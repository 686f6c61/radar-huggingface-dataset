# rchasman-leap/Nemotron-3-Diarization-NEMOINT1

## Resumen

Nemotron-3-Diarization-NEMOINT1 es una conversión cuantizada de solo pesos del modelo `nvidia/Nemotron-3-Diarization` de NVIDIA, orientada a la diarización de hablantes (identificación de quién habla en cada segmento de una grabación de audio). El autor del repositorio es `rchasman-leap`, que publica los checkpoints preconvertidos en dos variantes: INT8 por fila (W8) y 4 bits con grupos de 32 (W4-g32), con escalas FP32 por fila o por grupo y activaciones en FP32.

El objetivo principal es habilitar inferencia nativa sin dependencias dinámicas ("zero-dylib") mediante los runtimes en Rust `rchasman/nemotron-diar-rs` y `rchasman/nemotron-diar-blood`. La motivación técnica declarada por el autor es evitar la cuantización dinámica de activaciones (W8A8), que divergía respecto a PyTorch FP32 en CPU, y mantener en cambio paridad exacta en las decisiones de frame con el checkpoint FP32 original.

La relevancia práctica es la reducción del peso en disco: de un checkpoint FP32 de aproximadamente 397 MB se pasa a 104,97 MB (W8) o 67,83 MB (W4-g32), manteniendo según el autor un DER (Diarization Error Rate) agregado de 15,96 % (W8) y 15,95 % (W4-g32) frente a 16,26 % (FP32) en un benchmark telefónico de 31 llamadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de diarizacion de hablantes de NVIDIA (Nemotron-3-Diarization) con 186 matrices lineales en el encoder; detalles de arquitectura no disponibles |
| Parametros totales | 97.517.568 parametros en el encoder (98,28 % del modelo); 1.708.936 parametros en FP32 no cuantizados (biases, LayerNorms, proyeccion del embedder, upsampler Conv1D, classifier head y `silence_embeds`). Total exacto no disponible |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Weight-only INT8 por fila (`|i1`, escala f32 por fila) y weight-only 4-bit group-32 (`|u1`, nibbles empaquetados, escala f32 por grupo); activaciones en FP32 |
| Idiomas soportados | No disponible (modelo de audio, la model card no declara idiomas) |
| Licencia | NVIDIA Open Model License (OpenMDW-1.1), heredada del modelo base |
| Formato de pesos | Binario propio `.bin` con trailer de integridad SHA-256 de 32 bytes; no safetensors ni GGUF |

## Arquitectura y entrenamiento

No se proporciona informacion detallada de la arquitectura interna ni del proceso de entrenamiento del modelo original en la informacion disponible. La model card indica que el checkpoint deriva de `nvidia/Nemotron-3-Diarization` en la revision fijada `52a432672732425e4c19765b9fec9b5810e6f4ba`, y que no se realizo reentrenamiento ni fine-tuning: se trata exclusivamente de una conversion de formato y cuantizacion de solo pesos.

El detalle tecnico aportado se centra en el esquema de cuantizacion. Se cuantizan las 186 matrices lineales del encoder (97.517.568 parametros, 98,28 % del total) y se dejan en FP32 el resto de componentes (biases, LayerNorms, proyeccion del embedder, Conv1D del upsampler, classifier head y `silence_embeds`, sumando 1.708.936 parametros). Cada fichero termina con un trailer SHA-256 de 32 bytes que se verifica antes de la inferencia. El autor descarta W8A8 (cuantizacion dinamica de activaciones) porque divergia en CPU, con un empeoramiento de +6,17 puntos de DER en la peor llamada; las variantes weight-only W8 y W4-g32 alcanzaron 55.200 de 55.200 decisiones de frame identicas (100,00 %) frente a PyTorch CPU en `nemotron-diar-rs`.

## Capacidades

- Diarizacion de hablantes: segmentacion de audio en turnos y asignacion de etiquetas de hablante, con salida en formato RTTM segun el ejemplo de la model card.
- Inferencia nativa sin bibliotecas dinamicas ("zero-dylib") mediante los runtimes en Rust `nemotron-diar-rs` y `nemotron-diar-blood`.
- Verificacion de integridad SHA-256 de los pesos antes de la inferencia.
- Ejecucion en CPU con activaciones FP32 y paridad declarada con PyTorch CPU en las decisiones de frame.
- Entrada de audio telefonico y mono a 16 kHz segun el ejemplo de uso (`call_16k_mono.wav`).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision, texto generativo o audio generativo: no disponibles; el modelo es especifico de diarizacion.

## Casos de uso

- Analisis de grabaciones telefonicas: el modelo procesa audio mono a 16 kHz y produce etiquetas de hablante por segmento; los checkpoints cuantizados (104,97 MB en W8, 67,83 MB en W4-g32) permiten desplegarlo en servidores de telefonia con recursos limitados.
- Transcripcion con atribucion de hablante: la salida en formato RTTM se puede cruzar con la salida de un sistema ASR para etiquetar cada transcripcion con el hablante correspondiente, lo que es util en actas de reuniones y soporte telefonico.
- Procesado de audio en el borde sin dependencias: el runtime en Rust con filosofia zero-dylib permite integrar la diarizacion en un binario unico desplegable en entornos con restricciones de librerias compartidas.
- Analisis forense y de compliance de llamadas: la verificacion SHA-256 del trailer antes de la inferencia aporta trazabilidad sobre los pesos utilizados, relevante en pipelines con requisitos de auditoria.
- Procesamiento por lotes en CPU: la paridad exacta de decisiones de frame con PyTorch CPU (55.200/55.200) permite sustituir el checkpoint FP32 por el cuantizado en infraestructura sin GPU con resultados equivalentes segun el autor.
- Investigacion y evaluacion de diarizacion: las dos variantes (W8 y W4-g32) facilitan la comparacion del impacto de la cuantizacion en DER sobre el mismo modelo base, con 15,96 % y 15,95 % frente a 16,26 % del FP32 en el benchmark del autor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card sobre un benchmark telefonico de 31 llamadas (DER agregado, menor es mejor):

| Variante | DER agregado | Tamano | Paridad de decisiones de frame con PyTorch CPU |
|---|---:|---:|---|
| FP32 (referencia upstream) | 16,26 % | ~397 MB | Referencia |
| Weight-only W8 (`|i1`, per-row) | 15,96 % | 104,97 MB | 55.200/55.200 (100,00 %) |
| Weight-only W4-g32 (`|u1`) | 15,95 % | 67,83 MB | 55.200/55.200 (100,00 %) |
| W8A8 (dinamica de activaciones) | +6,17 puntos en la peor llamada respecto a FP32 | No disponible | No aplica |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es de diarizacion de audio y no de texto generativo.

## Requisitos de hardware

- VRAM: no disponible. El modelo se ejecuta en CPU segun la model card.
- Memoria en disco: 104.968.800 bytes para W8 y 67.828.832 bytes para W4-g32; el repo ocupa 0,2 GB.
- GPU recomendadas: no disponibles; el runtime documentado es CPU nativa en Rust.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: binario `nemotron-diar` del proyecto `rchasman/nemotron-diar-rs` y runtime `rchasman/nemotron-diar-blood`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `.bin` propio no es GGUF ni safetensors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Diarization-NEMOINT1 (W8 / W4-g32) | 97,5 M en encoder + 1,7 M FP32 | No disponible | DER 15,96 % / 15,95 % en benchmark propio de 31 llamadas | NVIDIA Open Model License | Hugging Face, 0 descargas |
| nvidia/Nemotron-3-Diarization (FP32) | Mismo modelo base, ~397 MB | No disponible | DER 16,26 % en el mismo benchmark | NVIDIA Open Model License | Hugging Face (modelo upstream) |
| Otros modelos de diarizacion | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos en la informacion disponible es frente al checkpoint FP32 del que deriva. No se proporcionan resultados de otros sistemas de diarizacion.

## Limitaciones y advertencias

- No es un modelo generalista: solo realiza diarizacion de hablantes; no genera texto, no hace tool calling ni razonamiento.
- Los datos de rendimiento provienen de un benchmark propio del autor de 31 llamadas telefonicas; no hay evaluacion independiente ni en dominios distintos del telefonico.
- La cuantizacion W8A8 se descarta explicitamente por divergencia en CPU; no usar cuantizacion dinamica de activaciones si se busca paridad con FP32.
- El formato de pesos `.bin` es propietario del runtime de Rust referenciado; no es compatible con stacks habituales como llama.cpp, vLLM o Transformers sin conversion.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue.
- Licencia NVIDIA Open Model License (OpenMDW-1.1): el uso comercial esta sujeto a los terminos de dicha licencia; el modelo base tambien impone atribucion a NVIDIA.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2027-01-01, por lo que no hay validacion comunitaria del checkpoint.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de asignacion erronea de hablantes, cuantificado por el DER del 15-16 % en el benchmark citado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rchasman-leap/Nemotron-3-Diarization-NEMOINT1
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Runtime Rust: https://github.com/rchasman/nemotron-diar-rs
- Runtime Rust alternativo: https://github.com/rchasman/nemotron-diar-blood
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Fichero W8: https://huggingface.co/rchasman-leap/Nemotron-3-Diarization-NEMOINT1/resolve/main/nemotron-3-diarization-w8.bin
- Fichero W4-g32: https://huggingface.co/rchasman-leap/Nemotron-3-Diarization-NEMOINT1/resolve/main/nemotron-3-diarization-w4g32.bin
