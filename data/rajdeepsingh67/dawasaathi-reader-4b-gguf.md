# rajdeepsingh67/dawasaathi-reader-4b-GGUF

## Resumen

DawaSaathi Reader 4B GGUF es la versión cuantizada en formato GGUF (Q4_K_M, 2,6 GB) del modelo `rajdeepsingh67/dawasaathi-reader-4b`, un fine-tuning de Qwen3.5-4B desarrollado por Rajdeep Singh Kushwaha. Su propósito es extraer información estructurada en JSON a partir de documentos sanitarios indios: facturas de farmacia, recibos, recetas médicas y notas de voz. El modelo está orientado a un caso de uso muy concreto (information extraction en el dominio de salud en India) y se distribuye bajo licencia Apache 2.0.

El modelo base tiene 4.205.751.296 parámetros (aproximadamente 4,2B) y fue adaptado mediante Adaption AutoScientist sobre Qwen3.5-4B. La cuantización Q4_K_M reduce el peso a 2,6 GB y, según el autor, mantiene el mismo resultado que la versión bf16 en 118 de 120 mensajes de validación. El modelo está pensado para ejecutarse en CPU (unos 40 segundos por factura en un procesador de 4 núcleos con llama.cpp), lo que lo hace viable en entornos con recursos limitados.

La relevancia de este modelo radica en su enfoque de "el modelo lee, el código decide": el autor recomienda explícitamente pasar la salida por un motor de reglas y comprobaciones en el repositorio de GitHub, en lugar de confiar ciegamente en la generación. Es un ejemplo de adaptación vertical de un LLM pequeño a una tarea de extracción de información en un dominio regulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B, fine-tuning con Adaption AutoScientist) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de lanzamiento usa `--ctx-size 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (2,6 GB) |
| Idiomas soportados | no disponibles (el caso de uso es India, pero no se listan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen3.5-4B, una arquitectura transformer de aproximadamente 4,2B parámetros. El ajuste se realizó con Adaption AutoScientist, una herramienta de adaptación automatizada, sobre un conjunto de datos orientado a la lectura de documentos sanitarios indios (facturas de medicina, recibos, recetas y notas de voz) y su conversión a hechos en formato JSON.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La cuantización se generó con `llama.cpp` (`convert_hf_to_gguf.py` seguido de `llama-quantize Q4_K_M`) en una GPU de Kaggle; el script está disponible en `kaggle/release/` del repositorio de GitHub. El autor indica que la versión Q4_K_M reproduce el comportamiento de la versión bf16 en 118 de 120 mensajes de validación, y en los 2 restantes la versión cuantizada respondió correctamente donde el modelo completo pidió aclaración al usuario.

## Capacidades

- Extracción de información estructurada: convierte facturas de farmacia, recibos, recetas médicas y notas de voz en hechos JSON.
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Ejecución en CPU mediante llama.cpp, con un rendimiento aproximado de 40 segundos por factura en 4 núcleos.
- Modo de razonamiento desactivado en el flujo recomendado: el prompt de ejemplo incluye etiquetas think vacías para forzar respuestas directas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo explícito más allá del caso de uso indio.

## Casos de uso

- Digitalización de facturas de farmacia en India: el modelo lee el texto de la factura y devuelve un JSON con los hechos relevantes (importes, medicamentos, cantidades), lo que permite alimentar sistemas de contabilidad o reembolso sin transcripción manual.
- Procesamiento de recetas médicas en puntos de atención rural: al ejecutarse en CPU con llama.cpp, puede desplegarse en equipos modestos de clínicas o farmacias donde no hay GPU disponible.
- Extracción de datos de notas de voz transcritas: el modelo convierte el texto de una nota de voz en hechos estructurados, útil para registros clínicos o de dispensación.
- Pipeline de validación con motor de reglas: el autor recomienda pasar la salida del modelo por `dawasaathi/pipeline.py` (comprobaciones y reglas) antes de aceptar los datos, lo que encaja en flujos de ingesta con verificación automática.
- Prototipado de asistentes sanitarios en entornos con presupuesto reducido: el tamaño de 2,6 GB y la licencia Apache 2.0 permiten experimentar y desplegar sin costes de licencia.
- Evaluación de extracción de información en dominios regulados: sirve como base para comparar enfoques de "modelo lee, código decide" frente a modelos más grandes en tareas de IE sanitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es la concordancia con la versión bf16: mismo resultado en 118 de 120 mensajes de validación, y respuesta correcta en los 2 restantes donde el modelo completo solicitó aclaración. También se indica un rendimiento de aproximadamente 40 segundos por factura en una CPU de 4 núcleos con llama.cpp.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; en GPU, el archivo Q4_K_M de 2,6 GB requiere aproximadamente 3-4 GB de VRAM considerando el contexto de 4096 tokens.
- GPU recomendadas: no se especifican; el autor demuestra ejecución en CPU (Kaggle CPU notebook). Cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060) debería poder cargarlo.
- Cabe en GPU consumer: sí, con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server -m dawasaathi-reader-4b-Q4_K_M.gguf --ctx-size 4096`); compatible con endpoints del Hub (`endpoints_compatible`).
- Latencia y throughput: aproximadamente 40 s por factura en CPU de 4 núcleos; no se reportan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DawaSaathi Reader 4B GGUF | ~4,2B | no disponible (ejemplo con 4096) | Apache 2.0 | Fine-tuning vertical para IE sanitaria en India; Q4_K_M de 2,6 GB |
| Qwen3.5-4B (base) | ~4,2B | no disponible | según el modelo base | Modelo generalista del que deriva; no especializado en IE sanitaria |
| Alternativas de IE sanitario de ~4B | no disponible | no disponible | no disponible | No se dispone de información sobre modelos comparables en la documentación proporcionada |

No se dispone de datos de benchmarks ni de otros modelos directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor recomienda explícitamente no confiar en la salida del modelo sin pasar por el motor de reglas y comprobaciones de `dawasaathi/pipeline.py`: "el modelo lee; el código decide".
- Riesgo de alucinación en la extracción de campos JSON, especialmente en documentos con texto degradado o notas de voz transcritas.
- La model card no documenta sesgos conocidos, idiomas soportados ni composición del dataset de entrenamiento.
- No se especifica la longitud de contexto máxima del modelo; el ejemplo usa 4096 tokens.
- El uso está orientado a documentos sanitarios indios; su comportamiento fuera de ese dominio no está validado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en producción.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b-GGUF
- Modelo base en Hugging Face: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b
- Repositorio en GitHub: https://github.com/RajdeepKushwaha5/DawaSaathi
