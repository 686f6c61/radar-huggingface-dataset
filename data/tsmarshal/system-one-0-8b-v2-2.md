# tsmarshal/System-One-0.8B-v2.2

## Resumen

System One 0.8B v2.2 es un modelo pequeno especializado en toma de decisiones dentro de bucles de agente (agent loop): seleccion de herramientas, enrutamiento de intenciones, puntuacion de candidatos y salida de confianza calibrada. Lo desarrolla el autor independiente tsmarshal y se construye como un fine-tuning del modelo base Qwen3.5-0.8B-Base, del que hereda la licencia. No es un modelo generativo de proposito general, sino un componente de infraestructura para orquestar agentes: recibe un estado, un conjunto de opciones y una instruccion, y devuelve el indice de la opcion seleccionada junto con las probabilidades de cada candidata.

La innovacion principal es su arquitectura de "branch/fork": solo ejecuta las primeras 16 de las 24 capas del transformer base y anade una cabeza de decision (MLP) que lee el estado oculto de la capa 16 y puntua cada opcion mediante un softmax dentro del grupo. Esto permite soportar de forma nativa hasta 255 candidatos compartiendo el prefijo de estado y bifurcando solo el sufijo de cada opcion, lo que reduce el coste computacional frente a evaluar cada candidato de forma independiente.

El modelo es relevante para quienes construyen sistemas de agentes que necesitan un enrutador rapido y bien calibrado en lugar de recurrir a un LLM grande para cada decision de seleccion. Su calibracion (ECE de 0.027 en su suite interna) y su latencia mediana de unos 54 ms en una L40S lo situan como un componente ligero para capas de decision de alta frecuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B-Base truncado a 16/24 capas) + cabeza de decision MLP sobre estado oculto de capa 16 |
| Parametros totales | No disponible (derivado de un base de 0.8B; solo se publican las capas 1-16 mas la cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card esta en chino; el modelo base Qwen es multilingue, pero no se declara) |
| Licencia | qwen3.5-base-license (derivada del base; el codigo acompanante es Apache-2.0) |
| Formato de pesos | Diferencias en PyTorch: `backbone_ft.pt` + `head.pt` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base y solo ejecuta las primeras 16 capas del transformer (read_layer=16). Sobre el estado oculto de esa capa 16 se aplica una cabeza MLP que puntua cada opcion candidata y normaliza con softmax dentro del grupo de opciones. La separacion entre "branch" (entrenamiento) y "fork" (inferencia) es matematicamente equivalente y permite compartir el prefijo de estado entre todas las opciones, bifurcando solo el sufijo de cada candidata; esto habilita de forma nativa hasta 255 candidatos por peticion.

El entrenamiento combina entropia cruzada (CE) con una perdida de calibracion Brier ponderada a 0.3. Se uso un limite dinamico de opciones k~U[32,128] y un corpus de 1,29 millones de decisiones (LemonDecider completo mas un refuerzo dirigido del conjunto DI-train), durante 1 epoca en 8 GPUs L40S. Los pesos publicados son una mezcla 0.3 x base + 0.7 x punto final de entrenamiento (base_blend_0.3), una receta de fusion elegida por pre-registro entre tres entrenamientos independientes. Los pesos son diferencias respecto al base, no un modelo autonomo: requieren el Qwen3.5-0.8B-Base y el codigo de inferencia del repositorio del autor.

## Capacidades

- Seleccion de herramientas (tool selection) entre conjuntos de candidatos de hasta 255 opciones.
- Enrutamiento de intenciones (intent routing) para clasificar peticiones en categorias predefinidas.
- Puntuacion de candidatos con probabilidades por opcion (softmax de grupo).
- Salida de confianza calibrada (ECE bajo) apta para umbrales y politicas de escalado.
- Toma de decisiones dentro de bucles de agente (agent loop) de multiples pasos.
- Respuesta estructurada via API HTTP (`POST /v1/systemone`) con `selected` y `probabilities`.
- No soporta generacion de texto libre, codigo, matematicas ni vision: es un modelo de decision, no generativo.

## Casos de uso

- Enrutamiento de intenciones en atencion al cliente: dado un mensaje de usuario y un catalogo de intenciones, el modelo devuelve la intencion mas probable con probabilidades, permitiendo derivar a un agente humano cuando la confianza cae por debajo de un umbral gracias a su calibracion.
- Seleccion de herramientas en agentes LLM: en un pipeline donde un modelo grande planifica, este 0.8B elige que herramienta invocar en cada paso, reduciendo coste y latencia frente a usar el modelo grande para cada decision.
- Enrutamiento de consultas en sistemas RAG: decidir si una pregunta debe resolverse con busqueda vectorial, con una API externa o con respuesta directa, usando las probabilidades como senal de incertidumbre.
- Clasificacion de tickets en soporte tecnico: mapear tickets a colas o categorias (equivalente a BANKING77 o CLINC150) con salida calibrada para gestionar casos ambiguos.
- Moderacion y triaje de contenido: puntuar opciones de accion (permitir, revisar, bloquear) con confianza explicita para priorizar la revision humana.
- Orquestacion de agentes multi-paso: como capa de decision de bajo nivel en un bucle que comparte prefijo de estado y evalua muchas opciones por paso, aprovechando el soporte nativo de hasta 255 candidatos y la latencia de ~54 ms.
- Despliegue en produccion de alta frecuencia: al ejecutar solo 16/24 capas y una cabeza MLP, es adecuado para servicios que necesitan muchas decisiones por segundo con coste contenido.

## Benchmarks y rendimiento

| Metrica | System One 0.8B v2.2 | Referencia |
|---|---|---|
| Decision Index 0.3 (indice publico) | 21.27 (raw 40.09) | Local, no oficial |
| JPT-0.8B | No disponible | 19.37 (DI 0.2) |
| Sieve-0.8B | No disponible | 32.26 (DI 0.2) |
| Precision en dominio (acc) | 0.7204 | Suite propia |
| NLL en dominio | 0.7339 | Suite propia |
| ECE en dominio | 0.027 | Suite propia |
| Latencia mediana | ~54 ms | L40S |

Desglose por benchmark (DI 0.3): BPoMP 92.3, CLINC150+OOS 81.6, BANKING77 81.1, RouterBench 78.8, VAST 71.3, FinEntity 57.4. El autor advierte que las puntuaciones DI se basan en una suite reconstruida localmente (mismo numero de filas que el manifest oficial, pero con diferencias de serializacion; byte_identical=false) y no constituyen un resultado oficial de ranking.

## Requisitos de hardware

- El modelo completo requiere cargar el Qwen3.5-0.8B-Base y aplicar los pesos diferenciales; el coste de VRAM es el del base de 0.8B mas la cabeza MLP.
- VRAM estimada: no disponible de forma oficial; por el tamano del base (0.8B), en FP16 rondaria los 2 GB y en cuantizacion de 4 bits por debajo de 1 GB, aunque no se publican recetas de cuantizacion.
- GPU recomendadas: el autor reporta latencias en L40S; el tamano permite GPUs consumer (RTX 4090, 3090, 4080) con holgura, aunque no se publican mediciones.
- Cabe en GPU consumer: si, por el tamano del base, aunque no hay cifras oficiales.
- Opciones de despliegue: servidor propio del autor (`src/systemone_server.py`) con endpoint `/v1/systemone`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (los pesos son `.pt` diferenciales, no safetensors/GGUF).
- Latencia: mediana de ~54 ms en L40S; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System One 0.8B v2.2 | Base 0.8B (16/24 capas) | No disponible | DI 0.3: 21.27; ECE 0.027 | qwen3.5-base-license | Pesos diferenciales en HF |
| JPT-0.8B | 0.8B | No disponible | DI 0.2: 19.37 | No disponible | No disponible |
| Sieve-0.8B | 0.8B | No disponible | DI 0.2: 32.26 | No disponible | No disponible |

La comparacion con JPT-0.8B y Sieve-0.8B procede de la propia model card y usa una metrica (DI 0.2) distinta de la del modelo (DI 0.3), por lo que no es directamente equiparable. No se dispone de otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- No es un modelo generativo: solo selecciona entre opciones dadas; no produce texto libre, codigo ni razonamiento abierto.
- Los pesos son diferencias respecto al base y requieren el Qwen3.5-0.8B-Base y el codigo de inferencia; no son un paquete autonomo.
- Las puntuaciones DI provienen de una suite reconstruida localmente y no de un ranking oficial; el autor lo advierte explicitamente.
- Los benchmarks publicados son en gran parte de autoevaluacion (suite propia, DI local), sin validacion externa independiente.
- No se declaran idiomas soportados ni sesgos conocidos; al derivar de Qwen3.5, puede heredar sesgos del base.
- No se documenta el riesgo de alucinacion en el sentido generativo (no genera texto), pero la seleccion puede ser erronea con opciones fuera de distribucion.
- Licencia derivada del base Qwen3.5; el uso comercial queda sujeto a los terminos de qwen3.5-base-license, que no se detallan en la model card.
- Sin cuantizaciones publicadas ni soporte documentado para runtimes estandar (vLLM, llama.cpp, Ollama), lo que limita su integracion en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tsmarshal/System-One-0.8B-v2.2
- Codigo y reporte tecnico: https://github.com/tunsuy/system-one
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Documentacion de resultados (referenciada en la model card): docs/results.md dentro del repositorio de GitHub
