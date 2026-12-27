# SZLHOLDINGS/salad-flagship55-v2

## Resumen

salad-flagship55-v2 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS, un "estate" interno de modelos, que se monta sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct. No es un modelo entrenado desde cero: es un conjunto de pesos de adaptación que modifica el comportamiento del base de 4.000 millones de parámetros de NVIDIA, orientado a generación de texto en inglés. El repositorio ocupa 3,4 GB y contiene 489 archivos, de los cuales 201 son ficheros de pesos según la auditoría del propio autor.

El interés práctico de este artefacto es limitado fuera de su ecosistema. La model card lo marca explícitamente como "historical/superseded frontier artifact" (reemplazado por la línea actual del estate), con cero descargas y cero likes en el momento de la consulta. La propia documentación contiene inconsistencias: la sección de carga añadida el 2026-12-21 sugiere como base Qwen/Qwen3.5-9B, mientras que el metadato `base_model` y el quickstart original apuntan a nvidia/Nemotron-Mini-4B-Instruct.

Aun así, resulta relevante como caso de estudio de gobernanza de artefactos de IA: incluye trazabilidad de auditoría, escaneo de secretos y verificación de ejecución en CPU con recibo de fecha. Para un desarrollador que evalúe modelos, conviene tratarlo como un adaptador experimental sin evaluación pública de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only; arquitectura del base no detallada en la información disponible |
| Parametros totales | 4B en el modelo base (nvidia/Nemotron-Mini-4B-Instruct); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el quickstart usa bfloat16; no se documentan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponibles en metadatos del repo |
| Licencia | nvidia-open-model-license (etiqueta `other` en el campo license) |
| Formato de pesos | safetensors (formato PEFT), ficheros en subcarpetas `final/` y `checkpoint-10000/` |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA que se superpone al modelo nvidia/Nemotron-Mini-4B-Instruct. La librería declarada es `peft`, el pipeline es `text-generation` y los pesos se distribuyen en safetensors dentro de dos subcarpetas: `final/` (referenciada en el quickstart original) y `checkpoint-10000/` (referenciada en la nota de carga del 2026-12-21). El repositorio pesa 3,4 GB e incluye 201 ficheros de pesos, lo que sugiere la presencia de múltiples checkpoints además del adaptador final.

No hay información sobre el dataset de entrenamiento, número de tokens, composición de datos, uso de RLHF o DPO, ni hiperparámetros del adaptador (rango, alpha, módulos objetivo). La model card no documenta ninguna innovación técnica: no menciona decodificación especulativa, atención lineal ni mecanismos híbridos. El único dato de entrenamiento implícito es que el modelo se declara "TRAINED ESTATE ARTIFACT" con linaje interno y que pasó un escaneo de secretos sobre todos los ficheros de texto y el historial de git completo, sin hallazgos (lap108).

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del modelo base Nemotron-Mini-4B-Instruct.
- Capacidad de razonamiento, código y matemáticas: no verificada ni documentada para este adaptador; el base no detalla sus habilidades en la información disponible.
- Tool calling y function calling: no disponible, no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible, no se documenta.
- Capacidades multilingües: no disponibles; el campo de idiomas del repo está vacío.
- Modo thinking o razonamiento extendido: no disponible.
- Vision y audio: no disponibles, el artefacto es solo de texto.
- Ejecución verificada en CPU: el quickstart se ejecutó literalmente en CPU el 2026-12-08 y produjo la generación de muestra `'operational\n\nExplanation:'`.

## Casos de uso

- Evaluación de adaptadores LoRA sobre Nemotron-Mini-4B-Instruct: permite montar el adaptador con PEFT y comparar su salida frente al base para medir el efecto del ajuste, algo útil para quien investigue el propio ecosistema SZL.
- Estudio de gobernanza y trazabilidad de artefactos: el repo incorpora auditoría de ficheros, escaneo de secretos y recibos con marca temporal, por lo que sirve como ejemplo de plantilla de documentación reproducible.
- Reproducción de pipelines PEFT con subcarpetas: la necesidad de pasar `subfolder="final"` o `subfolder="checkpoint-10000"` lo convierte en un caso práctico de cómo no estructurar un repo de adaptador y cómo cargarlo correctamente.
- Generación de texto corto en entornos con CPU: el quickstart ya se ejecutó en CPU con bfloat16, así que puede usarse como prueba de humo en máquinas sin GPU.
- Investigación académica sobre adaptadores de bajo rango: interesa como instancia adicional de un adaptador de 4B para comparar en estudios de degradación o olvido catastrófico.
- Base para pruebas de integración en pipelines de Hugging Face: útil para validar que un código de carga genérico de PEFT maneja correctamente subcarpetas antes de pasar a modelos en producción, dado que su estado es superseeded y no debería desplegarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 8-9 GB para el modelo base de 4B más el adaptador; el adaptador en sí añade poco, pero el repo completo pesa 3,4 GB en disco, de los cuales hay que prever espacio para los checkpoints.
- GPU recomendadas: cualquier GPU con 12 GB o más (RTX 3060 12GB, RTX 4080, RTX 4090, A10G, L4, A100, H100). Para bf16 puro, una RTX 3090 o RTX 4090 de 24 GB da margen holgado.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB si se usa cuantización (aunque el repo no publica versiones cuantizadas) o bf16 con margen ajustado en 12 GB.
- Opciones de despliegue: transformers + peft (única ruta documentada); llama.cpp, Ollama, vLLM y TGI no se mencionan, y al ser un adaptador PEFT habrá que fusionarlo antes para usarlo con la mayoría de servidores.
- Latencia y throughput: no disponibles. Solo existe el registro de una ejecución en CPU el 2026-12-08 sin mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/salad-flagship55-v2 | 4B base + adaptador PEFT | No disponible | nvidia-open-model-license | 0 descargas | Adaptador LoRA, estado superseeded |
| nvidia/Nemotron-Mini-4B-Instruct | 4B | No disponible en esta información | nvidia-open-model-license | Público en Hugging Face | Modelo base original, sin adaptador |
| Otros adaptadores PEFT sobre 4B | Variable | No disponible | Variable | Variable | No hay comparables documentados en la información proporcionada |

La única comparación razonable es con el modelo base original de NVIDIA, del cual este artefacto es un derivado; no se dispone de datos de la comunidad que permitan contrastar con otros adaptadores de 4B.

## Limitaciones y advertencias

- Estado oficial: la propia tarjeta lo declara "historical/superseded frontier artifact", reemplazado por la línea actual del estate de SZL Holdings. No debe usarse en producción.
- Cero descargas y cero likes: sin validación de la comunidad ni informes independientes de calidad.
- Inconsistencia en la base: el metadato `base_model` y el quickstart apuntan a nvidia/Nemotron-Mini-4B-Instruct, pero la nota de carga del 2026-12-21 sugiere Qwen/Qwen3.5-9B. Hay que leer `adapter_config.json` antes de montar el adaptador.
- Estructura anómala: los pesos están en subcarpetas (`final/`, `checkpoint-10000/`) y la carga en la raíz del repo falla; hay que especificar `subfolder` explícitamente.
- Riesgo de alucinación: no medida ni evaluada; no hay benchmarks ni conjunto de pruebas.
- Idiomas: no se listan idiomas soportados en los metadatos; se espera inglés heredado del base, pero no está verificado.
- Sesgos: no documentados por el autor ni evaluados.
- Licencia: nvidia-open-model-license; hay que revisar el enlace oficial para los términos de uso comercial y de redistribución, que pueden restringir la publicación de versiones derivadas.
- Trazabilidad interna: la documentación remite a repositorios privados del autor (SZLHOLDINGS/wave-logs, SZLHOLDINGS/commander-bridge, github.com/szl-holdings) que pueden no ser accesibles públicamente.
- Número de ficheros elevado: 201 ficheros de pesos en 3,4 GB; conviene verificar integridad antes de usar en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-flagship55-v2
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Índice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organización en GitHub: https://github.com/szl-holdings
