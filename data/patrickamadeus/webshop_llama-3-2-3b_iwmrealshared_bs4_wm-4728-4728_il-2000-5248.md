# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2000.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus`, orientado a la resolucion de tareas de compra online en el entorno WebShop. El modelo forma parte de un experimento de investigacion sobre modelos del mundo ("imagined experience", rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`) y se distribuye como snapshot intermedio: los pesos corresponden al paso 2.000 de una agenda de 5.248 pasos de la segunda etapa de entrenamiento.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only denso, 3.606.752.256 parametros segun los metadatos del Hub), con una longitud de contexto de entrenamiento de 4.096 tokens. El entrenamiento se realizo en dos etapas: primero con 18.911 filas de "world model" (transiciones estado-accion a observacion siguiente) y despues con 15.678 filas expertas del conjunto Early Experience de WebShop. El resultado publicado es un exito del 9,8 % y una puntuacion de 27,6 en 256 episodios de validacion.

Su relevancia es acotada: no es un modelo generalista de proposito multiple, sino un artefacto de investigacion reproducible para estudiar el uso de modelos del mundo en agentes de decision secuencial. La licencia Llama 3.2 y el caracter intermedio del checkpoint condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | No disponibles (heredados del modelo base Llama 3.2, no declarados en la ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa 1 (world model) | 18.911 filas, 4.728 pasos, 1,00 epocas |
| Etapa 2 (expert IL) | 15.678 filas, snapshot en paso 2.000 de 5.248 (0,51 epocas) |
| Batch efectivo | 4 filas por paso |
| Precisión de entrenamiento | bf16, paged AdamW 8-bit |
| Learning rate | 1e-5, cosine con 3 % de warmup por etapa |
| Semilla | 0 |
| Framework | LlamaFactory SFT |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso con 3.606.752.256 parametros. No se introduce ninguna modificacion arquitectonica: es un ajuste fino completo con LlamaFactory SFT, learning rate 1e-5, agenda coseno con 3 % de warmup por etapa, bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento se estructura en dos etapas encadenadas. La primera, etiquetada `WM.4728.4728`, entrena el modelo como modelo del mundo sobre 18.911 filas que mapean pares (estado, accion) a la observacion siguiente; estas filas combinan transiciones expertas con la observacion real siguiente y alternativas generadas por Llama-3.2-3B-Instruct junto con el resultado que devolvio el entorno real. Esta etapa se completa con 1,00 epocas (4.728 de 4.728 pasos). La segunda, `IL.2000.5248`, aplica imitacion sobre 15.678 filas expertas del conjunto Early Experience de WebShop (`osunlp/early-experience`, `webshop/expert_sft.jsonl`); el snapshot publicado corresponde al paso 2.000 de una agenda de 5.248 pasos (0,51 epocas), por lo que el modelo no ha terminado esta fase.

La innovacion metodologica no reside en el modelo sino en el procedimiento: usar un modelo del mundo para generar experiencia imaginada y combinarla con datos expertos en un esquema de aprendizaje por imitacion. El estado del optimizador no se publica; solo se comparten los pesos y, en la carpeta `resume/`, la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git.

## Capacidades

- Generacion de texto autoregresiva en el dominio de interacciones de compra online (WebShop).
- Prediccion de la siguiente observacion a partir de un estado y una accion (modelo del mundo), gracias a la primera etapa de entrenamiento.
- Ejecucion de politicas de agente de corto horizonte: la evaluacion se realiza con 15 pasos por episodio.
- Seguimiento de instrucciones basicas heredado de Llama-3.2-3B-Instruct.
- Razonamiento multi-paso limitado al formato de acciones del entorno WebShop.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion reproducible en agentes de decision secuencial: el checkpoint permite replicar el experimento de "imagined experience" descrito en el repositorio del autor, comparando el brazo IWMrealshared con otras variantes del ablation.
- Estudio de modelos del mundo para entornos de comercio electronico: la primera etapa del entrenamiento habilita evaluar la calidad de las transiciones (estado, accion) a observacion siguiente frente a transiciones reales del entorno.
- Linea base para imitacion en WebShop: con 9,8 % de exito y 27,6 de puntuacion en 256 episodios, sirve como referencia intermedia para medir el efecto de completar la agenda de 5.248 pasos.
- Analisis de checkpoints intermedios: al ser un snapshot en el paso 2.000 de 5.248, permite estudiar curvas de aprendizaje y el efecto de la proporcion de datos de world model frente a datos expertos.
- Prototipado de agentes de compra en entornos simulados: util para validar pipelines de evaluacion con verl-agent (semillas 1000+, 1.000 productos, objetivos sinteticos, temperatura 0,4) antes de invertir en modelos mayores.
- Docencia y experimentacion academica: el repositorio incluye configuracion, hashes y commits, lo que facilita la reproduccion en cursos o talleres sobre aprendizaje por refuerzo e imitacion.
- Generacion de datos sinteticos de transiciones: el modelo puede proponer acciones alternativas cuyo resultado se contrasta con el entorno real, tal como se hizo durante la etapa WM.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a la evaluacion en WebShop descrita en la model card:

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| WebShop | Tasa de exito (%) | 9,8 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop | Puntuacion media | 27,6 | Mismas condiciones |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 a 5 GB; en 4 bits, alrededor de 2,5 a 3,5 GB (cuantizaciones derivadas no publicadas, estimaciones a partir del tamano de pesos).
- GPU recomendadas para entrenamiento o ajuste fino: A100 40/80 GB, H100, o GPUs consumer de 24 GB como RTX 3090/4090 con tecnicas de ahorro de memoria (el entrenamiento original uso bf16, AdamW 8-bit paginado y contexto de 4.096).
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090, y en GPUs de 8 a 12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; no se documentan recetas especificas en la ficha.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMrealshared (este) | 3,61 B | 4.096 (entrenamiento) | 9,8 % exito / 27,6 puntuacion | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,61 B | 128.000 (modelo base) | No disponible | llama3.2 | Hugging Face, publico |
| Alternativas especificas para WebShop | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con otros checkpoints del mismo ablation (por ejemplo, brazos sin world model) no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es el ajuste fino en dos etapas y la reduccion de la ventana de contexto efectiva a 4.096 tokens durante el entrenamiento.

## Limitaciones y advertencias

- Es un checkpoint intermedio: la segunda etapa se detuvo en el paso 2.000 de 5.248 (0,51 epocas), por lo que el rendimiento no representa el resultado final de la agenda.
- Dominio muy restringido: el modelo esta especializado en WebShop y no se han evaluado capacidades generales de lenguaje, codigo o matematicas.
- El estado del optimizador no se publica; solo los pesos y la configuracion en `resume/`, lo que limita la reanudacion exacta del entrenamiento.
- Riesgo de alucinacion en observaciones del modelo del mundo: las transiciones generadas pueden no reflejar el comportamiento real del entorno, algo que el propio diseno del experimento intenta mitigar contrastando con el entorno.
- Sesgos: no se documentan analisis de sesgo; al heredar el modelo base Llama 3.2, arrastra los sesgos de sus datos de preentrenamiento.
- Idiomas: no se declaran idiomas soportados; el entrenamiento se realizo sobre datos en ingles del entorno WebShop.
- Licencia Llama 3.2: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); es necesario revisar los terminos antes de cualquier despliegue en produccion.
- Trazabilidad: el modelo depende de un repositorio externo (`github.com/patrickamadeus/imagined-experience`) y de la rama `repro/srreal`; la reproducibilidad depende de que esos artefactos sigan disponibles.
- Popularidad muy baja (28 descargas, 0 likes) y ausencia de pipeline declarado en el Hub: no hay garantia de mantenimiento ni soporte.
- La evaluacion se limita a 256 episodios con objetivos sinteticos y 15 pasos, lo que deja fuera horizontes mas largos y distribuciones de productos distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Conjunto de datos Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Documentacion de la convencion de nombres: `HF_UPLOAD.md` en el repositorio del experimento
- Detalles de diseno y decisiones: `report/DESIGN.md` (Amendment 2026-11-30) y `report/DECISIONS.md` (D-107, D-108) en el repositorio del experimento
