# Team-AER/ace-step-v1.5-xl-turbo-mlx

## Resumen

ACE-Step v1.5 XL Turbo MLX es una conversión del modelo de generación de música a partir de texto ACE-Step v1.5 XL Turbo, publicada por Team-AER y empaquetada específicamente para la aplicación Cantis en macOS sobre Apple Silicon. El modelo original lo desarrolla el equipo ACE-Step y se distribuye bajo licencia MIT. Resuelve la síntesis de audio musical (text-to-audio) a partir de indicaciones textuales, permitiendo generar pistas musicales localmente en un Mac sin depender de servicios en la nube.

Esta variante «Fast XL» emplea un decodificador de 32 capas y está configurada para ejecutar ocho pasos de muestreo por defecto, lo que reduce el coste de inferencia frente al pipeline completo. Los pesos se han convertido a FP16 y se organizan en dos directorios propios de Cantis: `dit/` con el checkpoint convertido y el latente de silencio, y `coreai/` con el decodificador, acondicionador, codificador de texto y códec de audio en formato Core AI. El repositorio ocupa 13,1 GB.

La relevancia de esta ficha es acotada: se trata de una conversión de formato para un runtime concreto (Core AI en Apple Silicon) que requiere al menos 24 GB de memoria unificada, y no de un modelo nuevo. Para usuarios de Python o Diffusers, el autor remite al pipeline upstream de ACE-Music.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador tipo DiT de 32 capas (checkpoint convertido) más codificador de texto, acondicionador y códec de audio en Core AI; detalles completos no disponibles |
| Parámetros totales | No disponible (repo de 13,1 GB en FP16) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (conversión de los pesos del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors propios de Cantis en `dit/` y pack Core AI en `coreai/`; no se ofrece GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo base ACE-Step v1.5 XL Turbo se convirtió a FP16 y que la variante Fast XL utiliza un decodificador de 32 capas con ocho pasos de muestreo por defecto. El repositorio separa el checkpoint convertido y el latente de silencio (directorio `dit/`) del decodificador, acondicionador, codificador de texto y códec de audio (directorio `coreai/`), un layout específico de Cantis y no compatible directamente con el pipeline de Diffusers.

La etapa de texto incorpora una conversión de Qwen3-Embedding-0.6B bajo licencia Apache 2.0. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset original, ni si el modelo base empleó RLHF o DPO. El modelo original procede de ACE-Music/acestep-v15-xl-turbo, cuyo commit de referencia se enlaza en la model card.

## Capacidades

- Generación de música y audio a partir de texto (pipeline `text-to-audio`).
- Síntesis de audio rápido mediante un decodificador de 32 capas y ocho pasos de muestreo por defecto.
- Ejecución local en Apple Silicon a través de la aplicación Cantis 1.4 o superior.
- Reutilización de archivos compartidos de texto y audio con la variante Fast (`Team-AER/ace-step-v1.5-mlx`).
- Instalación autónoma sin necesidad de la variante Fast.
- Soporte de sonidos personales entrenados para el modelo base; no se garantiza transferencia desde otros modelos.
- Codificación de texto mediante Qwen3-Embedding-0.6B convertido.
- No se indica soporte de tool calling, agentes, visión, audio de entrada, modo de razonamiento ni capacidades multilingües específicas.

## Casos de uso

- Generación de música ambiental local en Mac: un compositor o desarrollador puede producir pistas instrumentales a partir de descripciones de texto en Cantis 1.4+, sin enviar datos a servicios externos, aprovechando la inferencia en Apple Silicon con 24 GB de memoria unificada.
- Banda sonora para vídeo y prototipos: creadores de contenido pueden generar piezas breves de forma iterativa ajustando la indicación textual y regulando el número de pasos de muestreo (ocho por defecto) para equilibrar calidad y latencia.
- Prototipado de aplicaciones de audio para macOS: desarrolladores que integren Cantis como componente pueden usar el pack Core AI como referencia de despliegue en un runtime nativo de Apple Silicon.
- Investigación de modelos generativos de música: el formato FP16 y el directorio `dit/` permiten inspeccionar y ejecutar el checkpoint convertido en un entorno controlado, útil para estudios de latencia y de calidad subjetiva.
- Generación de música para entornos sin conexión: al ejecutarse en local, encaja en estaciones de trabajo con restricciones de red o requisitos de privacidad sobre prompts y activos sonoros.
- Ajuste de sonidos personales: la model card reconoce la posibilidad de entrenar sonidos personales para el modelo, de modo que un usuario puede adaptar la generación a un timbre concreto y reutilizarlo en Cantis.
- Evaluación comparativa de variantes: utilizado como referencia frente a la variante Fast (`ace-step-v1.5-mlx`) para medir el impacto del decodificador de 32 capas y los pasos de muestreo en la calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (FAD, MOS, MMLU ni equivalentes) ni comparativas numéricas de calidad o latencia; solo indica el número de pasos de muestreo por defecto (ocho) y el requisito de memoria (24 GB de memoria unificada).

## Requisitos de hardware

- Memoria: al menos 24 GB de memoria unificada en un Apple silicon Mac, según la model card.
- Tipo de aceleración: Apple Silicon mediante el runtime Core AI; no se indican versiones mínimas de chip (M1, M2, M3 o M4).
- GPU dedicadas (NVIDIA/AMD): no soportadas por este paquete, que está orientado a Core AI y al layout de Cantis.
- Tamaño en disco: repositorio de 13,1 GB en FP16.
- Despliegue: aplicación Cantis 1.4 o posterior (ruta Settings → Models → Fast XL); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Alternativa para Python: pipeline upstream en `ACE-Music/acestep-v15-xl-turbo-diffusers`.
- Latencia y throughput: no disponibles; el único dato relacionado es que se ejecutan ocho pasos de muestreo por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ACE-Step v1.5 XL Turbo MLX (esta ficha) | No disponible (13,1 GB en FP16) | No disponible | MIT | Repo Hugging Face, uso vía Cantis en Apple Silicon | Decodificador de 32 capas, 8 pasos de muestreo |
| ACE-Step v1.5 Fast (`Team-AER/ace-step-v1.5-mlx`) | No disponible | No disponible | MIT | Repo Hugging Face, uso vía Cantis | Comparte archivos de texto y audio con Fast XL |
| ACE-Step v1.5 XL Turbo (`ACE-Music/acestep-v15-xl-turbo`) | No disponible | No disponible | MIT | Repo Hugging Face | Modelo base del que deriva esta conversión |
| ACE-Step v1.5 XL Turbo Diffusers (`ACE-Music/acestep-v15-xl-turbo-diffusers`) | No disponible | No disponible | MIT | Repo Hugging Face | Pipeline para Python Diffusers |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que la comparación se limita a licencia, disponibilidad y formato de despliegue.

## Limitaciones y advertencias

- El layout de directorios (`dit/` y `coreai/`) es específico de Cantis; no es intercambiable con el pipeline de Diffusers ni con cargadores estándar de safetensors.
- Requiere Apple silicon con 24 GB de memoria unificada como mínimo; no hay ruta documentada para GPU NVIDIA ni para CPU convencional.
- Los sonidos personales entrenados para otros modelos no se transfieren a Fast XL, lo que limita la reutilización de adaptaciones existentes.
- No se documentan idiomas soportados; el comportamiento multilingüe de las indicaciones no está verificado.
- No se publican benchmarks ni evaluaciones objetivas de calidad; el rendimiento musical se describe de forma cualitativa.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la model card.
- La entrada de texto se procesa con Qwen3-Embedding-0.6B convertido bajo Apache 2.0; cualquier redistribución debe respetar esa licencia además de la MIT del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.
- Aunque la licencia MIT permite uso comercial, el paquete depende del runtime Cantis y de Core AI, cuya disponibilidad y términos no se detallan en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Team-AER/ace-step-v1.5-xl-turbo-mlx
- Modelo base: https://huggingface.co/ACE-Music/acestep-v15-xl-turbo
- Commit del modelo base: https://huggingface.co/ACE-Music/acestep-v15-xl-turbo/tree/d4a0b288b83ebb7e25a8c0b32c573c22e134e8ee
- Pipeline Diffusers upstream: https://huggingface.co/ACE-Music/acestep-v15-xl-turbo-diffusers
- Variante Fast: https://huggingface.co/Team-AER/ace-step-v1.5-mlx
- Codificador de texto Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio de Cantis: https://github.com/Team-AER/Cantis
- Licencia: https://huggingface.co/Team-AER/ace-step-v1.5-xl-turbo-mlx/LICENSE
- Licencia Qwen: https://huggingface.co/Team-AER/ace-step-v1.5-xl-turbo-mlx/LICENSE-Qwen
