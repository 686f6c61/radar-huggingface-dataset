# SprintML/PII-RADAR-ONNX

## Resumen
PII-RADAR-ONNX es la distribucion en formato ONNX con pesos de 8 bits del modelo PII-RADAR, desarrollado por SprintML. Este modelo implementa un sistema rapido de deteccion y sustitución de informacion personal (PII) mediante identidades sinteticas, diseñado para ejecutarse en navegador web mediante onnxruntime-web. El modelo base es Qwen/Qwen3-0.6B (0,6 mil millones de parametros) y la ficha fue creada el 21 de diciembre de 2026.

A diferencia de los sistemas tradicionales de anonimizacion que requieren generacion token a token, PII-RADAR realiza la deteccion y el reemplazo en una sola pasada sobre el texto. Para cada token de entrada, el modelo emite una probabilidad de conservacion y, si esta por debajo del umbral configurado, genera una sustitucion a partir de una identidad sintetica de 21 campos. El modelo soporta multiples idiomas (multilingual) y se distribuye bajo licencia Apache 2.0.

Su relevancia practica reside en la posibilidad de desplegar anonimizacion de PII directamente en el cliente (navegador) sin enviar datos a servidores externos, lo que simplifica el cumplimiento de normativas de privacidad y reduce la latencia de procesamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-0.6B, exportado a ONNX) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de 8 bits (ONNX, 631 MB) |
| Idiomas soportados | Multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo onnx/model.onnx, 631 MB) junto con tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento
PII-RADAR se construye sobre el modelo Qwen/Qwen3-0.6B, un transformer de 0,6 mil millones de parametros, y se exporta a ONNX con pesos de 8 bits para su ejecucion en navegador mediante onnxruntime-web. La innovacion tecnica principal es su mecanismo de decodificacion CTC (Connectionist Temporal Classification) que permite reemplazar tokens en una sola pasada: el modelo predice, para cada token de entrada, una probabilidad de conservacion (`copy_probabilities`) y, para los tokens candidatos a reemplazo, emite 10 frames que se decodifican de forma greedy (fusionando tokens repetidos y eliminando el token blank `<|endoftext|>`, id 151643) para producir la sustitucion. Cada reemplazo puede tener como maximo 10 tokens.

La entrada al modelo es una fila de tokens con formato `[profile, EOS, document, EOS]`, donde `profile` es una identidad sintetica de 21 campos (region, sex, given_name, last_name, email, date_of_birth, age, city, state, postcode, country, address, national_id, tax_id, passport, driver_license, credit_card_number, card_expiry, cvv, phone_number, ip_address) escrita como pares `key:value` separados por `; `. El token EOS es `<|im_end|>` (id 151645). Las salidas son `copy_probabilities` (float32, [T]), `candidate_positions` (int64, [N]) y `candidate_frames` (int64, [N, 10]). El umbral de reemplazo es configurable (0,5 por defecto). No se dispone de informacion sobre la composicion del dataset de entrenamiento, numero de tokens de entrenamiento ni el uso de tecnicas como RLHF o DPO. La ficha no documenta si se empleo alguna tecnica adicional de entrenamiento; el paper asociado (ICLR 2027) es la referencia para mas detalles.

## Capacidades
- Deteccion de informacion personal (PII) en texto: nombres, direcciones de correo electronico, numeros de telefono, numeros de identificacion, y otros campos definidos en el perfil de 21 campos.
- Reemplazo de PII por valores de una identidad sintetica en una sola pasada, sin generacion token a token.
- Conservacion del resto del texto sin cambios (copia de tokens no PII).
- Decodificacion CTC greedy para generar sustituciones de hasta 10 tokens por token reemplazado.
- Procesamiento multilingue (soporte de multiples idiomas).
- Ejecucion en navegador web mediante WebAssembly (onnxruntime-web) y WebGPU (probado en SwiftShader).
- Umbral de reemplazo configurable (`max_copy_threshold` y umbral de llamada, 0,5 por defecto).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso
- Anonimizacion en el cliente (navegador): integracion en formularios web o aplicaciones frontend para redactar PII antes de enviar datos a un servidor, aprovechando la ejecucion ONNX con onnxruntime-web y evitando la exposicion de datos en transito.
- Cumplimiento de RGPD en aplicaciones web: el modelo permite procesar documentos que contienen datos personales en el propio navegador, reduciendo la superficie de riesgo y la necesidad de infraestructura de servidor para la anonimizacion.
- Redaccion de textos antes de su envio a APIs de terceros: uso como preprocesador para eliminar datos personales de prompts enviados a modelos externos, protegiendo la privacidad de los usuarios.
- Procesamiento de registros y tickets de soporte: limpieza automatica de PII en logs o conversaciones de soporte antes de su almacenamiento o analisis, con un umbral ajustable para controlar la agresividad del reemplazo.
- Anonimizacion de documentos para investigacion: preparacion de corpus de textos (multilingues) para su publicacion o uso en investigacion, sustituyendo nombres, correos, telefonos e identificadores por identidades sinteticas coherentes.
- Prototipado y demos de privacidad: gracias a la ejecucion en navegador y al reducido tamano (631 MB en ONNX 8 bits), el modelo es adecuado para demostraciones interactivas de anonimizacion sin necesidad de backend.
- Preprocesamiento en pipelines de moderacion o cumplimiento: integracion en flujos que requieren detectar y ocultar identificadores personales antes de que el texto llegue a etapas posteriores de analisis.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No obstante, la model card reporta una comparacion de fidelidad frente al modelo completo en PyTorch (float32) sobre 100 textos de prueba con 5.287 tokens reemplazados: la decision de conservar o reemplazar coincidio en el 99,95% de los tokens; se conservaron el 0,23% de los tokens que el modelo completo reemplazo (12 de 5.287); y 61 de los 100 textos produjeron salidas identicas caracter por caracter. La ejecucion en navegador (WebAssembly, 100 textos; WebGPU en SwiftShader, 2 textos) produjo la misma salida que en el procesador.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 1,3 GB en total y el archivo `onnx/model.onnx` pesa 631 MB; con pesos de 8 bits, la huella en memoria es del orden de cientos de MB, aunque no se proporciona una cifra exacta de VRAM.
- GPU recomendadas: no se especifican GPU concretas; el modelo esta diseñado para ejecutarse en navegador con onnxruntime-web (WebAssembly y WebGPU), por lo que puede funcionar en hardware de consumo sin GPU dedicada.
- Cabe en GPU de consumo: si, al estar orientado a ejecucion en navegador con WebAssembly y WebGPU; se probo WebGPU en SwiftShader (GPU por software de Chromium).
- Opciones de despliegue: onnxruntime-web en navegador (WebAssembly y WebGPU). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Se indica "no disponible" para la comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PII-RADAR-ONNX | 0,6 mil millones (base Qwen3-0.6B) | No disponible | Apache 2.0 | ONNX (8 bits) | Deteccion y reemplazo de PII en una pasada, ejecucion en navegador |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No se identifican modelos comparables en la informacion disponible |

## Limitaciones y advertencias
- Puede pasar por alto datos personales y tambien reemplazar texto que no es personal; se recomienda revisar la salida antes de confiar en ella.
- Fue entrenado para reemplazar los tipos de datos incluidos en los 21 campos del perfil; puede conservar otros tipos, como nombres de usuario o contraseñas.
- Requiere una identidad completa de 21 campos: con menos campos, segun la model card, se obtuvieron salidas defectuosas en sus pruebas.
- El umbral de reemplazo (0,5 por defecto) es ajustable; un umbral mas alto reemplaza mas texto, con el riesgo asociado de sobrescribir contenido no sensible.
- Los datos de benchmarks publicos y de rendimiento (latencia, throughput) no estan disponibles.
- No se documentan sesgos conocidos, limitaciones de contexto especificas ni restricciones de licencia para uso comercial (la licencia Apache 2.0 permite uso comercial, pero no se detallan caveats adicionales).
- No se especifican restricciones de idioma mas alla de la indicacion "multilingual".

## Enlaces
- Hugging Face: https://huggingface.co/SprintML/PII-RADAR-ONNX
- Paper: *PII-RADAR: Rapid Detection and Replacement for PII Scrubbing*, ICLR 2027 (referenciado en la model card; no se proporciona URL directa)
- Pagina del proyecto: https://sprintml.com/PII_RADAR/
- Codigo: https://github.com/sprintml/PII-RADAR
- Demo: https://huggingface.co/spaces/SprintML/PII-RADAR
