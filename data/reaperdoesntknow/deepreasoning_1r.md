# reaperdoesntknow/DeepReasoning_1R

## Resumen

DeepReasoning_1R es un modelo de generacion de texto publicado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. Se trata de un ajuste fino (fine-tune) del modelo base Qwen/Qwen2.5-0.5B-Instruct, entrenado sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, segun los metadatos de la model card. El modelo esta etiquetado como "reasoning" y "conversational" dentro del ecosistema transformers, con pipeline de text-generation.

Con 494.032.768 parametros de pesos completos segun los metadatos del Hub, es un modelo extremadamente pequeno (clase 0.5B), pensado para ejecucion en CPU o GPU de gama baja. Su relevancia practica radica en que permite experimentar con ajuste fino y razonamiento en entornos con recursos muy limitados, aunque no dispone de documentacion tecnica detallada sobre el proceso de entrenamiento ni de evaluaciones publicadas.

La model card esta dominada por material promocional del portafolio "Convergent Intelligence" y referencias a un marco teorico propio (Discrepancy Calculus), sin datos concretos sobre tokens de entrenamiento, hiperparametros, composicion del dataset ni resultados de evaluacion. La licencia no aparece especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (derivada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF en este repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion de tipo GQA y capas densas, sin mezcla de expertos. Los metadatos del Hub confirman 494.032.768 parametros de pesos completos y un tamano de repositorio de 1.0 GB, coherente con pesos en precision de 16 o 32 bits (safetensors).

El ajuste fino se realizo sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, segun los metadatos. No se documentan el numero de tokens de entrenamiento, la composicion completa del dataset, la presencia de fases de SFT/DPO/RLHF ni los hiperparametros utilizados. La model card describe el modelo dentro del marco "Discrepancy Calculus (DISC)" del autor, con conceptos como "Discrepancy Operator", "Jump Sets" y "Ghost Imprinting", pero no aporta detalles reproducibles del entrenamiento de este modelo concreto. No se documentan innovaciones tecnicas verificables como decodificacion especulativa, atencion lineal o ventanas extendidas.

## Capacidades

- Generacion de texto conversacional en espanol e ingles presumiblemente (idiomas no declarados; el base Qwen2.5 es multilingue, pero no se confirma para este fine-tune).
- Instrucciones y respuesta a prompts de tipo chat (hereda el formato de chat de Qwen2.5-Instruct).
- Razonamiento declarado en las etiquetas ("reasoning"), sin detalle sobre si usa etiquetas think ni profundidad de cadena de pensamiento.
- Capacidad de ajuste fino adicional por su tamano reducido (0,5B), adecuado para entrenamiento en hardware modesto.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo agente.
- Compatible con text-generation-inference y endpoints compatibles segun los tags.

## Casos de uso

- Prototipado rapido de chatbots conversacionales en local: con 494M de parametros el modelo puede ejecutarse en portatiles con CPU o GPU integrada, lo que permite iterar sobre prompts y formato de chat sin depender de la nube.
- Experimentacion academica en ajuste fino y DPO: al derivar de Qwen2.5-0.5B-Instruct y estar entrenado sobre un dataset DPO publico, sirve como caso de estudio para comparar estrategias de alineacion en modelos pequenos.
- Educacion sobre modelos de lenguaje: su tamano permite inspeccionar pesos, capas y embeddings en un entorno docente sin necesidad de clústeres.
- Generacion de texto en dispositivos con restricciones de memoria (edge, Raspberry Pi, mini-PC): al ocupar menos de 1 GB en precisiones habituales, cabe en entornos de bajo consumo.
- Filtrado o clasificacion ligera de mensajes en pipelines: para tareas de etiquetado simple o generacion de respuestas cortas en sistemas embebidos.
- Base para destilacion o adaptacion especifica: su bajo coste computacional permite aplicar LoRA/QLoRA sobre dominios concretos (soporte, documentacion) sin hardware dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones en MMLU, HumanEval, GSM8K, MT-Bench ni otros conjuntos, y no se dispone de comparativa numerica con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/bf16 (494M parametros x 2 bytes); en cuantizacion de 8 bits alrededor de 0,5-0,6 GB; en 4 bits aproximadamente 0,3-0,4 GB, sumando overhead de activaciones y KV cache (cifras orientativas, no publicadas por el autor).
- GPU recomendadas: cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4070, RTX 4090), en GPUs integradas con al menos 2 GB dedicados y en CPU con pocos hilos.
- Cabe en GPUs consumer, portatiles y dispositivos edge con 1-2 GB de memoria disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag compatible) y, presumiblemente, llama.cpp/Ollama si se generan conversiones a GGUF (no publicadas en este repo).
- Latencia y throughput estimados: no disponibles. En GPU consumer cabe esperar decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepReasoning_1R | 494M | no disponible | no disponible | Fine-tune de Qwen2.5-0.5B-Instruct sobre dataset DPO |
| Qwen2.5-0.5B-Instruct | 494M | 32K (segun documentacion del base) | Apache 2.0 (segun documentacion del base) | Base oficial de Qwen; benchmark publicos extensos |
| SmolLM2-360M-Instruct | 360M | 8K (segun documentacion de SmolLM2) | Apache 2.0 (segun documentacion de SmolLM2) | Alternativa similar en tamano del ecosistema HuggingFace |
| Phi-2 / Phi-1.5 | 1,3B | 2K-4K (segun documentacion) | MIT (segun documentacion) | Alternativa un escalon por encima en tamano |

La comparativa de benchmarks no esta disponible para DeepReasoning_1R; el base Qwen2.5-0.5B-Instruct dispone de evaluaciones publicas por parte de Alibaba, pero este fine-tune no las reproduce ni documenta.

## Limitaciones y advertencias

- Licencia no especificada en la informacion disponible: no hay seguridad juridica sobre uso comercial o redistribucion.
- Idiomas soportados no declarados: aunque el base Qwen2.5 es multilingue, el ajuste puede haber degradado capacidades en idiomas distintos del ingles del dataset DPO.
- Riesgo de alucinacion alto por el tamano reducido (0,5B) y por la ausencia de evaluaciones que cuantifiquen su fiabilidad.
- No hay documentacion tecnica reproducible (tokens, hiperparametros, receta de DPO), lo que dificulta validar las afirmaciones de "reasoning" de la model card.
- La model card contiene extenso material promocional y referencias a un marco teorico propio del autor (Discrepancy Calculus) sin evidencia empirica de sus efectos sobre este modelo.
- Longitud de contexto no confirmada: no se garantiza el contexto nativo de 32K de Qwen2.5-0.5B tras el ajuste.
- Ausencia de benchmarks publicos: no es posible comparar objetivamente con alternativas del mismo tamano.
- No se ha publicado version GGUF en este repositorio, lo que limita su uso directo en llama.cpp/Ollama sin conversion previa.
- Recomendado solo para prototipado, educacion y experimentacion; no para produccion sin evaluacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/DeepReasoning_1R
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Portafolio del autor: https://huggingface.co/reaperdoesntknow
- Modelo relacionado SMOLM2Prover: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo relacionado SMOLM2Prover-GGUF: https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo relacionado SAGI: https://huggingface.co/reaperdoesntknow/SAGI
- Modelo relacionado S-AGI: https://huggingface.co/reaperdoesntknow/S-AGI
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia Structure Over Scale (DOI): https://doi.org/10.57967/hf/8165
- Discrepancy Calculus: Foundations and Core Theory (DOI): https://doi.org/10.57967/hf/8194
- Documento Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Documento Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
