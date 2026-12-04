# yuSSelSelim/ayas-duzeltici-8b-lora

## Resumen

Ayas-Düzeltici 8B es un adaptador LoRA (r=32) entrenado sobre el modelo base Qwen/Qwen3-8B para la corrección ortográfica y gramatical del turco. Lo desarrolla el usuario yuSSelSelim y su objetivo es corregir errores tipicos de escritura en turco: erratas de teclado Q/F, caracteres turcos ausentes (ç, ğ, ı, ö, ş, ü), errores en las particulas de/da/ki/mi, armonia vocálica en sufijos, abreviaturas y expresiones coloquiales, siguiendo las normas de la Türk Dil Kurumu (TDK). El adaptador no sustituye al modelo base: se carga junto a Qwen3-8B mediante PEFT o vLLM.

El modelo resuelve un problema concreto y acotado: la normalizacion de texto turco en pipelines de produccion, donde la calidad ortografica afecta a busqueda, moderacion o atencion al cliente. Segun la model card, el adaptador alcanza un 93,4 % de coincidencia exacta de frase en un conjunto realista de 316 frases y un 97,3 % en un examen retenido de 150 frases, frente al 62,3 % y 63,3 % del Qwen3-8B sin adaptar. El flujo completo del repositorio (reglas previas, modelo, proteccion morfologica con zeyrek, reparador ortografico y reglas TDK) eleva la cifra al 95,9 % en el conjunto realista.

Es relevante ahora porque demuestra un patron habitual en IA open source: adaptar un modelo generalista de 8B a una tarea linguistica estrecha con un LoRA pequeno (0,4 GB de pesos) y un dataset curado de 235.318 ejemplos, obteniendo mejoras sustanciales sobre el modelo base y sobre alternativas mucho mayores (Qwen3-27B FP8, con 81,0 % y 82,0 % en los mismos conjuntos). La licencia Apache-2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-8B; r=32, alpha=64, aplicado a todas las capas lineales |
| Parametros totales | No disponible para el adaptador (el modelo base Qwen3-8B tiene 8,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B); la entrada recomendada es una sola frase de hasta 400 caracteres |
| Tipos de cuantizacion | bf16 para el adaptador; existe una version MLX 4-bit del flujo completo (ayas-duzeltici-8b-mlx-4bit) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors/GGUF segun el repositorio de Qwen |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 insertado en todas las capas lineales de Qwen/Qwen3-8B (revision b968826d9c46dd6066d109eabc6255188de91218). El modelo base es un transformer decoder denso de la familia Qwen3, con modo de razonamiento desactivable; la model card indica que para esta tarea debe usarse con el modo de pensamiento desactivado (enable_thinking=False) y temperatura 0, lo que implica decodificacion determinista.

El entrenamiento uso 235.318 ejemplos compuestos por el split de entrenamiento de GECTurk (excluyendo el conjunto de test), frases de la Wikipedia en turco y frases oficiales y coloquiales generadas con Qwen3-27B y filtradas por auto-consistencia. Se anadieron ejemplos sinteticos generados por codigo para erratas de teclado Q/F, ausencia de caracteres turcos, particulas de/da/ki/mi, abreviaturas, armonia de sufijos, registros dialectales y errores frecuentes. Los objetivos se limpiaron con las reglas de la TDK. El entrenamiento duro 7.350 pasos (aproximadamente una epoca) con learning rate 2e-4 sobre una AMD Instinct MI300X. El sistema prompt de entrenamiento esta fijado en la model card y debe reutilizarse en inferencia.

## Capacidades

- Correccion ortografica en turco: erratas de teclado Q/F, caracteres turcos ausentes, errores comunes segun la TDK.
- Correccion gramatical: armonia vocalica y de sufijos, particulas de/da/ki/mi, concordancias.
- Normalizacion de abreviaturas y sufijos numericos.
- Correccion de expresiones coloquiales y de registro en correspondencia oficial.
- Preservacion del texto correcto: segun la model card, no introduce cambios innecesarios en frases ya correctas (0/106 y 0/61 en el flujo completo).
- Generacion de texto conversacional (pipeline text-generation), aunque su uso previsto es la correccion.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- Multilingue: solo turco.

## Casos de uso

- Normalizacion de texto en buscadores: corregir consultas de usuarios con erratas antes de indexarlas o enviarlas al motor de busqueda, mejorando la tasa de coincidencia en turco.
- Moderacion y clasificacion de contenido: limpiar comentarios y mensajes de usuario antes de pasarlos a clasificadores o filtros, reduciendo falsos negativos por errores ortograficos.
- Atencion al cliente automatizada: preprocesar mensajes entrantes en turco para que el chatbot o el sistema de tickets reciba texto normalizado y pueda interpretar la intencion con mayor fiabilidad.
- Correccion de correspondencia oficial: el adaptador esta entrenado con frases de registro formal y aplica reglas TDK, adecuado para revisar correos y documentos administrativos antes de su envio.
- Enriquecimiento de datasets: limpiar corpus turcos extraidos de web o redes sociales (Wikipedia, foros) antes de usarlos para entrenar otros modelos o para analisis linguistico.
- Integracion en editores y herramientas de escritura: como servicio de correccion en un IDE, procesador de textos o extension de navegador, usando vLLM con el adaptador cargado y el pipeline ayas-duzelt para segmentar textos largos en frases.
- Pipelines de CI/CD de contenido: validacion automatica de textos turcos en repositorios de documentacion o en flujos de publicacion, con el flujo completo del repositorio para maxima precision.

## Benchmarks y rendimiento

Datos publicados en la model card (porcentaje de frases con coincidencia exacta completa, conjuntos escritos a mano):

| Sistema | Realista (316) | Examen-2 (150, no usado en desarrollo) | Cambios innecesarios en frases correctas |
|---|---|---|---|
| Qwen3-8B (base, solo modelo) | 62,3 | 63,3 | 18/106 · 12/61 |
| Qwen3-27B FP8 (solo modelo) | 81,0 | 82,0 | 12/106 · 3/61 |
| Ayas-Düzeltici (solo modelo, bf16) | 93,4 | 97,3 | 1/106 · 0/61 |
| Ayas-Düzeltici (flujo completo, MLX 4-bit) | 95,9 | 97,3 | 0/106 · 0/61 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que la tarea evaluada es especifica de correccion ortografica en turco.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,4 GB; el modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB, y en cuantizacion 4-bit unos 5-6 GB (estimacion a partir del tamano del modelo base, no confirmada en la model card).
- GPU recomendadas: AMD Instinct MI300X fue la usada en entrenamiento; para inferencia, A100 o H100 para bf16 con vLLM. En consumer, una RTX 4090 (24 GB) permite bf16 con margen, y GPUs de 8-12 GB pueden usar cuantizacion 4-bit.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas usando cuantizacion; en bf16 se recomienda 16-24 GB.
- Opciones de despliegue: vLLM con --enable-lora --max-lora-rank 32 y --lora-modules, PEFT, y MLX 4-bit para Mac (ayas-duzeltici-8b-mlx-4bit). El repositorio incluye el cliente ayas-duzelt que consume la API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada; con temperatura 0 y entradas de una sola frase (hasta 400 caracteres) el coste por peticion es bajo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ayas-Düzeltici 8B (LoRA) | 8,2 B (base) + adaptador | No disponible | 93,4 / 97,3 % exact-match (solo modelo) | Apache-2.0 | Hugging Face |
| Qwen3-8B (base) | 8,2 B | No disponible | 62,3 / 63,3 % | Apache-2.0 | Hugging Face |
| Qwen3-27B FP8 | 27 B | No disponible | 81,0 / 82,0 % | Apache-2.0 | Hugging Face |

La comparativa se limita a los sistemas medidos en la propia model card; no se dispone de datos de otros correctores ortograficos turcos (por ejemplo, modelos especializados tipo GECTurk) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrada pensada para una sola frase de hasta 400 caracteres; los textos largos deben segmentarse con el flujo del repositorio, no enviarse directamente.
- Requiere el sistema prompt exacto de entrenamiento y el modo de pensamiento desactivado con temperatura 0; usarlo de otra forma puede degradar los resultados.
- El mejor rendimiento se obtiene con el pipeline completo (reglas, modelo, zeyrek, reparador ortografico, proteccion de direcciones y reglas TDK), no con el adaptador aislado.
- Solo cubre turco; no es un modelo multilingue ni un corrector general.
- Riesgo de alucinacion y de cambios de significado en frases ambiguas o fuera de distribucion (textos muy tecnicos, jerga no vista en entrenamiento).
- Sesgos: el entrenamiento incluye frases generadas por otro modelo (Qwen3-27B) y datos de Wikipedia, lo que puede introducir sesgos de registro o de variedad linguistica.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-8B y las fuentes de datos (Wikipedia CC BY-SA 4.0, GECTurk Apache-2.0) imponen obligaciones de atribucion recogidas en el archivo NOTICE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de terceros sobre los resultados publicados.
- No soporta tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuSSelSelim/ayas-duzeltici-8b-lora
- Version MLX 4-bit: https://huggingface.co/yuSSelSelim/ayas-duzeltici-8b-mlx-4bit
- Repositorio del proyecto (codigo, reglas, mediciones): https://github.com/yuSSelSelim/ayas-duzeltici
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
