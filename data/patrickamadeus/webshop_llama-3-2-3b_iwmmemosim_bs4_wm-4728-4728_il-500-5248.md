# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.500.5248` es un ajuste fino completo del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en el marco de su proyecto de investigacion `imagined-experience`. El modelo esta especializado en la tarea de compra online simulada del entorno WebShop, y se ha entrenado en dos etapas: una primera fase de modelado del mundo (world model) sobre 18.911 transiciones `(estado, accion) -> siguiente observacion`, y una segunda fase de imitacion de comportamiento experto (IL) sobre 15.678 trayectorias expertas del conjunto de datos Early Experience de WebShop.

La relevancia de esta publicacion es metodologica: forma parte de un estudio de ablacion sobre agentes que combinan un modelo del mundo con politicas de imitacion, y la nomenclatura del repositorio codifica de forma explicita el brazo experimental (`IWMmemosim`), el tamano de batch (`bs4`), las etapas de entrenamiento y los pasos de checkpoint (`WM.4728.4728` completada, `IL.500.5248` en curso). El checkpoint publicado corresponde al paso 500 de un calendario de 5.248 actualizaciones en la fase de imitacion, por lo que es un snapshot intermedio y no el modelo final.

Arquitectonicamente es un transformer decoder-only de 3.606.752.256 parametros, con contexto de entrenamiento de 4.096 tokens, derivado directamente de Llama-3.2-3B-Instruct. No se trata de un modelo de proposito general, sino de un artefacto experimental de investigacion sobre agentes de decision secuencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima durante el entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors en bf16) |
| Idiomas soportados | no disponible en la model card (heredados de Llama-3.2-3B-Instruct) |
| Licencia | Llama 3.2 Community License (`llama3.2`) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se ajusta por completo (full fine-tune) mediante LlamaFactory SFT con `lr 1e-5`, calendario coseno con un 3 % de warmup por etapa, precision `bf16`, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 0. No se introduce ninguna modificacion arquitectonica respecto al modelo base; el cambio es exclusivamente de pesos.

El entrenamiento se organiza en dos etapas secuenciales. La primera, etiquetada `WM.4728.4728`, entrena al modelo como world model sobre 18.911 filas de transicion `(estado, accion) -> siguiente observacion`, combinando transiciones expertas con la observacion real siguiente y alternativas generadas por Llama-3.2-3B-Instruct con MemoSim r2 (descrito en la model card como Qwen3.8-27B-FP8 con memoria completa). Esta etapa se completa en 4.728 actualizaciones, equivalentes a 1,00 epoca sobre las 18.911 filas. La segunda etapa, `IL.500.5248`, inicializa desde la anterior y entrena sobre 15.678 filas expertas publicadas en `osunlp/early-experience` (`webshop/expert_sft.jsonl`), con un calendario de 5.248 pasos; el checkpoint publicado corresponde al paso 500 (0,13 epocas), por lo que la fase de imitacion esta incompleta. El batch efectivo es de 4 filas por actualizacion del optimizador, lo que explica el elevado numero de pasos para un volumen de datos relativamente pequeno.

## Capacidades

- Generacion de texto autoregresiva en el dominio de WebShop: el modelo produce acciones de compra (busqueda, seleccion de producto, opciones) condicionadas por el historial de observaciones.
- Modelado del mundo: tras la primera etapa, esta entrenado para predecir la siguiente observacion dado un estado y una accion, habilidad que puede aprovecharse para planificacion o simulacion interna.
- Razonamiento de multiples pasos orientado a agentes: la evaluacion reportada utiliza 15 pasos por episodio, lo que implica mantener coherencia de objetivo a lo largo de una traza de interaccion.
- Capacidades heredadas de Llama-3.2-3B-Instruct: generacion de texto general, codigo y matematicas basicas, aunque el ajuste fino puede degradar estas habilidades fuera de dominio.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card; el modelo base si lo soporta, pero el ajuste no documenta su preservacion.
- Capacidades multilingues: no disponibles en la model card; el modelo base soporta varios idiomas, pero el ajuste se ha realizado sobre datos en ingles de WebShop.
- Modo de razonamiento extendido (thinking), vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes de compra simulada: el caso de uso principal es reproducir y extender los experimentos del proyecto `imagined-experience`, evaluando politicas de imitacion inicializadas con un world model en el entorno WebShop.
- Ablacion de world models en agentes: el nombre del repositorio codifica el brazo experimental (`IWMmemosim`), por lo que el modelo sirve como punto de comparacion frente a otras variantes del mismo estudio.
- Planificacion con modelo del mundo interno: la etapa `WM` permite generar rollouts sinteticos de observaciones para evaluar acciones candidatas antes de ejecutarlas, util en entornos con interacciones costosas.
- Generacion de datos sinteticos de transiciones: el modelo puede proponer observaciones alternativas para aumentar el conjunto de entrenamiento de otros agentes, tal como se hizo durante la primera etapa con MemoSim r2.
- Evaluacion de checkpoints intermedios: al publicarse el paso 500 de 5.248, es util para estudiar la dinamica de aprendizaje de la fase de imitacion (curvas de exito y score frente a pasos).
- Prototipado de agentes de atencion al cliente o e-commerce en entornos controlados: con las cautelas de licencia y de dominio, puede servir como base para experimentos de dialogo transaccional de varios turnos con contexto de hasta 4.096 tokens.
- Analisis de transferencia de habilidades: comparar el rendimiento en tareas generales antes y despues del ajuste permite medir el olvido catastrofico inducido por el SFT en un modelo de 3B.

## Benchmarks y rendimiento

La model card reporta una unica evaluacion en WebShop: 256 episodios muestreados segun la validacion de `verl-agent` (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos por episodio y temperatura 0,4.

| Metrica | Valor | Condiciones |
|---|---|---|
| Exito (success) | 19,5 | 256 episodios, 15 pasos, temp. 0,4 |
| Score | 36,4 | 256 episodios, 15 pasos, temp. 0,4 |
| Checkpoint evaluado | paso 500 de 5.248 | fase IL, inicializada desde WM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos, mas overhead; en 4 bits, aproximadamente 2 GB de pesos.
- GPU recomendadas para bf16: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia comoda.
- Compatibilidad con GPU de consumo: si, cabe en RTX 3090, RTX 4090, RTX 4080 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `device_map`; el formato publicado es safetensors, por lo que para llama.cpp u Ollama seria necesario convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3,61 B | 4.096 | success 19,5 / score 36,4 | Llama 3.2 | Hugging Face (30 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 | no disponible | Llama 3.2 | Hugging Face (oficial) |
| Otros agentes WebShop del proyecto imagined-experience | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con el modelo base o con otras variantes del mismo estudio no esta disponible en la informacion proporcionada. Cabe senalar que el contexto de 4.096 tokens del ajuste es inferior al contexto nativo de 128.000 tokens de Llama-3.2-3B-Instruct, lo que limita el uso en tareas de contexto largo.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 5.248 en la fase de imitacion (0,13 epocas), por lo que el rendimiento final del modelo sera previsiblemente distinto y no debe tratarse como version definitiva.
- Dominio muy restringido: el ajuste se ha realizado exclusivamente sobre datos de WebShop en ingles; fuera de ese dominio el comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir observaciones o acciones inexistentes en el entorno, especialmente al usarse como world model.
- Perdida de contexto: el entrenamiento con longitud maxima de 4.096 tokens puede reducir la ventana efectiva respecto a los 128.000 tokens del modelo base, aunque no se documenta si se ha modificado la configuracion de RoPE.
- Sesgos: no se documenta ningun analisis de sesgos; se heredan los del modelo base y los del conjunto de datos WebShop.
- Licencia: Llama 3.2 Community License, con las restricciones habituales de la familia Llama (incluida la politica de uso aceptable y la clausula de atribucion); el uso comercial esta permitido bajo esas condiciones, pero conviene revisar los terminos antes de desplegar.
- Reproducibilidad: la model card indica que el estado del optimizador no se publica y que la configuracion exacta, los hashes del dataset y el commit estan en `resume/`; sin ese directorio no es posible reanudar el entrenamiento.
- Sin datos de cuantizacion ni de idiomas: no se han publicado variantes GGUF ni evaluaciones multilingues.
- Uso en produccion: no se recomienda su despliegue en produccion sin evaluacion adicional, dado su caracter experimental y el reducido numero de descargas (30) y likes (0).

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Referencia al evaluador: `verl-agent` (mencionado en la model card, sin enlace directo)
