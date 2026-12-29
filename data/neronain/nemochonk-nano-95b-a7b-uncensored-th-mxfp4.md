# neronain/NemoChonk-Nano-95B-A7B-Uncensored-TH-MXFP4

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-TH-MXFP4 es una version cuantizada en formato MXFP4 de un modelo de tipo Mixture of Experts (MoE) denominado NemoChonk-Nano-95B-A7B, publicado por el usuario neronain en Hugging Face. El nombre indica 95.000 millones de parametros totales y unos 7.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos MoE de gran capacidad total y coste de inferencia reducido. La variante "Uncensored" sugiere que el autor ha eliminado o reducido los filtros de rechazo, y "TH" podria corresponder a un ajuste orientado a modo de razonamiento (probablemente con etiquetas think en la plantilla de conversacion), aunque la model card no lo documenta.

El modelo se publica bajo la licencia mistral-5-ecosystem-open-weight-license, que remite al texto de licencia del repositorio mistralai/NemoChonk-Nano-95B-A7B-Preview. La ficha en Hugging Face no incluye descripcion, pipeline, idiomas, datos de entrenamiento ni resultados de benchmarks. Se trata de un repositorio recien creado, con 0 descargas y 0 likes en el momento de la consulta, por lo que toda la informacion tecnica adicional debe considerarse no disponible.

Su relevancia actual es limitada pero practica: ofrece una version pre-cuantizada en MXFP4 de un MoE de ~95B/A7B, formato que reduce el peso en memoria aproximadamente a 4 bits por parametro y facilita el despliegue en GPU con soporte de microscaling FP4 (por ejemplo, hardware Blackwell o stacks de inferencia compatibles). No obstante, la ausencia de documentacion, evaluaciones y trazabilidad del ajuste hace que deba tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el nombre del modelo; detalles no disponibles |
| Parametros totales | ~95B (inferido del nombre; no verificado en la model card) |
| Parametros activos | ~7B (inferido del sufijo A7B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (formato de pesos publicado) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (presunto en un repo de HF sin GGUF declarado; no confirmado) |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas como RLHF, DPO o refuerzos por reglas. La unica fuente informativa es el nombre del repositorio, que apunta a un MoE con ~95B de parametros totales y ~7B activos, y a una cuantizacion en MXFP4.

El sufijo MXFP4 hace referencia al formato de microscaling FP4 definido en estandares recientes de cuantizacion (bloques compartidos con mantisa de 4 bits), que reduce el uso de memoria y puede aumentar el rendimiento en hardware con unidades FP4 nativas. El sufijo "Uncensored" indica que el ajuste posterior ha eliminado o relajado las politicas de rechazo (safety alignment), y "TH" es probablemente una referencia a un modo de razonamiento con etiquetas think, pero no hay documentacion que lo confirme. Tampoco se indica si el modelo base procede de Mistral AI o de otro autor; la licencia remite a un repositorio de mistralai, lo que sugiere una ascendencia Mistral, sin confirmar. La evidencia disponible es insuficiente para caracterizar la calidad del entrenamiento y la naturaleza del ajuste.

## Capacidades

- Generacion de texto autoregresiva (asumida por tratarse de un modelo de lenguaje; no verificada en la model card).
- Razonamiento y modo "think": el sufijo TH sugiere soporte de cadenas de razonamiento con etiquetas think, no documentado.
- Sin censura o con filtros relajados en la generacion (segun el sufijo "Uncensored").
- Tool calling / function calling: no disponible.
- Agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local avanzada en GPU con soporte FP4: el formato MXFP4 permite cargar un MoE de ~95B en un espacio de memoria muy inferior al de FP16, lo que lo hace adecuado para prototipos en hardware con unidades FP4 o con stacks de cuantizacion experimental.
- Experimentacion academica con MoE de gran capacidad: util para estudiar comportamiento de enrutamiento de expertos y calidad de generacion en un modelo con ~7B activos por token.
- Generacion de texto sin filtros en entornos de investigacion controlada: la variante "Uncensored" resulta de interes para estudios sobre alineacion, seguridad y sesgos, siempre que se cumpla la legislacion aplicable.
- Comparacion de tecnicas de cuantizacion: al existir el modelo en MXFP4, puede servir como caso de prueba frente a otras cuantizaciones (INT8, INT4, GGUF) para medir degradacion de calidad.
- Prototipado de pipelines de razonamiento con etiquetas think (si se confirma), como entrada de sistemas de rescoring o de generacion estructurada.
- Base para evaluar requisitos de hardware y rendimiento de MoE cuantizados en nuevos formatos antes de adoptarlos en produccion.

En todos los casos, el uso en produccion no esta respaldado por documentacion suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa, un MoE de ~95B en MXFP4 (aproximadamente 4 bits por parametro, con escalas de bloque) ocuparia en torno a 50-55 GB solo en pesos, mas activaciones y cache KV; esta cifra es una estimacion y no procede de la model card.
- GPU recomendadas: no disponible. El formato MXFP4 requiere soporte de microscaling FP4 en software y, para mayor rendimiento, en hardware (por ejemplo, generaciones recientes de GPU con unidades FP4). No hay confirmacion del autor sobre GPU soportadas.
- Cabe en GPU de consumo: probablemente no en tarjetas de 24 GB como la RTX 4090, dado el tamano estimado del modelo. En configuraciones multi-GPU de consumo (p. ej. dos o mas tarjetas de 24 GB) requiere comprobar la compatibilidad del stack.
- Opciones de despliegue: no disponible. MXFP4 no es un formato soportado por todas las herramientas habituales (vLLM, llama.cpp, Ollama, TGI); requiere confirmar soporte en el stack escogido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-TH-MXFP4 | ~95B (inferido) | ~7B (inferido) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas) |
| Otros MoE de rango ~90-100B/A7B con documentacion publica | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay informacion suficiente para comparar con alternativas concretas con datos verificables de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Model card vacia: no hay descripcion, pipeline, idiomas ni instrucciones de uso.
- No hay evaluaciones publicadas; la calidad del modelo resulta desconocida.
- El calificativo "Uncensored" implica ausencia o relajacion de filtros de seguridad, con riesgos de contenido ofensivo, ilegal o peligroso si se usa sin controles.
- La licencia mistral-5-ecosystem-open-weight-license puede imponer restricciones de uso comercial; debe revisarse el texto enlazado antes de cualquier despliegue.
- La cuantizacion MXFP4 introduce degradacion respecto al modelo original en precision (no medida).
- Sin datos de entrenamiento ni de ascendencia del modelo; riesgo de alucinacion y de sesgos no cuantificado.
- No hay soporte declarado de herramientas de despliegue habituales para MXFP4; conviene validar el stack antes de invertir en infraestructura.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de comunidad ni mantenimiento.

## Enlaces

- Repositorio del modelo: https://huggingface.co/neronain/NemoChonk-Nano-95B-A7B-Uncensored-TH-MXFP4
- Licencia (enlace referenciado en la model card): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Otros enlaces (paper, blog, demo, repositorio de codigo): no disponible.
