# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix es una cuantización de precisión reducida del modelo GLM-4.7-Flash de zai-org, empaquetada específicamente para los aceleradores Tensix de Tenstorrent (arquitectura Blackhole y Wormhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y redistribuye los pesos en un formato propietario de bloques empaquetados (`bfp4-packed/`) pensado para ejecutarse con el runtime `tensix-runner` sobre `tt-metal` y `ttnn`.

El modelo conserva la arquitectura MoE ligera del original (`glm4_moe_lite`) y aplica cuantización de bloques en coma flotante (`bfloat4_b`, 4 bits) a las proyecciones MLA, MLP densas, MLP enrutadas y MLP compartidas, manteniendo el resto de tensores en `bf16` o `float32`. El repositorio ocupa 20,7 GB en disco y está orientado a inferencia de texto en inglés y chino.

Su relevancia es doble: por un lado, permite ejecutar un modelo MoE de gran tamaño sobre hardware de Tenstorrent con consumo energético medido (39,3 W en un solo chip, 164,3 W en configuración TP4 de cuatro chips); por otro, es uno de los pocos artefactos públicos que documenta métricas de degradación por cuantización (KL medio de 0,093059 frente a BF16) y rendimiento real en tok/s sobre Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE ligera (`glm4_moe_lite`) con atención MLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; las pruebas se ejecutan con `max_seq=4224` |
| Tipos de cuantizacion | `bfloat4_b` (block-floating-point 4 bits) en MLA, MLP densas, enrutadas y compartidas; `bf16`/`float32` en el resto |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`), descomprimibles a BF16 para Transformers |

## Arquitectura y entrenamiento

El modelo base es `zai-org/GLM-4.7-Flash`, una variante MoE ligera de la familia GLM-4.7 con atención de múltiples cabezas latentes (MLA). La versión de Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento de tipo block-floating-point sobre los tensores de mayor coste computacional y los reempaqueta en tiles nativos de Tensix para su ejecución en `tt-metal`/`ttnn` y `tt-forge`.

La cuantización cubre las proyecciones MLA (`q_b_proj`, `kv_a_proj_with_mqa`), las capas MLP densas, las MLP enrutadas y las MLP compartidas, con un error medio de KL de 0,093059 medido sobre 16.288 posiciones en inglés y coreano (WikiText-2 test y Wikipedia en coreano). Las filas de sufijo rotatorio (últimas 64 filas de cada cabeza de `q_b_proj` y de `kv_a_proj_with_mqa`) emplean ordenación par-antes-que-impar, un detalle crítico para reproducir la salida correcta al desempaquetar. El repositorio incluye un script (`python -m tensix_bfp.packed unpack`) para revertir los tiles a BF16 y cargarlos en Transformers 5.22.2 o superior.

## Capacidades

- Generación de texto autoregresiva en inglés y chino.
- Razonamiento y respuesta a preguntas de propósito general heredados del modelo base GLM-4.7-Flash.
- Ejecución en modo eager (un chip) y en modo traced con paralelismo tensorial TP4 (cuatro chips).
- Soporte de decodificación con kernels optimizados (`--kernels`) en el runtime `tensix-runner`.
- Compatibilidad con el ecosistema Transformers tras desempaquetar los tiles a BF16.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en edge: el modelo corre en un único chip Blackhole p300c a 39,3 W y 10,12 tok/s sostenidos, lo que lo hace adecuado para despliegues en entornos con restricciones térmicas o de alimentación donde no hay GPU disponible.
- Servicio de chat en chino e inglés: al soportar ambos idiomas de forma nativa, puede atender asistentes conversacionales bilingües en mercados asiáticos sin necesidad de un modelo multilingüe más pesado.
- Evaluación de hardware Tenstorrent: sirve como carga de referencia reproducible (pp512, tg128, tg512, energía por token) para comparar configuraciones de chips, TDP y versiones de `tt-metal`.
- Prototipado de pipelines MoE cuantizados: el repositorio documenta el proceso de empaquetado y desempaquetado, útil para equipos que quieran reproducir la metodología BFP4 sobre otros modelos.
- Investigación en cuantización block-floating-point: la métrica de KL frente a BF16 permite estudiar el impacto de `bfloat4_b` en capas MLA y MLP de forma aislada.
- Despliegue en clústeres TP4: con cuatro chips Blackhole se alcanzan 56,52 tok/s en tg128 a distancia 0 y 46,78 tok/s a distancia 4096, suficiente para cargas interactivas de un solo usuario o lotes pequeños.
- Integración en Transformers: tras desempaquetar a BF16, el modelo puede cargarse en pipelines estándar de Hugging Face para evaluación offline o generación por lotes.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole p300c a 180 W TDP, batch 1, decodificación simple, `max_seq=4224`, con `--kernels`:

| Configuración | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | eager | 352,73 | 8,53 | 7,22 | 10,12 | 39,3 | 3,885 |
| `bfp4` (TP4) | 4 | traced | 616,40 | 56,52 | 46,78 | no disponible | 164,3 | 2,926 |

Calidad de cuantización:

| Métrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,093059 |
| Corpus de evaluación | 16.288 posiciones (WikiText-2 test + Wikipedia en coreano) |
| PCC mínimo en capas 0/23/46 (1 chip, eager) | 0,999957 frente a referencia CPU en float32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: 20,691 GB para los pesos empaquetados `bfp4-packed/`.
- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (probado) y, por extensión del stack `tt-metal`/`ttnn`, potencialmente Wormhole; no se documenta soporte en GPU convencionales.
- Configuración mínima: 1 chip Blackhole p300c, modo eager, 39,3 W medidos.
- Configuración de mayor rendimiento: 4 chips en TP4, modo traced, 164,3 W y 56,52 tok/s en tg128.
- No cabe en GPU de consumo (RTX 4090, etc.) en su formato empaquetado, ya que el runtime es específico de Tensix; tras desempaquetar a BF16 el tamaño aumenta y no se documenta su huella exacta.
- Opciones de despliegue: `tensix-runner` (runtime propio), `tt-metal`, `ttnn` y `tt-forge`; para Transformers se requiere desempaquetar a BF16 con `tensix_bfp.packed unpack` y Transformers >= 5.22.2.
- Latencia y throughput: ver tabla de benchmarks (pp512 de 352,73 tok/s en 1 chip y 616,40 tok/s en TP4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix (este) | no disponible (MoE ligera) | no disponible | 10,12 tok/s sostenido en 1 chip; 56,52 tok/s en TP4 | MIT | Hugging Face, 115 descargas |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | no disponible en esta ficha | MIT (según upstream) | Hugging Face |
| Otras cuantizaciones de GLM-4.7-Flash (GGUF, AWQ, etc.) | no disponible | no disponible | no disponible | MIT | no disponible en la información proporcionada |

La comparativa se limita al modelo base y a la versión cuantizada; no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está empaquetado en tiles Tensix propietarios: no es cargable directamente en vLLM, llama.cpp, Ollama ni TGI sin desempaquetar a BF16.
- La cuantización `bfloat4_b` introduce una degradación medible (KL medio 0,093059 frente a BF16); en tareas sensibles a precisión numérica conviene validar la salida antes de producción.
- El corpus de evaluación de la cuantización incluye coreano, pero el modelo solo declara soporte de inglés y chino; no hay garantía de calidad en otros idiomas.
- No se documentan parámetros totales ni activos, ni longitud de contexto oficial; las pruebas usan `max_seq=4224`, por lo que contextos mayores no están verificados.
- El orden par-antes-que-impar de las filas rotatorias es un requisito estricto al desempaquetar; invertirlo produce salidas incorrectas.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia MIT se hereda del modelo upstream; el archivo `NOTICE` lista la revisión de origen y los cambios, que deben conservarse en redistribuciones.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en esta ficha.
- El número de descargas (115) y de likes (0) indica una adopción muy limitada, con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
