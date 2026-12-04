# s-ds-hiro/qwen35-08b-matsuoken2-sft-v7v8-blend

## Resumen
qwen35-08b-matsuoken2-sft-v7v8-blend es un modelo derivado de Qwen/Qwen3.5-0.8B creado por el usuario s-ds-hiro en el contexto del curso LLM 2026 del laboratorio Matsuo (Universidad de Tokio). No es un modelo entrenado desde cero, sino el resultado de fusionar por pesos dos ajustes finos previos del mismo autor (sft-v7 y sft-v8) mediante TIES-Merging multi-modelo, manteniendo intactas la arquitectura, el vocabulario y la plantilla de chat del modelo base.

El modelo hereda la modalidad image-text-to-text del pipeline declarado y está orientado a tareas de pregunta-respuesta sobre contexto documental en japones, ya que los datos de ajuste fino proceden de corpus como auto-wiki-qa, JEMHopQA, JSQuAD/JGLUE, NIILC QA y JaQuAD, todos convertidos a un formato de QA con contexto recuperado. Con 852.985.920 parametros y licencia Apache 2.0, es un modelo pequeno pensado para experimentacion academica y despliegue ligero.

Su relevancia es limitada fuera del ambito del curso: apenas acumula descargas, no publica benchmarks comparativos y su model card esta integramente en japones. Resulta util como ejemplo reproducible de tecnicas de model merging (TIES con densidad 0,70 y pesos 0,6/0,4) y como base para tareas de QA extractiva en japones con contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-0.8B (sin cambios respecto al base) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible oficialmente; los datos de ajuste fino son en japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura del Qwen3.5-0.8B original sin modificaciones: misma estructura de capas, mismo vocabulario y misma plantilla de chat. La innovacion no esta en la arquitectura sino en el procedimiento de fusion: se aplico TIES-Merging multi-modelo con densidad 0,70, escala 1,00 y pesos [0,6, 0,4] sobre los deltas respecto al modelo base de dos ajustes finos previos (sft-v8 con peso 0,6 y sft-v7 con peso 0,4). El metodo trunca al 70% superior los deltas, resuelve conflictos de signo por mayoria ponderada y promedia solo los elementos coherentes con el signo mayoritario, sumando el resultado al base en precision F16.

Los datos de ajuste fino son exclusivamente japoneses y de naturaleza extractiva: auto-wiki-qa, JEMHopQA, JSQuAD/JGLUE, NIILC QA y JaQuAD, todos transformados mecanicamente a un formato de QA con contexto recuperado de los chunks de bumbuboon/llm-course-final-2026 (Wikipedia japonesa). El autor declara que la seleccion y el formateo de datos fueron procesos automaticos, sin intervencion humana ni modelos no autorizados. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La validacion reportada por el autor es un composite_score de 0,7595 sobre n=237 con 60,8% de acierto en ambos criterios y 100% de validez JSON.

## Capacidades
- Generacion de texto y respuesta a preguntas extractivas sobre contexto documental en japones.
- Procesamiento de entrada imagen-texto segun el pipeline declarado (image-text-to-text), heredado del modelo base.
- Formato de salida JSON consistente (100% de validez JSON reportada en la validacion del autor).
- Razonamiento multi-paso limitado, orientado a QA con contexto recuperado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas; el ajuste fino es solo en japones.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- QA extractiva sobre documentacion japonesa: el modelo responde preguntas citando fragmentos de contexto recuperado, adecuado por el formato de entrenamiento basado en chunks de Wikipedia japonesa.
- Sistemas RAG en japones: puede integrarse como generador final de respuestas tras la recuperacion, ya que fue ajustado con contexto inyectado en el prompt.
- Extraccion estructurada en JSON: su salida JSON valida al 100% en la validacion del autor lo hace util para pipelines que necesitan respuestas parseables.
- Prototipado academico de tecnicas de merging: sirve como referencia reproducible de TIES-Merging multi-modelo con hiperparametros documentados.
- Evaluacion de modelos pequenos en entornos con recursos limitados: con menos de 1000 millones de parametros cabe en GPUs de consumo para experimentacion.
- Clasificacion y respuesta sobre pares pregunta-respuesta de dominios japoneses (historia, geografia, literatura) tomados de JEMHopQA y JaQuAD.
- Base para nuevos ajustes finos: al mantener la arquitectura y plantilla del Qwen3.5-0.8B, puede reutilizarse como punto de partida en experimentos de SFT.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta una validacion interna:

| Metrica | Valor |
|---|---|
| composite_score | 0,7595 |
| Tamano de validacion (n) | 237 |
| Acierto en ambos criterios (both) | 60,8% |
| estLB | 0,7595 |
| Validez JSON | 100,0% |

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 1,7 GB solo para pesos (852,9 M de parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,9 GB; en 4 bits, alrededor de 0,5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con 4-8 GB de VRAM es suficiente; tambien A100, H100 o L4 para despliegues en servidor.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no se distribuyen pesos GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-08b-matsuoken2-sft-v7v8-blend | 852,9 M | no disponible | Apache 2.0 | Hugging Face, 7 descargas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache 2.0 | Hugging Face, ampliamente usado |
| qwen35-08b-matsuoken2-sft-v7 | ~0,8 B | no disponible | Apache 2.0 | Hugging Face (input del blend) |
| qwen35-08b-matsuoken2-sft-v8 | ~0,8 B | no disponible | Apache 2.0 | Hugging Face (input del blend) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de nicho con solo 7 descargas y sin benchmarks publicos; su calidad real no esta validada de forma independiente.
- El ajuste fino se limita a japones y a tareas de QA extractiva; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a modelos de menos de 1000 millones de parametros, especialmente fuera del dominio de entrenamiento.
- La validacion reportada (n=237) es pequena y procede del propio autor, sin verificacion externa.
- No se documentan sesgos conocidos, pero los corpus de origen (Wikipedia japonesa y datasets academicos) pueden introducir sesgos culturales y linguisticos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar las licencias de los datasets de entrenamiento (CC BY-SA 3.0 y 4.0) si se redistribuye el modelo en productos derivados.
- No se distribuyen cuantizaciones GGUF ni versiones optimizadas, lo que limita el despliegue en entornos sin transformers.
- El pipeline declarado es image-text-to-text, pero no se documenta el rendimiento en tareas de vision tras el ajuste fino.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v7v8-blend
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de entrada 1 (sft-v8): https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v8
- Modelo de entrada 2 (sft-v7): https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v7
- Dataset de chunks: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
