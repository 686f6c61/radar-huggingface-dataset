# WintsWorks/gemma-4-e4b-tutor-v2-GGUF

## Resumen

gemma-4-e4b-tutor-v2-GGUF es un ajuste fino (fine-tuning) del modelo multimodal Gemma 4 E4B en su variante instruct, publicado por el usuario WintsWorks en formato GGUF para su uso con llama.cpp y herramientas compatibles. El modelo parte de la familia Gemma de Google y ha sido entrenado y convertido a GGUF mediante Unsloth, una librería de ajuste fino optimizada para reducir memoria y acelerar el entrenamiento. El sufijo "tutor-v2" sugiere una especialización orientada a tareas de tutoría o asistencia educativa, aunque la model card no detalla la composición del dataset de ajuste.

Se trata de un modelo de visión y lenguaje (vision-language model), como indican las etiquetas y la presencia de un fichero de proyector multimodal separado (`F16-mmproj.gguf`). El repositorio incluye dos artefactos: una cuantización Q4_K_M del modelo principal y el proyector de visión en precisión F16, necesarios ambos para el uso multimodal a través de `llama-mtmd-cli`.

El modelo cuenta con aproximadamente 7.518 millones de parámetros (según los datos de safetensors), lo que lo sitúa en la gama de modelos pequeños-medianos aptos para hardware de consumo. Es relevante para desarrolladores que buscan un modelo multimodal ajustado, ejecutable localmente y con soporte para inferencia tanto de texto como de imagen a través del ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language model), basado en Gemma 4 E4B |
| Parametros totales | 7.518.069.290 (~7,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal), F16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors como origen del ajuste) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 E4B, un transformer multimodal que combina un codificador de visión con un modelo de lenguaje. La variante "it" indica que parte de una versión instruida, presumiblemente con ajuste por instrucciones previo. Sobre esa base, el autor ha aplicado un ajuste fino adicional (el sufijo "tutor-v2") y ha convertido los pesos a GGUF mediante Unsloth, que según la model card permitió un entrenamiento "2x más rápido".

La model card no especifica el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO en esta fase. Tampoco se detalla la innovación técnica del ajuste más allá del uso de Unsloth para eficiencia. La separación del proyector multimodal en un fichero independiente (`F16-mmproj.gguf`) es una práctica habitual en llama.cpp para modelos de visión, y permite cargar el codificador visual por separado del modelo de lenguaje.

## Capacidades

- Generación de texto conversacional, con especialización declarada en tareas de tutoría (según el nombre del modelo).
- Procesamiento de imágenes (vision-language model): puede recibir entradas visuales junto con texto mediante el proyector multimodal.
- Soporte de plantillas de chat mediante la opción `--jinja` de llama.cpp, lo que facilita la integración con formatos de conversación estructurados.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere uso a través de APIs compatibles con OpenAI.
- Capacidades multilingües: no confirmadas en la información disponible (los idiomas no están listados).
- Tool calling / function calling: no confirmado en la información disponible.
- Modo de razonamiento (thinking): no confirmado en la información disponible.

## Casos de uso

- Tutoría educativa conversacional: el ajuste "tutor-v2" apunta a un uso como asistente de aprendizaje; puede gestionar diálogos multi-turno explicando conceptos y resolviendo dudas, con la ventaja de ejecutarse localmente.
- Análisis de imágenes en entornos educativos: al ser multimodal, puede describir diagramas, gráficos o ejercicios escaneados y comentarlos con el estudiante mediante `llama-mtmd-cli`.
- Asistencia de estudio offline: al distribuirse en GGUF Q4_K_M (tamaño de repo de 6,3 GB), puede desplegarse en portátiles sin conexión, útil en contextos con conectividad limitada.
- Prototipado rápido con llama.cpp: la disponibilidad de un GGUF listo para usar permite integrarlo en scripts de línea de comandos o servicios ligeros sin infraestructura de GPU dedicada.
- Integración en pipelines compatibles con endpoints: la etiqueta `endpoints_compatible` facilita conectarlo a frameworks que esperan una API estilo OpenAI para tareas de generación aumentada por recuperación (RAG) con soporte de imágenes.
- Evaluación de modelos ajustados: sirve como caso de estudio de fine-tuning con Unsloth y conversión a GGUF para equipos que quieran replicar el flujo con sus propios datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M de un modelo de ~7,5 mil millones de parámetros ocupa del orden de 4,5-5 GB; sumando el proyector mmproj en F16 y el contexto, se recomienda al menos 6-8 GB de VRAM para uso multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, así como A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para la cuantización Q4_K_M; con 6 GB puede requerir descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal), Ollama (con la salvedad de que no soporta ficheros mmproj separados y requiere crear un modelo unificado en bf16), y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-e4b-tutor-v2-GGUF | ~7,5 mil millones | no disponible | Sí | no disponible | GGUF |
| Gemma 4 E4B (base) | ~7,5 mil millones | no disponible | Sí | no disponible | safetensors/GGUF |
| Modelos de ~7B de la familia Llama | ~7-8 mil millones | no disponible | No (variantes texto) | no disponible | GGUF/safetensors |

La comparativa detallada con alternativas de la misma categoría no está disponible en la información proporcionada, ya que no se han publicado datos de rendimiento ni especificaciones completas del modelo base.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; no se puede confirmar el uso comercial sin consultar el repositorio original y la licencia de Gemma 4 subyacente.
- Los idiomas soportados no están documentados; el rendimiento en castellano no está garantizado.
- No hay datos de benchmarks ni de evaluación, por lo que el rendimiento real del ajuste "tutor-v2" frente al modelo base es desconocido.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, especialmente en tareas de tutoría donde la precisión factual es crítica.
- El ajuste fino sobre un dataset no documentado puede introducir sesgos o comportamientos no deseados no evaluados.
- Ollama no soporta ficheros mmproj separados, lo que limita el uso multimodal directo en esa plataforma sin conversión previa a un modelo unificado en bf16 (mayor consumo de memoria).
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación (2026-12-13) es futura respecto a la información habitual disponible, lo que puede indicar metadatos inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/WintsWorks/gemma-4-e4b-tutor-v2-GGUF
- Unsloth (herramienta de ajuste y conversión): https://github.com/unslothai/unsloth
