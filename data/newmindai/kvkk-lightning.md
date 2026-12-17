# newmindai/KVKK-lightning

## Resumen

KVKK-lightning es un modelo de etiquetado de tokens (token classification) desarrollado por newmindai para detectar datos personales (PII) en texto en turco directamente en el dispositivo del usuario, en el navegador y sin GPU. Su nombre hace referencia a la KVKK (Ley turca de Protección de Datos Personales, equivalente al RGPD europeo), y su objetivo es facilitar el cumplimiento normativo en aplicaciones que procesan texto en turco sin enviar los datos a servidores externos.

El modelo es una red LSTM bidireccional de una sola capa con aproximadamente 2,3 millones de parámetros, exportada a ONNX en cuantización de 8 bits con un tamaño de 2,3 MB. Está diseñado explícitamente para funcionar junto con listas de palabras y reglas, no de forma autónoma: el repositorio incluye `lists.json` (36 KB) con nombres y apellidos comunes, sufijos de empresas, palabras de direcciones, empresas conocidas y el vocabulario de caracteres que el modelo reconoce.

Su relevancia radica en que ofrece una solución de privacidad por diseño (edge computing) para una tarea regulada: la detección de PII en turco con un modelo lo suficientemente pequeño para ejecutarse en WebAssembly con un solo hilo. Para casos que requieran mayor precisión, el autor remite a un modelo hermano de mayor tamaño, `newmindai/gliner-kvkk`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM bidireccional de 1 capa |
| Parametros totales | ~2,3 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa texto dividido en palabras; sin límite explícito documentado) |
| Tipos de cuantizacion | ONNX 8 bits (INT8) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`tagger.onnx`, 2,3 MB) |

## Arquitectura y entrenamiento

El modelo es una LSTM bidireccional de una sola capa con unos 2,3 millones de parámetros. Recibe tres tensores por lote de palabras: `chars` con forma `[1, n, 16]`, `hashes` con forma `[1, n, 3]` (int64) y `flags` con forma `[1, n, 13]` (float32). La salida es `chances` con forma `[1, n, 11]`: una probabilidad de "ninguna entidad" y, para cada una de las cinco categorías (persona, empresa, dirección, fecha o lugar de nacimiento, y número), una probabilidad de inicio y otra de continuación de la entidad.

El preprocesado de entrada (construcción de `chars`, `hashes` y `flags`) se realiza con el mismo código que durante el entrenamiento, pero ese código no está incluido en el repositorio. El modelo se apoya en dos umbrales documentados en `manifest.json`: `hide` (0,3), probabilidad a partir de la cual una palabra se oculta basándose solo en la predicción del modelo, y `likely` (0,05), umbral cuando una lista de palabras indica que la palabra es probablemente una entidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Detección de entidades nombradas de tipo PII en texto en turco: personas, empresas, direcciones, fechas o lugares de nacimiento, y números.
- Etiquetado a nivel de token con probabilidades de inicio y continuación por categoría.
- Integración con listas de palabras y reglas externas (`lists.json`) para mejorar la precisión mediante los umbrales `hide` y `likely`.
- Ejecución en el navegador mediante WebAssembly con un solo hilo y sin GPU.
- Procesamiento local en el dispositivo, sin envío de datos a servidores externos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Cumplimiento de la KVKK en formularios web: el modelo puede ejecutarse en el navegador del usuario para detectar y enmascarar nombres, direcciones o números de identificación antes de que el texto se envíe a un backend, reduciendo la exposición de datos personales.
- Anonimización de documentos en turco en el cliente: integrado en una aplicación de edición de texto, permite resaltar entidades PII en tiempo real sin depender de servicios en la nube.
- Filtrado previo en pipelines de atención al cliente: al procesar transcripciones o mensajes en turco, el modelo puede marcar entidades antes de almacenarlas en un CRM, cumpliendo con requisitos de minimización de datos.
- Detección de PII en correos electrónicos o chats corporativos: al ejecutarse en WebAssembly con un solo hilo y 2,3 MB, es viable en extensiones de navegador o clientes de correo que necesitan una primera pasada rápida.
- Preprocesado para modelos mayores: el autor lo plantea como complemento de `newmindai/gliner-kvkk`; KVKK-lightning puede actuar como filtro de primera línea para decidir qué fragmentos requieren un modelo más preciso.
- Cumplimiento en entornos con requisitos de soberanía de datos: organizaciones turcas que no pueden enviar texto a APIs externas pueden desplegar el modelo localmente en el navegador o en dispositivos de borde.
- Enmascarado de datos en registros de aplicaciones: antes de escribir logs en turco, el modelo puede señalar entidades para su redacción automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en cuantización ONNX de 8 bits (el archivo del modelo pesa 2,3 MB).
- GPU recomendadas: no requiere GPU; está diseñado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; el autor indica ejecución en WebAssembly con un solo hilo.
- Opciones de despliegue: ONNX Runtime (incluido WebAssembly en navegador), con soporte para un solo hilo. No se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVKK-lightning | ~2,3 M | no disponible | Token classification (PII en turco) | Apache 2.0 | Hugging Face, ONNX |
| newmindai/gliner-kvkk | no disponible | no disponible | Detección de PII en turco (mayor precisión según el autor) | no disponible | Hugging Face |
| Modelos NER multilingües basados en transformers (p. ej. familia XLM-R) | cientos de millones | 512 tokens típicamente | NER multilingüe | variable | Hugging Face |

La comparativa se limita a los datos disponibles: el autor recomienda `newmindai/gliner-kvkk` como alternativa más grande y cuidadosa, pero no se proporcionan parámetros ni benchmarks de ese modelo en la información disponible.

## Limitaciones y advertencias

- El modelo está diseñado para funcionar junto con listas de palabras y reglas, no de forma autónoma; su uso aislado puede degradar la precisión.
- El código de preprocesado de entrada no está incluido en el repositorio, lo que dificulta la reproducción exacta de la inferencia sin acceso al código de entrenamiento.
- Solo soporta turco; no hay evidencia de capacidades multilingües.
- No se han publicado benchmarks, por lo que no es posible evaluar su precisión frente a alternativas.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de entidades, atenuado por los umbrales `hide` y `likely`.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento normativo (KVKK) depende de la implementación completa, no solo del modelo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/newmindai/KVKK-lightning
- Modelo hermano recomendado por el autor: https://huggingface.co/newmindai/gliner-kvkk
