# reaperdoesntknow/SMOLM2Prover-GGUF

## Resumen

SMOLM2Prover-GGUF es la version cuantizada en formato GGUF del modelo SMOLM2Prover, un ajuste fino de tipo SFT sobre el modelo base prithivMLmods/SmolLM2-CoT-360M (de la familia SmolLM2 de Hugging Face), desarrollado por el usuario reaperdoesntknow dentro de lo que denomina Convergent Intelligence LLC: Research Division. El modelo esta especializado en generacion de demostraciones y pruebas matematicas, calculo y logica, con enfasis en el razonamiento encadenado (chain-of-thought, etiquetas think) y fue entrenado sobre el dataset AI-MO/NuminaMath-1.5.

Con 361.821.120 parametros (aproximadamente 362 millones) y una arquitectura LlamaForCausalLM de 32 capas con embedding de 960 dimensiones, el modelo esta disenado para ejecutarse en hardware muy modesto: la version Q4_K_M ocupa solo 258 MB, lo que lo hace viable en CPU o en GPUs de consumo de gama baja. Su ventana de contexto es de 8192 tokens y soporta oficialmente solo ingles.

Su relevancia actual reside en que ofrece capacidades de razonamiento matematico en un tamano extremadamente reducido, lo que lo convierte en una opcion practica para entornos con restricciones de memoria, despliegue en el borde (edge) o experimentacion educativa con modelos de prueba formal. El repositorio acumula mas de 6300 descargas, aunque no cuenta con likes ni con resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16 (sin cuantizar) y Q4_K_M; la Q4_K_M usa Q4_K para la mayoria de pesos, Q5_0 para tensores no divisibles por 256 y Q6_K/Q8_0 en capas criticas (5,94 BPW) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y runtimes compatibles); el modelo original se distribuye en formato transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM con 32 capas, dimension de embedding de 960, 15 cabezas de atencion en consulta (Q) y 5 en clave/valor (KV), lo que implica Grouped-Query Attention (GQA) con una relacion de 3:1. Hereda la arquitectura y el preentrenamiento del modelo base SmolLM2-CoT-360M de prithivMLmods, que a su vez deriva de la familia SmolLM2 de Hugging Face y aporta la capacidad de razonamiento encadenado mediante etiquetas think.

El ajuste se realizo mediante SFT (supervised fine-tuning) con la libreria TRL, usando como dataset AI-MO/NuminaMath-1.5, un corpus orientado a problemas matematicos y razonamiento con cadenas de solucion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El autor enmarca el desarrollo dentro de su marco teorico "Discrepancy Calculus (DISC)", una aproximacion de teoria de la medida para controlar la brecha entre el comportamiento esperado y observado del modelo, aunque no se proporcionan metricas cuantitativas que respalden el efecto de dicho marco en este modelo concreto.

## Capacidades

- Generacion de texto en ingles con enfasis en demostraciones y pruebas matematicas.
- Razonamiento encadenado (chain-of-thought) mediante etiquetas think heredadas del modelo base.
- Resolucion de problemas de calculo y logica.
- Generacion de pasos intermedios de demostracion (proof writing).
- Conversacion multi-turno (tag conversacional en metadatos).
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del CoT.
- Sin capacidades de vision, audio ni multimodalidad.
- Multilingue limitado: solo ingles segun los metadatos.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede generar explicaciones paso a paso de problemas de calculo y algebra, aprovechando las etiquetas think para exponer el razonamiento intermedio en un entorno educativo o de autoaprendizaje.
- Asistente de resolucion de ejercicios en plataformas de aprendizaje: con 8192 tokens de contexto, puede recibir un enunciado completo junto con enunciados previos de una sesion y producir una solucion razonada en ingles.
- Generacion de borradores de pruebas formales: util como primer borrador de demostraciones logicas o de calculo que despues un humano revisa, reduciendo el tiempo inicial de redaccion.
- Despliegue en el borde (edge) o en dispositivos sin GPU: al ocupar 258 MB cuantizado en Q4_K_M, cabe en Raspberry Pi, portatiles antiguos o contenedores con poca memoria, ideal para prototipos offline de razonamiento matematico.
- Filtrado y clasificacion de problemas matematicos: puede utilizarse en pipelines de curaza de datasets para etiquetar o descartar ejercicios segun la calidad de la solucion generada.
- Educacion en IA y experimentacion con CoT: su tamano reducido permite estudiar el comportamiento de cadenas de razonamiento en un modelo pequeno, util para docencia o investigacion inicial sobre interpretabilidad.
- Backend ligero en aplicaciones de chatbot tematico: integrado via llama.cpp u Ollama, sirve como motor de respuestas sobre temas matematicos en aplicaciones con restricciones de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en F16 (tamano del archivo 692 MB) y aproximadamente 0,26 GB en Q4_K_M (258 MB), mas la memoria del contexto (8192 tokens).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1 GB de VRAM libre es suficiente (GTX 1050, GTX 1650, RTX 3050 y superiores).
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y tambien en CPU.
- Opciones de despliegue documentadas: llama.cpp (llama-cli), Ollama (mediante Modelfile), LM Studio; el modelo original en formato transformers puede servirse con frameworks compatibles con LlamaForCausalLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SMOLM2Prover-GGUF (este modelo) | 361.821.120 | 8192 | Apache 2.0 | GGUF, transformers | Especializado en pruebas y CoT matematico; solo ingles |
| prithivMLmods/SmolLM2-CoT-360M (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base con CoT; origen del ajuste |
| SmolLM2 (familia, 360M) | no disponible | no disponible | no disponible | Hugging Face | Modelo generalista de Hugging Face de tamano similar |
| AI-MO/NuminaMath-1.5 | no disponible (dataset) | no disponible | no disponible | Hugging Face | Dataset fuente; no es un modelo comparable |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier prompt en castellano u otro idioma degradara la calidad de las respuestas.
- Tamano muy reducido (362M de parametros) implica alta probabilidad de alucinacion en problemas complejos, en especial en demostraciones largas o con muchos pasos.
- Riesgo de errores en calculo numerico y en pasos intermedios de demostraciones formales; requiere verificacion humana.
- No se han publicado benchmarks que respalden la calidad del ajuste SFT ni del marco DISC; las afirmaciones teoricas del autor no estan contrastadas con metricas independientes.
- No cuenta con likes ni evaluaciones de la comunidad; la madurez del modelo es baja.
- El autor lo enmarca en un marco teorico propio (Discrepancy Calculus) con afirmaciones no validadas por terceros; conviene tratarlo como experimental.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base (prithivMLmods/SmolLM2-CoT-360M) y del dataset AI-MO/NuminaMath-1.5 por posibles restricciones adicionales no detalladas aqui.
- Al estar cuantizado en Q4_K_M, puede haber una perdida adicional de precision en tareas de razonamiento sensible; se recomienda usar F16 si la VRAM lo permite.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo original: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus (DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/DeepReasoning_1R, https://huggingface.co/reaperdoesntknow/SAGI, https://huggingface.co/reaperdoesntknow/S-AGI
