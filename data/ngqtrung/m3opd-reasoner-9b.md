# ngqtrung/M3OPD-Reasoner-9B

## Resumen

M3OPD-Reasoner-9B es un modelo multimodal de razonamiento desarrollado por Nguyen Quang Trung (junto con Hoang Phan, Shuo Sun, Longyin Zhang y AiTi Aw) y publicado en noviembre de 2026. Se trata del checkpoint principal de la receta M3OPD-Reasoner, un pipeline de post-entrenamiento abierto que combina destilacion on-policy con multiples profesores y aprendizaje por refuerzo. El modelo parte de Qwen/Qwen3.5-9B y hereda su arquitectura, tokenizer, processor y plantilla de chat, por lo que es compatible con el ecosistema existente de Qwen3.5.

El problema que aborda es el post-entrenamiento de modelos multimodales para razonamiento: en lugar de entrenar un unico profesor, la receta entrena tres profesores GSPO especializados por dominio directamente desde Qwen3.5-9B, los destila en un unico estudiante mediante MOPD (Multi-teacher On-Policy Distillation) y despues aplica MixRL con GSPO sobre el conjunto completo de prompts de M3OPD-RL-193K. El resultado es un modelo de 9.409.813.744 parametros (9,4 mil millones) con ventana de contexto de 40.960 tokens, segun el comando de despliegue recomendado con vLLM.

Su relevancia radica en que publica de forma abierta no solo los pesos finales, sino toda la receta (profesores, estudiante intermedio y datos SFT/RL), lo que permite reproducir y auditar el proceso. La licencia Apache 2.0, heredada de Qwen3.5-9B, facilita su uso comercial. El modelo tiene 121 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Qwen3.5-9B; pipeline_tag qwen3_5 |
| Parametros totales | 9.409.813.744 (9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (segun el comando `vllm serve --max-model-len 40960`) |
| Tipos de cuantizacion | no disponible en la model card; al ser compatible con vLLM/SGLang/Transformers se pueden aplicar cuantizaciones estandar (FP8, AWQ, GPTQ) segun el runtime, pero no se documentan en la ficha |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text) y conserva el tokenizer, el processor y la plantilla de chat nativa de Qwen3.5. No se documentan en la informacion disponible innovaciones arquitectonicas propias; la contribucion del trabajo esta en el procedimiento de post-entrenamiento, no en la arquitectura base.

La receta de entrenamiento consta de tres etapas. Primero se entrena un profesor GSPO por dominio directamente desde Qwen3.5-9B. Despues se realiza MOPD (Multi-teacher On-Policy Distillation) de los tres profesores en un unico estudiante, el checkpoint M3OPD-MOPD-9B. Finalmente se aplica MixRL: GSPO sobre todos los prompts de M3OPD-RL-193K, con las recompensas y los ajustes de GSPO de los profesores de cada dominio. Los datos empleados son M3OPD-SFT-1.35M (1,35 millones de ejemplos SFT) y M3OPD-RL-193K (193.000 prompts de RL). El entrenamiento y la evaluacion usan la plantilla nativa de Qwen3.5 con thinking habilitado, sin system prompt y con una linea de formato de respuesta tras la pregunta (por ejemplo, `Put your final answer within \boxed{}.`). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto y produce cadenas de razonamiento con thinking habilitado.
- Razonamiento matematico y de dominio cientifico: la receta entrena profesores especializados por dominio, lo que sugiere cobertura de matematicas y otras areas de razonamiento.
- Formato de respuesta controlado: admite instrucciones de formato como el recubrimiento de la respuesta final en `\boxed{}`.
- Conversacion multi-turno: pipeline conversational con plantilla de chat nativa de Qwen3.5.
- Compatibilidad con tool calling y function calling: no documentado explicitamente en la model card; al heredar Qwen3.5-9B, es probable que conserve las capacidades del base, pero no se confirma.
- Capacidades de agente y razonamiento multi-paso: no documentado explicitamente; el modo thinking y el RL con GSPO apuntan a razonamiento multi-paso, pero no hay confirmacion en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo thinking: habilitado por defecto en el entrenamiento y la evaluacion (etiquetas think de la plantilla de Qwen3.5).

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas paso a paso con thinking habilitado y devolver la respuesta final en formato `\boxed{}`, lo que facilita el parseo automatico en pipelines de correccion y evaluacion.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de graficos, tablas o diagramas y razonar sobre ella en tareas de document understanding.
- Tutoria educativa multimodal: puede explicar problemas a partir de una foto del enunciado, manteniendo conversaciones multi-turno con contexto de hasta 40.960 tokens.
- Investigacion en post-entrenamiento: sirve como referencia reproducible de la receta M3OPD-Reasoner, ya que se publican los profesores, el estudiante intermedio y los datasets, permitiendo experimentos de destilacion y RL comparables.
- Evaluacion de razonamiento cientifico: util para construir bancos de pruebas internos donde se requiere cadena de razonamiento visible y respuesta final normalizada.
- Prototipado de asistentes multimodales: su compatibilidad con vLLM, SGLang y Transformers permite desplegarlo rapidamente en entornos de investigacion con una sola GPU de 80 GB o configuraciones multi-GPU.
- Generacion de datos sinteticos de razonamiento: puede emplearse para producir trazas de razonamiento etiquetadas que alimenten otros entrenamientos, dado su modo thinking y su formato de respuesta controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,4 mil millones de parametros en safetensors (18,8 GB de repositorio), en BF16 se requieren aproximadamente 19 GB solo para pesos, mas KV cache; en cuantizacion de 8 bits, unos 10 GB; en 4 bits, unos 5-6 GB (estimaciones estandar, no confirmadas en la model card).
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto completo de 40.960 tokens; A100 40 GB o L40S para contextos reducidos; RTX 4090 (24 GB) viable en BF16 con contexto moderado o en cuantizacion para contextos largos.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion o contexto reducido; en GPUs de 16 GB probablemente solo con cuantizacion agresiva.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve ngqtrung/M3OPD-Reasoner-9B --max-model-len 40960`), SGLang y Transformers, segun la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| M3OPD-Reasoner-9B | 9,4 mil millones | 40.960 tokens | Apache 2.0 | Hugging Face (121 descargas) | Multimodal, receta de destilacion multi-profesor + MixRL |
| Qwen/Qwen3.5-9B | 9 mil millones (aproximado) | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) | Modelo base del que hereda arquitectura y tokenizer |
| M3OPD-MOPD-9B | 9 mil millones (aproximado) | no disponible | Apache 2.0 (presumible, mismo autor) | Hugging Face (checkpoint intermedio de la receta) | Estudiante tras MOPD, antes de MixRL |

No se dispone de datos de benchmarks para comparar el rendimiento relativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, no evaluados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en dominios fuera de los profesores entrenados.
- Limitaciones de contexto e idioma: contexto maximo documentado de 40.960 tokens; no se declaran idiomas soportados, por lo que el rendimiento fuera del ingles (y posiblemente chino) es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datasets M3OPD-SFT-1.35M y M3OPD-RL-193K antes de un despliegue productivo.
- Caveat de produccion: el modelo se entrena y evalua sin system prompt y con una linea de formato de respuesta; alterar la plantilla puede degradar el rendimiento. La adopcion es muy baja (121 descargas, 0 likes), por lo que no hay evidencia comunitaria de robustez en produccion.
- No se documentan capacidades de tool calling ni de agente; no asumirlas sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Reasoner-9B
- Paper: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Checkpoint intermedio MOPD: https://huggingface.co/ngqtrung/M3OPD-MOPD-9B
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Coleccion de checkpoints: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
