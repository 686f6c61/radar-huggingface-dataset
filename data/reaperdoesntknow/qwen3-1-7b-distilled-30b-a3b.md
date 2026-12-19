# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

## Resumen

Qwen3-1.7B-Distilled-30B-A3B es un modelo de lenguaje causal de 1.700 millones de parametros (2.031.739.904 parametros exactos segun los metadatos del Hub) desarrollado por reaperdoesntknow / Convergent Intelligence LLC: Research Division. Se trata de un ajuste fino del modelo base Qwen/Qwen3-1.7B destilado a partir del profesor Qwen/Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought de ambito STEM (fisica, algebra lineal, electromagnetismo, biologia molecular, fisiologia, mecanica clasica, ecuaciones diferenciales, ingenieria y matematicas). El objetivo es transferir capacidad de razonamiento estructurado y demostraciones a un modelo pequeno apto para entornos edge.

La relevancia tecnica del modelo reside en su metodologia de destilacion, denominada "discrepancy-informed knowledge distillation" (DISC v3), que no trata todos los tokens por igual: detecta "pivotes de razonamiento" mediante picos locales en la divergencia KL profesor-alumno y amplifica el peso de destilacion en esos tokens. Ademas, aplica suavizado sobre tokens del alumno con entropia anomala y monitoriza la "energia de discrepancia" como regularizador estructural. El resultado es un modelo de 1,7B con contexto de entrenamiento de 1.024 tokens, precisión bf16, licencia Apache 2.0 y un repositorio de 12,2 GB.

El modelo esta orientado a generacion de texto en ingles, con enfasis declarado en demostraciones matematicas y cientificas, y se distribuye en formato safetensors compatible con transformers y con endpoints de text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3), fine-tune de Qwen/Qwen3-1.7B |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (longitud de contexto de entrenamiento); la context window nativa del base Qwen3-1.7B no se detalla en la informacion disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en bf16, admite cuantizacion estandar via llama.cpp/GGUF o AWQ/GPTQ, pero no se documentan conversiones oficiales |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 12,2 GB, precision bf16) |
| Modelo base | Qwen/Qwen3-1.7B |
| Modelo profesor | Qwen/Qwen3-30B-A3B-Instruct-2507 |
| Precision de entrenamiento | bf16 (autocast) |
| Libreria / pipeline | transformers / text-generation |
| Etiquetas relevantes | causal-lm, distillation, knowledge-distillation, reasoning, mathematics, physics, engineering, biology, stem, edge |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-1.7B: un transformer causal denso de ~2,03B parametros. El entrenamiento es un ajuste fino con destilacion de conocimiento desde Qwen3-30B-A3B-Instruct-2507 (modelo MoE de 30B con ~3B activos) sobre un corpus de 6.122 muestras de chain-of-thought STEM procedentes de 10 datasets de 0xZee (fisica: 2.254; algebra lineal: 667; ecuaciones diferenciales: 636; electromagnetismo: 580; ingenieria: 574; mecanica clasica: 343; mecanica teorica: 307; fisica general: 225; fisiologia: 114; biologia molecular: 71; matematicas sin recuento desglosado). El split es de 5.815 muestras de entrenamiento y 307 de evaluacion, una sola epoca, batch efectivo 8 (gradiente acumulado 8), AdamW con learning rate 1,5e-5, cosine decay, 30 pasos de warmup, weight decay 0,01, grad clipping 1,0 y temperatura de destilacion 2,0.

La innovacion tecnica es la funcion de perdida DISC v3, compuesta por tres terminos: (1) cross-entropy ponderada por demostracion, donde los tokens dentro del tramo `Proof:` a `Final Answer:` reciben un peso que decae linealmente de 2,5x a 1,5x durante el entrenamiento; (2) destilacion ponderada por discrepancia, que calcula la KL por token entre alumno y profesor, detecta saltos locales en esa secuencia KL (umbral media + 2 sigma) y amplifica el peso KD en esos tokens "pivote" con un factor de 3,0x; y (3) regularizacion por energia de discrepancia, que penaliza la degradacion estructural en los pivotes con un termino aditivo de peso lambda = 0,02. Adicionalmente se aplica un suavizado DG-Limit (ventana de 3 tokens, umbral de entropia media + 1 sigma) que sustituye los logits del alumno por una media de vecindad cuando la entropia es anomala. Los pesos combinados son alpha_ce = 0,55 y alpha_kd = 0,45. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con enfasis en razonamiento paso a paso (chain-of-thought).
- Resolucion de problemas y demostraciones de matematicas: algebra lineal, ecuaciones diferenciales, calculo y matematicas generales.
- Razonamiento cientifico en fisica (mecanica clasica, mecanica teorica, electromagnetismo, fisica general), ingenieria, biologia molecular y fisiologia.
- Produccion de derivaciones estructuradas con formato explicito `Proof:` ... `Final Answer:`, que es el esquema con el que fue entrenado.
- Conversacion multi-turno basica (etiqueta `conversational`), orientada a consultas tecnicas.
- Ajuste a despliegue edge por su tamano reducido (~2B parametros) y bajo requisito de memoria en bf16 o cuantizado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think. El modelo base Qwen3 si incorpora modo thinking, pero la model card de este fine-tune no lo confirma ni lo describe.

## Casos de uso

- Tutoria STEM automatizada: el modelo puede generar explicaciones paso a paso de problemas de fisica o matematicas siguiendo el formato de demostracion con el que fue entrenado (`Proof:` ... `Final Answer:`), util para plataformas educativas que necesitan derivaciones detalladas y no solo la respuesta final.
- Generacion de soluciones de algebra lineal y ecuaciones diferenciales: adecuado para asistentes de estudio que resuelven ejercicios universitarios y muestran el procedimiento, gracias al entrenamiento especifico en datasets CoT de estas materias.
- Preprocesado y resumen tecnico en pipelines de documentacion cientifica: con 1.024 tokens de contexto puede resumir fragmentos de articulos o apuntes de fisica e ingenieria y extraer pasos de derivacion, integrándose como paso intermedio en un pipeline mayor.
- Despliegue en dispositivos edge o entornos con GPU de gama baja: al ser un modelo de ~2B en bf16 (unos 4 GB de pesos), cabe en GPUs consumer como RTX 3060/4060/4090 y en placas tipo Jetson, lo que permite inferencia local sin depender de la nube para tareas de razonamiento cientifico acotado.
- Prototipado rapido de asistentes conversacionales tecnicos: la etiqueta `conversational` y el formato transformers estandar permiten levantar un chatbot de consultas de fisica o matematicas con vLLM o TGI en minutos para validar producto antes de escalar a un modelo mayor.
- Generacion de conjuntos de datos sinteticos de chain-of-thought: el modelo puede producir derivaciones etiquetadas en el formato Proof/Final Answer que sirvan como datos de entrenamiento o evaluacion para otros modelos, aprovechando que fue destilado especificamente en ese esquema.
- Evaluacion comparativa de tecnicas de destilacion: investigadores pueden usar este checkpoint como referencia reproducible de DISC v3 frente a destilaciones estandar sobre el mismo base Qwen3-1.7B y el mismo corpus de 6.122 muestras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodologia de entrenamiento y los hiperparametros, pero no incluye tablas de MMLU, GSM8K, HumanEval ni metricas comparativas frente al modelo base o al profesor.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,1 GB solo para pesos (2,03B x 2 bytes), mas overhead de KV cache y activaciones; en la practica, entre 5 y 6 GB para contextos de 1.024 tokens.
- VRAM estimada en cuantizacion de 8 bits: ~2,2 GB de pesos; en 4 bits (GGUF Q4_K_M o similar): ~1,2-1,4 GB de pesos, aunque no se distribuyen conversiones oficiales en el repo.
- GPU recomendadas: A100, H100 o L40S para serving de alta concurrencia; RTX 4090, RTX 3090, RTX 4080 para inferencia local sin problemas; RTX 3060 12 GB, RTX 4060 Ti 16 GB o incluso GPUs de 8 GB en cuantizacion 4 bits.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas en bf16, y en GPUs de 4-8 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama mediante conversion a GGUF no oficial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por tamano, en una RTX 4090 en bf16 cabria esperar decenas de tokens por segundo, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B (este) | ~2,03B | 1.024 (entrenamiento) | Destilacion DISC v3 en STEM CoT | Apache 2.0 | Hugging Face, transformers/TGI |
| Qwen/Qwen3-1.7B (base) | ~2,03B | No disponible en la ficha | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face, ampliamente soportado |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales, ~3B activos | No disponible en la ficha | MoE generalista instruct | Apache 2.0 | Hugging Face, requiere hardware mucho mayor |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | No disponible en la ficha | Destilacion de razonamiento de R1 | MIT (segun su model card publica) | Hugging Face, muy extendido |

La comparativa cualitativa: este modelo se diferencia del base Qwen3-1.7B por el ajuste especifico en demostraciones STEM y por la perdida DISC v3, pero no hay benchmarks que cuantifiquen la mejora. Frente al profesor Qwen3-30B-A3B ofrece una reduccion de ~15x en parametros totales a costa de menor capacidad general y de un contexto de entrenamiento limitado a 1.024 tokens. Frente a DeepSeek-R1-Distill-Qwen-1.5B comparte categoria (destilacion de razonamiento en ~1,5-2B), pero se enfoca en STEM con formato Proof/Final Answer y tiene mucha menos traccion (2 likes, 2.567 descargas).

## Limitaciones y advertencias

- Contexto de entrenamiento de solo 1.024 tokens: las tareas que requieran razonamiento largo o documentos extensos pueden degradarse, aunque el modelo base soporte ventanas mayores.
- Entrenado exclusivamente en ingles: no hay garantia de calidad en castellano ni en otros idiomas, pese a que el base Qwen3 es multilingue.
- Corpus de entrenamiento pequeno (6.122 muestras, una epoca): riesgo de sobreajuste al formato `Proof:` ... `Final Answer:` y de pobre generalizacion fuera de los dominios STEM cubiertos.
- Riesgo de alucinacion en derivaciones cientificas: el modelo puede producir pasos plausibles pero incorrectos, especialmente en problemas fuera de la distribucion de los 10 datasets de entrenamiento. No hay evaluacion publicada de exactitud.
- Sesgos conocidos: no documentados por el autor; al ser un fine-tune de Qwen3-1.7B hereda los sesgos del base, pero no hay analisis especifico.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte.
- Repositorio de 12,2 GB para un modelo de ~2B en bf16: sugiere la presencia de checkpoints intermedios u otros artefactos; conviene revisar el contenido antes de descargar en entornos con cuota de almacenamiento.
- Adopcion muy baja (2 likes, 2.567 descargas) y sin benchmarks publicados: no se recomienda como dependencia critica de produccion sin evaluacion propia.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Datasets de entrenamiento (autor 0xZee): https://huggingface.co/0xZee (coleccion de datasets CoT de fisica, matematicas, ingenieria y biologia)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
