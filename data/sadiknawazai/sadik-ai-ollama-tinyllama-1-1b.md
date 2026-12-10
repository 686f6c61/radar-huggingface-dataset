# SadikNawazAI/sadik-ai-ollama-tinyllama-1.1b

## Resumen

SADIK AI Ollama Pack - TinyLlama 1.1B Chat v1.0 es un repositorio de redistribucion del modelo TinyLlama-1.1B-Chat-v1.0, desarrollado originalmente por el proyecto TinyLlama. El autor, Sadik Nawaz, descarga el blob GGUF que Ollama distribuye para la etiqueta `tinyllama:latest`, verifica su SHA-256 y lo republica sin modificaciones junto con un Modelfile y documentacion de procedencia. No hay entrenamiento, fine-tuning, poda, fusion ni recuantizacion por parte del autor del repositorio.

El modelo subyacente es un transformer de arquitectura Llama con 1.100.048.384 parametros, tamano de embedding y oculto de 2.048, y una ventana de contexto de 2.048 tokens. Se distribuye en cuantizacion Q4_0 con un fichero de 637.699.456 bytes (608,2 MiB), lo que lo hace adecuado para experimentacion en CPU y entornos de bajos recursos. Es un modelo unicamente de texto y solo soporta ingles.

La relevancia de este repositorio es fundamentalmente practica: ofrece un empaquetado reproducible y verificable para ejecutar TinyLlama en Ollama, llama.cpp y LM Studio, con atribucion honesta del origen de los pesos. No obstante, TinyLlama es un modelo de 2023 que precede a la generacion actual de modelos pequenos, por lo que su calidad factual y su seguimiento de instrucciones estan por debajo de los estandares contemporaneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 1.100.048.384 (1,1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q4_0 (unica incluida en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (fichero `tinyllama-1.1b-Q4_0.gguf`) |
| Tamano de embedding / oculto | 2.048 |
| Tamano del fichero | 637.699.456 bytes (608,2 MiB) |
| SHA-256 del GGUF | 2af3b81862c6be03c769683af18efdadb2c33f60ff32ab6f83e42c043d6c7816 |
| Etiqueta de origen en Ollama | `tinyllama:latest` |
| Modalidades | solo texto |

## Arquitectura y entrenamiento

El modelo base TinyLlama-1.1B-Chat-v1.0 emplea una arquitectura Llama clasica de tipo decoder-only, con un tamano de embedding y dimension oculta de 2.048 y 1,1B parametros totales. Segun la model card del repositorio, fue entrenado en 2023 sobre una mezcla de datos limitada; no se proporcionan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la version chat. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

Este repositorio concreto no introduce ningun cambio en los pesos: es una republicacion byte a byte del blob GGUF de Ollama, verificado por SHA-256. El unico artefacto adicional es un `Modelfile` que define un system prompt honesto indicando que Sadik Nawaz empaqueto el modelo y que los pesos pertenecen al proyecto TinyLlama, ademas de ficheros `LICENSE`, `NOTICE` y `checksums.txt` para trazabilidad.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat basado en marcadores `<|system|>`, `<|user|>` y `<|assistant|>` con separadores `</s>`.
- Respuesta a preguntas simples y tareas de conocimiento general basico (por ejemplo, "The capital of France is Paris.").
- Ejecucion local en CPU sin GPU, con latencia de aproximadamente 2,3 segundos incluyendo la carga del modelo en el hardware de prueba del autor.
- Compatibilidad con Ollama mediante `ollama run hf.co/...` o mediante `ollama create` con el Modelfile empaquetado.
- Compatibilidad con llama.cpp (probado con build `b1-756aea7`) y con LM Studio mediante carga directa del GGUF (no verificado por el autor).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Pruebas de integracion de pipelines con Ollama: sirve para validar el flujo `ollama pull`, `ollama create` y `ollama run` en entornos de desarrollo antes de desplegar modelos mayores, gracias a su tamano reducido de 608 MiB.
- Experimentacion educativa con LLM en hardware modesto: permite ejecutar un modelo de chat completo en CPU (probado en un Intel Core i5-6500T sin GPU), util para talleres y demostraciones de inferencia local.
- Verificacion de cadena de suministro de modelos: el repositorio incluye SHA-256 y NOTICE, lo que permite practicar la validacion de procedencia de pesos en pipelines de MLOps.
- Prototipado rapido de interfaces conversacionales: con 2.048 tokens de contexto y respuesta en pocos segundos, es adecuado para maquetar chatbots de demostracion donde la calidad factual no es critica.
- Pruebas de compatibilidad de herramientas: util para comprobar que llama.cpp, LM Studio u otros clientes GGUF cargan correctamente un fichero GGUF v3 antes de migrar a modelos mas grandes.
- Benchmarking de infraestructura local: al ser un modelo pequeno y ligero, permite medir latencia base, consumo de memoria y throughput de un equipo sin que el cuello de botella sea el modelo.
- Docencia sobre cuantizacion: permite comparar el comportamiento de Q4_0 frente a formatos modernos como Q4_K_M en el mismo modelo base, ya que la model card advierte explicitamente de la menor calidad de Q4_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas realizadas son "sanity checks, not benchmark scores" y que una sola respuesta no mide la calidad del modelo. Los unicos datos de rendimiento reportados son de caracter operativo: respuesta en 2,3 segundos incluyendo carga del modelo en un Intel Core i5-6500T sin GPU, y generacion correcta de texto con llama.cpp build `b1-756aea7`.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q4_0 ocupa 608,2 MiB y puede ejecutarse integramente en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer con mas de 1 GB de memoria libre puede alojar el modelo, aunque el caso de uso documentado es CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y en sistemas sin GPU dedicada.
- Opciones de despliegue: Ollama (via Hub o Modelfile), llama.cpp (build `b1-756aea7` probado), LM Studio (no verificado por el autor). vLLM y TGI no estan documentados para este repositorio.
- Latencia estimada: aproximadamente 2,3 segundos por respuesta corta incluyendo carga del modelo en un Intel Core i5-6500T sin GPU (dato del autor).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SadikNawazAI/sadik-ai-ollama-tinyllama-1.1b | 1,1B | 2.048 | Q4_0 | Apache 2.0 | GGUF en HF, Ollama |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2.048 | safetensors y multiples GGUF | Apache 2.0 | HF oficial |
| Ollama `tinyllama:latest` | 1,1B | 2.048 | Q4_0 | Apache 2.0 | Registro de Ollama |

La comparativa se limita al mismo modelo base en distintos canales de distribucion, ya que la informacion proporcionada no incluye datos de rendimiento frente a alternativas de otros proyectos. No se dispone de datos de benchmarks que permitan comparar calidad con modelos pequenos contemporaneos.

## Limitaciones y advertencias

- Contexto limitado a 2.048 tokens; las peticiones largas se truncan.
- La cuantizacion Q4_0 es un formato antiguo y su calidad es inferior a la de builds modernos como Q4_K_M.
- Entrenado en 2023 sobre una mezcla de datos limitada; la precision factual es debil segun los estandares actuales.
- El seguimiento de instrucciones es inconsistente; las restricciones de una sola palabra y de formato JSON suelen ignorarse.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion elevado en preguntas factuales dada la antiguedad y el tamano del modelo.
- No se documentan sesgos especificos en la informacion disponible, aunque al ser un modelo entrenado en 2023 sobre datos no detallados, es previsible que herede sesgos de su corpus.
- Licencia Apache 2.0 permite uso comercial, pero la atribucion corresponde al proyecto TinyLlama; este repositorio es un reempaquetado independiente no afiliado ni respaldado por TinyLlama ni por Ollama.
- No apto para produccion en tareas que requieran precision factual, formato estricto o contexto largo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-ollama-tinyllama-1.1b
- Modelo base oficial: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Pagina de Ollama library para tinyllama: https://ollama.com/library/tinyllama
- Showcase del autor: https://huggingface.co/spaces/SadikNawazAI/sadik-ai
- Coleccion de modelos SADIK AI: https://huggingface.co/collections/SadikNawazAI/sadik-ai-portable-local-models-6b1a5e75bf53a610288ea1ad
