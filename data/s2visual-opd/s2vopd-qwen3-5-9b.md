# S2Visual-OPD/S2VOPD-Qwen3.5-9B

## Resumen

S2VOPD-Qwen3.5-9B es un modelo vision-lenguaje (VLM) de percepcion visual fina desarrollado por S2Visual-OPD, construido mediante ajuste fino sobre Qwen/Qwen3.5-9B. Su aportacion principal es el metodo de entrenamiento: destilacion on-policy autosupervisada, en la que un estudiante genera sobre una vista degradada de la imagen mientras un profesor EMA puntua el mismo prefijo sobre la imagen original limpia. La discrepancia entre ambos es toda la senal de entrenamiento, sin modelo de recompensa, sin anotacion humana y sin profesor de mayor tamano.

El modelo resuelve el problema del reconocimiento de detalle visual fino (texto en imagenes de alta resolucion, objetos pequenos, regiones concretas) sin depender de datos etiquetados costosos. Cuenta con 9.409.813.744 parametros en formato safetensors y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

Es relevante ahora porque demuestra que la autodestilacion on-policy puede mejorar la percepcion visual fina de un VLM de 9B sin necesidad de un profesor mayor, un enfoque mas economico que las tecnicas habituales de RLHF multimodal o destilacion clasica. El repositorio ocupa 37,7 GB y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basado en Qwen3.5; detalles internos de la torre visual no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa prompt <= 8192 y respuesta <= 1024 tokens |
| Tipos de cuantizacion | no disponibles (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un VLM de aproximadamente 9,4 mil millones de parametros, y se ajusta con destilacion on-policy autosupervisada. El estudiante genera sobre una vista degradada de la imagen mientras un profesor EMA (tasa de actualizacion 0,05) puntua el mismo prefijo sobre la imagen original limpia. La perdida es una JSD generalizada con alpha=0,5, top-k=100 renormalizado dentro del top-k del profesor e is_clip=2,0. La senal es grande exactamente en los tokens que dependen de detalle visual fino y casi nula en el resto.

El entrenamiento dura 65 pasos (una epoca), con lote de 96 prompts y n=8 rollouts por prompt, learning rate de 2e-6 y 10 pasos de warmup. Los datos provienen de Vision-OPD-6K (6.241 muestras, sin cajas delimitadoras: ambas vistas salen de la imagen original y se elimina la pista de caja roja de cada pregunta). Cada imagen de entrenamiento recibe exactamente una degradacion, elegida entre tres familias al 30% cada una (resolucion no uniforme, zoom-out y downscale con jitter fotometrico) y un 10% se deja intacta. Aplicar varias degradaciones en cadena destruye la imagen y anula la informacion que transporta la brecha profesor-estudiante.

## Capacidades

- Percepcion visual fina: reconocimiento de detalle en imagenes de alta resolucion, regiones concretas y objetos pequenos, objetivo central del entrenamiento.
- Razonamiento matematico sobre imagenes: resuelve problemas matematicos visuales con presupuestos de generacion largos (hasta 24.576 tokens).
- Generacion de texto e image-text-to-text conversacional segun el pipeline declarado.
- Razonamiento multi-paso: los resultados en MathVista, MathVerse y MathVision implican cadenas de razonamiento sobre contenido visual.
- Capacidades heredadas de Qwen3.5-9B (codigo, tool calling, multilingue): no verificadas de forma especifica en la model card, por lo que deben validarse antes de usarlas en produccion.
- No se documentan capacidades de audio ni modo thinking explicito.

## Casos de uso

- Analisis de documentos escaneados y capturas de alta resolucion: el modelo esta entrenado para mantener detalle en regiones concretas, lo que lo hace adecuado para extraer texto y datos de facturas, planos o pantallazos 4K/8K.
- Inspeccion visual industrial y control de calidad: detectar defectos pequenos en imagenes de producto o PCB, donde la percepcion fina es critica y el modelo rinde mejor que un VLM generico del mismo tamano.
- Teledeteccion y analisis de imagenes satelitales: identificacion de elementos pequenos en imagenes de gran formato, apoyandose en el rendimiento reportado en HR-Bench 4K y 8K.
- Tutoria matematica asistida por imagen: resolver problemas de un enunciado fotografiado o de un diagrama, con presupuesto de generacion largo para cadenas de razonamiento.
- Accesibilidad: describir con detalle el contenido de imagenes para usuarios con discapacidad visual, incluyendo texto y elementos pequenos que otros modelos omiten.
- Verificacion de contenido visual en moderacion: inspeccionar detalles finos de imagenes (marcas de agua, texto superpuesto) en pipelines de revision automatizada.
- Agente visual con tool calling: integrado en un pipeline que consulte APIs tras interpretar la imagen, siempre que se valide previamente que las capacidades de function calling del modelo base se conservan tras el ajuste.

## Benchmarks y rendimiento

Percepcion visual fina (decodificacion greedy, 4096 tokens, semilla 42):

| Benchmark | Puntuacion |
|---|---|
| V* Bench | 90,05 |
| ZoomBench | 57,75 |
| HR-Bench 4K | 86,00 |
| HR-Bench 8K | 84,88 |
| MME-RealWorld | 77,47 |
| MME-RealWorld-CN | 73,43 |
| Media | 78,26 |

Razonamiento matematico (24576 tokens, T=0,3, top-p 0,95, top-k 20, presence penalty 1,5, semilla 42; juez Qwen2.5-72B-Instruct):

| Benchmark | Puntuacion |
|---|---|
| MathVista | 81,40 |
| MathVerse | 75,53 |
| MathVision | 69,57 |
| WeMath | 88,85 |
| Media | 78,84 |

La model card advierte que el presupuesto largo es necesario: con 16k tokens, entre el 8% y el 11% de las generaciones siguen alcanzando el limite, por lo que las cifras de matematicas obtenidas con protocolo greedy/4096 no son comparables. No se publican resultados frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 19 GB solo para pesos (9,4B x 2 bytes), mas cache KV y activaciones; en la practica se recomienda 24 GB o mas.
- Cuantizacion: no se publican variantes GGUF ni AWQ/GPTQ oficiales; habria que generarlas a partir de los safetensors. En 8 bits los pesos rondarian los 9,5 GB y en 4 bits unos 5 GB, con la perdida de calidad correspondiente.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en produccion con contexto largo; RTX 4090 (24 GB) es suficiente para bf16 en una sola tarjeta con lotes pequenos.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion a 8 o 4 bits, en tarjetas de 16 GB o incluso 12 GB, aunque el presupuesto de 24k tokens para matematicas exige mas memoria de cache KV.
- Despliegue: transformers con flash_attention_2 segun el ejemplo de la model card; vLLM y TGI son opciones previsibles para servir, pero no se confirman oficialmente. llama.cpp/Ollama requeriria conversion a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S2VOPD-Qwen3.5-9B | 9,4B | no disponible | VLM de percepcion fina por autodestilacion | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,4B | no disponible | VLM generalista | segun Qwen3.5 | Hugging Face |
| Alternativas de percepcion fina de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos: no documentados; al heredar el modelo base, puede reproducir los sesgos de Qwen3.5-9B.
- Alucinacion: riesgo inherente a los VLM; el ajuste se centra en detalle visual y no elimina la generacion de contenido no fundamentado.
- Contexto: la model card no declara la ventana de contexto oficial; el entrenamiento limita prompts a 8192 tokens y respuestas a 1024, lo que puede afectar a entradas mas largas.
- Idiomas: no se especifican los idiomas soportados; el benchmark MME-RealWorld-CN sugiere capacidad en chino, pero no esta confirmado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Produccion: solo 65 pasos de entrenamiento y 6.241 muestras; el ajuste es acotado y puede degradar capacidades generales del modelo base no cubiertas por el dataset.
- Matematicas: las cifras requieren presupuestos de generacion muy largos (24k tokens), lo que encarece la inferencia y puede no ser viable en tiempo real.
- Formato: no hay cuantizaciones oficiales ni soporte confirmado en vLLM, TGI o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/S2Visual-OPD/S2VOPD-Qwen3.5-9B
- Paper: https://arxiv.org/abs/2608.14144
- Pagina del proyecto: https://williamium3000.github.io/s2vopd/
- Codigo: https://github.com/williamium3000/s2vopd
- Dataset Vision-OPD-6K: https://huggingface.co/datasets/yuanqianhao/Vision-OPD-6K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
