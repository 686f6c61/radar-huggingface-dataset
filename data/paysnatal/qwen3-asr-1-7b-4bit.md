# Paysnatal/Qwen3-ASR-1.7B-4bit

## Resumen

Qwen3-ASR-1.7B-4bit es una conversión cuantizada a 4 bits del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-1.7B, realizada por el usuario Paysnatal para su uso en Apple Silicon mediante el framework MLX. El modelo está pensado para ejecutar transcripción de voz en el dispositivo (on-device) en aplicaciones de escritorio para macOS, concretamente en la aplicación SaidIn. No se trata de un lanzamiento oficial del equipo Qwen, sino de una versión de la comunidad derivada de la revisión concreta 7278e1e del modelo original.

La conversión mantiene intacta la arquitectura del modelo base: un codificador de voz (audio encoder) y un decodificador de texto (text decoder) del Qwen3-ASR-1.7B, con aproximadamente 1.700 millones de parámetros totales. La cuantización aplica 8 bits a las 147 matrices del codificador de voz y 4 bits a las 197 matrices del decodificador de texto, con cuantización afín y tamaño de grupo 64. El resultado ocupa 1,3 GB en el repositorio, lo que facilita el despliegue en portátiles y equipos Apple con memoria unificada.

Es relevante ahora porque permite ejecutar un modelo ASR de casi 2.000 millones de parámetros en hardware de consumo y sin conexión, sin depender de servicios en la nube, manteniendo la licencia Apache 2.0 del modelo original. El interés técnico principal es la combinación de precisión mixta (8 bits en el encoder, 4 bits en el decoder) para preservar calidad de reconocimiento de voz mientras se reduce el espacio de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de voz + decodificador de texto (Qwen3-ASR, transformador) |
| Parámetros totales | ~1.700 millones (modelo base 1.7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (decoder) y 8 bits (audio encoder), cuantización afín, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), quantization_config.json |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del Qwen3-ASR-1.7B: un codificador de audio que transforma la señal de voz en representaciones, seguido de un decodificador de texto que genera la transcripción. La conversión a MLX reordena los kernels de convolución para MLX y emplea embeddings ligados (tied embeddings), conservando el vocabulario, los ficheros de merges y la configuración del modelo original. El proceso de cuantización se realizó con MLX 0.30.6, convirtiendo primero los pesos oficiales en BF16 a FP16 y aplicando después la cuantización: 147 matrices del encoder en 8 bits y 197 del decoder en 4 bits.

No se llevó a cabo ningún tipo de ajuste fino ni entrenamiento adicional; el autor indica expresamente que no se declara ninguna mejora de calidad respecto al original. El fichero de pesos `weights.safetensors` tiene el hash SHA-256 `5c9177b6fc67851d3c1af234ab8bd9d240faf07d08499bf3e751257d1ec88c5f`, y se indica que es idéntico byte a byte al de la conversión comunitaria de Daniel Moon (moona3k). No se dispone de información sobre los datos de entrenamiento del modelo base, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO).

## Capacidades

- Reconocimiento automático del habla (transcripción de voz a texto), tarea principal del modelo.
- Inferencia local en Apple Silicon mediante el framework MLX.
- Ejecución offline, sin conexión a servicios en la nube.
- Uso ligero en memoria gracias a la cuantización mixta 8/4 bits.
- Integración en aplicaciones de escritorio para macOS (caso SaidIn).
- Compatibilidad con runtimes MLX compatibles con Qwen3-ASR que carguen `weights.safetensors` y `quantization_config.json`.
- Capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada adicional o modo de razonamiento: no disponible.
- Soporte multilingüe: no disponible (el autor no especifica idiomas).

## Casos de uso

- Transcripción en tiempo real en aplicaciones de escritorio para macOS: el modelo puede ejecutarse en memoria unificada de un Mac gracias a los 1,3 GB de pesos cuantizados, permitiendo dictado y subtitulado sin conexión.
- Aplicaciones de notas de voz y reuniones: transcripción local de grabaciones para herramientas de notas que requieran privacidad y no quieran enviar audio a la nube.
- Subtitulado offline de vídeo y pódcast: procesado por lotes en portátiles Apple para generar transcripciones sin depender de APIs externas.
- Accesibilidad: dictado por voz en aplicaciones de escritura para usuarios con movilidad reducida al integrarse en runtimes MLX dentro de apps nativas.
- Automatización de documentación clínica o de campo: transcripción de entrevistas y notas dictadas en equipos portátiles donde no hay red disponible.
- Prototipos de investigación en ASR: evaluación de un modelo de 1,7B en hardware de consumo mediante MLX, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada mínima estimada: alrededor de 1,3 GB de pesos en memoria, más las activaciones del contexto y del audio de entrada, por lo que se recomienda al menos 4 GB de memoria unificada en Apple Silicon.
- Hardware objetivo: Apple Silicon (chips M1/M2/M3/M4 y superiores) con memoria unificada.
- ¿Cabe en GPU de consumo? El formato MLX está orientado a Apple Silicon; para GPU NVIDIA no es un formato directamente desplegable sin reconversión previa.
- Opciones de despliegue: runtime MLX compatible con Qwen3-ASR que cargue `weights.safetensors` y `quantization_config.json`. No es un checkpoint de Transformers; vLLM, TGI, llama.cpp u Ollama no están indicados para esta build concreta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Paysnatal/Qwen3-ASR-1.7B-4bit | ~1,7B (cuantizado 8/4 bits) | no disponible | Apache 2.0 | MLX (Apple Silicon), 1,3 GB | Conversión comunitaria, no oficial |
| Qwen/Qwen3-ASR-1.7B | ~1,7B (BF16) | no disponible | Apache 2.0 | Hugging Face, pesos originales | Modelo oficial de referencia |
| moona3k/mlx-qwen3-asr-1.7b-4bit | ~1,7B (cuantizado 8/4 bits) | no disponible | Apache 2.0 | MLX (Apple Silicon) | Conversión comunitaria con pesos idénticos byte a byte al presente modelo |

## Limitaciones y advertencias

- Al ser una conversión comunitaria, no está respaldada ni avalada por el equipo Qwen original ni por el conversor comunitario de referencia; tampoco percibe ninguna mejora de calidad.
- Las capacidades, el rendimiento y las limitaciones heredan las del modelo base; el autor remite a la model card de Qwen/Qwen3-ASR-1.7B para más detalles.
- La cuantización a 4 bits en el decoder puede introducir degradación de precisión en la transcripción en comparación con el modelo en BF16, aunque no se aportan métricas de comprobación.
- El formato MLX limita el despliegue a Apple Silicon; no es un checkpoint de Transformers.
- No se han documentado los idiomas soportados ni las restricciones idiomáticas del modelo.
- No se dispone de información sobre sesgos, riesgo de alucinación, latencia ni throughput.
- Para despliegues reproducibles se recomienda fijar una revisión concreta del repositorio y verificar el hash SHA-256 del fichero de pesos.
- La licencia Apache 2.0 permite uso comercial y modificación, pero se debe conservar el aviso de licencia (LICENSE.txt y NOTICE).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Paysnatal/Qwen3-ASR-1.7B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Revisión del modelo base usada como fuente: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Conversión comunitaria de referencia (Daniel Moon / moona3k): https://huggingface.co/moona3k/mlx-qwen3-asr-1.7b-4bit/tree/b2315a2537123353af98e37fc93eae078f1b7cf3
