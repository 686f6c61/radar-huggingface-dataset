# netprojects/WeMM-Ecom-4B-MLX-8bit

## Resumen

WeMM-Ecom-4B es un modelo de vision-lenguaje especializado en comercio electronico desarrollado por Tencent (WeChat Vision), afinado a partir de Qwen3.5. Esta ficha cubre la conversion a MLX en 8 bits publicada por NetProjects (Internet Projects Ltd), pensada para ejecutar el modelo en Apple Silicon con la libreria mlx-vlm. El modelo lee imagenes de producto, varias imagenes simultaneamente y video junto con texto, en chino e ingles, e incorpora modo de razonamiento hibrido (thinking activado por defecto, desactivable por peticion).

La relevancia de esta build concreta es practica: permite desplegar un VLM de 4.539 millones de parametros en un Mac con memoria unificada, manteniendo el 98,9 % de coincidencia en el siguiente token respecto a los pesos bf16 originales de Tencent y un KL medio de 0,0008. El repo ocupa 5,2 GB y el pico de memoria medido en una prueba con imagen es de 5,8 GB.

La licencia es Apache-2.0, heredada del modelo original, lo que facilita el uso comercial. La arquitectura subyacente es la de Qwen3.5 (transformer con encoder de vision incluido), aunque la model card no detalla la composicion exacta del entrenamiento ni el numero de tokens utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basada en Qwen3.5 (encoder de vision incluido) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afine con group size 64 (esta build); existe tambien build de 4 bits |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 5,1 GB |

## Arquitectura y entrenamiento

El modelo original es un VLM de la familia WeMM-Ecom de Tencent WeChat Vision, afinado desde Qwen3.5. Procesa entradas multimodales: imagenes individuales, multiples imagenes en una misma peticion y video, combinadas con instrucciones de texto. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable es el modo de razonamiento hibrido: el modelo genera un bloque de razonamiento antes de la respuesta cuando thinking esta activo (por defecto), y puede desactivarse por peticion mediante el parametro `enable_thinking`. Esta build MLX cuantiza los pesos a 8 bits con cuantizacion afine y group size 64, conserva el tokenizer, la plantilla de chat y los ficheros de procesador originales sin cambios, e incluye el encoder de vision. La conversion se verifico contra los pesos bf16 de Tencent con 10 prompts cortos en ingles y chino (362 posiciones con teacher forcing), obteniendo un 98,9 % de coincidencia en el siguiente token.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes de producto.
- Comprension de multiples imagenes en una misma peticion (comparacion de listados, variantes de color).
- Comprension de video junto con texto.
- Modo thinking hibrido: razonamiento explicito activable o desactivable por peticion.
- Generacion de titulos de producto, puntos de venta y descripciones en chino e ingles.
- Respuesta a preguntas sobre atributos de producto (color, precio, categoria).
- Servido mediante API compatible con OpenAI a traves de `mlx_vlm.server`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de fichas de producto: a partir de una foto, el modelo produce un titulo corto y tres puntos de venta, como demuestra el ejemplo de la model card con `mlx_vlm.generate`.
- Comparacion de listados duplicados: con dos imagenes de entrada y thinking activado, el modelo explica diferencias entre dos publicaciones para detectar duplicados o variantes.
- Moderacion de catalogo: verificacion de que la imagen coincide con la categoria y atributos declarados (color, precio visible) en flujos de alta de producto.
- Etiquetado y enriquecimiento de inventario en lote: procesamiento de imagenes de producto para extraer atributos en chino e ingles y poblar bases de datos de catalogo.
- Analisis de video de producto: revision de videos de demostracion o unboxing para extraer caracteristicas y generar resumenes textuales.
- Asistente de atencion al cliente en e-commerce: respuesta a preguntas sobre productos a partir de la imagen enviada por el usuario, con thinking desactivado para reducir latencia en conversacion.
- Prototipado local en Apple Silicon: evaluacion de un VLM de comercio electronico en un MacBook sin GPU dedicada, con pico de memoria de 5,8 GB en pruebas con imagen.

## Benchmarks y rendimiento

La model card de esta build remite a las tablas de benchmarks de Tencent en la model card original (comparativas de e-commerce y generales, en modo instruct y thinking), pero no reproduce las cifras numericas. Los unicos datos cuantitativos disponibles en la informacion proporcionada son las metricas de fidelidad de la cuantizacion:

| Build | Tamano | Mismo siguiente token que bf16 original | KL medio vs original | Pico de memoria (prueba con imagen) |
|---|---|---|---|---|
| MLX 8 bits (recomendada) | 5,1 GB | 98,9 % | 0,0008 | 5,8 GB |
| MLX 4 bits | 3,0 GB | 93,6 % | 0,0572 | 3,9 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) con cifras en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 5,8 GB de pico en prueba con imagen para la build de 8 bits; 3,9 GB para la de 4 bits.
- Hardware objetivo: Apple Silicon con memoria unificada; la verificacion se realizo en un MacBook Pro M5 Max con 128 GB.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable, esta build es especifica de MLX para Apple Silicon.
- Cabe en Macs consumer con al menos 8 GB de memoria unificada para la build de 4 bits; se recomienda mas margen para la de 8 bits.
- Despliegue: mlx-vlm (version >= 0.7.11), `mlx_vlm.generate` para CLI, `mlx_vlm.server` para API compatible con OpenAI; compatible con LM Studio segun los tags.
- Software verificado: mlx 0.32.4 y mlx-vlm 0.7.11.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-4B MLX 8 bits (esta ficha) | 4.539 M | No disponible | MLX safetensors | Apache-2.0 | Hugging Face |
| WeMM-Ecom-4B MLX 4 bits | 4.539 M | No disponible | MLX safetensors | Apache-2.0 | Hugging Face |
| tencent/WeMM-Ecom-4B (original) | 4.539 M | No disponible | bf16 | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo frente a otros VLM de tamano similar, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no se declara soporte de castellano.
- No se especifica la longitud de contexto, lo que impide planificar cargas con documentos o videos largos.
- Riesgo de alucinacion inherente a los VLM: puede describir atributos de producto no presentes en la imagen.
- La cuantizacion introduce desviacion respecto al original: 98,9 % de coincidencia en 8 bits y 93,6 % en 4 bits, con KL medio de 0,0572 en 4 bits, mas sensible en tareas de razonamiento largo.
- Build especifica de MLX: no es desplegable en CUDA ni en entornos sin Apple Silicon.
- El modo thinking esta activado por defecto y consume mas tokens; debe desactivarse explicitamente para respuestas de baja latencia.
- Licencia Apache-2.0 permite uso comercial, pero el fichero LICENSE es el de Tencent e incluye la seccion de terceros de Qwen3.5 (Alibaba Cloud); conviene revisarlo antes de redistribuir.
- NetProjects no esta afiliado a Tencent ni a Alibaba; los benchmarks de rendimiento del modelo original no se han reproducido en esta build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeMM-Ecom-4B-MLX-8bit
- Modelo base original: https://huggingface.co/tencent/WeMM-Ecom-4B
- Build MLX 4 bits: https://huggingface.co/netprojects/WeMM-Ecom-4B-MLX-4bit
- Perfil del publicador en Hugging Face: https://huggingface.co/netprojects
- Sitio del publicador: https://netprojects.com
