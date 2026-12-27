# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 es una cuantización comunitaria del modelo base inclusionAI/Ling-3.0-tiny, publicada por Xylolabs con el objetivo de ejecutar el modelo sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole) mediante la pila de software tt-metal/ttnn/tt-forge. El peso de la contribución no es el modelo en sí, sino el formato de cuantización BFP4 (block-floating-point con tipo `bfloat4_b`) aplicado a los módulos KDA y MLA, a los MLP densos, a los expertos y a la LM head, manteniendo el resto en bf16/float32.

La arquitectura subyacente es `bailing_hybrid` (combinación de atención lineal KDA y MLA con MLP de mezcla de expertos, según los tags de la model card), con código de modelado personalizado que requiere `trust_remote_code=True`, Transformers 4.57.1 y flash-linear-attention 0.4.2. La carpeta `bfp4/` empaquetada ocupa 4,794 GB y presenta una KL media de 0,0903 frente a BF16 medida sobre 16.276 posiciones de inglés y coreano.

Su relevancia es acotada pero concreta: permite desplegar un modelo híbrido de atención lineal sobre hardware Tenstorrent con un consumo medido de 38,3 W y 2,102 J/token en un chip Blackhole p300c, lo que lo sitúa en el nicho de inferencia de bajo consumo energético fuera de la pila CUDA. La licencia es MIT, heredada del modelo original, lo que facilita el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (KDA + MLA, MLP denso y expertos) |
| Parametros totales | no disponible (el recuento del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en la medición se evalúan posiciones hasta 4096) |
| Tipos de cuantizacion | BFP4 con tipo de dato `bfloat4_b` (block floating point) en KDA, MLA, MLP densos, expertos y LM head; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluación de KL cubre inglés y coreano) |
| Licencia | MIT (código de modelado original con cabecera Apache-2.0; scripts en `LICENSE-CODE`) |
| Formato de pesos | safetensors, empaquetado propietario para TT-NN en la carpeta `bfp4/` |

## Arquitectura y entrenamiento

El modelo base, inclusionAI/Ling-3.0-tiny, usa una arquitectura híbrida identificada en los tags como `bailing_hybrid`. Los componentes cuantizados de forma explícita en la model card son los módulos KDA (atención lineal), MLA (multi-head latent attention), el MLP denso, los expertos de la mezcla y la LM head. El resto de tensores permanece en bf16 o float32. La cuantización es de tipo block-floating-point con formato `bfloat4_b`, aplicada mediante un pipeline GPTQ de Xylolabs (`tensix-bfp-gptq`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO del modelo base en la información proporcionada. La innovación técnica destacable en esta ficha es el empaquetado específico para TT-NN: los módulos `q_b_proj` y `kv_a_proj_with_mqa` de las capas 3, 7, 11, 15, 19 y 23 requieren un reordenamiento concreto (conservar las primeras 128 filas de cada cabeza de `q_b_proj` y permutar las 64 últimas en pares pares/impares; conservar las primeras 512 filas de `kv_a_proj_with_mqa` y aplicar la misma permutación a sus 64 últimas filas), con índices relativos al sufijo rotatorio empezando en cero. Cualquier implementación debe alinear los pares rotatorios con este orden de empaquetado.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Atención lineal (KDA) combinada con atención latente multi-cabeza (MLA) para secuencias largas con coste subcuadrático en el componente lineal.
- Razonamiento y generación de código: no hay documentación explícita en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la evaluación de calidad de cuantización cubre inglés y coreano.
- Ejecución sobre NPUs Tenstorrent Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge.
- Modo «thinking» o etiquetas think: no disponible.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: el modelo se ha medido en un chip Blackhole p300c con un límite de 180 W, obteniendo 38,3 W de media y 2,102 J/token en decodificación de 512 tokens; es adecuado para despliegues con restricciones de energía o de refrigeración.
- Servicio de generación de texto en FPGA/NPU fuera de la pila NVIDIA: al estar empaquetado para TT-NN y contar con `pack_tensix.py` y `verify_grid.py`, se puede integrar en nodos TT-QuietBox 2 sin dependencias CUDA en tiempo de ejecución (aunque el empaquetado sí las requiere).
- Evaluación de calidad de cuantización en producción: la model card publica una KL media de 0,0903 frente a BF16 sobre 16.276 posiciones, lo que permite fijar ese valor como umbral de aceptación antes de sustituir un despliegue BF16 por BFP4.
- Investigación en atención lineal híbrida: el modelo combina KDA y MLA en un mismo bloque, por lo que sirve como banco de pruebas para estudiar el comportamiento de atención lineal a ventanas de hasta 4096 tokens en el proceso de decodificación medido.
- Llama a agentes de código para el empaquetado: la model card incluye un prompt listo para dar a un agente de programación que descargue los pesos y los empaquete para TT-NN, útil como caso de automatización de flujos de despliegue.
- Integración en pipelines de transformers con código remoto: al usar `trust_remote_code=True` con Transformers 4.57.1 y flash-linear-attention 0.4.2, se puede envolver en un servicio HTTP interno para pruebas de regresión del modelo original versus la versión cuantizada.
- Reproducción de benchmarks en nodos Tenstorrent: los datos de `pp512`, `tg128` (a distancia 0 y 4096) y `tg512` permiten validar nodos TT-QuietBox 2 y detectar degradaciones de versión de ttnn.

## Benchmarks y rendimiento

Calidad de cuantización (KL media a BF16, 16.276 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat; límite de KL media fijado en 1,5 veces la referencia Q4_K_M):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4/` | KDA, MLA, MLP densos, expertos y LM head en bfloat4_b; resto bf16/float32 | 4,794 | 0,0903 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, límite 180 W), `tensix-runner` commit `9321318`, ttnn 0.83.0, un usuario, decodificación sin trazar, media de 3 ejecuciones; potencia y energía del chip sobre 512 tokens de decodificación:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4/` | 1 | 285,93 | 18,04 | 18,25 | 18,22 | 38,3 | 2,102 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; la carpeta BFP4 empaquetada ocupa 4,794 GB, pero el despliegue objetivo es sobre NPU Tenstorrent con memoria propia.
- Hardware objetivo: NPUs Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole; el rendimiento publicado corresponde a un único chip Blackhole p300c en TT-QuietBox 2.
- GPU consumidoras: el empaquetado (`pack_tensix.py`) y el modelo original en Hugging Face requieren dependencias CUDA/FLA, pero la inferencia publicada es sobre Tensix, no sobre GPU.
- Opciones de despliegue: `tensix-runner` de Xylolabs y la guía del Model Zoo (`modelzoo.xylolabs.com/m/ling-3.0-tiny-tenstorrent-tensix/`); la carga con Transformers requiere `trust_remote_code=True`, Transformers 4.57.1 y flash-linear-attention 0.4.2. No hay referencias a vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 285,93 tok/s en prefill de 512 tokens y 18,04-18,25 tok/s en decodificación, prácticamente invariante entre distancia 0 y 4096.
- Eficiencia energética: 2,102 J/token con 38,3 W de media en decodificación de 512 tokens.
- Verificación: se incluyen `pack_tensix.py` y `verify_grid.py` en `bfp4/` para el empaquetado y la comprobación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | BFP4 empaquetado TT-NN (4,794 GB), safetensors | MIT | Tensix (Wormhole, Blackhole) |
| inclusionAI/Ling-3.0-tiny (original) | no disponible | no disponible | safetensors bf16 | MIT (según la model card) | GPU (CUDA, FLA) |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | cuantización Q4_K_M | no disponible | no disponible |

No se han documentado en la información disponible otros modelos cuantizados específicamente para NPU Tenstorrent con los que comparar parámetros o rendimiento.

## Limitaciones y advertencias

- No se dispone de datos del modelo base sobre parámetros totales, parámetros activos, longitud de contexto máxima ni idiomas soportados; cualquier decisión de producción en esos ejes requiere consultar la card original.
- La cuantización introduce una pérdida medible: KL media de 0,0903 frente a BF16, aunque dentro del límite declarado de 1,5 veces la referencia Q4_K_M.
- El código de modelado original exige `trust_remote_code=True`, lo que implica ejecutar código no auditado; conviene revisarlo antes de desplegar.
- El proceso de empaquetado depende de versiones fijas (Transformers 4.57.1, flash-linear-attention 0.4.2, ttnn 0.83.0, commit `9321318` de `tensix-runner`); otras versiones pueden romper la disposición de pesos.
- Requiere un reordenamiento específico de `q_b_proj` y `kv_a_proj_with_mqa` en las capas 3, 7, 11, 15, 19 y 23; una implementación que no respete el orden de pares rotatorios producirá resultados silenciosamente incorrectos.
- El reordenamiento indicado se limita a esas seis capas según la documentación; no se explicita el tratamiento de las capas restantes, lo que constituye una laguna documental.
- La medición de rendimiento es de un único caso (un chip, un usuario, decodificación sin trazar, media de 3 ejecuciones); no hay datos de concurrencia, lotes mayores ni multi-chip.
- El proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia MIT aplica al modelo; el archivo de modelado original conserva cabecera Apache-2.0 y los scripts propios se rigen por `LICENSE-CODE`, por lo que hay que revisar los tres textos antes de redistribuir.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Uso comercial: permitido en principio por la licencia MIT, sujeta a las condiciones del código Apache-2.0 incluido.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4)
- [Modelo base inclusionAI/Ling-3.0-tiny](https://huggingface.co/inclusionAI/Ling-3.0-tiny)
- [Guía en el Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/ling-3.0-tiny-tenstorrent-tensix/)
- [Repositorio XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [Commit de referencia 9321318 de tensix-runner](https://github.com/XylolabsInc/tensix-runner/tree/9321318d563400d3d7c6b881439fbe96f6af324d)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md)
