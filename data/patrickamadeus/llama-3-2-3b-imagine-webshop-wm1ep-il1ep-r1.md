# patrickamadeus/Llama-3.2-3B-imagine-webshop-wm1ep-il1ep-r1

## Resumen

Llama-3.2-3B-imagine-webshop-wm1ep-il1ep-r1 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus, orientado especificamente al entorno WebShop (compra online simulada). El modelo no es un asistente generalista: es un agente entrenado en dos etapas para resolver tareas de navegacion y compra dentro de WebShop, un benchmark de agentes con acciones sobre paginas web y observaciones textuales. El nombre codifica el regimen de entrenamiento: modelado implicito del mundo (IWM) seguido de imitacion (IL), con un lote efectivo de 4 y un total de dos etapas completas.

La relevancia de esta ficha es acotada pero clara: se trata de un artefacto de investigacion reproducible que ilustra una receta concreta (world modeling implicito + imitacion) sobre un modelo pequeno de 3.200 millones de parametros. La model card reporta una tasa de exito del 38,2 % en el conjunto estandar de WebShop y del 33,0 % en un conjunto limpio sin solapamiento con tareas de entrenamiento, cifras inferiores a las del articulo de referencia para la misma receta (60,2 % con IWM), lo que sugiere que el ajuste publicado no reproduce exactamente los resultados del paper.

Arquitectonicamente hereda todo de Llama 3.2 3B Instruct: transformer decoder-only denso, contexto de 128.000 tokens en el modelo base (aunque el entrenamiento se hizo con longitud maxima de 4.096), licencia Llama 3.2 y pesos en safetensors. No hay innovaciones de arquitectura propias; la innovacion esta en el procedimiento de datos y en las dos etapas de SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), heredada de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenamiento con max length 4.096 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors de Llama 3.2 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | no disponibles (heredados del modelo base, predominantemente ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapas de entrenamiento | 2 (WM: 23.166 pasos, 1 epoch sobre 92.662 filas; IL: 3.920 pasos, 1 epoch sobre 15.678 filas) |
| Lote efectivo | 4 filas por paso |
| Precisión de entrenamiento | bf16, paged AdamW 8-bit |
| Learning rate | 1e-5, cosine con 3 % warmup por etapa |
| Framework | LlamaFactory SFT, full fine-tune, seed 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.200 millones de parametros con atencion causal estandar. No introduce cambios arquitectonicos: la atencion, el tokenizador y la cabeza de lenguaje son los del modelo base. El entrenamiento se realizo con LlamaFactory en modo SFT, precision bf16, optimizador paged AdamW de 8 bits, learning rate 1e-5 con schedule cosine y 3 % de warmup por etapa, longitud maxima de 4.096 tokens y semilla 0.

La receta tiene dos etapas secuenciales. La primera, etiquetada WM (world model), entrena al modelo para predecir la observacion siguiente a partir de un par (estado, accion), usando 92.662 filas de un world model publicado de WebShop con descripciones en lenguaje natural de la pagina siguiente real; se ejecuta durante 23.166 pasos (1 epoch). La segunda, etiquetada IL (imitation learning), entrena sobre 15.678 filas de trayectorias expertas de WebShop durante 3.920 pasos (1 epoch), partiendo de los pesos de la primera etapa. El nombre del repositorio indica que ambas etapas estan completas (los dos numeros de cada bloque coinciden). No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en WebShop: seleccion de acciones sobre una pagina de compra (buscar, clicar, comprar) a partir de observaciones textuales.
- Modelado implicito del mundo: prediccion de la observacion siguiente dada una accion, adquirido en la primera etapa de entrenamiento.
- Razonamiento multi-paso dentro de una trayectoria de agente (hasta 15 pasos en la evaluacion reportada).
- Soporte de tool calling / function calling: no documentado especificamente para este ajuste; el modelo base lo soporta, pero el fine-tune no lo preserva de forma garantizada.
- Capacidades multilingues: no documentadas; el modelo base esta orientado al ingles y el entrenamiento se hizo sobre WebShop, en ingles.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion en agentes web: utilizar el modelo como baseline reproducible de la receta IWM + IL sobre WebShop para comparar con otras tecnicas de aprendizaje por imitacion. Es adecuado porque el repositorio documenta pasos, epochs y datos exactos.
- Evaluacion de world models en entornos simulados: la primera etapa del entrenamiento produce un modelo capaz de predecir la siguiente observacion, util para estudiar la calidad del modelado implicito del mundo en entornos de compra.
- Reproduccion de experimentos academicos: el nombre codifica cada hiperparametro (batch, pasos, epochs), lo que facilita replicar el setup con LlamaFactory y los mismos datos publicos.
- Generacion de trayectorias sinteticas para aumento de datos: el modelo puede generar secuencias de acciones plausibles en WebShop que sirvan como datos adicionales para entrenar otros agentes.
- Estudio de degradacion de capacidades generales tras fine-tuning especializado: comparar el rendimiento del modelo base frente a este ajuste en tareas generales permite medir el olvido catastrofico inducido por el SFT en dos etapas.
- Prototipado de asistentes de compra en entornos controlados: en un sandbox con catalogo y acciones fijas, el modelo puede servir para validar pipelines de agente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Tasa de exito en WebShop (%, temperatura 0,4, 15 pasos, intervalo de confianza del 95 %):

| Conjunto de prueba | Exito | IC 95 % |
|---|---|---|
| Objetivos estandar 0-499 | 38,2 | 33,8-42,6 |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento publicada) | 33,0 | 29,0-37,2 |

Referencia del articulo Early Experience (tabla 1, Llama-3.2-3B, WebShop):

| Metodo | Exito (%) |
|---|---|
| Imitacion | 41,8 |
| Modelado implicito del mundo (IWM) | 60,2 |
| Auto-reflexion | 52,7 |

El ajuste publicado (38,2 % en el conjunto estandar) queda por debajo de la imitacion pura del articulo (41,8 %) y muy lejos del IWM reportado (60,2 %), lo que indica que la receta aplicada aqui no reproduce los resultados del paper.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para contextos moderados.
- VRAM en cuantizacion de 8 bits: unos 3,5-4 GB; en 4 bits: unos 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a gran escala y contextos largos; RTX 4090, RTX 3090, A10G o L4 para inferencia interactiva.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers. Al ser un safetensors de Llama 3.2, es convertible a GGUF con llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebShop (exito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IWM + IL) | 3,21 B | 128k (entrenado a 4k) | 38,2 % estandar / 33,0 % limpio | llama3.2 | Hugging Face, 29 descargas |
| Llama-3.2-3B-Instruct (base) | 3,21 B | 128k | no evaluado como agente WebShop | llama3.2 | Hugging Face, ampliamente disponible |
| IWM del articulo Early Experience (Llama-3.2-3B) | 3,21 B | no disponible | 60,2 % | no disponible | no disponible como pesos publicos |

No se dispone de otros ajustes publicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para WebShop; su uso como asistente general degradara el rendimiento respecto al modelo base.
- Resultados inferiores al paper: la tasa de exito reportada (38,2 %) no alcanza la imitacion pura del articulo (41,8 %) ni el IWM (60,2 %); no debe citarse como validacion de la receta.
- Sesgos: no documentados, pero hereda los del modelo base Llama 3.2 y los del dataset WebShop (catalogo y objetivos en ingles, dominio de compra).
- Riesgo de alucinacion: alto en la prediccion de observaciones del world model, ya que las descripciones de la pagina siguiente fueron generadas por un LLM y no son el HTML real.
- Limitaciones de contexto e idioma: aunque el modelo base soporta 128k, el entrenamiento se hizo a 4.096 tokens y en ingles; no hay evidencia de comportamiento multilingue.
- Licencia Llama 3.2: permite uso comercial con las condiciones de Meta (incluida la clausula de nomenclatura y las restricciones de uso aceptable); conviene revisar los terminos antes de desplegar.
- Madurez: 29 descargas y 0 likes; sin pipeline declarado, sin datos de cuantizacion publicados y sin evaluacion independiente. No es un modelo listo para produccion.
- Caveat de reproducibilidad: el nombre indica lotes de 4 filas y pasos exactos, pero no se publican los scripts ni la configuracion de LlamaFactory en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-webshop-wm1ep-il1ep-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Referencia al articulo Early Experience (tabla 1) citada en la model card: no se proporciona URL en la informacion disponible.
