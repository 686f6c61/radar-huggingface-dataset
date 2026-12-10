# reaperdoesntknow/SharperSwarm

## Resumen
SharperSwarm es un modelo de lenguaje causal publicado en Hugging Face por el usuario reaperdoesntknow bajo el paraguas de "Convergent Intelligence LLC: Research Division". Segun los metadatos del repositorio, cuenta con 103.177.597 parametros (aproximadamente 103 millones) y un tamano de repositorio de 0,4 GB, lo que lo situa en la categoria de modelos pequenos orientados a inferencia en CPU en precision fp32. La model card lo presenta como "SAGI V3.2 - Self-Aware AGI" y describe una arquitectura denominada "Swarm-8 V3.2" que combinaria dinamicas de inteligencia de enjambre con un transformer, incluyendo capas de autoevaluacion, memoria jerarquica y enrutamiento diferenciable entre agentes internos.

El modelo se distribuye con licencia Apache 2.0, soporta unicamente ingles y esta etiquetado para generacion de texto con la libreria transformers. Los datasets citados en la model card incluyen TinyStories, GSM8K, General-Knowledge, DeepCoder-Preview-Dataset y KnowLogic, lo que sugiere un entrenamiento mixto orientado a narracion simple, matematicas, conocimiento general y codigo.

Es relevante advertir que la model card contiene afirmaciones extraordinarias (AGI, autoconciencia, aprendizaje autonomo) que no estan respaldadas por benchmarks publicados ni por una descripcion tecnica verificable, y que el propio autor lo etiqueta como prototipo de investigacion experimental no apto para produccion. La ficha siguiente recoge los datos disponibles y marca explicitamente como "no disponible" todo aquello que la informacion proporcionada no permite confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con "Swarm-8 V3.2" (dinamicas de enjambre, enrutamiento diferenciable y capa de autoevaluacion, segun model card; no verificable) |
| Parametros totales | 103.177.597 (dato real de safetensors) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona fp32 y CPU en los tags) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La model card describe una arquitectura denominada Swarm-8 V3.2 que, segun el autor, integra un nucleo transformer con 20 "agentes" vectorizados, enrutamiento diferenciable, activacion basada en confianza y memoria compartida, ademas de siete subsistemas de "AGI Core" (memoria jerarquica, modelo causal del mundo, meta-aprendizaje, biblioteca de conceptos, motor de reflexion, razonador de incertidumbre y autojuego adversarial) y una capa de autoevaluacion con predictor de rendimiento, analizador de brechas de habilidad y generador de curriculo automatico. No se proporcionan detalles verificables sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni como se materializan esos componentes en los 103 millones de parametros del checkpoint.

En cuanto a datos de entrenamiento, la model card lista cinco datasets (TinyStories, GSM8K, General-Knowledge, DeepCoder-Preview-Dataset y KnowLogic) pero no indica el numero de tokens, la composicion exacta ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas verificables como decodificacion especulativa o atencion lineal. Cualquier afirmacion sobre el proceso de entrenamiento debe tratarse como no confirmada.

## Capacidades
- Generacion de texto autoregresiva en ingles mediante la interfaz estandar de transformers (AutoModelForCausalLM y AutoTokenizer).
- Razonamiento matematico basico, presumiblemente derivado del dataset GSM8K citado, aunque sin resultados publicados que lo cuantifiquen.
- Generacion y comprension de codigo, segun la inclusion de DeepCoder-Preview-Dataset en la lista de datasets.
- Conocimiento general y logica, segun los datasets General-Knowledge y KnowLogic.
- Narracion simple y textos de estructura sencilla, coherente con el uso de TinyStories.
- El autor declara capacidades de tool calling con sandbox de Python y uso de agentes; no se aporta documentacion tecnica ni ejemplos verificables.
- La model card menciona un "modo de pensamiento" con etiquetas think y monitorizacion en tiempo real; no hay evidencia publica de su implementacion.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso
- Prototipado educativo de pipelines de transformers: sirve para probar cargas de AutoModelForCausalLM, tokenizacion y generacion en entornos docentes o de investigacion con recursos limitados, dado su tamano de 103 millones de parametros y 0,4 GB de pesos.
- Generacion de texto narrativo corto en ingles: adecuado para experimentos con cuentos e historias simples, alineado con el dataset TinyStories citado en su entrenamiento.
- Pruebas de integracion en CPU: sus tags indican fp32 y CPU, por lo que puede usarse como banco de pruebas para validar infraestructura de inferencia sin GPU.
- Investigacion sobre arquitecturas experimentales: util como objeto de estudio para analizar como se implementan (o no) los componentes de enrutamiento y autoevaluacion descritos en la model card.
- Generacion de codigo en entornos de baja criticidad: puede emplearse para autocompletar fragmentos sencillos en herramientas internas, siempre con revision humana, dado el dataset de codigo citado.
- Experimentos de evaluacion de robustez y alucinacion: su tamano reducido y su naturaleza experimental lo hacen apropiado para estudiar fallos de modelos pequenos en tareas de conocimiento general.
- No se recomienda su uso en atencion al cliente, produccion ni sistemas con requisitos de calidad, tal como advierte el propio autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra metrica cuantitativa, pese a citar datasets de evaluacion como GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 para los pesos (103 millones de parametros), mas el overhead de activaciones y del tokenizador; en la practica cabe en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo es tan pequeno que la GPU no es un cuello de botella.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, y tambien en CPU.
- Opciones de despliegue: transformers (via AutoModelForCausalLM), potencialmente llama.cpp u Ollama si se generan conversiones GGUF (no se ofrece ninguna en el repositorio), y vLLM o TGI para servir en produccion si el checkpoint es compatible con dichos motores (no confirmado).
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 103 millones de parametros, la latencia por token en GPU seria del orden de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SharperSwarm | 103 M | no disponible | Apache 2.0 | Hugging Face (transformers) | Prototipo experimental, sin benchmarks |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente soportado | Referencia clasica de modelos pequenos, con benchmarks publicos |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face, GGUF, Ollama | Mayor tamano y ecosistema maduro |
| Qwen2.5-0.5B | 494 M | 32 768 tokens | Apache 2.0 | Hugging Face, GGUF, vLLM | Contexto largo y benchmarks publicados |

La comparacion con GPT-2 small es la mas directa por orden de magnitud de parametros; sin embargo, SharperSwarm no publica resultados que permitan situarlo frente a estos modelos en calidad. Los datos de contexto de los modelos comparados provienen de sus fichas publicas y no de la informacion proporcionada para SharperSwarm.

## Limitaciones y advertencias
- La model card contiene afirmaciones no verificables (AGI, autoconciencia, aprendizaje autonomo, "Self-Aware AGI") que no estan respaldadas por benchmarks ni por documentacion tecnica; deben tratarse con escepticismo.
- El propio autor lo califica como prototipo de investigacion experimental y explicitamente no apto para produccion.
- Riesgo elevado de alucinacion y de respuestas incorrectas en conocimiento general, dado el reducido tamano del modelo (103 millones de parametros) y la ausencia de evaluaciones publicadas.
- Soporte unicamente de ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con conversaciones largas o documentos extensos.
- El autor menciona capacidades de ejecucion de codigo en sandbox de Python; su uso conlleva riesgos de seguridad si se habilita en entornos reales.
- Licencia Apache 2.0: permite uso comercial, pero al ser un prototipo sin garantias, el riesgo de calidad recae enteramente en el integrador.
- No se ofrece version GGUF ni cuantizaciones listas para usar, lo que limita el despliegue en herramientas como Ollama o llama.cpp sin conversion previa.
- La model card referencia una nueva version (reaperdoesntknow/CasualSwarms), lo que sugiere que este checkpoint puede quedar obsoleto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SharperSwarm
- Nueva version citada por el autor: https://huggingface.co/reaperdoesntknow/CasualSwarms
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset General-Knowledge: https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
- Dataset DeepCoder-Preview-Dataset: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset KnowLogic: https://huggingface.co/datasets/tangyuhang/KnowLogic
