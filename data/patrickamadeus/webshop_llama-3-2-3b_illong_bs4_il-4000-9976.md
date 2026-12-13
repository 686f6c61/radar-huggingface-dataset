# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.4000.9976

## Resumen

webshop_Llama-3.2-3B_ILlong_bs4_IL.4000.9976 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un experimento de investigacion sobre el entorno WebShop (un benchmark de agentes que navegan una tienda online simulada), entrenado dentro del repositorio imagined-experience. El modelo no es un lanzamiento de producto, sino un punto intermedio de un entrenamiento mas largo: concretamente el paso 4.000 de una programacion de 9.976 pasos, en la rama "repro/srreal" y el brazo "IL".

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original (3.606.752.256 parametros), por lo que hereda sus capacidades generales de generacion de texto e instrucciones, pero los pesos han sido modificados mediante aprendizaje por imitacion (IL, imitation learning) sobre trayectorias del entorno WebShop. Su relevancia es acotada: sirve como artefacto reproducible para quienes investigan agentes LLM en entornos de compra simulados, no como modelo de proposito general.

La model card es extremadamente escueta: solo indica el paso de entrenamiento, el nombre de la ejecucion, la rama y que el estado del optimizador no se incluye (solo pesos). No se documentan datos de entrenamiento, hiperparametros, resultados ni limitaciones. Cualquier uso en produccion deberia tratarse con cautela y validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la del modelo base Llama-3.2-3B-Instruct es de 128.000 tokens) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base, sin documentar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 4.000 de 9.976 |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, con aproximadamente 3.600 millones de parametros. El checkpoint publicado no modifica la arquitectura, solo los pesos, y se distribuye en formato safetensors con un tamano de repositorio de 7,2 GB (compatible con pesos en precision completa o mixta).

El entrenamiento documentado es un ajuste fino por aprendizaje por imitacion (IL) sobre el entorno WebShop, ejecutado en la rama "repro/srreal" del repositorio github.com/patrickamadeus/imagined-experience, con nombre de ejecucion "srrwsillong" y el brazo "IL". El checkpoint corresponde al paso 4.000 de una programacion total de 9.976 pasos, con batch size 4 segun el identificador del modelo. La model card indica que el estado del optimizador permanece en la maquina de entrenamiento y que el directorio "resume/" contiene la configuracion exacta, los hashes del dataset y el commit de git. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto e instrucciones: hereda las capacidades conversacionales del Llama-3.2-3B-Instruct.
- Razonamiento y codigo: capacidades basicas del modelo base, no evaluadas en este checkpoint.
- Agentes en entornos simulados: el ajuste esta orientado a tareas de navegacion y compra en el entorno WebShop (seleccion de productos, busqueda, compra).
- Tool calling / function calling: no documentado especificamente; el modelo base soporta formato de llamadas a herramientas, pero no hay evidencia de que el fine-tuning lo preserve.
- Razonamiento multi-paso: potencialmente mejorado por el entrenamiento en trayectorias de agente, sin datos publicados que lo confirmen.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en agentes LLM para comercio electronico: el checkpoint permite reproducir y comparar el comportamiento del agente en WebShop en el paso 4.000 frente a otros pasos o brazos del mismo entrenamiento.
- Reproducibilidad de experimentos: junto con el directorio "resume/" del repositorio, sirve para verificar la configuracion, los hashes del dataset y el commit de git de una ejecucion concreta.
- Analisis de aprendizaje por imitacion: util para estudiar como evoluciona la politica del agente a lo largo del entrenamiento (paso 4.000 de 9.976).
- Evaluacion de checkpoints intermedios: permite medir si un checkpoint parcial ya resuelve tareas de navegacion o si el rendimiento llega en fases posteriores.
- Base para nuevos ajustes: al estar en formato safetensors y ser compatible con el ecosistema Hugging Face, puede servir como punto de partida para fine-tunings adicionales sobre WebShop u otros entornos.
- Docencia y prototipado: ejemplo practico de como se publica un checkpoint intermedio de un pipeline de entrenamiento de agentes, con trazabilidad de configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion practica de 9-10 GB en GPU).
- Cuantizacion a 8 bits: alrededor de 4 GB de VRAM; a 4 bits: alrededor de 2,5-3 GB.
- GPU recomendadas: cualquier GPU con 12 GB o mas para FP16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4); para cuantizacion 4/8 bits basta con 6-8 GB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores en FP16, y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp y Ollama (estos dos ultimos requieren convertir los safetensors a GGUF, ya que el repo no incluye cuantizaciones).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.4000.9976 | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay resultados de benchmarks publicados para este checkpoint. Frente a los modelos de proposito general, este checkpoint esta especializado en WebShop y no se ha validado en tareas generales.

## Limitaciones y advertencias

- Model card incompleta: no documenta datos de entrenamiento, hiperparametros, evaluacion ni limitaciones; el uso en produccion requiere validacion propia.
- Checkpoint intermedio: solo se publica el paso 4.000 de 9.976, por lo que el modelo puede estar infraentrenado respecto al resultado final del pipeline.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuracion del directorio "resume/".
- Especializacion estrecha: el ajuste esta orientado a WebShop; puede degradar el rendimiento general del modelo base en tareas ajenas al entorno.
- Riesgo de alucinacion: inherente a los modelos Llama-3.2 de 3B, sin mitigaciones documentadas.
- Sesgos: no evaluados; se heredan los del modelo base y los del dataset de trayectorias de WebShop.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier despliegue.
- Idiomas: no documentados; el modelo base esta orientado principalmente al ingles.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.4000.9976
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Entorno WebShop: no disponible en la informacion proporcionada.
