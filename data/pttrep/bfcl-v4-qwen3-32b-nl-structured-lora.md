# PTTREP/bfcl-v4-qwen3-32b-nl-structured-lora

## Resumen

El repositorio `PTTREP/bfcl-v4-qwen3-32b-nl-structured-lora` contiene un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen3-32B, desarrollado por el usuario PTTREP. No se trata de un modelo completo, sino de un ajuste fino ligero (0,5 GB de pesos) que se aplica sobre los pesos originales de Qwen3-32B para especializarlo en una tarea muy concreta: generar llamadas a herramientas (tool calling) en formato JSON a partir de peticiones de un solo turno del benchmark BFCL V4 y de la documentación de las herramientas candidatas.

El adaptador se entrena con documentación en forma "Structured NL", una de las cuatro variantes de reescritura de documentación de herramientas que el autor documenta en su repositorio de GitHub. El objetivo experimental es evaluar si un ajuste fino con LoRA sobre Qwen3-32B mejora la selección de herramienta y la generación de la llamada completa respecto al modelo base sin adaptar. Los resultados publicados por el autor muestran una mejora en la selección del nombre de la herramienta (794/800 frente a la referencia) pero un descenso en la validación de la llamada completa (689/800 frente a 714/800 del base), lo que convierte este artefacto en un experimento de investigación más que en un modelo listo para producción.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con 18 descargas y sin likes, pensado para reproducir un experimento de tool calling sobre BFCL V4. No debe confundirse con un modelo conversacional general ni con una versión oficial de Qwen3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-32B |
| Parámetros totales | No disponible (el adaptador LoRA tiene un tamaño de repo de 0,5 GB; los pesos base son 32B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-32B; no especificada en la información) |
| Tipos de cuantización | Base cargado en 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-32B, un transformer denso de 32 mil millones de parámetros. El entrenamiento utilizó carga del base en 4 bits NF4, LoRA con rango 16, alpha 32, dropout 0,05, aplicado a todas las proyecciones lineales, con tasa de aprendizaje 1e-4, 3 épocas y semilla 42. El conjunto de entrenamiento consta de 400 ejemplos personalizados de BFCL de un solo turno, repartidos entre las categorías `simple_python`, `multiple`, `live_simple` y `live_multiple`, con 549 definiciones de herramienta únicas. No es el split oficial de entrenamiento del leaderboard de BFCL.

La innovación técnica del experimento reside en la forma de la documentación de herramientas: se entrena con la variante "Structured NL", una reescritura controlada de la documentación, y se evalúa con los documentos JSON originales de BFCL. El protocolo de salida exige una única llamada JSON canónica dentro de etiquetas tool_call, con el modo de razonamiento (thinking) desactivado. El adaptador se fija al commit `9216db5781bf21249d130ec9da846c4624c16137` del base y el archivo de pesos tiene SHA-256 `2f0ae21a84436dece3ea34cfadb2f10a395b3c82f566f1c6186ef51f05ce1888`.

## Capacidades

- Generación de llamadas a herramientas en formato JSON a partir de una petición y de la documentación de herramientas candidatas.
- Selección del nombre de herramienta correcto entre un conjunto de definiciones (hasta 549 definiciones vistas en entrenamiento).
- Generación de argumentos de la llamada dentro de etiquetas tool_call.
- Tool calling de un solo turno; no se documentan capacidades multi-turno ni de agente.
- Modo thinking desactivado en el protocolo de salida.
- Capacidades multilingües: no disponibles (no especificadas).
- No se documentan capacidades de visión, audio, código general ni matemáticas fuera del contexto de tool calling.

## Casos de uso

- Reproducción de experimentos de tool calling: sirve para replicar los resultados del autor sobre el split retenido de 800 preguntas y comparar con el base sin adaptar, usando el código de evaluación enlazado en el repositorio.
- Investigación sobre formatos de documentación de herramientas: permite estudiar cómo la forma "Structured NL" afecta a la selección de herramienta y a la validez de la llamada frente a los documentos JSON originales.
- Evaluación de adaptadores LoRA de bajo rango para tareas estructuradas: con rango 16 y 400 ejemplos, es un caso de estudio de ajuste eficiente en parámetros para generación de JSON.
- Generación de llamadas en pipelines internos de agentes: podría integrarse como capa de selección de herramienta en un sistema que ya tenga el base Qwen3-32B desplegado, siempre que se valide la fidelidad semántica de las llamadas.
- Comparación de estrategias de cuantización en entrenamiento: el uso de NF4 para cargar el base y LoRA en bf16 permite estudiar el impacto en la calidad de la llamada generada.
- Docencia y formación: como ejemplo práctico de PEFT, BFCL y evaluación de tool calling con métricas de nombre de herramienta y validez de llamada completa.

## Benchmarks y rendimiento

| Métrica | Adaptador LoRA | Qwen3-32B base |
|---|---|---|
| Selección correcta del nombre de herramienta (800 preguntas retenidas) | 794/800 | No disponible |
| Llamada completa válida según el checker de BFCL (800 preguntas retenidas) | 689/800 | 714/800 |

Los datos provienen de un único split retenido y una única semilla de entrenamiento; el autor advierte que no establecen una mejora general ni la fidelidad semántica de las reescrituras. No se han publicado resultados en el leaderboard oficial de BFCL en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade un overhead pequeño (0,5 GB) sobre el base. El base Qwen3-32B en bf16 requiere aproximadamente 64 GB de VRAM; en cuantización 4-bit, en torno a 18-20 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB, L40S o RTX 6000 Ada para cuantización 4-bit u 8-bit.
- GPU de consumo: el base de 32B en 4-bit puede caber en una RTX 4090 (24 GB) con cuantización agresiva y contexto reducido; el adaptador en sí es ligero, pero no elimina el requisito del base.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), vLLM con soporte de adaptadores LoRA, TGI con adaptadores; llama.cpp y Ollama requerirían fusión previa del adaptador con el base y conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTTREP/bfcl-v4-qwen3-32b-nl-structured-lora | Adaptador sobre 32B | No disponible | Tool calling BFCL V4 | Apache 2.0 | Hugging Face, 18 descargas |
| Qwen/Qwen3-32B (base) | 32B | No disponible en esta ficha | Modelo general | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores BFCL de la comunidad | Variable | No disponible | Tool calling | Variable | No disponible |

No se dispone de datos comparativos de rendimiento con otros adaptadores BFCL en la información proporcionada.

## Limitaciones y advertencias

- El adaptador empeora la validez de la llamada completa frente al base en el split evaluado (689/800 frente a 714/800), pese a mejorar la selección del nombre de herramienta.
- Los resultados proceden de un único split y una única semilla; no establecen mejora general ni fidelidad semántica de las reescrituras.
- El conjunto de entrenamiento es personalizado (400 ejemplos) y no corresponde al split oficial de BFCL; los números no son comparables con el leaderboard.
- Solo cubre tool calling de un solo turno; no se documentan capacidades multi-turno, de agente ni conversacionales generales.
- No se especifican idiomas soportados ni sesgos conocidos; el base Qwen3-32B puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación en nombres de herramienta y argumentos fuera de las definiciones vistas en entrenamiento.
- Requiere el base Qwen3-32B en una revisión concreta; no es un modelo autónomo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad para producción; se recomienda validación propia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-nl-structured-lora
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio del pipeline de reescritura BFCL V4: https://github.com/zhenwu0831/PTTREP/tree/bfcl-v4-rewrite-pipeline/bfcl_v4_rewrite
- Código de evaluación del test STRUCT: https://github.com/zhenwu0831/PTTREP/blob/bfcl-v4-rewrite-pipeline/bfcl_v4_rewrite/scripts/eval_tool_selection_struct.py
