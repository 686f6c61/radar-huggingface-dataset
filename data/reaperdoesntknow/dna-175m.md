# reaperdoesntknow/DNA-175M

## Resumen

DNA-175M es un modelo de generacion de texto de 175 millones de parametros publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) en Hugging Face. Segun las etiquetas del repositorio, utiliza una arquitectura denominada "liquid-former", una variante de transformer con capas liquido-recurrentes, y esta orientado a generacion de texto conversacional. El modelo se distribuye en formato de la libreria transformers con pesos PyTorch y ocupa aproximadamente 0,7 GB en el repositorio.

El modelo se presenta como parte del portafolio de Convergent Intelligence bajo el marco teorico "Discrepancy Calculus" (DISC), una aproximacion de teoria de la medida para analizar la brecha entre el comportamiento esperado y observado durante el entrenamiento. La model card es una plantilla auto-generada sin rellenar, por lo que la mayoria de los detalles tecnicos (datos de entrenamiento, licencia, idiomas, hiperparametros) no estan disponibles.

Su relevancia es limitada pero resulta interesante como ejemplo de modelos pequenos experimentales con arquitecturas alternativas al transformer estandar. Con 1.202 descargas y 0 likes en el momento de la consulta, se trata de un modelo de nicho, probablemente de investigacion, sin validacion comunitaria significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | liquid-former (variante de transformer con componentes liquido-recurrentes, segun tags) |
| Parametros totales | 175M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch/transformers; cuantizacion a GGUF/INT8 no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es "liquid-former", un tipo de red neuronal recurrente con dinamica continua inspirada en los modelos Liquid Neural Networks. Estos modelos sustituyen algunas capas de atencion por unidades con estado continuo que evolucionan segun ecuaciones diferenciales, lo que en teoria permite adaptacion a secuencias de longitud variable con menor coste computacional. No obstante, la model card no proporciona detalles sobre el numero de capas, dimensiones internas, mecanismo de atencion exacto ni la implementacion concreta.

No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning. La model card menciona conceptos del marco DISC como "Discrepancy Operator", "Jump Sets" y "Ghost Imprinting", pero sin datos cuantitativos que permitan evaluar su impacto en el entrenamiento. Tampoco se especifica el regimen de precision (fp32, bf16, etc.) ni la infraestructura de computo utilizada.

## Capacidades

- Generacion de texto autoregresiva en el pipeline `text-generation`.
- Orientacion conversacional segun el tag "conversational".
- Compatibilidad con endpoints de Hugging Face (tag "endpoints_compatible").
- No hay evidencia documentada de soporte de tool calling, function calling ni agentes multi-paso.
- No hay evidencia documentada de capacidades multilingues, vision, audio ni modo de razonamiento extendido.
- El tag "arxiv:1910.09700" corresponde a la referencia del calculo de impacto ambiental (Lacoste et al., 2019), no a un paper del modelo.

## Casos de uso

- Prototipado de chatbots ligeros: con 175M de parametros y ~0,7 GB de pesos, el modelo puede desplegarse en una unica GPU consumer para experimentar con generacion conversacional en entornos de desarrollo.
- Investigacion sobre arquitecturas alternativas: util como banco de pruebas para comparar liquid-formers frente a transformers estandar en tareas de generacion de texto a escala pequena.
- Fine-tuning experimental en dominios acotados: su tamano reducido permite ajuste completo en una GPU de 16-24 GB para tareas especificas (clasificacion de intenciones, generacion de respuestas cortas).
- Educacion y divulgacion: ejemplo practico para explicar el marco Discrepancy Calculus y arquitecturas liquido-recurrentes en cursos o articulos tecnicos.
- Inferencia en dispositivos con recursos limitados: candidato para despliegue en CPU o GPU de gama baja si se convierte a GGUF y se cuantiza, aunque no hay recetas publicadas.
- Evaluacion comparativa de tecnicas de entrenamiento: util como linea base en estudios sobre "ghost imprinting" o transferencia de conocimiento entre modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones en MMLU, HumanEval, GSM8K ni ningun otro conjunto estandar, ni comparaciones con modelos de tamano similar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,35-0,5 GB para los pesos mas overhead de activaciones y cache KV (el repo ocupa 0,7 GB, probablemente por incluir pesos en fp32).
- VRAM estimada en cuantizacion INT8: ~0,2 GB para pesos; en INT4: ~0,1 GB, aunque no hay ficheros GGUF publicados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien cabe en CPU con llama.cpp si se convierte a GGUF.
- Cabe en GPU consumer sin problema, incluso en GPUs integradas con 4-8 GB de VRAM compartida.
- Opciones de despliegue: transformers (nativo), vLLM y TGI si la arquitectura liquid-former es compatible con sus kernels (no confirmado); llama.cpp/Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput estimados: no disponibles. Para un modelo de 175M en una RTX 4090 se esperaria un throughput alto (cientos de tokens por segundo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DNA-175M | 175M | no disponible | no disponible | Hugging Face (reaperdoesntknow) |
| GPT-2 (small) | 124M | 1024 tokens | MIT | Hugging Face (openai-community) |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| Qwen2.5-0.5B | 494M | 32K tokens | Apache 2.0 | Hugging Face (Qwen) |

DNA-175M se situa en la misma liga de modelos pequenos que GPT-2 small o SmolLM-135M, pero carece de la documentacion, licencia clara y evaluaciones publicas de estos. Frente a Qwen2.5-0.5B, que ofrece contexto de 32K y licencia Apache 2.0, DNA-175M no presenta ventajas documentadas salvo su arquitectura experimental.

## Limitaciones y advertencias

- La model card es una plantilla auto-generada sin informacion sustantiva: no hay datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no disponible: no se puede asumir uso comercial sin contactar al autor.
- Idiomas no especificados: no hay garantia de soporte de castellano ni de otros idiomas distintos del ingles.
- Longitud de contexto desconocida: dificulta planificar aplicaciones que requieran ventanas largas.
- Riesgo de alucinacion alto por el tamano reducido (175M) y la ausencia de evaluaciones.
- Sesgos desconocidos: sin analisis de sesgo ni documentacion del dataset.
- Arquitectura liquid-former poco comun: puede no ser compatible con herramientas estandar (vLLM, TGI, llama.cpp) sin adaptaciones.
- Estado del repositorio: 0 likes y actualizacion en 2026-12-19, lo que sugiere mantenimiento minimo o experimental.
- No se recomienda su uso en produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DNA-175M
- Portafolio del autor: https://huggingface.co/reaperdoesntknow
- Documento "Discrepancy Calculus: Foundations and Core Theory": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Referencia de impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact
