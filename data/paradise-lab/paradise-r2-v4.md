# paradise-lab/paradise-r2-v4

## Resumen

paradise-r2-v4 es un modelo de lenguaje publicado por paradise-lab en Hugging Face bajo licencia Apache 2.0. Segun los metadatos del repositorio, se trata de un modelo de aproximadamente 31.273 millones de parametros (31,27 B) almacenado en formato safetensors, con un tamano de repositorio de 62,6 GB, lo que es coherente con pesos en precision de 16 bits. La etiqueta `gemma4` sugiere que deriva de la familia Gemma de Google, aunque no se dispone de documentacion que confirme la relacion exacta ni el proceso de entrenamiento.

El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos. El modelo se creo y actualizo el 28 de noviembre de 2026, cuenta con 8 descargas y ningun "like", y no tiene pipeline declarado ni idiomas especificados en la model card.

La informacion publica disponible es muy limitada: no se han encontrado resultados de busqueda web relevantes (las busquedas devuelven contenido sobre una serie de television, una tienda de tarjetas prepago y una cancion de Coldplay, sin relacion con el modelo). Por tanto, muchos de los campos de esta ficha se indican como "no disponible" y no deben interpretarse como datos confirmados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4` sugiere base de la familia Gemma) |
| Parametros totales | 31.273.088.876 (31,27 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. La etiqueta `gemma4` en el repositorio apunta a que podria tratarse de un ajuste o derivado de la familia Gemma de Google, pero no hay model card ni documentacion tecnica que lo confirme. El numero de parametros (31,27 B) no coincide con los tamanos publicos conocidos de Gemma (2B, 7B, 9B, 27B en Gemma 2/3), por lo que la relacion exacta con esa familia es incierta.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones multilingues), sobre el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas. Toda esta seccion queda pendiente de la model card oficial.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de 31 B, aunque no documentada oficialmente.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible (no hay indicios de componentes multimodales en los metadatos).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta especificado).
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Audio: no disponible.

## Casos de uso

Dado que no se dispone de model card ni de evaluaciones publicas, los siguientes casos son escenarios plausibles para un modelo denso de ~31 B con licencia Apache 2.0, no aplicaciones verificadas:

- Generacion de texto asistida en produccion: un modelo de 31 B puede desplegarse en una GPU de 80 GB en bf16 o en configuraciones multi-GPU para tareas de redaccion, resumen y parafrasis, con la ventaja de una licencia permisiva que facilita su integracion comercial.
- Ajuste fino supervisado (SFT) sobre dominios verticales: al publicarse en safetensors y con licencia Apache 2.0, es candidato para fine-tuning con LoRA o QLoRA sobre datos propietarios (legal, sanitario, financiero) sin las restricciones de licencias copyleft.
- Destilacion y generacion de datos sinteticos: un modelo de este tamano puede emplearse como profesor para generar datasets de entrenamiento o para destilar conocimiento en modelos mas pequenos.
- Investigacion academica en interpretabilidad y alineacion: la licencia permisiva y el acceso mediante solicitud facilitan la experimentacion controlada.
- Despliegue on-premise con requisitos de privacidad: al poder ejecutarse en infraestructura propia (vLLM, TGI, llama.cpp), encaja en entornos donde no se permite enviar datos a APIs externas.
- Evaluacion comparativa de modelos abiertos: sirve como punto de referencia en estudios de benchmarking frente a otros modelos de ~30 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere al menos 80 GB (por ejemplo, una A100 80 GB o H100 80 GB) para inferencia comoda.
- Cuantizacion a 8 bits: ~31 GB de pesos; cabe en una RTX 4090 (24 GB) solo con cuantizacion a 4 bits (~16 GB) y contexto reducido.
- Cuantizacion a 4 bits (GPTQ/AWQ/GGUF Q4): ~16-18 GB, viable en RTX 4090, RTX 3090 o GPUs consumer con 24 GB.
- Despliegue multi-GPU: con tensor parallelism en 2x A100 40 GB o 2x RTX 4090 es posible servir el modelo en bf16 con cuantizacion parcial.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan GGUF), Ollama (previa conversion), SGLang. No se dispone de datos de latencia ni throughput medidos.
- Nota: al ser un repositorio gated, es necesario aceptar las condiciones en Hugging Face y autenticarse con un token para descargar los pesos.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas concretas, ya que se desconocen contexto, rendimiento y capacidades reales del modelo. Como referencia de categoria (modelos abiertos de ~30 B), podrian considerarse familias como Gemma 2 27B, Qwen2.5 32B o Yi 34B, pero no se han verificado sus diferencias frente a paradise-r2-v4.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| paradise-r2-v4 | 31,27 B | no disponible | Apache 2.0 | gated |
| Alternativas de ~30 B | no verificado | no verificado | no verificado | no verificado |

## Limitaciones y advertencias

- Ausencia de model card: no hay documentacion sobre datos de entrenamiento, sesgos, alineacion ni evaluaciones; esto impide valorar su idoneidad para produccion.
- Riesgo de alucinacion: no cuantificado; sin benchmarks ni evaluaciones de fidelidad, no puede asumirse un comportamiento fiable en tareas factuales.
- Idiomas: no declarados; no puede confirmarse el soporte multilingue ni la calidad en castellano.
- Contexto: longitud de ventana desconocida; no debe asumirse soporte de contextos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de desplegar.
- Procedencia incierta: la etiqueta `gemma4` no confirma la base real del modelo; conviene verificar la trazabilidad antes de integrarlo.
- Madurez: 8 descargas y 0 likes sugieren un modelo muy reciente o poco validado por la comunidad; no hay evidencia de uso en produccion.
- Repositorio de 62,6 GB: requiere planificacion de almacenamiento y ancho de banda para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paradise-lab/paradise-r2-v4
- No se han encontrado enlaces adicionales relevantes (papers, blogs, repos, demos) en la busqueda web.
