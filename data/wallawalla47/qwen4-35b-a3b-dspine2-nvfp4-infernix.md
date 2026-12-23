# wallawalla47/Qwen4-35B-A3B-DSpine2-NVFP4-Infernix

## Resumen

`wallawalla47/Qwen4-35B-A3B-DSpine2-NVFP4-Infernix` es un artefacto companion para Infernix: el drafter DSpine2 de Tencent para Qwen4-35B-A3B, cuantizado a NVFP4 y empaquetado para el motor C++/CUDA Infernix. No es un modelo autonomo: se carga junto a un artefacto Qwen4-35B-A3B (`--draft-model`) y propone hasta siete tokens por ronda de decodificacion que el modelo completo verifica despues, de modo que cada token emitido sigue siendo eleccion del modelo principal.

El modelo base es `tencent/Qwen4-35B-A3B-DSpine2-b8`, un MoE de 35.000 millones de parametros totales y 3.000 millones activos (denominacion A3B). El drafter ocupa solo 388.878.852 bytes (0,4 GB de repo) porque lee el token embedding y el output head del artefacto principal y almacena unicamente sus propias capas. Su proposito es acelerar la decodificacion especulativa en contextos de agente largos sobre una unica RTX 5090 (Blackwell), donde reporta un 9 % mas de velocidad que el drafter DFlash2 incluido por defecto.

Es relevante ahora por dos motivos: demuestra el estado de las tecnicas de decodificacion especulativa cuantizada en 4 bits para GPUs consumer de gama alta, y sirve como ejemplo de ecosistema de inferencia alternativo (Infernix) fuera de vLLM o llama.cpp. El autor advierte explicitamente que el artefacto, la receta de conversion y la model card se generaron con asistencia de IA y que se trata de trabajo de aficionado, probablemente incompleto o impreciso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (drafter para Qwen4-35B-A3B, modelo MoE con Gated DeltaNet; arquitectura del drafter no detallada) |
| Parametros totales | no disponible (artefacto de 388.878.852 bytes; lee embedding y head del modelo principal) |
| Parametros activos | no disponible (el modelo base es A3B, ~3.000 millones activos) |
| Longitud de contexto | no disponible (depende del artefacto Qwen4-35B-A3B cargado; `--max-context auto`) |
| Tipos de cuantizacion | NVFP4 (4 bits con escalas por minimo error cuadratico, activaciones de 16 bits) en 46 proyecciones grandes; `q8_g32_fp16` (codigos de 8 bits, una escala FP16 por grupo) en 58 proyecciones pequenas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario de Infernix); incluye `.infernix.conversion.json` |

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificacion especulativa: en cada ronda propone hasta siete tokens que el modelo Qwen4-35B-A3B completo verifica, garantizando que la salida final proviene del modelo principal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el drafter.

La conversion se realizo desde el checkpoint de Tencent (revision `52c91fbb36fb9e9e6de6300869b931fd9b18c97e`) con la receta `qwen4_35b_a3b_dspine2_nvfp4` de Infernix. El 88 % de los valores (46 proyecciones grandes: queries de atencion, MLP, entradas de Gated DeltaNet, contexto y cola) se cuantizaron a NVFP4 con escalas optimizadas para minimo error cuadratico y activaciones de 16 bits; las 58 proyecciones menores usan `q8_g32_fp16`. El drafter consume aproximadamente 1 GB de VRAM (pesos y tablas derivadas del head y el embedding del modelo principal), y al no cargarse DFlash2 en paralelo la KV cache es un 3,5 % menor en los artefactos NVFP4. La seleccion de longitud de borrador puede ser dinamica (`--draft-tokens auto`), calibrada por peticion segun las probabilidades del propio drafter.

## Capacidades

- Decodificacion especulativa: propone hasta siete tokens por ronda para verificacion del modelo principal.
- Longitud de borrador adaptativa por ronda (`--draft-tokens auto`) calibrada con las probabilidades del drafter.
- Compatibilidad con todos los artefactos Qwen4-35B-A3B de Infernix: NVIDIA NVFP4 Dense8 (recomendado), NVIDIA NVFP4, NVFP4 Dense8, NVFP4, FP8 y Swift FP8.
- Concurrencia de 1 a 8 peticiones (`--max-concurrency`); con `--draft-tokens auto` en artefactos NVFP4, las rondas de una a tres peticiones usan borradores y las de cuatro o mas decodifican sin ellos.
- Modo reproducible (`--reproducible`) que mantiene la salida de una peticion identica independientemente de lo que se ejecute en paralelo.
- No soporta el formato KV `k4v2`; el resto de formatos KV si funcionan.
- No requiere archivos de Dynamic LoRA: la configuracion se aplica al modelo objetivo con su gate y adaptador.

## Casos de uso

- Aceleracion de agentes de contexto largo en una RTX 5090: es el escenario para el que se diseno el drafter, con un 9 % mas de velocidad que DFlash2 en contextos de agente largos y una peticion a la vez. Se activa con `--draft-model` y `--spec auto`.
- Servicio local de un solo usuario con Qwen4-35B-A3B en NVFP4: el drafter ocupa ~1 GB adicional de VRAM y reduce el coste por token en tareas de generacion larga donde la verificacion especulativa compensa.
- Pipelines de inferencia con salida reproducible: con `--reproducible` se garantiza que la salida de una peticion no depende de la concurrencia, util para evaluaciones comparativas y pruebas de regresion.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como banco de pruebas para comparar DSpine2 frente a DFlash2 con distintas longitudes de borrador y formatos KV.
- Despliegue de alto rendimiento en Blackwell: al estar cuantizado a NVFP4 y disenado para la RTX 5090, permite ejecutar un MoE de 35B en una unica GPU consumer de gama alta.
- Integracion en flujos de trabajo con Dynamic LoRA: el drafter no necesita los archivos de LoRA, por lo que puede combinarse con adaptadores aplicados al modelo objetivo sin duplicar configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento reportados son relativos al drafter DFlash2:

| Escenario | DSpine2 frente a DFlash2 |
|---|---|
| Contextos de agente largos, una peticion a la vez | 9 % mas rapido |
| Prompts cortos | 6-23 % mas lento |
| `--lm-head-draft` en prompts cortos | 1-3 % mas rapido |
| `--lm-head-draft` tras prompts largos | 1-8 % mas lento |
| Longitud de borrador fija de 7 | mas lento que `--draft-tokens auto` |

## Requisitos de hardware

- VRAM estimada: ~1 GB para el drafter (sus pesos y las tablas derivadas del head y el embedding del modelo principal), ademas de la VRAM del artefacto Qwen4-35B-A3B y su KV cache.
- GPU recomendada: RTX 5090 (Blackwell), unica GPU objetivo mencionada en la model card.
- Compatibilidad consumer: disenado especificamente para ejecutar Qwen4-35B-A3B en una RTX 5090; no se documenta soporte para otras GPUs consumer.
- Opciones de despliegue: exclusivamente Infernix (motor C++/CUDA, `infernix-serve.exe` o el launcher grafico). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisito de version: DSpine2 necesita una compilacion de `main` del 20 de diciembre de 2026 o posterior; la release `windows-2026.12.15` lo rechaza.
- Latencia y throughput: no se publican cifras absolutas; solo las diferencias relativas frente a DFlash2 indicadas arriba.

## Comparativa con modelos similares

| Aspecto | DSpine2 (este artefacto) | DFlash2 (RadixArk, incluido por defecto) |
|---|---|---|
| Funcion | Drafter de decodificacion especulativa | Drafter de decodificacion especulativa |
| Cuantizacion | NVFP4 + `q8_g32_fp16` | no disponible |
| Tamano del artefacto | 0,4 GB | no disponible |
| Contextos largos de agente | 9 % mas rapido | referencia |
| Prompts cortos | 6-23 % mas lento | referencia |
| Licencia | Apache 2.0 | no disponible |
| Disponibilidad | Opcional, se activa con `--draft-model` | Incluido en todos los artefactos Qwen4-35B-A3B de Infernix |

No se dispone de informacion sobre otros drafters comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un artefacto Qwen4-35B-A3B de Infernix junto al que cargarse, no produce texto.
- En prompts cortos es entre un 6 % y un 23 % mas lento que el drafter DFlash2 incluido por defecto; solo compensa en contextos de agente largos y con una peticion a la vez.
- En la ruta por defecto, el texto puede diferir del que se obtendria sin drafter cuando dos palabras obtienen puntuaciones casi identicas; `--reproducible` elimina esa dependencia.
- Con `--max-concurrency` de 4 o mas en artefactos NVFP4 no se usan borradores, por lo que la aceleracion desaparece en escenarios de alta concurrencia.
- El formato KV `k4v2` no esta soportado.
- Requiere una compilacion reciente de Infernix (`main` del 20 de diciembre de 2026 o posterior); las releases anteriores lo rechazan.
- El autor declara que el artefacto, la receta de conversion, el motor y la model card se generaron con asistencia de IA y que es trabajo de aficionado, probablemente incompleto o impreciso.
- Riesgo de alucinacion y sesgos: no disponibles para el drafter; dependen del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0, permisiva para uso comercial, con archivos `LICENSE` y `NOTICE` de Tencent que incluyen atribucion y cambios.
- El artefacto tiene 141 descargas y 1 like en el momento de la consulta, lo que indica un ecosistema muy reducido y poco validado.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-DSpine2-NVFP4-Infernix
- Modelo base: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Repositorio de Infernix: https://github.com/Wallawalla47/Infernix
- Releases de Infernix: https://github.com/Wallawalla47/Infernix/releases
- Documentacion de Dynamic LoRA: https://github.com/Wallawalla47/Infernix/blob/d01979a7e143792b63ed996825db8ad0be472927/docs/lora.md#dynamic-lora
- Artefacto recomendado NVIDIA NVFP4 Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Artefacto NVIDIA NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Artefacto NVFP4 Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Artefacto NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Artefacto FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Artefacto Swift FP8: https://huggingface.co/Wallawalla47/Swift-Qwen4-35B-A3B-FP8-Infernix
