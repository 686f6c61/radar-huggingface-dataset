# Rockerleo/partial-credit-qwen3-4b

## Resumen

Partial Credit es un ajuste fino de Qwen3-4B-Instruct-2507 especializado en verificacion de afirmaciones (fact verification) con atribucion de evidencia. Desarrollado por Rockerleo para la White Circle Halo Competition (track ft-hf), el modelo recibe una afirmacion y las oraciones numeradas de una pagina fuente, y devuelve un JSON con una etiqueta de tres niveles ("supported", "partially_supported", "not_supported") junto con los identificadores de las oraciones que sirven como evidencia.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros, y se entrena mediante LoRA (r=64, 2 epocas) fusionado en los pesos base sobre el split de entrenamiento de WiCE. Su relevancia radica en que aborda la granularidad intermedia de la verificacion: no solo decide si una afirmacion esta respaldada o no, sino que distingue el caso parcialmente respaldado, algo critico en sistemas de atribucion y RAG donde la evidencia suele ser incompleta.

Frente al modelo base, el ajuste mejora el macro-F1 de 0,447 a 0,716 y la exactitud de 0,455 a 0,742 en el test de WiCE (358 afirmaciones, decodificacion greedy, media de 3 repeticiones), con un recall de "supported" de 0,766. Es un modelo pequeno y desplegable en hardware de consumo, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. El entrenamiento se realizo con LoRA de rango 64 durante 2 epocas sobre el split de entrenamiento del dataset WiCE (Wikipedia-based claim verification), y los adaptadores se fusionaron en los pesos base, por lo que el repositorio contiene un modelo completo y no un adaptador separado.

La tarea esta formulada como una clasificacion de tres clases con extraccion de evidencia: el modelo debe responder en JSON con la etiqueta y los identificadores de las oraciones que sustentan la decision. La model card indica que se debe usar el prompt exacto definido en `partial_credit/task.py` (`prompt_messages`) del repositorio de la submission y decodificacion greedy. No se documentan tecnicas adicionales como RLHF, DPO o decodificacion especulativa. Las paginas de mas de 20.000 caracteres fueron truncadas durante la evaluacion.

## Capacidades

- Verificacion de afirmaciones con tres niveles de credito parcial: "supported", "partially_supported" y "not_supported".
- Atribucion de evidencia: devuelve los identificadores de las oraciones numeradas de la pagina fuente que respaldan la etiqueta.
- Salida estructurada en JSON, apta para integracion en pipelines automatizados.
- Razonamiento sobre texto de referencia largo (paginas de Wikipedia en el entorno de evaluacion, con truncado a 20.000 caracteres).
- Herencia de las capacidades generales de instruccion y conversacion del Qwen3-4B-Instruct-2507 base.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada para este ajuste.
- Capacidades multilingues: no disponible.

## Casos de uso

- Verificacion de hechos en pipelines de RAG: dado un fragmento recuperado y una afirmacion generada por otro modelo, el modelo clasifica el grado de respaldo y devuelve las oraciones de evidencia, lo que permite filtrar respuestas no fundamentadas antes de mostrarlas al usuario.
- Auditoria de resumenes y articulos: comparar cada afirmacion de un resumen con el documento original y marcar las que estan solo parcialmente respaldadas, con trazabilidad a las oraciones concretas.
- Moderacion de contenido factual en foros o wikis: comprobar afirmaciones contra la pagina de referencia citada y generar avisos de credito parcial cuando la evidencia no es concluyente.
- Construccion de datasets de atribucion: usar el modelo para preetiquetar pares afirmacion-fuente con tres niveles y evidencia, reduciendo el coste de anotacion manual antes de la revision humana.
- Asistentes de investigacion: integrar el modelo como verificador intermedio que señala que partes de una respuesta estan sustentadas por las fuentes recuperadas y cuales requieren mas evidencia.
- Evaluacion de calidad de sistemas generativos: medir la tasa de afirmaciones no respaldadas en las salidas de un LLM comparandolas contra documentos de referencia, usando el recall de "supported" como metrica.
- Despliegue en entornos con recursos limitados: al tener 4.000 millones de parametros, puede ejecutarse en una unica GPU de consumo para tareas de verificacion por lotes.

## Benchmarks y rendimiento

Resultados en el test de afirmaciones de WiCE (358 afirmaciones, una sola semilla de entrenamiento, decodificacion greedy, media de 3 repeticiones):

| Modelo | macro-F1 | Exactitud | Falsa assurance | Recall de "supported" |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 0,447 | 0,455 | 0,146 | 0,459 |
| Partial Credit (este modelo) | 0,716 | 0,742 | 0,182 | 0,766 |

La "falsa assurance" (etiquetar como "supported" cuando la pagina es parcial o silente) no es inferior a la del modelo base en decodificacion greedy, segun la propia model card. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en FP16/BF16 para los 4.022 millones de parametros; en cuantizacion de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en FP16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Partial Credit (este modelo) | 4,02 B | no disponible | Verificacion con credito parcial y evidencia | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Instruccion general | Apache-2.0 | Hugging Face |
| WiCE baseline (Kamoi et al., EMNLP 2023) | no disponible | no disponible | Verificacion de afirmaciones en WiCE | no disponible | Paper y datos publicos |

La comparacion directa con el modelo base es la mas relevante: el ajuste mejora el macro-F1 en 0,269 puntos y la exactitud en 0,287 puntos sobre WiCE, a costa de un aumento de la falsa assurance de 0,146 a 0,182. No se dispone de datos de otros modelos especializados en verificacion con credito parcial en la informacion proporcionada.

## Limitaciones y advertencias

- Falsa assurance elevada: el modelo tiende mas que el base a etiquetar como "supported" afirmaciones que solo estan parcialmente respaldadas o no lo estan (0,182 frente a 0,146); es un riesgo critico en produccion si se usa como filtro automatico sin revision.
- Las etiquetas de WiCE son ruidosas y el modelo puede haber visto Wikipedia y WiCE durante el preentrenamiento del base, lo que puede inflar los resultados.
- Truncado de entrada: las paginas de mas de 20.000 caracteres se cortaron en la evaluacion, por lo que el comportamiento con documentos mas largos no esta caracterizado.
- Requiere el prompt exacto de `partial_credit/task.py` y decodificacion greedy; otros formatos de prompt pueden degradar el rendimiento.
- Entrenado con una sola semilla; no se reporta varianza entre semillas.
- Idiomas soportados no documentados; la evaluacion se realizo sobre WiCE (Wikipedia en ingles), por lo que el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento derivan de WiCE (anotaciones ODC-BY; texto CC BY-SA y terminos de Common Crawl), lo que impone obligaciones de atribucion y condiciones de la fuente original.
- Alucinacion: como todo modelo generativo, puede producir identificadores de oraciones inexistentes o mal formados en el JSON; conviene validar la salida contra el esquema y el rango de identificadores.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rockerleo/partial-credit-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Rockerleo/partial-credit-wice-sft
- Dataset de evaluacion: https://huggingface.co/datasets/Rockerleo/partial-credit-wice-eval
- Paper de WiCE (Kamoi et al., EMNLP 2023): no disponible en la informacion proporcionada
- Repositorio de la submission (referenciado como `partial_credit/task.py`): no disponible en la informacion proporcionada
