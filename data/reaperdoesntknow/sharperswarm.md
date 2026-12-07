# reaperdoesntknow/SharperSwarm

## Resumen

SharperSwarm (publicado internamente como SAGI V3.2, "Self-Aware AGI") es un modelo de lenguaje causal de tipo transformer desarrollado por el usuario reaperdoesntknow bajo la supuesta marca Convergent Intelligence LLC. Con 103.177.597 parametros totales (aproximadamente 103 millones) y un tamano de repositorio de 0,4 GB, se presenta como un prototipo de investigacion que combina dinamicas de inteligencia de enjambre con una arquitectura transformer, simulando multiples "agentes" internos que colaboran mediante enrutamiento diferenciable, mecanismos de confianza y memoria compartida.

El modelo se distribuye con licencia Apache 2.0, pesos en safetensors, biblioteca transformers y pipeline de text-generation, y esta exclusivamente orientado al idioma ingles. Su model card describe capas de autoevaluacion, un "AGI Core" con siete subsistemas y un "Swarm Core" de veinte agentes, ademas de una taxonomia de 24 habilidades. Conviene subrayar que estas afirmaciones proceden unicamente de la documentacion del autor y no estan respaldadas por benchmarks publicados ni por una arquitectura verificable mas alla del recuento de parametros.

El modelo es relevante ahora por su caracter de curiosidad tecnica: un ejemplo de model card ambiciosa sobre una base de apenas 103 millones de parametros, entrenada sobre datasets como TinyStories, GSM8K, General-Knowledge, DeepCoder-Preview-Dataset y KnowLogic. Su utilidad practica real es limitada y debe evaluarse con escepticismo; el propio autor lo etiqueta como prototipo experimental no apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con dinamicas de enjambre (segun el autor: "Swarm-8 V3.2" con enrutamiento diferenciable y agentes internos) |
| Parametros totales | 103.177.597 |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; el autor menciona soporte CPU/fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

La model card describe una arquitectura denominada Swarm-8 V3.2 que integra un transformer causal con lo que el autor llama "inteligencia de enjambre": veinte agentes vectorizados con enrutamiento diferenciable, activacion basada en confianza y gestion dinamica de recursos, sobre los que se superpone un "AGI Core" de siete subsistemas (memoria jerarquica, modelo causal del mundo, meta-aprendiz, biblioteca de conceptos, motor de reflexion, razonador de incertidumbre y autojuego adversarial). Por encima se situa una capa de autoevaluacion con predictor de rendimiento, analizador de carencias de habilidad, generador de curriculo automatico y detector de errores en tiempo real. No se especifica en la informacion disponible el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto, por lo que no es posible verificar la implementacion real de estas afirmaciones.

En cuanto a datos de entrenamiento, la model card lista cinco datasets: roneneldan/TinyStories, openai/gsm8k, MuskumPillerum/General-Knowledge, agentica-org/DeepCoder-Preview-Dataset y tangyuhang/KnowLogic. No se indica el numero total de tokens procesados, la composicion proporcional del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas verificables como decodificacion especulativa o atencion lineal; las menciones a "autoconciencia predictiva" y "aprendizaje autonomo" deben interpretarse como descripcion de diseno del autor, no como capacidades demostradas.

## Capacidades

- Generacion de texto en ingles mediante pipeline estandar de transformers (AutoModelForCausalLM y AutoTokenizer).
- Razonamiento basico y resolucion de problemas matematicos elementales, presumiblemente influido por el dataset GSM8K incluido en el entrenamiento.
- Generacion y comprension de codigo, segun la inclusion del dataset DeepCoder-Preview-Dataset; la model card menciona comprension de sintaxis, diseno de algoritmos, depuracion y optimizacion.
- Capacidades de tool calling y ejecucion de codigo en sandbox de Python, citadas por el autor como "tool-use capabilities (Python sandbox)".
- Razonamiento logico, segun el dataset KnowLogic.
- Taxonomia declarada de 24 habilidades agrupadas en cognicion, conocimiento, codigo, creatividad, planificacion y metacognicion.
- Capacidades multilingues: no disponibles; el modelo esta entrenado y etiquetado solo para ingles.
- Modo de pensamiento o vision/audio: no disponibles.

## Casos de uso

- Prototipado educativo de agentes: el modelo puede servir para experimentar con arquitecturas de enrutamiento multiagente en entornos academicos, dado su bajo coste computacional y su naturaleza de investigacion.
- Generacion de cuentos e historias cortas: el dataset TinyStories sugiere un ajuste hacia narrativa simple en ingles, util para demos de generacion creativa de baja complejidad.
- Experimentacion con tool calling en sandbox: el autor menciona un sandbox de Python; puede emplearse en pruebas controladas de invocacion de herramientas sin expectativas de robustez en produccion.
- Investigacion sobre metacognicion simulada: la capa de autoevaluacion permite estudiar, a nivel de prototipo, como un modelo pequeno representa predicciones de exito o deteccion de errores.
- Banco de pruebas para evaluacion de model cards: util como caso de estudio sobre discrepancias entre afirmaciones de documentacion y capacidades reales de un modelo de 103 millones de parametros.
- Educacion sobre limitaciones de LLM: adecuado para demostrar a estudiantes por que un modelo de este tamano no puede sostener razonamiento complejo ni conversaciones multi-turno largas pese a las afirmaciones de la model card.
- Generacion de texto offline en CPU: con pesos fp32 y 0,4 GB, puede ejecutarse en portatiles sin GPU para tareas triviales de completado de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra metrica cuantitativa, pese a citar esos datasets como fuentes de entrenamiento. Cualquier cifra de rendimiento atribuida a este modelo careceria de respaldo verificable.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB para los pesos, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En cuantizacion de 8 bits: alrededor de 0,1 GB; en 4 bits: alrededor de 0,05 GB, aunque no se publican versiones GGUF oficiales y habria que generarlas.
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 estan sobradamente dimensionadas. El modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas.
- Opciones de despliegue: transformers (soporte oficial), llama.cpp u Ollama solo si se convierten los pesos a GGUF manualmente; vLLM y TGI no estan confirmados para esta arquitectura personalizada.
- Latencia y throughput: no disponibles; con 103 millones de parametros se espera una generacion rapida en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SharperSwarm (SAGI V3.2) | 103,2 M | no disponible | Apache 2.0 | Hugging Face, transformers | Prototipo experimental, solo ingles, sin benchmarks |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face, transformers | Referencia clasica de generacion de texto en ingles, ampliamente evaluada |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face, transformers, GGUF | Modelo pequeno con benchmarks publicados y soporte de ecosistema amplio |
| SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | Hugging Face, transformers, GGUF | Alternativa moderna de tamano similar con evaluacion transparente |

La comparacion directa es dificil porque SharperSwarm no publica metricas. Frente a GPT-2 small o SmolLM-135M, de tamano comparable, carece de evaluacion reproducible y de soporte de ecosistema (GGUF, vLLM). Su principal diferencia es la licencia permisiva y la experimentacion con enrutamiento tipo enjambre, no un rendimiento superior demostrado.

## Limitaciones y advertencias

- Modelo de 103 millones de parametros: la capacidad de razonamiento, conocimiento factual y coherencia en contextos largos es estructuralmente limitada, con independencia de lo que afirme la model card.
- Las afirmaciones de "AGI", "autoconciencia" y "aprendizaje autonomo" no estan respaldadas por benchmarks ni por documentacion tecnica verificable; deben tratarse como marketing o descripcion aspiracional.
- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo elevado de alucinacion, especialmente en conocimiento factual, dada la inclusion de datasets pequenos y especializados como TinyStories.
- Longitud de contexto no documentada; no es apto para conversaciones multi-turno largas ni para procesamiento de documentos extensos.
- El autor lo declara explicitamente como prototipo de investigacion no apto para produccion.
- La mencion a ejecucion de codigo en sandbox implica riesgos de seguridad si se despliega sin aislamiento adecuado.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion hace desaconsejable emplearlo en productos reales sin validacion exhaustiva.
- Existe una version posterior indicada en la model card (reaperdoesntknow/CasualSwarms); conviene revisar si sustituye a este modelo.
- No hay versiones GGUF, cuantizaciones oficiales ni integracion confirmada con vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SharperSwarm
- Version posterior mencionada: https://huggingface.co/reaperdoesntknow/CasualSwarms
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset General-Knowledge: https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
- Dataset DeepCoder-Preview-Dataset: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset KnowLogic: https://huggingface.co/datasets/tangyuhang/KnowLogic
