# rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-8bit

## Resumen

Swift-1.5-Qwen3.8-27B-VectorCut-MLX-8bit es una cuantizacion en 8 bits para MLX (Apple Silicon) del modelo multimodal Swift-1.5-Qwen3.8-27B-VectorCut-BF16, publicado por el desarrollador independiente rarevector (Rare Vector Labs). Se construye sobre Qwen3.8-27B mediante un proceso de "ablacion quirurgica" denominado VectorCut que modifica selectivamente las capas MLP con compuerta (gated MLP), dando lugar a una variante sin censura ("uncensored") manteniendo intactos el codificador de vision y la cabeza MTP (multi-token prediction).

El modelo resuelve el problema de ejecutar un VLM de 27.781 millones de parametros en hardware Apple Silicon con un peso de aproximadamente 28 GB a 8,627 bits por peso, preservando las 333 tensores de vision en BF16 completo y los 15 tensores MTP sin tocar. Esto permite mantener velocidad nativa en el motor oMLX sin degradar la capacidad visual ni el rendimiento de decodificacion especulativa.

Es relevante para desarrolladores e investigadores que trabajan en Mac con chip Apple Silicon y necesitan un modelo multimodal conversacional multilingue (10 idiomas declarados) sin las restricciones de alineacion del modelo base original, con licencia propia (Swift Open License 1.0) y trazabilidad SHA-256 de los tensores modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.8-27B, con codificador de vision y cabeza MTP |
| Parametros totales | 27.781.427.952 (~27,78 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible (el benchmark muestra pruebas hasta 65.536 tokens de prompt) |
| Tipos de cuantizacion | MLX 8-bit (8,627 bpw, group_size=64); familia disponible en BF16, 8-bit, 6-bit y 4-bit |
| Idiomas soportados | Multilingue: en, zh, ja, ko, pt, ru, ar, fr, de, es |
| Licencia | swift-open-license-1.0 (derivada de Swift Open License v1.0 y Apache 2.0 de Qwen) |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 59,5 GB (incluye pesos y artefactos) |
| Peso de la cuantizacion 8-bit | ~28 GB |
| Bits por peso | 8,627 bpw |
| Group size | 64 |
| Tensores totales | 1.199 |
| Tensores MLP con compuerta modificados | 105 |
| Tensores de vision identicos | 333 / 333 (BF16) |
| Tensores MTP identicos | 15 / 15 |
| Tensores protegidos alterados | 0 |
| Modelo base | rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-BF16 (upstream: ukisai/Swift-1.5-Qwen3.8-27b) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal derivado de Qwen3.8-27B, con un codificador de vision acoplado y una cabeza MTP (multi-token prediction) que actua como acelerador de decodificacion. La intervencion de VectorCut aplica una ablacion quirurgica sobre 105 tensores de las capas MLP con compuerta, presumiblemente para eliminar direcciones de activacion asociadas a comportamientos de rechazo o censura, mientras que los 333 tensores del modulo visual y los 15 tensores MTP se conservan identicos al modelo upstream (verificado por auditoria SHA-256 contra ukisai/Swift-1.5-Qwen3.8-27b). De los 1.199 tensores totales, los 1.094 restantes no se declaran como protegidos y no se detalla su estado.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF, DPO o similar en el modelo original. La model card no documenta el proceso de entrenamiento de Qwen3.8-27B ni del afinado de ukisai. La innovacion tecnica destacable es la preservacion de la cabeza MTP y del codificador de vision durante la cuantizacion, algo que, segun el autor, otros builds "uncensored" suelen degradar accidentalmente. La cuantizacion MLX se realiza con group_size=64 y mantiene el modulo visual en BF16.

## Capacidades

- Generacion de texto conversacional multi-turno en 10 idiomas (en, zh, ja, ko, pt, ru, ar, fr, de, es).
- Vision e imagen-a-texto: pipeline image-text-to-text con codificador visual intacto en BF16.
- Razonamiento y codigo: el benchmark interno usa contexto de codigo Python, lo que sugiere uso previsto en tareas de programacion.
- Modo sin censura: la ablacion VectorCut elimina parte de los comportamientos de rechazo del modelo base.
- Decodificacion acelerada por MTP: los 15 tensores MTP se conservan para habilitar decodificacion especulativa en oMLX.
- Soporte de tool calling / function calling: no disponible (no se documenta explicitamente en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explicitamente).
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local multimodal en Mac: ejecutar el modelo en un Apple Silicon con 32 GB o mas de memoria unificada mediante oMLX, aprovechando la cuantizacion de 8 bits (~28 GB) para tareas de descripcion de imagenes y respuesta a preguntas visuales sin depender de la nube.
- Asistencia de codigo en local: el benchmark del autor usa contexto Python y muestra throughput estable hasta 65.536 tokens de prompt, lo que lo hace adecuado para autocompletado y revision de codigo en entornos de desarrollo sobre macOS.
- Procesamiento de documentos con imagenes: al conservar el codificador visual en BF16, puede extraer informacion de capturas, diagramas o formularios escaneados en flujos de digitalizacion por lotes.
- Investigacion sobre alineacion y censura: la ablacion quirurgica documentada (105 tensores modificados, 0 protegidos alterados) permite estudiar el efecto de eliminar direcciones de rechazo sobre el comportamiento del modelo con trazabilidad SHA-256.
- Atencion al cliente multilingue en local: con soporte para 10 idiomas y contexto de hasta 65.536 tokens demostrado, puede gestionar conversaciones multi-turno en despliegues con requisitos de privacidad que impiden usar APIs externas.
- Generacion de contenido asistida por imagen: redaccion de pies de foto, resumenes de graficos o traduccion de material visual en un pipeline integrado en herramientas de escritorio para Mac.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir el impacto de 8 bits frente a 6 y 4 bits del mismo modelo en tareas de vision y decodificacion MTP.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de inferencia del autor en un M5 Ultra con 256 GB de RAM usando oMLX (modelo de referencia: Swift-1.5-Qwen3.8-27B-VectorCut-oQ8e-mtp, contexto Python). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

Peticion unica:

| Test | TTFT (ms) | TPOT (ms) | PP TPS | TG TPS | E2E (s) | Throughput | Pico MLX |
|---|---|---|---|---|---|---|---|
| PP1024/TG128 | 885,4 | 13,84 | 1156,5 | 72,8 | 2,648 | 435,0 tok/s | 33,85 GB |
| PP4096/TG128 | 2949,1 | 14,52 | 1388,9 | 69,4 | 4,799 | 880,1 tok/s | 34,91 GB |
| PP16384/TG128 | 12271,2 | 10,89 | 1335,2 | 92,5 | 13,670 | 1207,9 tok/s | 35,72 GB |
| PP32768/TG128 | 26129,0 | 6,86 | 1254,1 | 146,8 | 27,018 | 1217,6 tok/s | 36,87 GB |
| PP65536/TG128 | 61312,1 | 14,60 | 1068,9 | 69,0 | 63,209 | 1038,8 tok/s | 39,25 GB |

Batching continuo (PP1024 / TG128):

| Batch | TG TPS | Speedup | PP TPS | PP TPS/req | TTFT (ms) | E2E (s) |
|---|---|---|---|---|---|---|
| 1x | 72,8 | 1,00x | 1156,5 | 1156,5 | 885,4 | 2,648 |
| 2x | 60,3 | 0,83x | 1141,6 | 570,8 | 1727,9 | 5,992 |
| 4x | 118,3 | 1,63x | 1199,2 | 299,8 | 2931,3 | 7,659 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~28 GB de pesos en 8 bits; el pico medido por el autor en oMLX oscila entre 33,85 GB (prompt de 1.024 tokens) y 39,25 GB (prompt de 65.536 tokens).
- Hardware de referencia del autor: M5 Ultra con 256 GB de RAM. Para uso real se recomienda un Mac con al menos 48-64 GB de memoria unificada si se trabaja con contextos largos.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta (M3/M4/M5 Max o Ultra con 48 GB o mas). No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Despliegue: exclusivamente via MLX y el motor oMLX (https://github.com/jundot/omlx). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato; para esos motores habria que usar los pesos BF16 o GGUF, que no se ofrecen en esta publicacion.
- Latencia y throughput medidos: TTFT de 885 ms con prompt de 1.024 tokens, hasta 61,3 s con 65.536 tokens; generacion de 69-147 tok/s segun configuracion; batching de 4 peticiones alcanza 118,3 tok/s agregados (1,63x sobre una sola peticion).
- Cuantizaciones alternativas de la misma familia: 6-bit (~21 GB) y 4-bit (~15 GB), utiles para Mac con 24-32 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-VectorCut-MLX-8bit | 27,78 B | no disponible (probado hasta 65.536) | MLX 8-bit (~28 GB) | Swift Open License 1.0 | Hugging Face |
| Swift-1.5-Qwen3.8-27B-VectorCut-BF16 | 27,78 B | no disponible | Safetensors BF16 (~55 GB) | Swift Open License 1.0 | Hugging Face |
| Qwen3.8-27B (upstream) | no disponible | no disponible | Safetensors (formato original) | Apache 2.0 | Hugging Face |
| ukisai/Swift-1.5-Qwen3.8-27b (upstream del afinado) | no disponible | no disponible | Safetensors | Swift Open License 1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks academicos) entre estas variantes en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion elimina parte de los comportamientos de rechazo, lo que incrementa el riesgo de generar contenido sensible, ofensivo o inseguro sin filtros. No es apto para despliegues publicos sin moderacion adicional.
- Es una cuantizacion de 8 bits: aunque preserva vision y MTP en BF16, puede haber degradacion menor frente al maestro BF16 en tareas de razonamiento complejo o matices linguisticos.
- Solo funciona en Apple Silicon con MLX y oMLX; no es portable a CUDA ni a otros runtimes sin reconversion.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar sesgos conocidos.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados.
- El contexto maximo real no se declara; las pruebas llegan a 65.536 tokens de prompt, pero no se confirma cual es el limite de la ventana.
- Licencia Swift Open License 1.0: es una licencia "other" con terminos propios; es necesario revisar el archivo LICENSE y NOTICE antes de uso comercial. El modelo deriva de Qwen (Apache 2.0) y de ukisai (Swift Open License v1.0), por lo que pueden aplicar condiciones adicionales.
- El autor es un desarrollador independiente; no hay garantias de soporte ni mantenimiento a largo plazo.
- El rendimiento medido corresponde a un M5 Ultra con 256 GB de RAM; en equipos con menos memoria el throughput y el contexto util seran menores.
- El batching de 2 peticiones muestra una caida de throughput (0,83x) en las mediciones del autor, lo que sugiere ineficiencia en concurrencia baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-8bit
- Modelo base BF16: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-BF16
- Cuantizacion MLX 6-bit: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-6bit
- Cuantizacion MLX 4-bit: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-4bit
- Upstream del afinado: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://huggingface.co/RareVector
- Motor oMLX: https://github.com/jundot/omlx
- Apoyo al autor: https://ko-fi.com/rarevector
