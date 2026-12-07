# Z841973620/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización en NVFP4 (formato de 4 bits de NVIDIA) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "abliterated" y sin censura de la familia Qwen4 de Alibaba. El modelo lo publica el usuario Z841973620 y está pensado para desplegarse en hardware Blackwell de NVIDIA, en concreto una DGX Spark o una Jetson AGX Thor, manteniendo una ventana de contexto completa de 256k tokens (1.048.576 en la configuración de ejemplo de vLLM).

Se trata de un modelo de mezcla de expertos (MoE) con arquitectura qwen4_moe, orientado a tareas multimodales de imagen-texto (pipeline image-text-to-text). Aunque el nombre comercial indica "35B-A3B", los pesos reales en safetensors suman 46.583.032.467 parámetros totales, lo que sugiere que la etiqueta hace referencia a parámetros activos o a una convención de nombre del autor más que al recuento total real.

Su relevancia radica en combinar tres características poco habituales: cuantización NVFP4 de 8 bits declarada en los tags (formato ModelOpt), contexto muy largo (256k) y una variante sin restricciones de contenido. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mezcla de expertos, transformer) |
| Parametros totales | 46.583.032.467 |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 256k tokens (configurado hasta 1.048.576 en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 (4 bits), etiquetado también como 8-bit y modelopt |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una cuantización de OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la familia Qwen4 de Alibaba. La arquitectura es de mezcla de expertos (MoE) bajo el identificador qwen4_moe, con capacidades multimodales de entrada imagen-texto. El proceso de cuantización emplea el formato NVFP4 de NVIDIA a través de ModelOpt, lo que reduce el peso del repositorio a 36,1 GB para 46.583 millones de parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La variante base está marcada como "abliterated" y "uncensored", lo que implica que se ha aplicado una técnica de edición de pesos para eliminar la dirección de rechazo del modelo original, aunque el autor no documenta el procedimiento exacto. El ejemplo de despliegue de la model card menciona decodificación especulativa con método "mtp" (multi-token prediction) y dos tokens especulativos, además de caché KV en NVFP4 y prefix caching.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto (pipeline image-text-to-text).
- Procesamiento de contexto largo de hasta 256k tokens, adecuado para documentos extensos o conversaciones multi-turno.
- Tool calling y function calling: el ejemplo de vLLM activa `--enable-auto-tool-choice` con parser `qwen3_coder`.
- Soporte de agentes y razonamiento multi-paso mediante parser de razonamiento `qwen3`.
- Modo de razonamiento (thinking) a través del parser `qwen3`, con etiquetas think.
- Capacidades multilingües: no disponibles (no documentadas por el autor).
- Variante sin censura: el modelo no aplica los filtros de rechazo del modelo original.

## Casos de uso

- Despliegue en hardware Blackwell de borde: el modelo está diseñado para ejecutarse en una DGX Spark o Jetson AGX Thor con contexto completo de 256k, lo que permite llevar un modelo multimodal grande a entornos con recursos limitados.
- Procesamiento de documentos largos con imágenes: gracias a su contexto de 256k y su naturaleza imagen-texto, puede analizar informes, contratos o manuales con figuras en una sola pasada.
- Asistentes conversacionales multi-turno: la ventana de contexto permite mantener historiales extensos sin truncar, útil en atención al cliente o soporte técnico.
- Generación de código en pipelines automatizados: el soporte de tool calling y el parser qwen3_coder permiten integrarlo en flujos de CI/CD o agentes de código.
- Investigación sobre alineación y censura: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados.
- Agentes autónomos multi-paso: la combinación de razonamiento, tool calling y contexto largo lo hace apto para tareas que requieren planificación y ejecución de varias etapas.
- Prototipado de aplicaciones multimodales en local: el formato NVFP4 y el tamaño del repo (36,1 GB) facilitan su ejecución en una sola GPU Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 36,1 GB en NVFP4, por lo que se necesita al menos ~40 GB de memoria para cargar los pesos, más espacio para caché KV (configurada en NVFP4 en el ejemplo).
- GPU recomendadas: DGX Spark y Jetson AGX Thor (Blackwell), que son las plataformas citadas por el autor. El formato NVFP4 requiere soporte de hardware Blackwell.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU consumer; el formato NVFP4 depende de las instrucciones de tensor core de Blackwell.
- Opciones de despliegue: vLLM 0.32.0 con CUDA 13.0 y Python 3.12 (imagen Docker del autor), con flags para prefix caching, chunked prefill, decodificación especulativa MTP y caché KV en NVFP4.
- Latencia y throughput: no disponibles. El ejemplo limita a 8 secuencias concurrentes y 16 en cola, con 8192 tokens por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 | 46,58B (MoE) | 256k | apache-2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen4-35B-A3B (original de Alibaba) | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo es una variante "abliterated" y "uncensored": no aplica filtros de rechazo, lo que puede generar contenido inapropiado, ofensivo o peligroso. No es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar su fiabilidad.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del inglés o el chino.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo original en FP16/BF16; el autor no publica métricas de degradación.
- Dependencia de hardware Blackwell: el formato NVFP4 no se ejecuta en GPU anteriores sin conversión adicional.
- El modelo tiene cero descargas y cero likes, y fue creado y actualizado el mismo día: no hay evidencia de uso comunitario ni validación externa.
- Aunque la licencia es apache-2.0, la naturaleza sin censura del modelo puede incumplir políticas de plataformas o requisitos legales en determinados contextos.
- El nombre "35B-A3B" no coincide con los 46,58B parámetros reales, lo que puede inducir a error en la planificación de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Z841973620/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio Docker del autor (citado en la model card): docker.841973620.net:8888/build/vllm:0.32.0-cu130-py3.12
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
