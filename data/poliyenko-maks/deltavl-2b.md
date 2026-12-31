# poliyenko-maks/DeltaVL-2B

## Resumen

DeltaVL-2B es un modelo multimodal (texto e imagen) de 2.127.532.032 parámetros desarrollado por WeaveNode Lab (Polienko Maksim). Es un ajuste fino (fine-tune) de Qwen/Qwen3-VL-2B-Instruct, orientado a tareas agénticas, comprensión de capturas de pantalla, documentos y contexto visual, con soporte de ruso e inglés.

Su propuesta principal es el despliegue local sin GPU obligatoria: se distribuye en GGUF Q4_K_M junto a un codificador visual mmproj en f16, pensado para llama.cpp, Ollama y LM Studio en Windows, Linux y Android. El modelo emplea la arquitectura qwen3_vl del modelo base y pesos en safetensors bf16 para Transformers, con licencia Apache-2.0.

Es relevante porque ocupa el nicho de visión-lenguaje de 2B parámetros ejecutable en CPU y dispositivos móviles, con foco explícito en automatización de interfaces y lectura de pantalla. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (vision-language, transformer multimodal) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M; pesos bf16 (safetensors) |
| Idiomas soportados | ruso, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q4_K_M), mmproj GGUF (f16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_vl de Qwen/Qwen3-VL-2B-Instruct, un transformer multimodal con codificador visual acoplado a un modelo de lenguaje. En la distribución GGUF el codificador visual se separa en un archivo mmproj en f16, que es obligatorio para procesar imágenes; el resto de pesos se ofrece en Q4_K_M. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones específicas introducidas en el ajuste fino.

La única información sobre el entrenamiento es que se trata de un fine-tune del modelo base Qwen/Qwen3-VL-2B-Instruct. La model card menciona que el modelo entiende el rol de asistente, responde de forma directa y conoce su propio nombre y propósito, lo que sugiere un ajuste orientado a conversación. No se detalla la metodología de ajuste.

## Capacidades

- Comprensión de imágenes: descripción de fotos y capturas de pantalla, respuesta a preguntas sobre una imagen, lectura de texto en pantalla y análisis de interfaces y documentos.
- Tareas agénticas: análisis de capturas de aplicaciones, asistencia en automatización de UI, explicación de código y errores mostrados en imágenes, e instrucciones paso a paso.
- Integración en pipelines agénticos multimodales.
- Soporte de conversación multi-turno con rol de asistente.
- Multilingüe limitado a ruso e inglés.
- Ejecución local multiplataforma (Windows, Linux, Android) mediante llama.cpp con C API, JNI y bindings; compatible con Ollama y LM Studio.
- No se documenta soporte de tool calling, function calling, modo thinking ni otras capacidades especiales en la información disponible.

## Casos de uso

- Asistente de escritorio con comprensión de pantalla: el modelo puede analizar capturas del escritorio y responder preguntas sobre la interfaz, lo que permite construir ayudantes locales que explican diálogos, menús o mensajes de error sin enviar datos a la nube.
- Automatización de UI: a partir de una captura, el modelo genera instrucciones paso a paso para completar una tarea en una aplicación, útil para guiones de automatización asistidos por visión.
- Soporte técnico sobre errores mostrados en pantalla: el usuario sube una captura de un fallo o un stack trace y el modelo explica la causa probable y propone pasos de solución en ruso o inglés.
- Lectura y extracción de texto de documentos e imágenes: transcripción y resumen de texto visible en capturas, facturas o pantallas de aplicaciones, aprovechando la lectura de texto en imagen.
- Chat local privado en móvil o equipos sin GPU: al ejecutarse sobre GGUF Q4_K_M con llama.cpp, encaja en aplicaciones Android y portátiles modestos donde la privacidad impide usar APIs externas.
- Asistente de desarrollo en IDE: el modelo puede interpretar capturas de paneles de error o de interfaces de depuración y explicar el código visible en la imagen.
- Pipelines agénticos multimodales: como componente de percepción de bajo coste que convierte capturas en descripciones textuales para un agente planificador de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 2.127.532.032 parámetros, una cuantización Q4_K_M ocupa aproximadamente 1,2-1,4 GB de pesos, más el mmproj en f16; los pesos bf16 completos rondan los 4,25 GB (el repositorio ocupa 4,3 GB).
- GPU recomendadas: no disponible. El modelo está diseñado para funcionar sin GPU; cualquier GPU con suficiente memoria libre para los pesos sería suficiente, pero no se documentan modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier GPU con 2-4 GB de VRAM libres con GGUF Q4_K_M, aunque el autor no publica requisitos específicos.
- Opciones de despliegue: llama.cpp (C API, JNI y bindings), Ollama (`ollama run hf.co/poliyenko-maks/DeltaVL-2B:Q4_K_M`), LM Studio y Transformers con safetensors. Requiere cargar el archivo mmproj para las tareas de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeltaVL-2B | 2.127.532.032 | no disponible | ru, en | Apache-2.0 | safetensors + GGUF (llama.cpp/Ollama/LM Studio) |
| Qwen/Qwen3-VL-2B-Instruct (base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de 2B vision-language | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con su modelo base, Qwen/Qwen3-VL-2B-Instruct, del que DeltaVL-2B es un fine-tune. No se dispone de datos de rendimiento comparativos ni de especificaciones de contexto e idiomas del base en la información proporcionada.

## Limitaciones y advertencias

- Se trata de un modelo de 2B parámetros: la capacidad de razonamiento complejo, matemáticas y código es limitada frente a modelos de mayor tamaño.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión de este tamaño, especialmente al describir detalles finos de imágenes o texto de baja resolución.
- Idiomas limitados a ruso e inglés; no se documenta soporte de español ni de otros idiomas.
- No se documenta la longitud de contexto máxima; las tareas con capturas de pantalla de alta resolución o conversaciones largas pueden quedar limitadas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-VL-2B-Instruct y su archivo LICENSE.
- El uso con imágenes exige cargar el archivo mmproj; sin él el modelo solo procesa texto.
- Repositorio con 0 descargas y 0 likes y publicado el mismo día de la consulta: no hay evidencia pública de uso en producción ni de validación por terceros.
- No se publican benchmarks ni requisitos de hardware; cualquier estimación de rendimiento debe validarse localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/poliyenko-maks/DeltaVL-2B
- Modelo base Qwen/Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Pesos GGUF Q4_K_M: https://huggingface.co/poliyenko-maks/DeltaVL-2B/resolve/main/DeltaVL-2B-Q4_K_M.gguf
- Codificador visual mmproj: https://huggingface.co/poliyenko-maks/DeltaVL-2B/resolve/main/DeltaVL-2B-mmproj-f16.gguf
- Invocación en Ollama: `ollama run hf.co/poliyenko-maks/DeltaVL-2B:Q4_K_M`
