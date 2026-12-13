# strangelab/sat-3l-sm-onnx-int4-embeddings

## Resumen

sat-3l-sm-onnx-int4-embeddings es una version cuantizada y empaquetada en ONNX del modelo Segment Any Text (SaT) 3L-SM, desarrollado originalmente por el grupo segment-any-text y redistribuido por Strange Lab. Su proposito no es generar texto, sino resolver la segmentacion de frases: identificar donde termina una oracion y empieza la siguiente en un flujo de texto, una tarea de etiquetado de tokens (token-classification) que resulta critica en pipelines de procesamiento de lenguaje natural, TTS, subtitulado y restauracion de puntuacion. El modelo se integra a traves de la libreria `wtpsplit` y se ejecuta con ONNX Runtime.

La aportacion principal de esta ficha es la compresion: el grafo ONNX ocupa 143 MB frente a los 428 MB del grafo optimizado original y los 215 MB de la conversion INT8 de ModelCloud, sin practicamente perdida de calidad (97,0 % de F1 de frontera frente a 97,1 % del original en texto GUM en ingles). La cuantizacion combina embeddings de palabras en bloques INT4 de 32 elementos y pesos del transformer en INT8 dinamico.

Es relevante porque demuestra que un modelo de segmentacion de frases de calidad casi estado del arte puede desplegarse en entornos con recursos limitados, incluido el navegador mediante ONNX Runtime Web y WASM, manteniendo un rendimiento casi identico al modelo sin cuantizar en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SaT 3L-SM, exportado a ONNX); embeddings INT4 en bloques de 32, transformer con pesos INT8 dinamicos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (embeddings, bloques de 32) + INT8 dinamico (transformer) |
| Idiomas soportados | no disponible de forma explicita; evaluado en ingles (GUM), frances, portugues y ruso (PUD), y probado con chino, cantonés y japones en el contexto de Sokuji |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo de 143 MB, excluyendo el tokenizador XLM-R) |

## Arquitectura y entrenamiento

El modelo es una conversion ONNX del checkpoint SaT 3L-SM original, que emplea una arquitectura transformer y se usa mediante la API de segmentacion de frases de `wtpsplit`. No se ha reentrenado: el autor reconstruyo el grafo a partir del checkpoint MIT original y su exportacion ONNX, aplicando cuantizacion post-entrenamiento. Los embeddings de palabras se cuantizan en INT4 por bloques de 32, mientras que las capas del transformer usan pesos INT8 dinamicos. El grafo resultante requiere un operador contrib de ONNX Runtime para los embeddings cuantizados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada; esos detalles pertenecen al modelo base original, no a esta conversion. La innovacion tecnica destacable es la reduccion de tamano (de 428 MB a 143 MB) manteniendo la fidelidad de frontera, y la verificacion de ejecucion en navegador mediante ONNX Runtime Web con WASM, con salidas identicas al grafo fijado de Sokuji en 118 de 139 entradas.

## Capacidades

- Segmentacion de frases: detecta fronteras de oracion en texto continuo mediante etiquetado de tokens.
- Restauracion de puntuacion: util para texto sin puntuacion o con puntuacion degradada (aunque con menor precision, ver benchmarks).
- Integracion con `wtpsplit`: se carga como `SaT` y se usa con `split()` y un umbral configurable.
- Ejecucion en CPU y en navegador: soporta ONNX Runtime con `CPUExecutionProvider` y ONNX Runtime Web con WASM.
- Multilingue (parcial): evaluado en ingles, frances, portugues y ruso; probado con chino, cantonés y japones en el flujo de Sokuji, con limitaciones documentadas.
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo discriminativo de etiquetado, no un LLM generativo.

## Casos de uso

- Preprocesamiento de corpus para NLP: dividir documentos largos en oraciones antes de tokenizar, embeddings o indexacion, usando `wtpsplit` y el grafo ONNX en CPU.
- Subtitulado y transcripcion: insertar fronteras de oracion en transcripciones sin puntuacion (por ejemplo, salidas de ASR) para mejorar la legibilidad; el modelo esta pensado para flujos de restauracion de puntuacion.
- TTS y sintesis de voz: segmentar texto en frases para controlar prosodia y pausas antes de enviar cada fragmento al motor de sintesis.
- Procesamiento en el navegador: ejecutar la segmentacion en cliente con ONNX Runtime Web y WASM, sin enviar texto a un servidor, para aplicaciones de privacidad o edicion en linea.
- Pipelines de bajo recurso: desplegar la segmentacion en contenedores pequenos o dispositivos con poca memoria, ya que el grafo ocupa 143 MB frente a 428 MB del original.
- Analisis de documentos multilingues: segmentar textos en frances, portugues o ruso con F1 medio del 97,4 % en texto original, segun las mediciones del autor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre 30 documentos GUM en ingles con `wtpsplit` en CPU de Mac:

| Metrica | Grafo compacto (este modelo) | Grafo optimizado original |
|---|---:|---:|
| Descarga del modelo, excluyendo tokenizador (MB) | 143 | 428 |
| F1 de frontera en texto original GUM (%) | 97,0 | 97,1 |
| F1 de frontera en texto en minusculas sin puntuacion (%) | 63,5 | 63,7 |

Otras mediciones del autor:

| Prueba | Resultado |
|---|---|
| 132 fragmentos sinteticos multilingues estilo habla (micro F1) | 74,0 % (igual que ModelCloud INT8) |
| 180 extractos PUD en frances, portugues y ruso, F1 texto original | 97,4 % de media |
| 180 extractos PUD, F1 texto sin puntuacion | 66,6 % de media |
| ModelCloud INT8 en los mismos extractos PUD | 97,8 % / 66,8 % |
| Latencia relativa frente a ModelCloud INT8 | 1-7 % mas lento en tres entradas principales; 13 % mas lento en un lote frances |
| Navegador (Chromium headless, WASM) | Salidas identicas al grafo de Sokuji en 118 de 139 entradas |
| Japones (18 flujos sin puntuacion final) | 34 finales de referencia y 5 falsos finales, frente a 32 y 5 del grafo fijado |

## Requisitos de hardware

- VRAM/RAM estimada: el grafo ONNX ocupa 143 MB, mas el tokenizador XLM-R; cabe holgadamente en memoria de CPU y en GPUs de gama baja.
- GPU recomendadas: no requiere GPU; el autor lo evaluo en CPU de Mac. Cualquier GPU con soporte de ONNX Runtime sirve, pero no aporta ventaja significativa para esta carga.
- Consumer GPU: si, cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), ONNX Runtime Web con WASM; integracion via `wtpsplit==2.2.1` y `onnxruntime==1.24.2`.
- Latencia y throughput: no se publican valores absolutos; solo comparativas relativas (1-7 % mas lento que ModelCloud INT8 en las entradas principales, 13 % en un lote frances).

## Comparativa con modelos similares

| Modelo | Tamano del grafo | F1 original (GUM) | F1 sin puntuacion | Licencia | Formato |
|---|---:|---:|---:|---|---|
| sat-3l-sm-onnx-int4-embeddings (este) | 143 MB | 97,0 % | 63,5 % | MIT | ONNX |
| ModelCloud sat-3l-sm-int8-onnx | 215 MB | no disponible | no disponible | no disponible | ONNX |
| SaT 3L-SM original (upstream optimizado) | 428 MB | 97,1 % | 63,7 % | MIT | ONNX / PyTorch |

El modelo de referencia es el checkpoint original `segment-any-text/sat-3l-sm`; el comparador directo es la conversion INT8 de ModelCloud. No se dispone de datos de otros segmentadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El texto sin puntuacion es notablemente mas dificil: el F1 cae del 97,0 % al 63,5 % en texto en minusculas sin puntuacion.
- En japones, el grafo compacto cometio mas errores que el grafo fijado de Sokuji (34 finales de referencia frente a 32); el autor recomienda mantener el modelo fijado para ese flujo.
- Alimentar chino directamente a SaT anadio una division dentro de una palabra; Sokuji redirige chino y cantonés a FireRedPunc para evitarlo.
- La prueba en navegador solo cubrio WASM; WebGPU y la instalacion completa de la aplicacion quedaron sin verificar.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- No se documentan sesgos especificos; al ser un modelo de segmentacion, el riesgo de alucinacion no aplica en el sentido generativo, pero si el riesgo de fronteras erroneas en texto atipico.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del modelo base y del tokenizador XLM-R.
- Requiere un operador contrib de ONNX Runtime para los embeddings cuantizados, lo que puede limitar la portabilidad a algunos runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/sat-3l-sm-onnx-int4-embeddings
- Modelo base: https://huggingface.co/segment-any-text/sat-3l-sm
- Comparador INT8 de ModelCloud: https://huggingface.co/ModelCloud/sat-3l-sm-int8-onnx
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/sat-3l-sm-onnx-int4-embeddings/blob/9c7a65a114de9682d53e4dfc629ce9cb4f2f46fb/README.md
- Etiquetas de evaluacion GUM: https://github.com/UniversalDependencies/UD_English-GUM/blob/8e168382a25686ca6253deb7c4ef839494ddb154/en_gum-ud-test.conllu
- Fixtures multilingues de Sokuji: https://github.com/kizuna-ai-lab/sokuji/tree/5998f460767cc450dbf6b5983213fd3d75bcd989/benchmark/punctuation-restoration
