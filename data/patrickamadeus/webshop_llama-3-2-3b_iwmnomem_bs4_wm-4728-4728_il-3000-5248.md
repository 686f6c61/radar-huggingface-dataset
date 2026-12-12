# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.3000.5248

## Resumen

webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.3000.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 3.000 de un calendario de 5.248 pasos, dentro de una ejecucion identificada como NR_RUN=srrwsabnomem, brazo IWM, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El nombre del modelo sugiere que el ajuste se ha realizado sobre el entorno WebShop (un benchmark de compra web interactiva para agentes), con un regimen de entrenamiento que el autor etiqueta como IWM (probablemente "imagined world model" o "inverse world model", no confirmado en la informacion disponible) y sin memoria ("nomem"). El checkpoint se publica solo con pesos: el estado del optimizador permanece en la maquina de entrenamiento y el directorio `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git.

Es relevante como artefacto de investigacion reproducible para quienes trabajan en agentes que interactuan con entornos web y en tecnicas de entrenamiento con modelos del mundo, pero no constituye un modelo de proposito general listo para produccion: no hay model card descriptiva, no se declaran benchmarks y el pipeline no esta definido. La ficha se limita a documentar lo que la informacion disponible permite afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct; no se detalla en la model card) |
| Parametros totales | 3.606.752.256 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tune no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y tokenizador de Llama 3, del que se heredan los 3.606.752.256 parametros. El autor no describe en la model card ninguna modificacion estructural, por lo que se asume que el fine-tune conserva la topologia del modelo base.

El entrenamiento se realizo sobre el repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal, con identificador de ejecucion srrwsabnomem y brazo IWM. El checkpoint publicado corresponde al paso 3.000 de un calendario total de 5.248 pasos, con un tamano de batch aparente de 4 (bs4 en el nombre). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo. El nombre del modelo contiene referencias a WebShop y a "WM" (world model), lo que apunta a un entrenamiento orientado a agentes en entornos web, pero es una inferencia no confirmada por el autor. El directorio `resume/` del repo contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

## Capacidades

- Generacion de texto y razonamiento conversacional: heredadas del modelo base Llama 3.2 3B Instruct.
- Instrucciones multi-turno: el modelo base esta ajustado para seguir instrucciones, aunque el fine-tune puede haber alterado este comportamiento.
- Posible especializacion en tareas de agente web: el nombre del modelo hace referencia a WebShop, un entorno de compra interactiva; no confirmado en la model card.
- Soporte de tool calling: no declarado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: plausible por el contexto del entrenamiento, pero no documentado.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no declarado.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en agentes web: el checkpoint puede utilizarse como punto de partida para reproducir los experimentos del repositorio imagined-experience en el entorno WebShop, comparando el paso 3.000 con otros checkpoints intermedios.
- Estudio de entrenamiento con modelos del mundo: el autor etiqueta el brazo como IWM, por lo que el modelo sirve para analizar como evoluciona la politica de un agente cuando se entrena con representaciones internas del entorno.
- Reproducibilidad de experimentos: al incluir `resume/` con configuracion, hashes de dataset y commit, el checkpoint permite reanudar o auditar el entrenamiento en una maquina propia.
- Evaluacion de degradacion por fine-tune: comparar este checkpoint con Llama 3.2 3B Instruct en tareas generales permite medir cuanto del comportamiento instruct original se conserva tras 3.000 pasos de ajuste especifico.
- Prototipado de agentes de compra: en un entorno simulado de e-commerce, el modelo podria generar acciones de busqueda y seleccion de productos, siempre con validacion humana y sin exponerlo a sistemas reales.
- Docencia y experimentacion con Llama 3.2: al ser un modelo de 3.600 millones de parametros, es viable para practicas de fine-tune y despliegue en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2 GB de pesos, con 4-6 GB totales recomendados.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB en cuantizacion de 4 bits (aunque el repo no incluye pesos GGUF, habria que generarlos).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF, y transformers con PyTorch para inferencia directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este modelo) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (aproximado, segun model card oficial) | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial |
| meta-llama/Llama-3.2-1B-Instruct | 1.240 millones (aproximado) | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3.090 millones (aproximado) | 32.768 tokens | Apache 2.0 | Hugging Face, modelo oficial |

La comparativa se limita a datos estructurales porque no hay benchmarks publicados para este checkpoint. El modelo base Llama 3.2 3B Instruct es la referencia natural; el checkpoint aqui descrito no documenta mejoras medibles sobre el.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.248), no un modelo final; su calidad puede ser inferior a la de un entrenamiento completado.
- No hay model card descriptiva ni evaluacion publicada: se desconoce su rendimiento real en tareas generales y en WebShop.
- El fine-tune puede haber degradado las capacidades instruct originales de Llama 3.2 3B Instruct, incluyendo seguimiento de instrucciones y multilingue.
- Riesgo de alucinacion: inherente a los modelos de 3.000 millones de parametros y no mitigado de forma documentada.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los del dataset de entrenamiento, que no se especifica.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de redistribucion; es necesario revisar los terminos de Meta antes de cualquier uso en produccion.
- El autor no declara pipeline, idiomas ni tipos de cuantizacion, lo que complica su integracion en pipelines automatizados.
- No debe usarse en sistemas de compra reales sin validacion humana: el modelo no ha sido evaluado para ello.
- El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la maquina original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.3000.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Entorno WebShop (referencia del nombre): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
