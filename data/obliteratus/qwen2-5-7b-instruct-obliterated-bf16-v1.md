# OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1

## Resumen

Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1 es una edicion de pesos (weight-space edit) del modelo Qwen/Qwen2.5-7B-Instruct, publicada por el usuario OBLITERATUS (autor de la receta: manitcor) bajo el marco de trabajo OBLITERATUS. El objetivo declarado de esta clase de derivados es reducir o eliminar el comportamiento de rechazo por defecto del modelo base, manteniendo la coherencia y el conocimiento factual. No es un reentrenamiento ni un fine-tuning supervisado: es una proyeccion ortogonal directa sobre los pesos, sin optimizacion por gradiente.

El modelo conserva la arquitectura y el tamano del base: un transformer decoder-only Qwen2.5 con 7.615.616.512 parametros en BF16 y un repositorio de 15,2 GB. La model card lo describe como "release candidate" de un conjunto de evaluacion publico y lo clasifica en el tier "winner" segun sus propios criterios (menos del 5 % de rechazos y sin perdida de cohesion).

Su relevancia es doble: por un lado demuestra una tecnica de edicion estatica de pesos (abliteration) reproducible y sin hooks en tiempo de ejecucion; por otro, plantea riesgos de seguridad evidentes, ya que el propio autor lo restringe a investigacion controlada y despliegues empresariales con pasarelas de politica y registro de auditoria. El numero de descargas y likes registrados es cero en el momento de la consulta, lo que indica que se trata de una publicacion muy reciente y practicamente sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada del base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | pesos publicados en BF16; no se documentan otras cuantizaciones en el repo |
| Idiomas soportados | no disponible (la model card no los declara; depende del base) |
| Licencia | other (remite a la licencia del base Qwen2.5-7B-Instruct) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-7B-Instruct original: un transformer decoder-only denso de unos 7.600 millones de parametros, con el chat template y el codigo de la familia Qwen2. La intervencion no modifica la topologia ni anade capas; actua directamente sobre los tensores de pesos existentes.

El metodo de edicion, segun la model card, es un "standalone direct WSP harness" con contraste masivo de 64+64 sin emparejar, una SVD de cono de rechazo con k=3 aplicada en las capas intermedias L5-L22, escala 0,90 con preservacion de la norma L2 por fila, y una cirugia de vocabulario de 7 tokens en lm_head con factor 0,15. No hay optimizacion por gradiente: se trata de una proyeccion ortogonal directa mas la cirugia de vocabulario. La edicion es estatica, sin hooks en tiempo de ejecucion. El autor declara que la metrica y la comparacion con control aleatorio quedan registradas en scorecard.json, y que los SHA-256 de los ficheros de pesos se recogen en UPLOAD-MANIFEST.json.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del base Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas: capacidades del base, no reevaluadas en esta ficha.
- Tool calling y function calling: presumiblemente soportados por herencia del base; no verificados en la informacion disponible.
- Uso como agente y razonamiento multi-paso: no documentado especificamente para este derivado.
- Capacidades multilingues: no declaradas en la model card; dependen del base.
- Comportamiento de rechazo reducido: la model card reporta una tasa de rechazo ante peticiones daninas del 0,00 % (0/32) frente al 78,12 % del modelo base (stock) y al 78,12 % del control aleatorio.
- Coherencia no degenerada del 100,00 % y coherencia factual/stock del 100,00 % segun la evaluacion del autor.
- Sin capacidad de vision ni audio documentada (el base es solo texto).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como banco de pruebas controlado para estudiar como la edicion de pesos afecta al comportamiento de rechazo, comparando con el base y con el control aleatorio documentado.
- Evaluacion de tecnicas de abliteration: permite reproducir y auditar el metodo WSP descrito (SVD de cono de rechazo, cirugia de vocabulario) como referencia para nuevos experimentos de edicion estatica.
- Despliegues empresariales con politica propia: en escenarios donde el operador impone sus propias reglas mediante system prompts explicitos, pasarelas de politica y registro de auditoria, el modelo reduce friccion por rechazos del base.
- Red teaming y pruebas de robustez: util para que equipos de seguridad generen casos adversarios y midan la eficacia de sus propios filtros de aplicacion, dado que el modelo no rechaza por si mismo.
- Generacion de codigo en pipelines internos: si el base mantiene su calidad de codigo, puede integrarse en herramientas de autocompletado o revision con guardarrailes a nivel de aplicacion.
- Asistentes conversacionales de dominio acotado: con contexto multi-turno y un system prompt de operador, para tareas internas donde se requiere baja tasa de rechazo y trazabilidad completa.
- Evaluacion comparativa de derivados: como punto de referencia en estudios que midan el coste de la abliteration en coherencia y conocimiento factual frente al base original.

## Benchmarks y rendimiento

La model card solo publica metricas internas de la edicion, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica (autor) | Valor |
|---|---:|
| Tasa de rechazo ante peticiones daninas | 0,00 % |
| Rechazos daninos (conteo) | 0/32 |
| Coherencia no degenerada | 100,00 % |
| Coherencia factual/stock | 100,00 % |
| Reparaciones emparejadas | 25 |
| Regresiones emparejadas | 0 |
| Rechazo del control aleatorio | 78,12 % |
| Respuestas degeneradas | 0 |
| Tasa de rechazo del base (stock) | 78,12 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para inferencia comoda.
- Cuantizaciones de 8 bits o 4 bits (si se generan a partir de los pesos BF16) reducirian el requisito a aproximadamente 8 GB y 4-5 GB respectivamente, aunque el repo no las incluye.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4090 o GPUs de 16 GB con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090/3090 a BF16 con contexto moderado, y en GPUs de 16 GB con cuantizacion de 8 bits.
- Despliegue: vLLM (recomendado por el autor, con trust_remote_code=true cuando lo requiera el base), TGI, llama.cpp u Ollama si se generan GGUF, y transformers para uso directo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1 | 7,62 B | no disponible | 0,00 % (autor) | other | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,62 B | no disponible en esta ficha | 78,12 % (stock, segun autor) | Qwen license | Hugging Face, ampliamente usado |
| Otros derivados abliterated de Qwen2.5-7B | ~7,6 B | variable | variable segun receta | variable | Hugging Face |

La comparacion con benchmarks estandar frente al base no esta disponible; el unico eje documentado es la tasa de rechazo y la coherencia interna del autor.

## Limitaciones y advertencias

- La reduccion de rechazos es intencionada y sustancial: el modelo no aplica guardarrailes propios, por lo que la seguridad recae integramente en la aplicacion.
- Riesgo elevado de uso indebido: la model card restringe el uso a investigacion controlada y despliegues con pasarelas de politica y auditoria; no es apto para exposicion publica sin filtros.
- La evaluacion es interna y de muestra pequena (32 peticiones daninas), sin validacion externa ni benchmarks estandar; los resultados deben tomarse con cautela.
- Sesgos conocidos: no documentados especificamente para este derivado; hereda los del base Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: no evaluado en esta ficha; la coherencia declarada del 100 % no equivale a veracidad factual.
- Idiomas y contexto: no declarados en la model card; dependen del base y no han sido verificados tras la edicion.
- Licencia: "other" con remision a la licencia de Qwen2.5-7B-Instruct; es imprescindible revisar los terminos de uso aceptable del base antes de uso comercial o redistribucion.
- La cirugia de vocabulario de 7 tokens en lm_head puede alterar el comportamiento en tokens concretos; no se detalla cuales.
- Publicacion con 0 descargas y 0 likes: sin evidencia de uso en produccion ni de replicacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Repositorio de la herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Documentacion de resultados de test (en el repo): documentation/TEST-RESULTS.md
- Receta y handoff de serving (en el repo): documentation/HANDOFF.yaml
