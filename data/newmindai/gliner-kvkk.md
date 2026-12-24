# newmindai/gliner-kvkk

## Resumen

`gliner-kvkk` es un modelo de extracción de entidades nombradas (token classification) desarrollado por newmindai, especializado en la detección de datos personales (PII) en texto en turco y orientado al cumplimiento de la KVKK, la ley turca de protección de datos. Es una conversión a ONNX del modelo `newmindai/gliner2.5-kvkk-tr-v2` (entidades únicamente, sin relaciones) diseñada para ejecutarse íntegramente en el navegador del usuario mediante WebGPU y WebAssembly, de modo que el texto sensible no abandone el dispositivo.

El repositorio se reparte en dos artefactos: un encoder mDeBERTa de 179 MB en precisión media con pesos de 4 bits (`encoder_q4f16.onnx`, requiere WebGPU con `shader-f16`) y una cabeza span de 5 MB en precisión completa (`head.onnx`, ejecutable en WebAssembly). El modelo cubre 21 etiquetas PII definidas en `manifest.json`, con un umbral de decisión configurable y un mecanismo de descarte por etiqueta (`null_logits`).

Su relevancia actual radica en que permite anonimizar o redactar documentos turcos (contratos, formularios, currículums, historiales) localmente, sin enviar los datos a un servidor. El modelo base reporta un recall estricto del 76,9 % sobre 118 documentos reales, cifra que conviene tener en cuenta antes de considerarlo una solución definitiva de anonimización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder mDeBERTa con cabeza span de GLiNER2 (zero-shot NER) |
| Parametros totales | no disponible (repo de 0,4 GB; encoder ONNX de 179 MB, cabeza de 5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana recomendada de unas 150 palabras con solapamiento de 30; maximo de 32 inicios de span por pasada |
| Tipos de cuantizacion | pesos de 4 bits en el encoder (`q4f16`, activaciones fp16); cabeza en fp32 |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_q4f16.onnx`, `head.onnx`), tokenizer.json, manifest.json con SHA-256 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER2: un encoder mDeBERTa que produce representaciones de tokens y de consultas (queries), y una cabeza que calcula `pair_logits` sobre pares etiqueta-span, junto con `indices` de candidatos, una máscara `valid` y `null_logits` por etiqueta. La agregación final selecciona, por etiqueta, un conjunto de spans sin solapamiento cuyo sigmoide supera el umbral configurado y descarta las etiquetas con `null_logits` por encima de 0.

La distribución ONNX se generó a partir de la revisión `ed6f23e310bb3353df2ef6d8ba8f54c6be8daf88` del checkpoint base. La model card indica que, a partir del 17 de diciembre de 2026, el encoder calcula las distancias entre tokens una sola vez en lugar de repetirlo en cada una de sus 12 capas. No se han publicado datos de composición del dataset, número de tokens de entrenamiento ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas zero-shot sobre 21 etiquetas PII (nombres, números y otras categorías definidas en `manifest.json`).
- Extracción de spans con detección de solapamiento: por cada etiqueta devuelve el mejor conjunto no solapado.
- Procesamiento local en navegador: encoder en WebGPU con `shader-f16` y cabeza en WebAssembly.
- Segmentación de textos largos mediante ventanas de ~150 palabras con 30 de solapamiento.
- Control de umbral y de confianza por etiqueta mediante `null_logits`.
- No soporta relaciones entre entidades (exportación solo de entidades).
- No es un modelo generativo: no hay tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe no soportada: únicamente turco.

## Casos de uso

- Redacción de PII en navegador para portales de atención ciudadana: el encoder WebGPU y la cabeza WASM permiten marcar nombres y números antes de que el formulario se envíe, sin enviar el documento a un servidor.
- Cumplimiento de KVKK en el sector sanitario turco: anonimizar informes y fichas de pacientes en el propio dispositivo del profesional antes de almacenarlos en un sistema compartido.
- Pretratamiento de datasets para entrenamiento: filtrar PII de corpus turcos de forma offline mediante procesamiento por ventanas de 150 palabras.
- Procesamiento de currículums y candidaturas: detectar nombres y datos de contacto en lotes de CV turcos, con la ventaja de que los datos no salen de la máquina del reclutador.
- Generación de versiones anonimizadas de contratos y correspondencia jurídica: aplicar extracción de spans con umbral ajustable y revisión humana posterior sobre textos en los que no se puede asumir cobertura total.
- Búsqueda de deriva en producción: comparar los spans detectados entre versiones del encoder (la model card reporta una mejora de 40,0 s a 20,3 s en 166 documentos sintéticos) para validar cambios de release.
- Escaneado de documentos de negocio en navegador para auditoría interna: la build previa cubrió 493 de 497 nombres y números conocidos en 166 documentos sintéticos empresariales con umbral 0,1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible para este modelo. Los únicos datos expuestos en la model card proceden de conjuntos sintéticos y de la ficha del modelo original:

| Prueba | Resultado |
|---|---|
| Recall estricto (modelo base, 118 documentos reales) | 76,9 % |
| 166 documentos sintéticos turcos (umbral 0,1, build de 17-12-2026) | 490 de 497 nombres y números detectados; 20,3 s en un Mac M4 (40,0 s antes) |
| 166 documentos sintéticos con patrones numéricos y búsqueda añadida (Chromium 156, build previa, umbral 0,1) | 493 de 497 nombres y números detectados |
| Equivalencia con el modelo original | entidades idénticas en nueve textos inventados con umbral 0,5 |

## Requisitos de hardware

- Tamaño de artefactos: encoder 179 MB (4 bits, fp16) y cabeza 5 MB (fp32); repo completo de 0,4 GB.
- Ejecución en navegador: WebGPU con soporte de `shader-f16` para el encoder; WebAssembly para la cabeza. El encoder no carga sin WebGPU porque su embedding de 4 bits no tiene kernel de CPU en ONNX Runtime Web.
- ONNX Runtime Web 1.31.1: la cabeza en WebGPU produce spans corruptos, así que debe ejecutarse en WebAssembly.
- GPU de servidor: no se han publicado pruebas fuera del navegador ni cifras de VRAM, latencia o throughput en GPU dedicadas (no disponible).
- En GPU de consumo: el requisito mínimo documentado es un navegador con WebGPU y `shader-f16`; no hay lista de modelos de GPU validados ni prueba en otras GPUs o navegadores.
- Despliegue: exportación ONNX para ONNX Runtime (Web). No se documentan scripts para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de clasificación de tokens, la vía natural es ONNX Runtime más que un motor de generación.
- Rendimiento medido: 166 documentos sintéticos turcos procesados en 20,3 segundos en un Mac M4 (aproximadamente 0,12 s por documento), con ventanas de 150 palabras.

## Comparativa con modelos similares

No se dispone de datos publicados para comparar directamente con alternativas; los únicos puntos de contraste que aporta la model card son con el propio modelo base y con la build anterior:

| Modelo | Formato | Ejecución | Recall reportado | Licencia |
|---|---|---|---|---|
| gliner-kvkk (esta ficha) | ONNX q4f16 + fp32 | Navegador (WebGPU/WASM) | 490/497 en 166 docs sintéticos | Apache 2.0 |
| newmindai/gliner2.5-kvkk-tr-v2 | Original (no cuantizado) | Servidor / Python | 76,9 % estricto en 118 docs reales | Apache 2.0 |
| Build previa del ONNX | ONNX | Navegador | 493/497 en 166 docs sintéticos con patrones añadidos | Apache 2.0 |

Otras alternativas de PII en turco o modelos GLiNER comparables: no disponible.

## Limitaciones y advertencias

- Cobertura incompleta: el propio autor advierte de que el modelo pasa por alto algunos datos personales, por lo que un texto procesado no puede considerarse anónimo.
- Todas las cifras de la model card sobre el modelo ONNX se obtuvieron con documentos sintéticos; el dato de en 118 documentos reales (76,9 % de recall estricto) pertenece al modelo base.
- Solo turco. El texto debe tokenizarse con la expresión de GLiNER2 en minúsculas y añadir un punto final si no termina en `.`, `!` o `?`.
- Ventanas largas reducen el recuerdo: el modelo pondera como máximo 32 inicios de span por pasada, de modo que ventanas más amplias que 150 palabras devuelven menos entidades.
- Restricción de infraestructura: sin WebGPU con `shader-f16` el encoder no carga; la cabeza debe ir en WebAssembly porque en WebGPU con ONNX Runtime Web 1.31.1 produce spans rotos.
- Solo se probó en un Mac M4 y en Chromium 156; no hay validación en otras GPUs ni navegadores.
- Licencia Apache 2.0: permite uso comercial y modificación, pero persiste el riesgo de clasificar datos sensibles por debajo del umbral.
- Al ser un modelo de extracción de spans con umbral, requiere calibración por dominio; el umbral 0,1 usado en las pruebas sintéticas puede no transferirse a documentos reales.
- Sesgos: no se han publicado análisis de sesgos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/newmindai/gliner-kvkk
- Modelo base: https://huggingface.co/newmindai/gliner2.5-kvkk-tr-v2
