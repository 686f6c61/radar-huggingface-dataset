# onicai/Julia-2-GGUF

## Resumen

Julia-2-GGUF es la conversión a formato GGUF del modelo SupersonicLabs/Julia-2, un modelo de decisión de aproximadamente 752 millones de parámetros (etiquetado como "1B" por el autor original) desarrollado por Supersonic Labs y convertido por onicai. A diferencia de un modelo generativo al uso, Julia-2 no produce texto: evalúa un estado (texto o imagen) y devuelve una probabilidad para cada opción de una pregunta de decisión, ya sea sí/no, elección entre alternativas o puntuaciones ordenadas.

La relevancia de esta ficha radica en que la conversión GGUF habilita la ejecución del modelo en CPU con llama.cpp, en `llama-server` y en el entorno de Internet Computer mediante `llama_cpp_canister`. El modelo base emplea una arquitectura basada en Qwen 3.5 (según las etiquetas del repositorio) con capacidades multimodales de texto e imagen, y está orientado a tareas de clasificación y triaje donde la salida estructurada y calibrada importa más que la generación libre.

La versión GGUF mantiene el comportamiento del original con alta fidelidad en cuantizaciones Q8_0 (298 de 299 respuestas idénticas en texto) y añade ficheros específicos para el canister de Internet Computer con una capa de puntuación de hasta 255 opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen 3.5 (según etiquetas del repositorio); modelo de decisión multimodal texto-imagen |
| Parametros totales | 752.654.399 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de carga usan `-c 4096`) |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M (y variantes `canister` en f16 y Q8_0) |
| Idiomas soportados | Inglés (en), portugués (pt), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio; el modelo base SupersonicLabs/Julia-2 es el origen) |

## Arquitectura y entrenamiento

Julia-2 es un modelo de decisión multimodal construido sobre una base de tipo Qwen 3.5, según las etiquetas del repositorio. Su funcionamiento difiere del de un LLM generativo: recibe un estado (texto o imagen) y una pregunta con un conjunto de opciones, y devuelve una distribución de probabilidad sobre esas opciones. La capa de puntuación del modelo original admite hasta 255 opciones por pregunta; en la conversión GGUF para `llama-server` el límite práctico es de 52 opciones, mientras que los ficheros `canister` conservan la capa de 255 opciones para `llama_cpp_canister`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión GGUF fue realizada por onicai mediante el script `convert_julia_2.py` incluido en el repositorio, que requiere una carpeta de llama.cpp. La torre de audio del modelo original no está incluida en estos ficheros GGUF, por lo que las capacidades de voz y llamadas en directo no están disponibles en esta versión.

## Capacidades

- Evaluación de decisiones sobre texto e imagen: responde preguntas de sí/no, elección entre opciones y puntuaciones ordenadas, devolviendo una probabilidad por opción.
- Clasificación de imágenes: identificación de tipo de documento, detección de daños en una foto y tareas similares de image-classification.
- Triaje y elegibilidad: evaluación de solicitudes de soporte, reembolsos bajo una política escrita y otras decisiones condicionadas por un estado.
- Soporte multilingüe limitado a inglés, portugués y etiqueta genérica multilingüe.
- No genera texto ni realiza cálculos aritméticos o de fechas: el estado debe incluir los resultados ya calculados.
- Capacidad de hasta 255 opciones por pregunta en el modelo original y en los ficheros `canister`; hasta 52 opciones en `llama-server`.
- No incluye capacidades de audio ni de llamadas en directo en esta conversión GGUF.

## Casos de uso

- Triaje de soporte al cliente: el modelo recibe el texto del ticket como estado y una pregunta con opciones (categoría, prioridad, departamento) y devuelve la probabilidad de cada una, permitiendo enrutar automáticamente sin generar texto libre.
- Evaluación de elegibilidad de reembolsos: se introduce la política escrita y los datos del pedido en el estado, y el modelo responde sí/no o con una puntuación de confianza sobre la elegibilidad, lo que facilita la revisión humana de los casos límite.
- Clasificación de documentos a partir de imagen: el modelo identifica el tipo de documento en una foto (factura, DNI, contrato) y devuelve la probabilidad por clase, útil en pipelines de digitalización.
- Detección de daños en fotografías: en seguros o logística, el modelo evalúa una imagen y responde con probabilidad sobre la presencia y gravedad del daño, como paso previo a la peritación.
- Despliegue en Internet Computer: los ficheros `canister` permiten ejecutar el modelo dentro de un canister de ICP con `llama_cpp_canister`, habilitando decisiones on-chain con hasta 255 opciones por pregunta.
- Moderación y filtrado de contenido: el modelo puntúa un texto o imagen frente a un conjunto de categorías de política, devolviendo probabilidades que se pueden umbralizar para decidir si se escala a revisión.
- Enrutamiento de consultas en un asistente: dado un mensaje del usuario, el modelo elige entre un conjunto de herramientas o intenciones con una probabilidad por opción, sirviendo como clasificador previo a un LLM generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF remite a la model card original de SupersonicLabs/Julia-2 para benchmarks y límites. Como datos de fidelidad de la cuantización, el autor reporta:

| Fichero | Tamano | Respuestas iguales al original | Mayor diferencia de probabilidad |
|---|---|---|---|
| `Julia-2-f16.gguf` | 2025 MB | 298 de 299 | 0.010 |
| `Julia-2-Q8_0.gguf` | 1082 MB | 298 de 299 | 0.034 |
| `Julia-2-Q4_K_M.gguf` | 739 MB | 295 de 299 | 0.20 |
| `Julia-2-canister-f16.gguf` | 1517 MB | 299 de 300 | 0.010 |
| `Julia-2-canister-Q8_0.gguf` | 812 MB | 299 de 300 | 0.034 |

Las pruebas se realizaron con llama.cpp en CPU sobre 299 preguntas de texto y 16 preguntas de imagen (con `mmproj-Julia-2-f16.gguf`, 205 MB). Todos los ficheros de texto evaluados coincidieron con el original en las 16 preguntas de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 739 MB (Q4_K_M) y 2025 MB (f16) para los pesos; hay que sumar el proyector multimodal `mmproj-Julia-2-f16.gguf` (205 MB) si se procesan imágenes.
- GPU recomendadas: no se especifican en la información disponible; el autor reporta ejecución en CPU con llama.cpp.
- Cabe en cualquier GPU consumer con al menos 3-4 GB de VRAM libre en f16, y en GPUs de gama baja o integradas en Q4_K_M.
- Opciones de despliegue: llama.cpp (CPU o GPU), `llama-server` (hasta 52 opciones por pregunta), `llama_cpp_canister` en Internet Computer (solo ficheros `canister`, hasta 255 opciones).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La carga de ejemplo en canister usa `-c 4096 -b 64 -ub 64 -fa off --cache-type-k f32 --cache-type-v f32`.
- Memoria del canister: el ejemplo de despliegue configura `--wasm-memory-limit 4026531840` (aproximadamente 4 GB) y un top-up de cycles para ejecutar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julia-2-GGUF (este) | 752 M | No disponible | Texto e imagen (decisión) | Apache 2.0 | GGUF en Hugging Face, canister ICP |
| SupersonicLabs/Julia-2 (base) | ~1B (según autor) | No disponible | Texto, imagen y audio | Apache 2.0 | Modelo original en Hugging Face |
| Julia-2-Flash | No disponible | No disponible | No disponible | No disponible | Mencionado en la model card como alternativa más pequeña en Q4_K_M |

No se dispone de información suficiente en la documentación proporcionada para comparar con otros modelos de decisión de la misma categoría (parámetros, contexto, rendimiento o disponibilidad).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni realiza cálculos aritméticos o de fechas; los sumas y fechas deben calcularse antes e incluirse en el estado.
- La torre de audio no está incluida en los ficheros GGUF, por lo que las capacidades de voz y llamadas en directo no funcionan.
- Límite de 52 opciones por pregunta en `llama-server`; las 255 opciones del original solo están disponibles en los ficheros `canister` con `llama_cpp_canister`.
- `llama-server` no carga los ficheros `canister` como modelo de decisión; hay que usar los ficheros específicos para cada entorno.
- Enviar el estado como lista JSON en lugar de texto u objeto JSON altera ligeramente las probabilidades respecto al runtime original.
- La cuantización Q4_K_M cambia más decisiones cercanas (295 de 299 respuestas iguales, diferencia máxima 0.20); se recomienda Q8_0 para producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una conversión no oficial de Supersonic Labs; para benchmarks y límites hay que consultar la model card original.
- Idiomas soportados limitados a inglés, portugués y etiqueta multilingüe genérica; no hay evaluación publicada de rendimiento en otros idiomas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de calibración deficiente en decisiones cercanas al umbral, especialmente con cuantizaciones agresivas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/onicai/Julia-2-GGUF
- Modelo base original: https://huggingface.co/SupersonicLabs/Julia-2
- llama_cpp_canister: https://github.com/onicai/llama_cpp_canister
- Release v0.26.0 de llama_cpp_canister: https://github.com/onicai/llama_cpp_canister/releases/tag/v0.26.0
- Script de conversión: `convert_julia_2.py` en el repositorio de Hugging Face
