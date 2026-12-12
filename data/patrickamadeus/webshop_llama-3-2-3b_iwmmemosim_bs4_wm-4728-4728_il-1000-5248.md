# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.1000.5248

## Resumen

webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.1000.5248 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre codifica el experimento: un ajuste sobre la tarea WebShop (entorno de compra simulada para agentes), con una variante identificada como IWM (memoria de trabajo imaginada, por las siglas en ingles de imagined working memory), batch size 4 y un checkpoint guardado en el paso 1.000 de un calendario de 5.248 pasos. No es un modelo de proposito general nuevo, sino un artefacto de investigacion reproducible dentro del repositorio github.com/patrickamadeus/imagined-experience.

El modelo conserva la arquitectura y el tokenizador del Llama-3.2-3B-Instruct original; el fine-tuning no cambia el tamano ni la ventana de contexto. Su interes es acotado: sirve como evidencia empirica de un experimento concreto sobre agentes que navegan entornos web, y como punto de partida para quien quiera reproducir o extender ese trabajo. La model card es minima y remite a la configuracion de entrenamiento incluida en la carpeta `resume/` del repositorio.

El checkpoint se publico en diciembre de 2026, no tiene descargas ni likes, y no incluye informacion sobre benchmarks, idiomas o pipeline de inferencia. Cualquier evaluacion de su calidad debe hacerse contra el modelo base y contra el entorno WebShop, no de forma generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune de meta-llama/Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base: 128.000 tokens segun la ficha oficial de Meta) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion posterior a 8 y 4 bits con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, sin cambios estructurales por parte del autor del fine-tune. El ajuste se realizo sobre el checkpoint Instruct ya alineado, de modo que el modelo parte de las capacidades conversacionales y de instrucciones del original.

El entrenamiento corresponde a un experimento de investigacion sobre agentes en el entorno WebShop. Segun la model card, se trata del paso 1.000 de un calendario de 5.248 pasos, con batch size 4, brazo "IWM" y rama `repro/srreal` del repositorio `imagined-experience`. El autor solo publica los pesos; el estado del optimizador permanece en la maquina de entrenamiento, y la carpeta `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales; esa informacion debe consultarse en el repositorio.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del Llama-3.2-3B-Instruct.
- Razonamiento de varios pasos orientado a entornos de agente, presumiblemente entrenado para la tarea WebShop (navegacion de catalogo, seleccion de productos, finalizacion de compra simulada).
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingues heredadas del modelo base; no verificadas en este checkpoint.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Investigacion en agentes web: usar el checkpoint como linea base para comparar estrategias de memoria de trabajo en entornos tipo WebShop, midiendo tasa de exito por episodio frente al Llama-3.2-3B-Instruct sin ajustar.
- Reproduccion de experimentos: cargar los pesos junto con la configuracion de `resume/` para replicar el paso 1.000 del entrenamiento y validar los resultados publicados en el repositorio.
- Evaluacion de tecnicas de memoria: analizar si la variante IWM mejora la retencion de estado de la tarea a lo largo de episodios largos, comparando con el modelo base en el mismo entorno.
- Generacion de trayectorias sinteticas: producir secuencias de acciones etiquetadas para ampliar datasets de entrenamiento de agentes de compra.
- Estudio de degradacion por fine-tuning: medir la perdida de capacidades generales (razonamiento, codigo) tras el ajuste especifico, usando benchmarks estandar contra el modelo base.
- Prototipado de asistentes de compra: experimentar con un modelo de 3.600 millones de parametros que cabe en una unica GPU consumer para tareas de seleccion de producto en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- Cuantizacion a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB.
- GPU recomendadas: A100 o H100 para entrenamiento o evaluacion por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits; en fp16 requiere 12 GB o mas para margen comodo.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un modelo Llama 3.2 estandar, los pesos son compatibles con el ecosistema habitual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (3B) | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens (hasta 128K con RoPE) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones | 128.000 tokens | MIT | Hugging Face |

La comparacion relevante es contra el Llama-3.2-3B-Instruct original: mismo tamano y licencia, pero este checkpoint esta especializado en la tarea WebShop y no ha sido evaluado publicamente. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de datos de rendimiento en este fine-tune.

## Limitaciones y advertencias

- Modelo de investigacion sin evaluacion publicada: no hay benchmarks que respalden su calidad frente al modelo base.
- Riesgo de sobreajuste a la tarea WebShop y de degradacion de capacidades generales tras el fine-tuning.
- Riesgo de alucinacion heredado del modelo base, potencialmente agravado por el ajuste en un dominio concreto.
- Idiomas soportados no documentados; se asume el multilingue del Llama-3.2-3B-Instruct, pero no esta verificado.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, con restricciones de atribucion y de uso por parte de entidades con mas de 700 millones de usuarios mensuales.
- Solo se publican los pesos; sin el estado del optimizador ni la configuracion de `resume/` no es posible reanudar el entrenamiento de forma exacta.
- El checkpoint corresponde al paso 1.000 de 5.248, por lo que no representa el resultado final del experimento.
- Cero descargas y cero likes: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.1000.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
