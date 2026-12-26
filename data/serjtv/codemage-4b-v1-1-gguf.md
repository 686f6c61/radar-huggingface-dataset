# SerjTv/CodeMage-4B-v1.1-GGUF

## Resumen
CodeMage-4B-v1.1-GGUF es la distribucion en formato GGUF del modelo CodeMage-4B-v1.1, un asistente de codificacion de 4.326 millones de parametros derivado mediante fine-tuning de Qwen/Qwen3.5-4B. Lo publica el usuario SerjTv en Hugging Face y esta pensado para ejecutarse en llama.cpp sobre hardware modesto, incluyendo GPUs de 8 GB y CPU. El repositorio incluye cuantizaciones Q4_K_M y Q8_0, generadas con Unsloth y llama.cpp a partir del modelo fusionado completo (no un adaptador LoRA).

El modelo se orienta a generacion de codigo y asistencia conversacional de programacion, con enfasis declarado en ejecucion multilingue (Java, Rust, JavaScript, TypeScript, C++, Go y Python). Su relevancia practica radica en el tamano reducido: con unos 2,8 GB en Q4_K_M puede desplegarse en entornos locales sin GPU dedicada de gama alta.

La ficha se basa unicamente en los metadatos del Hub y en la model card proporcionada. No hay informacion publicada sobre composicion del dataset de entrenamiento, longitud de contexto efectiva tras el fine-tuning ni resultados de benchmarks comparativos frente a otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-4B (arquitectura base de Qwen3.5, no disponible en detalle en la informacion proporcionada) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,33 mil millones) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 (este ultimo para mmproj) |
| Idiomas soportados | No disponible (la model card etiqueta el modelo como multilingual y cita pruebas en 6 lenguajes de programacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF adicional para entradas de imagen |

## Arquitectura y entrenamiento
El modelo es un fine-tuning del modelo base Qwen/Qwen3.5-4B, publicado como modelo fusionado completo. La model card indica que las cuantizaciones GGUF se produjeron con Unsloth y llama.cpp. Se describe como un modelo conversacional compatible con endpoints y con soporte de plantilla de chat estilo Qwen ChatML, con la opcion `enable_thinking=False` para desactivar el modo de razonamiento por etiquetas think.

La arquitectura subyacente es la de Qwen3.5, que en la informacion disponible se menciona como multimodal: el fichero F16 mmproj (~672 MB) solo es necesario si se quieren pasar imagenes al modelo; para generacion de texto y codigo basta con el fichero GGUF principal. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card afirma explicitamente que no se usaron datos de entrenamiento generados por OpenAI.

## Capacidades
- Generacion de codigo completo y ejecutable en Python, Java, Rust, JavaScript, TypeScript, C++ y Go (verificada en pruebas de compilacion y ejecucion con 22/24 tareas superadas).
- Conversacion multi-turno en formato ChatML, con soporte de modo de razonamiento configurable mediante etiquetas think.
- Generacion de texto general y explicacion de codigo dentro de un contexto de asistente de programacion.
- Ejecucion en local via llama.cpp, con binarios `llama-cli` u otros runners compatibles con GGUF.
- Entrada de imagenes opcional si se carga el mmproj (capacidad heredada de la arquitectura Qwen3.5 multimodal).
- Compatibilidad con endpoints y runners que acepten plantillas de chat.
- Soporte multilingue a nivel de lenguajes de programacion; el soporte de idiomas naturales concretos no se detalla.

## Casos de uso
- Asistente de programacion local en entornos sin GPU dedicada: con la cuantizacion Q4_K_M (~2,8 GB) puede ejecutarse en CPU o en GPUs de 8 GB, permitiendo autocompletado y generacion de funciones en proyectos personales o entornos air-gapped.
- Generacion de codigo en pipelines de integracion continua: el modelo puede integrarse mediante llama.cpp o librerias compatibles para generar tests, parches o documentacion de codigo antes del merge.
- Documentacion y explicacion de codigo legado: pidiendo al modelo explicaciones de funciones o modulos en Java, Rust o TypeScript aprovechando sus resultados declarados sobre ejecucion multilingue.
- Generacion de snippets rapidos en editores: al pesar pocos megabytes, puede emparejarse con extensiones de VS Code que llamen a llama.cpp local para autocomplete basico.
- Prototipado educativo de lenguajes: los resultados en Java, Rust, JavaScript y TypeScript permiten usarlo como tutor de programacion en ejercicios supervisados.
- Despliegue en contenedores de baja memoria: los 2,8 GB del Q4_K_M permiten incluirlo en entornos con limites de RAM estrictos, por ejemplo en sondas o servicios internos.
- Evaluacion y benchmark interno: sirve como baseline de 4B para comparar rendimiento frente a Qwen3.5-4B sin fine-tunear en tareas de generacion de codigo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---:|---|
| HumanEval (Python, evaluacion) | 131/164 = 79,9% | CodeMage-4B-v1.1 |
| HumanEval (Python, evaluacion) | 136/164 = 82,9% | CodeMage-4B-v1.0 (version previa) |
| Prueba multilingue 24 tareas | 22/24 = 91,7% | Java 4/4, Rust 4/4, JavaScript 4/4, TypeScript 4/4, C++ 4/4, Go 2/4 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, SWE-bench u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 3 GB para Q4_K_M (tamano del fichero ~2,8 GB) y 5 GB para Q8_0 (~4,6 GB), asumiendo overhead de contexto y cache KV; el mmproj anade ~672 MB si se carga.
- GPUs recomendadas: cualquier GPU consumer con 8 GB o mas (por ejemplo RTX 3060, RTX 4060, RTX 4070, RTX 4090); en GPUs de datacenter (A100, H100) es sobredimensionado, aunque funcional.
- Cabe en GPU consumer: si, en GPUs de 8 GB con Q4_K_M y en GPUs de 8 GB o mas con Q8_0.
- Tambien cabe en CPU: la model card sugiere Q4_K_M como opcion recomendada para CPU y GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`), y cualquier herramienta compatible con GGUF (Ollama, LM Studio, llama-cpp-python, TGI con backend GGUF si esta soportado). La model card solo detalla llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks destacados | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| CodeMage-4B-v1.1-GGUF | ~4,33 mil millones | No disponible | HumanEval Python 79,9%; prueba multilingue 91,7% | Apache-2.0 | GGUF en Hugging Face |
| CodeMage-4B-v1.0 | No disponible | No disponible | HumanEval Python 82,9% | Apache-2.0 (segun model card) | Hugging Face (modelo original) |
| Qwen/Qwen3.5-4B (modelo base) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al propio linaje CodeMage y al modelo base Qwen3.5-4B.

## Limitaciones y advertencias
- Alucinacion de APIs, bibliotecas o funciones inexistentes: riesgo inherente a un modelo de 4B especializado en codigo; conviene ejecutar y validar el codigo generado.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Contexto e idioma: la longitud de contexto efectiva no esta confirmada, y el soporte de idiomas naturales no se detalla (solo se declara `multilingual` como tag y se prueban lenguajes de programacion).
- Rendimiento en Go (2/4) es notablemente inferior al resto en la prueba multilingue, lo que sugiere debilidad relativa en ese lenguaje.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero se deben respetar los avisos de terceros (la model card referencia `THIRD_PARTY_NOTICES.md` en el repo del modelo completo).
- La model card advierte explicitamente de que no se usaron datos de entrenamiento generados por OpenAI; esto es una declaracion del autor, no verificable.
- El fichero mmproj solo es necesario para inputs de imagen; cargarlo innecesariamente anade ~672 MB de RAM/VRAM.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad.
- Dependencia de la plantilla ChatML de Qwen y de `enable_thinking=False`: si el runner no respeta la plantilla o el flag, el comportamiento puede degradarse.
- Repo de 8,1 GB: descargar solo el fichero GGUF deseado, no el repo completo.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/SerjTv/CodeMage-4B-v1.1-GGUF
- Modelo original fusionado: https://huggingface.co/SerjTv/CodeMage-4B-v1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo de llama.cpp (mencionado en la model card): https://github.com/ggerganov/llama.cpp
- Codigo de Unsloth (mencionado en la model card): https://github.com/unslothai/unsloth
