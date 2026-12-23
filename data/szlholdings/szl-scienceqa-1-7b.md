# SZLHOLDINGS/SZL-ScienceQA-1.7B

## Resumen

SZL-ScienceQA-1.7B es un adaptador PEFT/LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B, orientado por su nombre a tareas de preguntas y respuestas de ciencia (ScienceQA). No se trata de un modelo completo, sino de un conjunto de pesos de adaptador (`adapter_model.safetensors`) que debe cargarse junto con el modelo base Qwen3-1.7B para su uso.

El repositorio contiene 15 ficheros, entre ellos `adapter_config.json`, el adaptador en safetensors, plantilla de chat (`chat_template.jinja`), tokenizador y ficheros de "recibo" de entrenamiento (`training_receipt.json`, `training_receipt.unsloth.json`), lo que sugiere un entrenamiento realizado con Unsloth. La model card es autogenerada y declara explícitamente que no afirma resultados de benchmarks, ni evaluación, ni procedencia de datos de entrenamiento.

Su relevancia es limitada pero concreta: ofrece un adaptador ligero (1.7B parámetros en el modelo base) para experimentación con Q&A científica en entornos con recursos modestos. La ficha se basa únicamente en los metadatos del Hub y la model card; no hay información técnica detallada del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT/LoRA sobre transformer Qwen/Qwen3-1.7B (arquitectura del base no detallada en la información disponible) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-1.7B tiene 1.7B) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B; no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 en los tags del Hub; la model card indica que no se afirma licencia y que, salvo licencia explícita, todos los derechos quedan reservados por SZL Holdings |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA/PEFT que se aplica sobre Qwen/Qwen3-1.7B. La presencia de `adapter_config.json` confirma el formato PEFT, y los ficheros `training_receipt.json` y `training_receipt.unsloth.json` apuntan a un entrenamiento gestionado con Unsloth. No se especifican en la información disponible el rango LoRA, los módulos objetivo, la tasa de aprendizaje, el número de tokens de entrenamiento ni la composición del dataset.

La model card autogenerada indica explícitamente que no se afirma procedencia de datos de entrenamiento, ni resultados de evaluación, ni capacidades. Tampoco se documenta si hubo RLHF, DPO o ajuste supervisado más allá de la existencia de los ficheros de recibo. Cualquier resultado de evaluación, si existe, se remite a los "wave logs" del autor, no a la card.

## Capacidades

- Generación de texto y respuesta a preguntas, presumiblemente orientada a contenido científico por el nombre del adaptador (ScienceQA).
- Herencia de las capacidades del modelo base Qwen3-1.7B (razonamiento, código, matemáticas, multilingüismo), aunque no se documentan en la información disponible.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión, audio ni otras modalidades.
- No se documentan capacidades multilingües específicas del adaptador.

## Casos de uso

- Evaluación de adaptadores LoRA para Q&A científica: cargar el adaptador sobre Qwen3-1.7B con la librería PEFT y medir su comportamiento en preguntas de ciencia para comparar con el modelo base sin ajuste.
- Experimentación académica con recursos limitados: el tamaño del base (1.7B) permite ejecutar inferencia en GPU de consumo, útil para prototipos de respuesta a preguntas educativas.
- Integración en pipelines de fine-tuning: el adaptador sirve como punto de partida o referencia para estudiar cómo Unsloth entrena adaptadores sobre Qwen3 y comparar recetas de entrenamiento.
- Docencia y demostraciones: usar el adaptador en notebooks para ilustrar el flujo completo de carga de un LoRA PEFT sobre un modelo base y su aplicación en una tarea concreta.
- Análisis de trazabilidad de artefactos: los ficheros de recibo (`training_receipt.json`) permiten auditar cómo se generó el adaptador en un contexto de investigación sobre procedencia de modelos.
- Base para ajustes posteriores: partir de este adaptador como inicialización para nuevos fine-tunings sobre dominios científicos más específicos, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente que no afirma ningún resultado de benchmark, evaluación o capacidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un adaptador sobre un modelo de 1.7B, la inferencia en precisión completa ronda los 3-4 GB de VRAM, y en cuantización de 4 bits puede bajar a 1-2 GB (estimación orientativa basada en el tamaño del base, no confirmada por el autor).
- GPU recomendadas: no documentadas. Por tamaño del base, cabría en GPU de consumo como RTX 3060, RTX 4060, RTX 4090; también en A100/H100 sin problema.
- Cabe en GPU de consumo: sí, previsiblemente, al tratarse de un base de 1.7B.
- Opciones de despliegue: PEFT para cargar el adaptador; el base Qwen3-1.7B es compatible con vLLM, llama.cpp, Ollama y TGI según el ecosistema habitual de Qwen, aunque el adaptador requiere fusión o carga PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-ScienceQA-1.7B (adaptador sobre Qwen3-1.7B) | 1.7B (base) + LoRA | No disponible | No disponible | Apache-2.0 en tags; card indica derechos reservados salvo licencia explícita | Hugging Face (191 descargas) |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 (según el ecosistema Qwen) | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen3-1.7B | 1.7B (base) + LoRA | No disponible | No disponible | Variable | Hugging Face |

La comparativa se limita a señalar el modelo base y la categoría; no se dispone de datos de rendimiento del adaptador ni de alternativas concretas verificadas en la información proporcionada.

## Limitaciones y advertencias

- La model card es autogenerada y declara no afirmar benchmarks, evaluación, licencia ni procedencia de datos; la fiabilidad técnica del adaptador no está verificada.
- Ambigüedad de licencia: los tags del Hub indican Apache-2.0, pero la sección "License" de la card afirma que, salvo licencia explícita, todos los derechos quedan reservados por SZL Holdings y se requiere permiso escrito. Antes de uso comercial debe aclararse con el autor.
- Riesgo de alucinación: inherente a modelos de 1.7B y no evaluado en la información disponible.
- Sin documentación de idiomas soportados ni de sesgos conocidos.
- El adaptador requiere el modelo base Qwen/Qwen3-1.7B; no es un modelo autónomo.
- No se documenta que el artefacto esté servido en producción ni listo para ella.
- Los ficheros de "recibo" presentes no constituyen verificación de nada según la propia card.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-ScienceQA-1.7B
- Organización: https://huggingface.co/SZLHOLDINGS
- Índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/estate-index
- Wave logs: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- GitHub del autor: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
