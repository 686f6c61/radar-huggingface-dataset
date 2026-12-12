# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2000.5248

## Resumen

webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2000.5248 es un checkpoint de ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre codifica el experimento: un entrenamiento sobre el entorno WebShop (compra simulada en linea) con la variante IWM (memoria de trabajo imaginada), tamano de batch 4, una ventana de memoria de 4.728 pasos y un limite de iteraciones de 2.000 sobre un calendario total de 5.248 pasos. Se trata, por tanto, de un checkpoint intermedio de investigacion, no de un modelo listo para produccion.

El modelo conserva la arquitectura y el tamano del Llama 3.2 3B Instruct original: 3.606.752.256 parametros en safetensors y un repositorio de 7,2 GB. La model card es minima y solo documenta el paso de entrenamiento (2.000 de 5.248), el brazo experimental (IWM), la rama del repositorio de codigo (repro/srreal) y el hecho de que solo se publican los pesos, no el estado del optimizador.

Su relevancia es acotada: sirve como artefacto reproducible para quienes investigan agentes conversacionales entrenados con memoria de trabajo sobre tareas de compra, y como ejemplo de publicacion de checkpoints intermedios con trazabilidad de configuracion. No hay evidencia publicada de mejoras medibles frente al modelo base en tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base soporta 128.000 tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion estandar a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, disenado originalmente por Meta para instrucciones y dialogos multilingues. Este checkpoint no modifica la arquitectura; solo sustituye los pesos mediante ajuste fino.

El entrenamiento se realizo sobre el entorno WebShop, un benchmark de compra web en el que un agente debe navegar un catalogo, buscar productos y completar pedidos a partir de instrucciones en lenguaje natural. El identificador del experimento indica un regimen de memoria de trabajo imaginada (IWM) con batch de 4, ventana de memoria de 4.728 pasos y un limite de iteraciones de 2.000 dentro de un calendario de 5.248 pasos. La model card no detalla el numero de tokens vistos, la composicion del dataset, ni si hubo RLHF, DPO o aprendizaje por refuerzo; tampoco documenta innovaciones de decodificacion. El repositorio de codigo asociado (github.com/patrickamadeus/imagined-experience, rama repro/srreal) contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del Llama 3.2 3B Instruct base.
- Seguimiento de instrucciones multi-turno, con especializacion en tareas de navegacion y compra dentro del entorno WebShop.
- Razonamiento de varios pasos orientado a agentes: seleccion de acciones, busqueda de productos y cumplimiento de objetivos parciales.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente en este checkpoint).
- Capacidades multilingues del modelo base, aunque no hay documentacion que confirme su preservacion tras el ajuste.
- No se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Investigacion en agentes de compra: el checkpoint permite reproducir y comparar el efecto de la memoria de trabajo imaginada en tareas WebShop frente al modelo base, usando el repositorio de codigo para restaurar la configuracion exacta.
- Evaluacion de checkpoints intermedios: util para estudiar como evoluciona la politica del agente entre el paso 2.000 y el final del calendario de 5.248 pasos, sin necesidad de reentrenar.
- Reproducibilidad de experimentos: al incluir hashes de dataset y commit de git, sirve como referencia para validar resultados de terceros en entornos de laboratorio.
- Prototipado de asistentes de navegacion web: se puede integrar en un bucle de agente que consulte un catalogo simulado y emita acciones estructuradas, con la cautela de que no esta validado en produccion.
- Docencia y formacion: ejemplo practico de ajuste fino de un modelo de 3B sobre una tarea de decision secuencial, adecuado para cursos de aprendizaje por refuerzo o agentes.
- Base para experimentos de cuantizacion: sus 3.600 millones de parametros permiten probar tecnicas de cuantizacion y despliegue en GPUs de consumo dentro de un contexto de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para inferencia local; el formato safetensors requiere conversion a GGUF para llama.cpp y Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigacion en el paso 2.000 de 5.248 |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base sin ajuste en WebShop |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa abierta con contexto menor y licencia permisiva |

La comparacion de rendimiento con estas alternativas no esta disponible porque no se han publicado benchmarks de este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.248): no representa el resultado final del entrenamiento y puede mostrar una politica incompleta.
- Solo se publican los pesos; el estado del optimizador queda en la maquina de entrenamiento, lo que impide reanudar el entrenamiento exactamente desde este punto sin reconstruir el estado.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; se heredan los sesgos del Llama 3.2 3B Instruct base.
- Riesgo de alucinacion en tareas fuera del entorno WebShop, especialmente al generalizar a catalogos o interfaces no vistas durante el ajuste.
- No hay informacion sobre idiomas soportados ni sobre la preservacion de capacidades multilingues tras el ajuste.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de Meta antes de cualquier despliegue.
- No apto para produccion sin una evaluacion propia: cero descargas y cero likes indican ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2000.5248
- Repositorio de codigo: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
