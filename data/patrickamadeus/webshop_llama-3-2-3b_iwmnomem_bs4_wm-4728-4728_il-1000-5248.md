# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1000.5248` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus, orientado a la resolucion de tareas de compra online en el entorno WebShop. El modelo combina dos etapas de entrenamiento supervisado: primero se entrena como "world model" (predecir la siguiente observacion a partir de estado y accion) y despues sobre trayectorias expertas del conjunto de datos Early Experience de WebShop.

Se trata de un checkpoint intermedio: los pesos corresponden al paso 1.000 de un calendario de 5.248 pasos en la segunda etapa (0,26 epocas sobre 15.678 filas expertas). El autor reporta un 23,4 % de exito y una puntuacion de 63,5 en 256 episodios de validacion de WebShop. Es relevante como ejemplo reproducible de la linea de trabajo "imagined experience" del autor, que estudia si el entrenamiento con transiciones simuladas mejora el comportamiento de agentes en entornos interactivos con memoria restringida.

El modelo tiene 3.606.752.256 parametros, un tamaño de repositorio de 7,2 GB en safetensors y hereda la licencia Llama 3.2 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (hereda los del modelo base, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, una arquitectura transformer decoder-only de 3.606.752.256 parametros. El entrenamiento se realizo con LlamaFactory SFT, con tasa de aprendizaje 1e-5, calendario coseno con un 3 % de warmup por etapa, precision bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 0.

El proceso consta de dos etapas secuenciales. La primera, etiquetada como `WM.4728.4728`, entrena al modelo como world model sobre 18.911 filas de pares (estado, accion) -> siguiente observacion, combinando transiciones expertas con alternativas generadas por el propio Llama-3.2-3B-Instruct sin memoria; esta etapa se completa en 4.728 pasos (1,00 epoca). La segunda, `IL.1000.5248`, parte de los pesos anteriores y entrena sobre 15.678 filas expertas del archivo `webshop/expert_sft.jsonl` de `osunlp/early-experience`; el checkpoint publicado es una instantanea en el paso 1.000 de los 5.248 programados (0,26 epocas). El estado del optimizador no se publica, solo los pesos y la configuracion en `resume/`.

## Capacidades

- Generacion de texto y razonamiento en el dominio de compras online (WebShop).
- Planificacion de acciones multi-paso para agentes: el modelo fue entrenado para producir acciones a partir de observaciones del simulador.
- Modelado de transiciones: la primera etapa lo entrena para predecir la siguiente observacion dado un estado y una accion, lo que puede reutilizarse como world model.
- Hereda las capacidades generales de instruccion de Llama-3.2-3B-Instruct (generacion, codigo basico, razonamiento), aunque el ajuste fino no esta orientado a preservarlas de forma explicita.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no declaradas en la model card).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Agente de compra en simulador WebShop: el modelo recibe observaciones textuales del entorno y emite acciones; es el escenario para el que fue entrenado y donde el autor reporta 23,4 % de exito y 63,5 de puntuacion en 256 episodios.
- Investigacion en aprendizaje de agentes con experiencia imaginada: sirve como baseline reproducible de la linea "imagined experience", ya que la configuracion completa (`resume/`) y el codigo estan publicados.
- World model para planificacion: la primera etapa permite predecir la siguiente observacion a partir de un estado y una accion, util en busqueda de arbol o simulacion de trayectorias.
- Generacion de trayectorias sinteticas para aumento de datos: el modelo puede proponer alternativas de transiciones que se filtran y reutilizan en entrenamientos posteriores, como se hizo en la propia etapa WM.
- Evaluacion de tecnicas de memoria en agentes: el brazo `IWMnomem` forma parte de una ablacion sobre memoria, por lo que el checkpoint es adecuado para comparar variantes con y sin memoria.
- Prototipado de asistentes de compra en entornos controlados: con 3,6 B de parametros y contexto de 4.096 tokens, puede ejecutarse en una sola GPU consumer para experimentos de bajo coste.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, 15 pasos, temperatura 0,4, semillas 1000+, 1.000 productos, objetivos sinteticos) | Tasa de exito | 23,4 % |
| WebShop (mismas condiciones) | Puntuacion | 63,5 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,6 B de parametros en bf16 se situa en torno a 7,2 GB de pesos mas overhead de activaciones y cache KV, y con cuantizacion de 4 bits en torno a 2-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer con 8-12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) en cuantizacion baja, y en A100/H100 sin problemas.
- Cabe en GPU consumer: si, en funcion de la cuantizacion elegida.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al ser un modelo Llama 3.2 en safetensors, es compatible con el ecosistema habitual (vLLM, TGI, llama.cpp, Ollama) previa conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1000.5248 | 3,606 B | 4.096 tokens | 23,4 % exito / 63,5 puntuacion | llama3.2 | Hugging Face (29 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,606 B | no disponible en esta ficha | no disponible | llama3.2 | Hugging Face |
| Agentes WebShop de la literatura (p. ej. baselines de osunlp/early-experience) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 5.248 en la segunda etapa, por lo que el rendimiento puede no reflejar el modelo final del calendario.
- Dominio muy restringido: el ajuste fino esta orientado a WebShop; fuera de ese entorno las capacidades de instruccion pueden haberse degradado respecto al modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad fuera del simulador; en tareas abiertas el modelo puede generar acciones u observaciones inconsistentes.
- Idiomas: no se declaran idiomas soportados; se asume el comportamiento del modelo base, sin garantia.
- Licencia Llama 3.2: impone restricciones de uso comercial y requiere aceptar los terminos de Meta; conviene revisar la licencia antes de cualquier despliegue en produccion.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Reproducibilidad: el estado del optimizador no se publica, solo los pesos y la configuracion en `resume/`, lo que limita la reanudacion exacta del entrenamiento.
- Advertencia de uso: el modelo fue entrenado con transiciones generadas por otro modelo (MEMOSIM_MEMORY=none); esos datos sinteticos pueden introducir sesgos o artefactos en el comportamiento del agente.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de datos Early Experience: https://huggingface.co/datasets/osunlp/early-experience
