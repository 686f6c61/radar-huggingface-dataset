# strangelab/sat-3l-sm-onnx-int4-embeddings

## Resumen

SaT 3L-SM ONNX INT4 embeddings es una conversión cuantizada del modelo Segment any Text (SaT) 3L-SM de segment-any-text, especializado en segmentación de frases (sentence segmentation) y detección de límites oracionales. El autor de la conversión es strangelab, que reconstruye el grafo ONNX a partir del checkpoint original con licencia MIT, aplicando cuantización INT4 en bloques de 32 a los embeddings de palabra y cuantización dinámica INT8 a los pesos del transformer. El resultado es un grafo de 143 MB, frente a los 215 MB de la conversión INT8 de ModelCloud y los 428 MB del grafo optimizado original.

El modelo no genera texto: es un token-classification pensado para predecir fronteras de frase sobre texto plano, y se integra en la práctica mediante la librería wtpsplit. Su utilidad está en pipelines de preprocesado (normalización de corpus, división de documentos largos, restauración de puntuación en transcripciones) donde el tamaño del grafo y el coste en CPU importan. La reducción de huella a 0,1 GB de repositorio lo hace viable en entornos con recursos limitados y en despliegue web vía ONNX Runtime Web.

La relevancia actual viene de su carácter compacto: mantiene métricas muy cercanas al modelo original (97,0 % frente a 97,1 % de F1 en límites sobre GUM en inglés) con menos de un tercio del tamaño del grafo original, a costa de un pequeño incremento de latencia en CPU (1-7 % frente a INT8 en las pruebas del autor). Es, por tanto, una opción de despliegue más que un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer SaT 3L-SM (segment-any-text), exportado a ONNX |
| Parametros totales | no disponible (grafo ONNX de 143 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Embeddings de palabra INT4 en bloques de 32; pesos del transformer INT8 dinamico |
| Idiomas soportados | no disponible en la model card; evaluado en ingles, frances, portugues, ruso, japones y chino (con caveats) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo de 143 MB); tokenizador XLM-R externo |

## Arquitectura y entrenamiento

El modelo subyacente es SaT 3L-SM de segment-any-text, un transformer de tres capas orientado a la predicción de límites de frase, empaquetado para su uso con la librería wtpsplit. Esta conversión no reentrena el modelo: parte del checkpoint y la exportación ONNX originales (MIT) y aplica cuantización post-entrenamiento. Los embeddings de palabra se cuantizan a INT4 en bloques de 32, mientras que el resto de pesos del transformer usan cuantización dinámica INT8. El grafo resultante emplea un operador contrib de ONNX Runtime para los embeddings cuantizados, lo que condiciona el runtime compatible.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO; esos detalles corresponden al modelo base y no se recogen en la model card de esta conversión. La innovación técnica destacable es precisamente el esquema de cuantización mixta (INT4 en embeddings, INT8 dinámico en el transformer) que reduce el grafo de 428 MB a 143 MB manteniendo métricas prácticamente idénticas al original.

## Capacidades

- Segmentación de frases y detección de límites oracionales sobre texto plano.
- Funciona con el tokenizador XLM-R, lo que permite procesar texto multilingüe.
- Integración directa con la API `SaT.split()` de wtpsplit, con umbral de decisión configurable (por ejemplo, `threshold=0.25`).
- Uso offline posible descargando el grafo y un directorio local del tokenizador XLM-R.
- Ejecución en CPU mediante `CPUExecutionProvider` de ONNX Runtime.
- Ejecución en navegador mediante ONNX Runtime Web con backend WASM (probado en Chromium headless a través del adaptador SaT de Sokuji).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador de tokens.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Preprocesado de corpus para entrenamiento: dividir documentos largos en frases antes de tokenizar o anotar, usando `SaT.split()` con umbral ajustado; el grafo compacto permite procesar grandes volúmenes en CPU sin GPU.
- Restauración de puntuación en transcripciones ASR: insertar límites de frase en texto sin puntuación; el autor reporta 74,0 % de micro F1 en fragmentos sintéticos multilingües de estilo habla, aunque advierte que el texto sin puntuación sigue siendo más difícil (63,5 % de F1 en texto en minúsculas sin puntuación frente a 97,0 % en texto original).
- División de contextos para pipelines RAG: trocear documentos respetando fronteras oracionales antes de generar embeddings, lo que mejora la coherencia de los chunks.
- Despliegue en navegador: integrar el grafo vía ONNX Runtime Web con WASM en aplicaciones web de edición o lectura que necesiten segmentar texto en cliente sin backend; el autor validó la carga en Chromium headless.
- Normalización de texto multilingüe: segmentar texto en francés, portugués y ruso (evaluado con 97,4 % de F1 medio en texto original sobre 180 extractos PUD) para tareas de anotación lingüística.
- Entornos con recursos limitados: servir la segmentación en contenedores pequeños o dispositivos edge donde un grafo de 428 MB no es viable, aceptando un incremento de latencia de 1-7 % frente a INT8.
- Reconstrucción de flujos de subtitulado: dividir flujos de texto japonés en frases para sincronización, aunque el autor recomienda mantener el grafo fijado de Sokuji para ese flujo concreto.

## Benchmarks y rendimiento

| Prueba | Este modelo (INT4) | ModelCloud INT8 | Upstream |
|---|---|---|---|
| GUM ingles, texto original (F1 de limites) | 97,0 % | no disponible | 97,1 % |
| GUM ingles, texto sin puntuacion en minusculas (F1) | 63,5 % | no disponible | 63,7 % |
| Fragmentos sinteticos multilingues estilo habla (micro F1) | 74,0 % | 74,0 % | no disponible |
| PUD frances, portugues y ruso, texto original (F1 medio) | 97,4 % | 97,8 % | no disponible |
| PUD frances, portugues y ruso, texto sin puntuacion (F1 medio) | 66,6 % | 66,8 % | no disponible |

Las pruebas se ejecutaron con ONNX Runtime sobre CPU de Mac y la API de wtpsplit, con 30 documentos de test GUM en inglés, 132 fragmentos sintéticos multilingües y 180 extractos PUD. En lotes repetidos en CPU, el grafo compacto tardó entre un 1 % y un 7 % más que el INT8 de ModelCloud en las tres entradas principales, y un 13 % más en un lote de test en francés. En la prueba en navegador (Chromium headless, ONNX Runtime Web con WASM), produjo salidas idénticas al grafo fijado de Sokuji en 118 de 139 entradas. En 18 flujos de texto japonés sin puntuación final de frase, el grafo compacto fijó 34 finales de referencia y cinco falsos finales, frente a 32 y cinco del grafo fijado.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU y para WASM en navegador. El grafo ocupa 143 MB en disco, más el tokenizador XLM-R.
- GPU recomendadas: no aplica; el autor solo documenta `CPUExecutionProvider` y ONNX Runtime Web con WASM.
- GPU de consumo: irrelevante para el caso de uso documentado; no se han publicado pruebas con CUDA o WebGPU (el autor indica que WebGPU y la instalación completa de la app quedan sin verificar).
- Opciones de despliegue: ONNX Runtime (CPU), ONNX Runtime Web con WASM, wtpsplit 2.2.1 con onnxruntime 1.24.2.
- Latencia y throughput: sin cifras absolutas publicadas; solo se reportan comparativas relativas (1-7 % más lento que INT8 de ModelCloud en CPU, 13 % en un lote en francés).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GUM EN, F1) | Licencia | Formato |
|---|---|---|---|---|---|
| strangelab/sat-3l-sm-onnx-int4-embeddings | no disponible (grafo 143 MB) | no disponible | 97,0 % | MIT | ONNX INT4/INT8 |
| ModelCloud/sat-3l-sm-int8-onnx | no disponible (grafo 215 MB) | no disponible | no disponible | no disponible | ONNX INT8 |
| segment-any-text/sat-3l-sm (upstream) | no disponible (grafo 428 MB) | no disponible | 97,1 % | MIT | ONNX |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de otros segmentadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El texto sin puntuación degrada mucho el rendimiento: 63,5 % de F1 en inglés y 66,6 % en francés, portugués y ruso, frente a más del 97 % en texto con puntuación.
- En chino, alimentar el texto directamente a SaT introdujo una división dentro de una palabra; el flujo de Sokuji redirige chino y cantonés a FireRedPunc para evitarlo.
- En japonés, el autor recomienda mantener el grafo fijado de Sokuji en lugar de esta conversión para el flujo de reconstrucción de flujos de texto.
- Requiere un operador contrib de ONNX Runtime para los embeddings cuantizados, lo que puede limitar la portabilidad a otros runtimes.
- Depende de versiones concretas: wtpsplit 2.2.1 y onnxruntime 1.24.2.
- El uso en navegador solo se validó con WASM en Chromium headless; WebGPU y la instalación completa de la aplicación quedan sin verificar.
- No hay evaluación publicada de sesgos, alucinación (no genera texto) ni cobertura de idiomas más allá de los probados.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base y del tokenizador XLM-R por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/sat-3l-sm-onnx-int4-embeddings
- Modelo base: https://huggingface.co/segment-any-text/sat-3l-sm
- Comparador INT8 de ModelCloud: https://huggingface.co/ModelCloud/sat-3l-sm-int8-onnx
- Etiquetas de test GUM en inglés: https://github.com/UniversalDependencies/UD_English-GUM/blob/8e168382a25686ca6253deb7c4ef839494ddb154/en_gum-ud-test.conllu
- Fixtures multilingües de Sokuji: https://github.com/kizuna-ai-lab/sokuji/tree/5998f460767cc450dbf6b5983213fd3d75bcd989/benchmark/punctuation-restoration
