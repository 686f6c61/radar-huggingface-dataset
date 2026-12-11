# Redtricks/RedtricksVersionOne

## Resumen

RedtricksVersionOne es un ajuste fino (finetune) del modelo compacto SmolLM2-135M de Hugging Face, publicado por el usuario Redtricks bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de tipo decoder-only transformer con 134.515.008 parametros, disenado para ejecutarse en dispositivos con recursos muy limitados, incluyendo CPU y navegador mediante transformers.js y ONNX. El modelo hereda la arquitectura y el entrenamiento base de SmolLM2-135M, que fue preentrenado sobre 2 billones de tokens.

La relevancia de este modelo radica en su tamano reducido (aproximadamente 0,3 GB en el repositorio) y su compatibilidad con el ecosistema transformers, text-generation-inference y transformers.js, lo que lo hace adecuado para prototipado rapido, despliegue en el borde (edge) y experimentacion educativa. Al estar basado en SmolLM2-135M, incorpora las mejoras de la segunda generacion de la familia SmolLM frente a SmolLM1 en seguimiento de instrucciones, conocimiento y razonamiento.

No obstante, conviene senalar que la model card del repositorio reproduce integramente la documentacion de SmolLM2 y no documenta el proceso de ajuste fino especifico aplicado por Redtricks, por lo que los detalles sobre el dataset de finetune, el numero de pasos o los objetivos concretos del autor no estan disponibles. El modelo esta etiquetado unicamente para ingles y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (decoder-only) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M se evalua con ventana de 8k en la tabla de benchmarks) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo incluye safetensors y ONNX |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de SmolLM2-135M: un transformer decoder-only con normalizacion y atencion estandar, entrenado en precision bfloat16 sobre 64 GPU H100 con el framework nanotron. El preentrenamiento del modelo base consumio 2 billones de tokens procedentes de una combinacion de FineWeb-Edu, DCLM y The Stack, junto con datasets filtrados adicionales. Posteriormente, la version instruct de SmolLM2 se sometio a supervised fine-tuning (SFT) con datasets publicos y propios, seguido de Direct Preference Optimization (DPO) usando UltraFeedback.

En el caso de RedtricksVersionOne, la model card no detalla el proceso de ajuste fino especifico realizado por el autor sobre SmolLM2-135M. No se documenta el dataset de finetune, el numero de pasos, la funcion de perdida ni si se aplicaron tecnicas adicionales como RLHF o DPO. La informacion disponible corresponde integramente a la del modelo base, por lo que cualquier innovacion tecnica atribuible al finetune concreto no esta disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantillas de chat mediante `apply_chat_template`.
- Razonamiento basico y respuesta a preguntas de conocimiento general, con limitaciones propias de un modelo de 135M parametros.
- Generacion de codigo y matematicas a nivel muy elemental (GSM8K 5-shot de 1,4 en el modelo base).
- Soporte de function calling documentado para la variante de 1.7B del modelo base, no confirmado para esta variante de 135M.
- Ejecucion en navegador mediante transformers.js y ONNX, lo que permite inferencia en cliente sin backend.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Prototipado de chatbots en navegador: el modelo puede ejecutarse integramente en el cliente mediante transformers.js y ONNX, sin necesidad de infraestructura de servidor, lo que facilita demos y pruebas de concepto de asistentes conversacionales en ingles.
- Educacion y experimentacion con LLM: su tamano de 135M parametros y su licencia Apache 2.0 permiten usarlo en cursos y talleres para ilustrar el funcionamiento de un transformer decoder y el flujo de SFT y DPO.
- Generacion de texto en dispositivos de borde: al ocupar aproximadamente 0,3 GB, puede desplegarse en Raspberry Pi, moviles o navegadores para tareas de autocompletado o generacion de respuestas cortas sin conexion.
- Filtrado y clasificacion de texto ligera: puede emplearse como generador de etiquetas o resumenes muy breves en pipelines de preprocesamiento donde el coste computacional es critico.
- Pruebas de integracion con text-generation-inference: el tag `endpoints_compatible` permite validar despliegues TGI y flujos de API compatibles con OpenAI en entornos de desarrollo.
- Base para finetunes especificos: al ser un checkpoint pequeno y con licencia permisiva, sirve como punto de partida para ajustes en dominios concretos con presupuestos de computo minimos.
- Generacion de respuestas en asistentes de bajo consumo: util para tareas de reescritura o resumen de frases cortas en aplicaciones donde la latencia y el consumo energetico son la prioridad.

## Benchmarks y rendimiento

Los unicos datos de benchmarks disponibles corresponden al modelo base SmolLM2-135M y su predecesor SmolLM-135M, no al finetune RedtricksVersionOne. Se presentan a continuacion como referencia del rendimiento esperado de la arquitectura subyacente.

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (media prompt/inst) | 29,9 | 17,2 |
| MT-Bench | 19,8 | 16,8 |
| HellaSwag | 40,9 | 38,9 |
| ARC (media) | 37,3 | 33,9 |
| PIQA | 66,3 | 64,0 |
| MMLU (cloze) | 29,3 | 28,3 |
| BBH (3-shot) | 28,2 | 25,2 |
| GSM8K (5-shot) | 1,4 | 1,4 |

| Metrica (modelo base) | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42,1 | 41,2 |
| ARC (media) | 43,9 | 42,4 |
| PIQA | 68,4 | 68,4 |
| MMLU (cloze) | 31,5 | 30,2 |
| CommonsenseQA | 33,9 | 32,7 |
| TriviaQA | 4,1 | 4,3 |
| Winogrande | 51,3 | 51,3 |
| OpenBookQA | 34,6 | 34,0 |
| GSM8K (5-shot) | 1,4 | 1,0 |

No se han publicado resultados de benchmarks especificos del finetune RedtricksVersionOne en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (bfloat16, aproximadamente 270 MB de pesos) y en torno a 150-200 MB con cuantizacion de 8 bits; el repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o A100 queda enormemente sobredimensionada para este modelo. Tambien funciona en CPU.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores, asi como en iGPU y CPU.
- Opciones de despliegue: transformers (Python), TRL CLI (`trl chat`), transformers.js (navegador/Node), ONNX Runtime, text-generation-inference (tag `endpoints_compatible`) y llama.cpp si se convierte a GGUF (no se incluye GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| RedtricksVersionOne | 134,5M | no disponible | Apache 2.0 | en | Finetune de SmolLM2-135M, sin benchmarks propios |
| SmolLM2-135M-Instruct | 135M | 8k (segun evaluacion) | Apache 2.0 | en | Modelo base, benchmarks publicados (IFEval 29,9, MT-Bench 19,8) |
| SmolLM-135M-Instruct | 135M | no disponible | Apache 2.0 | en | Generacion anterior, IFEval 17,2, MT-Bench 16,8 |
| Qwen2.5-0.5B-Instruct | 0,5B | 32k | Apache 2.0 | multilingue | Mayor tamano y contexto, rendimiento superior esperado |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de benchmarks del finetune RedtricksVersionOne que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El modelo solo comprende y genera contenido en ingles; no se declaran capacidades en castellano ni en otros idiomas.
- Riesgo elevado de alucinacion y de inconsistencias logicas, propio de un modelo de 135M parametros; el contenido generado puede no ser factualmente correcto.
- Puede reproducir sesgos presentes en los datos de entrenamiento (FineWeb-Edu, DCLM, The Stack y datasets de SFT/DPO).
- No debe usarse como fuente definitiva de informacion; se recomienda verificar cualquier dato importante generado por el modelo.
- La model card no documenta el proceso de finetune especifico de Redtricks, por lo que se desconoce si el ajuste introduce sesgos o comportamientos adicionales.
- Licencia Apache 2.0 permite uso comercial, pero al ser un finetune sin documentacion de procedencia de datos, conviene auditar el origen del ajuste antes de usarlo en produccion.
- Sin descargas ni validacion comunitaria en el momento de la consulta; no hay evidencia de calidad mas alla de la del modelo base.
- No se dispone de informacion sobre la longitud de contexto efectiva del finetune ni sobre su comportamiento en conversaciones multi-turno largas.

## Enlaces

- Hugging Face: https://huggingface.co/Redtricks/RedtricksVersionOne
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset function calling: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Codigo de finetune: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Framework de entrenamiento: https://github.com/huggingface/nanotron/tree/main
- Herramienta de evaluacion: https://github.com/huggingface/lighteval
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
