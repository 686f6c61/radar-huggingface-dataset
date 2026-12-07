# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.3920.3920

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.3920.3920 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct desarrollado por el usuario patrickamadeus, orientado a la resolucion de tareas de compra online en el entorno WebShop mediante aprendizaje por imitacion (imitation learning). El modelo aprende a mapear estados del entorno (observaciones de la pagina de compra) a acciones concretas (busquedas, clics, seleccion de producto) a partir de trayectorias de un experto liberadas con el benchmark WebShop. No es un modelo de proposito general, sino un artefacto de investigacion para evaluar agentes de decision secuencial.

Se trata de un transformer denso de 3.212.749.824 parametros (3,2 mil millones) con la arquitectura y el tokenizador de Llama 3.2, heredados del modelo base. El entrenamiento se realizo con LlamaFactory en modo SFT de ajuste completo, con una sola etapa de imitation learning de 3.920 pasos sobre 15.678 filas de experto (una epoca completa), learning rate 1e-5, precision bf16 y longitud maxima de 4.096 tokens. El repositorio ocupa 12,9 GB en safetensors.

Su relevancia es acotada y experimental: sirve como punto de partida reproducible para comparar metodos de aprendizaje por imitacion frente a modelado implicito del mundo o autorreflexion en WebShop, y como referencia de como se comporta un modelo de 3B ajustado con muy pocos datos cuando se evalua fuera de la distribucion de entrenamiento. La tasa de exito reportada es modesta (36,6 % en objetivos estandar, 28,0 % en el conjunto limpio), lo que lo situa lejos de los resultados del articulo original con metodos mas elaborados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino completo del modelo instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento (heredada y usada como max length); contexto nativo de Llama 3.2 3B: no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible en el repositorio (solo pesos safetensors en bf16/fp32); al derivar de Llama 3.2 admite cuantizacion a 8 y 4 bits con herramientas estandar, no verificada por el autor |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 es multilingue, pero el ajuste se limita a instrucciones en ingles del entorno WebShop) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de entrenamiento | SFT con LlamaFactory, imitation learning sobre filas experto |
| Descargas / likes | 56 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only denso con normalizacion RMSNorm, activaciones SwiGLU, RoPE y atencion causal estandar. El ajuste es completo (todos los pesos se actualizan), no LoRA ni adaptadores. El entrenamiento se ejecuto con LlamaFactory en modo SFT, learning rate 1e-5, scheduler coseno con 3 % de warmup, bf16, AdamW paginado de 8 bits, seed 0 y longitud maxima de 4.096 tokens. El lote efectivo fue de 4 filas por paso de optimizacion.

Los datos son las filas de experto liberadas con el benchmark WebShop: 15.678 pares (estado, accion) que el modelo aprende a reproducir por imitacion supervisada. La etapa unica `IL.3920.3920` equivale a 3.920 pasos de optimizacion, es decir, 1,00 epoca completa sobre ese conjunto. No se documenta RLHF, DPO ni ninguna etapa posterior de alineamiento o refinamiento; tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La nomenclatura del nombre del modelo codifica el benchmark (webshop), el modelo base, el brazo de entrenamiento (IL, imitation learning), el tamano de lote (bs4) y el bloque de etapa con paso alcanzado y pasos programados.

## Capacidades

- Decision secuencial en el entorno WebShop: dado un estado textual de la tienda online, genera la siguiente accion (buscar, hacer clic en un resultado, seleccionar opciones de producto o comprar).
- Aprendizaje por imitacion de politicas expertas: reproduce el estilo de accion de las trayectorias de experto liberadas.
- Generacion de texto autoregresiva heredada del modelo instruct, aunque el ajuste la especializa hacia el formato de acciones de WebShop.
- Soporte de tool calling / function calling: no documentado ni evaluado en este ajuste.
- Soporte de agentes y razonamiento multi-paso: si, en el sentido acotado de ejecutar hasta 15 pasos de interaccion en WebShop durante la evaluacion.
- Capacidades multilingues: no evaluadas; el entrenamiento usa instrucciones en ingles del benchmark.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es solo texto.

## Casos de uso

- Investigacion en aprendizaje por imitacion para agentes: usar el modelo como linea base IL reproducible en WebShop y comparar contra variantes de modelado implicito del mundo o autorreflexion, ya que el autor publica la receta exacta (pasos, lr, lote, epocas).
- Evaluacion de generalizacion fuera de distribucion: el conjunto limpio de 500 objetivos sin tarea de entrenamiento liberada permite medir la caida de rendimiento (36,6 % a 28,0 %) y estudiar sobreajuste a las trayectorias de experto.
- Prototipado de agentes de compra conversacionales: el modelo puede integrarse en un bucle de entorno simulado para generar acciones de navegacion y seleccion de producto antes de trasladar la politica a un entorno real o a un modelo mayor.
- Generacion de datos sinteticos de interaccion: ejecutar la politica para producir trayectorias adicionales que luego se filtren por exito y se usen en entrenamiento por refuerzo o destilacion.
- Estudio de sensibilidad a hiperparametros: al ser un ajuste de una sola etapa con 3.920 pasos, sirve para analizar como afectan el lote (bs4) y el numero de epocas a la tasa de exito en tareas de decision.
- Docencia y reproduccion de experimentos: el bajo coste de un modelo de 3B y un dataset de 15.678 filas lo hace adecuado para practicas de ajuste fino completo en una sola GPU, con resultados medibles en WebShop.

## Benchmarks y rendimiento

Los unicos resultados publicados por el autor son la tasa de exito en WebShop, con temperatura 0,4 y un maximo de 15 pasos, con intervalo de confianza al 95 %:

| Conjunto de evaluacion | Tasa de exito (%) | IC 95 % |
|---|---|---|
| Objetivos estandar 0-499 | 36,6 | 32,4-40,8 |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 28,0 | 24,2-32,0 |

Referencia del articulo original (Early Experience, tabla 1, Llama-3.2-3B en WebShop): imitation 41,8; implicit world modeling 60,2; self-reflection 52,7.

| Metodo (Llama-3.2-3B, WebShop) | Tasa de exito (%) |
|---|---|
| Imitation learning (referencia del paper) | 41,8 |
| Implicit world modeling (referencia del paper) | 60,2 |
| Self-reflection (referencia del paper) | 52,7 |
| Este ajuste, objetivos estandar | 36,6 |
| Este ajuste, conjunto limpio | 28,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5-7 GB solo para pesos, mas cache KV y overhead; en la practica unos 8-10 GB para secuencias de hasta 4.096 tokens.
- Cuantizacion a 8 bits: aproximadamente 3,5-4 GB de pesos; a 4 bits: aproximadamente 2-2,5 GB, con perdida de calidad no evaluada por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion por lotes a gran escala; RTX 4090, RTX 3090, RTX 4080 y A10G suficientes para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores en bf16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: transformers con accelerate, vLLM y TGI para servir con batching; llama.cpp y Ollama requieren conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones del autor. Para un modelo de 3B en una RTX 4090 en bf16 cabe esperar decenas de tokens por segundo, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebShop (exito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (webshop_Llama-3.2-3B_IL) | 3,2 B | 4.096 (entrenamiento) | 36,6 % estandar / 28,0 % limpio | llama3.2 | Hugging Face, 56 descargas |
| Llama-3.2-3B-Instruct (base) | 3,2 B | contexto nativo de Llama 3.2 | no evaluado en WebShop sin ajuste | llama3.2 | Hugging Face, ampliamente disponible |
| Variantes IL del paper Early Experience (Llama-3.2-3B) | 3,2 B | no disponible | 41,8 % (imitation) | llama3.2 | pesos no publicados en la informacion disponible |
| Variantes con implicit world modeling (Llama-3.2-3B) | 3,2 B | no disponible | 60,2 % | llama3.2 | pesos no publicados en la informacion disponible |

La comparacion directa con otros ajustes WebShop de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento por debajo de la referencia de imitation learning del paper (36,6 % frente a 41,8 %), lo que sugiere diferencias en datos, hiperparametros o protocolo de evaluacion no documentadas.
- Caida notable en el conjunto limpio (28,0 %), indicativa de sobreajuste a las tareas de entrenamiento liberadas y de generalizacion limitada a objetivos nuevos.
- Especializacion estrecha: el modelo esta ajustado para el formato de acciones de WebShop; su uso como asistente general degrada las capacidades instruct originales.
- Riesgo de alucinacion en la generacion de acciones invalidas o productos inexistentes dentro del entorno, no cuantificado por el autor.
- Entrenamiento en una sola etapa de imitation learning sin RLHF ni DPO; no hay garantias de alineamiento ni de seguridad en produccion.
- Idiomas: no se documenta evaluacion multilingue; el ajuste usa instrucciones en ingles.
- Licencia llama3.2: uso comercial permitido bajo la Llama 3.2 Community License, con obligaciones de atribucion ("Built with Llama") y restricciones de la licencia de Meta; revisar los terminos antes de desplegar.
- Repositorio con 56 descargas y 0 likes: sin validacion independiente de la comunidad; tratar los resultados como preliminares.
- No incluye pesos en GGUF ni scripts de evaluacion; la reproducibilidad depende de reconstruir el pipeline de LlamaFactory y el entorno WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.3920.3920
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Benchmark WebShop (repositorio original): https://github.com/princeton-nlp/WebShop
- Articulo Early Experience (referenciado en la model card): no disponible el enlace directo en la informacion proporcionada
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
