# reaperdoesntknow/SAGI

## Resumen

SAGI (Swarm AGI Language Model) es un modelo de lenguaje causal de tipo decoder-only desarrollado por el usuario reaperdoesntknow, que propone integrar dinámicas de inteligencia de enjambre (swarm intelligence) dentro de la arquitectura transformer. El modelo trata la cognición como un sistema adaptativo en el que múltiples "agentes" internos colaboran mediante enrutamiento diferenciable, mecanismos de confianza y memoria compartida. Se publica bajo licencia Apache 2.0 y está disponible en Hugging Face.

Con 52,7 millones de parámetros, tamaño oculto de 512, 6 capas y 8 cabezas de atención, SAGI es un modelo de escala muy reducida, comparable en tamaño a GPT-2 small. Su ventana de contexto es de 2048 tokens y utiliza el tokenizador de GPT-2 con un vocabulario de 50.257 tokens. Está entrenado únicamente en inglés.

Es relevante como experimento de investigación sobre arquitecturas cognitivas híbridas, no como modelo de producción: el propio autor lo describe como un modelo de investigación temprana, entrenado sobre un subconjunto de TinyStories y con calidad de generación limitada. Su interés reside en la propuesta arquitectónica (agentes internos, presupuestos de recursos, motor de curiosidad) más que en su rendimiento lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con dinamicas de enjambre (Swarm-7 V2.2) |
| Parametros totales | 52.729.731 |
| Parametros activos | no disponible (no es MoE clasico; usa enrutamiento diferenciable con top-k=5 sobre 20 agentes) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

La arquitectura combina un decoder transformer estandar con un modulo de dinamicas de enjambre que procesa observaciones derivadas de los embeddings de tokens y mantiene un estado interno S. Ese estado condiciona los patrones de atencion y las activaciones de las capas feed-forward mediante proyecciones aprendidas, generando un flujo bidireccional entre el procesamiento simbolico (tokens) y el subsimbolico (dinamicas del enjambre). El modulo de enjambre se configura con 20 agentes internos, dimension de estado 64, dimension de tarea 32, dimension de observacion 48, enrutamiento disperso top-5 y hasta 5 iteraciones de "pensamiento" por paso. Incorpora presupuestos de recursos (computo 60,0, memoria 20,0, energia 25,0), tasas de aprendizaje de confianza de 0,07, EMAs rapida (0,10) y lenta (0,002) para plasticidad y consolidacion, y valores nucleo declarados como "truth", "safety" y "efficiency".

El entrenamiento se realizo sobre un subconjunto de TinyStories, con optimizador AdamW (lr=3e-4, betas 0,9/0,999, weight decay 0,01), scheduler de cosine annealing y precision FP32, ejecutado en CPU (compatible con CUDA). No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Las innovaciones declaradas incluyen enrutamiento diferenciable, gating adaptativo con mecanismo de confianza, memoria episodica y semantica con recuperacion entrenable, motor de curiosidad, automodelo con rollback para autocorreccion y monitorizacion de valores con congelacion de plasticidad ante deriva.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Razonamiento de varios pasos mediante iteraciones internas de "pensamiento" (hasta 5 por paso).
- Enrutamiento adaptativo entre agentes internos con mecanismos de confianza.
- Memoria dual (episodica y semantica) con recuperacion entrenable.
- Autocorreccion mediante prediccion de transiciones de estado y deteccion de anomalias.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes externos y orquestacion multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: modo de curiosidad (inyeccion de objetivos novedosos), monitorizacion de valores y gestion de presupuestos de recursos internos.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Investigacion en arquitecturas cognitivas multi-agente: el modelo sirve como banco de pruebas reproducible para estudiar enrutamiento diferenciable y dinamicas de confianza en transformers de escala pequena, con coste computacional bajo (entrenamiento en CPU).
- Experimentacion educativa sobre swarm intelligence aplicada a LLMs: util para cursos y talleres que quieran ilustrar como se acopla un modulo de estado subsimbolico a un decoder transformer.
- Estudio de mecanismos de memoria episodica y semantica: permite evaluar como afecta la recuperacion entrenable a la coherencia en generacion de historias cortas, dado el dominio TinyStories.
- Pruebas de conceptos sobre presupuestos de recursos y gating adaptativo: util para simular restricciones de computo, memoria y energia en la inferencia y medir su impacto en la calidad.
- Analisis de alineacion y monitorizacion de valores: el componente de value monitoring y congelacion de plasticidad puede estudiarse como prototipo de salvaguardas internas, siempre en entorno de laboratorio.
- Generacion de texto creativo simple en ingles para demos y prototipos no criticos, aprovechando el estilo de historias cortas del dataset de entrenamiento.
- Base para fine-tuning experimental: al ser pequeno (52,7 M de parametros) y Apache 2.0, puede adaptarse rapidamente a dominios acotados en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara el modelo SAGI con una lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (52,7 M de parametros, aproximadamente 211 MB de pesos); en FP16 alrededor de 105 MB. El repo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB o superior, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en GPU consumer y en entornos sin GPU; el propio autor entreno en CPU.
- Opciones de despliegue: transformers (AutoModelForCausalLM) es la via documentada; vLLM, llama.cpp, Ollama y TGI no estan documentados para esta arquitectura personalizada y podrian requerir adaptaciones por el modulo de enjambre.
- Latencia y throughput estimados: no disponibles; el autor advierte que las dinamicas de enjambre anaden sobrecarga frente a un transformer estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| SAGI | 52,7 M | 2048 | Apache 2.0 | Transformer + dinamicas de enjambre | Hugging Face (transformers) |
| GPT-2 small | 124 M | 1024 | MIT | Transformer decoder clasico | Hugging Face, ampliamente soportado |
| TinyLlama | 1,1 B | 2048 | Apache 2.0 | Transformer decoder con RoPE y SwiGLU | Hugging Face, vLLM, llama.cpp |
| DistilGPT-2 | 82 M | 1024 | Apache 2.0 | Transformer destilado | Hugging Face |

La comparacion con estos modelos es aproximada: SAGI es mucho mas pequeno que TinyLlama y no dispone de benchmarks publicados, por lo que no puede establecerse una comparacion de rendimiento cuantitativa. Su interes es arquitectonico, no de calidad de generacion.

## Limitaciones y advertencias

- Modelo de investigacion temprana: el autor lo declara experimental y no apto para produccion ni para sistemas criticos de seguridad.
- Entrenado solo en un subconjunto de TinyStories: las salidas tienden a ser simples, repetitivas o incoherentes, y el modelo esta infraentrenado.
- No debe usarse para generar contenido factual: riesgo elevado de alucinacion por falta de datos y de escala.
- Solo soporta ingles; no hay capacidades multilingues.
- Ventana de contexto limitada a 2048 tokens.
- Las dinamicas de enjambre anaden sobrecarga computacional frente a un transformer estandar del mismo tamano.
- No se documentan sesgos especificos, pero al entrenar sobre un corpus infantil en ingles pueden aparecer sesgos de dominio y de estilo.
- Licencia Apache 2.0: permite uso comercial, pero la calidad y la ausencia de garantias hacen desaconsejable cualquier despliegue productivo.
- No hay soporte documentado de tool calling, agentes externos ni cuantizaciones, lo que limita su integracion en pipelines estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SAGI
- Dataset de entrenamiento (TinyStories): no se proporciona enlace directo en la model card
- Paper o blog tecnico: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
