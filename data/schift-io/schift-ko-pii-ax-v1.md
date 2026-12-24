# schift-io/schift-ko-pii-ax-v1

## Resumen

schift-ko-pii-ax-v1 es un modelo de etiquetado de secuencias (token classification) en coreano especializado en detectar nombres de persona y direcciones postales con sus límites exactos de carácter, de modo que el llamador pueda sustituirlos por marcadores anonimizados. Lo desarrolla schift-io mediante ajuste fino del encoder skt/A.X-Encoder-base (arquitectura ModernBERT, 148.731.648 parámetros), que se distribuye con licencia Apache 2.0.

Resuelve un problema concreto de privacidad en documentos coreanos: la anonimización de expedientes legales, boletines oficiales (관보) y formularios, incluyendo nombres y direcciones parcialmente enmascarados como `홍○동` o `○○동 123-○`, y direcciones expresadas solo con número de lote catastral (`461-14`, `산34`). Los identificadores de tipo numérico y textual (teléfonos, correos, números de residente, cuentas, URL, claves) se delegan a reglas, no al modelo.

Su relevancia actual radica en que combinación de precisión a nivel de carácter (F1 de 0,950 en fp32 sobre el conjunto de retención del boletín oficial), despliegue en CPU y navegador web mediante exportaciones ONNX (int8 e incluso 4-bit de 81 MB), y uso local sin envío de datos a la nube. La ventana de inferencia es de 512 tokens por fragmento; los paquetes que lo consumen segmentan automáticamente textos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), modelo base skt/A.X-Encoder-base |
| Parametros totales | 148.731.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por fragmento en inferencia directa |
| Tipos de cuantizacion | fp32 (safetensors), int8 (ONNX, 151 MB), 4-bit b128 (ONNX, 81 MB; 77 MB gzip) |
| Idiomas soportados | ko (coreano) |
| Licencia | Schift License v2.1 (Apache 2.0 con restricciones por tamaño de empresa) |
| Formato de pesos | safetensors (model.safetensors + pii_head.safetensors), ONNX (onnx/pii_int8.onnx, onnx/pii_q4b128.onnx) |

Datos adicionales de distribución: repositorio de 0,8 GB en el Hub; etiquetado BIOES binario (persona y dirección); umbrales calibrados por archivo (0,475 para fp32, 0,625 para int8, 0,725 para 4-bit) sobre un conjunto de calibración de 976 casos.

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 149 millones de parámetros adaptado al etiquetado BIOES de spans. Sobre la salida del encoder se añade una cabeza de predicción de tokens almacenada por separado en `pii_head.safetensors`. La regla de decisión descarta un span si la probabilidad más baja entre todos los tokens que lo componen cae por debajo del umbral calibrado para cada formato de pesos, lo que favorece la precisión.

El ajuste fino consistió en 3.000 pasos completos con tamaño de lote 16, longitud máxima de 512 tokens, tasa de aprendizaje 5e-5 y semilla 42, sobre un total de 21.994 ejemplos. La mezcla de datos comprende: 4.560 documentos del split de entrenamiento de schift-io/schift-pii-bench-v4 (divididos por documento, 3.342 de ellos de KDPII); 5.106 ejemplos sintéticos generados por código (tablas estructuradas y plantillas con límites exactos de span); y 12.334 fragmentos de texto OCR del boletín oficial anotados por `claude-haiku-5-5` siguiendo reglas prefijadas, procedentes de documentos disjuntos de todos los conjuntos de evaluación. Las anotaciones incluyen como positivos los nombres y direcciones parcialmente enmascarados y las direcciones que figuran únicamente como número de parcela, y excluyen los códigos postales. No se reporta en la documentación disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Etiquetado de spans de nombre de persona y dirección con límites exactos de carácter (offsets `start`/`end`), no solo clasificación por token.
- Detección de entidades parcialmente enmascaradas: patrones como `홍○동`, `김영*` o `○○동 123-○` se reconocen como entidades válidas.
- Reconocimiento de direcciones abreviadas o incoadas en celdas de tabla, del tipo `461-14` o `산34`; los códigos postales se excluyen explícitamente de la clase dirección.
- Inferencia local en Python (PyTorch y ONNX Runtime) y en entornos Node/baveador mediante ONNX Runtime Web y el paquete `@schift-io/doc-redact`, sin salida de datos del dispositivo.
- Integración con enmascarado determinista: el paquete `schift-ko-pii` expone `mask()`, `detect()` y `analyze_text()` con política de riesgo configurable, y delega teléfonos, correos, números de residente, cuentas bancarias, URL y claves a reglas.
- Procesamiento de JSON: detecta personas y direcciones en los valores siempre que el texto conserve los caracteres Unicode legibles (`ensure_ascii=False` en Python); no funciona sobre JSON con escapes `\uXXXX`.
- No soporta tool calling, agentes, razonamiento multi-turno, visión, audio ni generación de texto: es un modelo exclusivamente discriminativo de anotación.

## Casos de uso

- Anonimización de sentencias y expedientes judiciales: el modelo localiza los nombres de las partes y sus domicilios en el texto de una resolución y el paquete `schift-ko-pii` los reemplaza por marcadores numerados (`[사람1]`, `[주소1]`), lo que permite publicar resoluciones sin redactar manualmente cada caso.
- Tratamiento de boletines oficiales y publicaciones administrativas: sobre texto OCR de 관보 con calidad irregular, el modelo extrae las direcciones presentes en tablas (incluidas las que solo tienen número de lote) para su redacción antes de la publicación, con F1 de 0,950 en fp32 sobre el conjunto de retención.
- Cumplimiento de normativa de privacidad en formularios y registros: bloqueo de nombre y dirección en campos de bases de datos antes de exportar a entornos analíticos, aplicando umbrales por formato (0,475 en fp32 para máxima recuperación, 0,625 en int8 con pérdida inferior al 0,5 % de F1).
- Redacción en cliente sin salida de datos: con `@schift-io/doc-redact`, la redacción de nombres y direcciones se ejecuta en el navegador sobre el modelo 4-bit de 81 MB mediante WASM, de modo que un documento sensible no abandona el dispositivo; la documentación reporta 0,40 s por fragmento de más de 300 tokens en Chrome 157 sobre Apple M5 Pro.
- Preprocesado de corpus para entrenamiento o investigación: generación de conjuntos de texto enmascarado a partir de grandes colecciones de documentos coreanos usando la variante int8 en CPU (49 ms de mediana por fragmento de hasta 512 tokens con 4 hilos en Ryzen 9 9950X), sin necesidad de GPU.
- Enmascarado selectivo por política: `analyze_text()` con modo STRICT deja sin redactar los casos con un único nombre, lo que resulta útil en informes agregados donde la mención aislada no identifica a la persona pero una dirección o varios nombres sí; `mask()` sirve para escenarios de redacción exhaustiva.
- Integración en pipelines de saneamiento de logs y correo: combinación del modelo (persona y dirección) con las reglas de la librería (teléfono, número de residente, cuenta) para reescribir registros de auditoría o cuerpos de mensaje antes de almacenarlos.

## Benchmarks y rendimiento

El método de evaluación exige coincidencia exacta de límites de carácter (misma frontera de inicio y fin) y la métrica reportada es F1.

| Conjunto de evaluacion | Casos | fp32 | int8 | 4-bit |
|---|---|---|---|---|
| Retención del boletín oficial (documentos no vistos) | 1.684 | 0,950 | 0,946 | 0,940 |
| Páginas del boletín con marcas de enmascarado | 1.065 | 0,911 | 0,910 | 0,906 |
| Retención del banco de pruebas | 978 | 0,990 | 0,989 | 0,988 |

Desglose en el conjunto de retención del boletín (fp32): persona con cobertura del 97,9 % y precisión del 99,0 %; dirección con cobertura del 93,5 % y precisión del 93,6 %. El autor advierte que el banco de pruebas comparte fuente con los datos de entrenamiento (133 de 354 nombres aparecen también en entrenamiento) y no debe interpretarse como rendimiento en tipos de documento nuevos. La referencia del boletín está anotada por un modelo; una revisión manual de 160 fragmentos halló coincidencia casi total en nombres y en torno al 70 % de coincidencia exacta de límites en direcciones, con discrepancias concentradas en dónde empieza y termina la dirección.

Rendimiento y latencia reportados por el autor:

| Entorno de ejecucion | Hardware | Archivo | Tiempo por fragmento (mediana) |
|---|---|---|---|
| onnxruntime CPU, 4 hilos | AMD Ryzen 9 9950X | int8 | 49 ms (máximo 132 ms) |
| onnxruntime CPU, 1 hilo | AMD Ryzen 9 9950X | int8 | 122 ms |
| Chrome 157 WASM, 8 hilos | Apple M5 Pro | 4-bit | 0,40 s en fragmentos de más de 300 tokens |

Fragmento máximo de 512 tokens. En la prueba de navegador, los resultados sobre 31 documentos coincidieron con los de Python. El archivo de 4-bit no funciona correctamente en WebGPU según la documentación; se recomienda WASM.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general en la información disponible, y no proceden para un modelo discriminativo de NER.

## Requisitos de hardware

- VRAM para fp32: el repositorio ocupa 0,8 GB y los pesos pesan 597 MB, por lo que la inferencia en fp32 se ajusta con holgura en GPU de 4 GB o incluso en CPU con alrededor de 1 GB de RAM.
- int8 ONNX: 151 MB de pesos; ejecución en CPU sin GPU con mediana de 49 ms por fragmento en 4 hilos de Ryzen 9 9950X (122 ms con 1 hilo).
- 4-bit ONNX: 81 MB (77 MB comprimido con gzip), pensado para CPU y navegador; 0,40 s por fragmento de más de 300 tokens en Chrome 157 WASM con 8 hilos sobre Apple M5 Pro.
- GPU recomendadas: el modelo es de pequeño tamaño y no requiere aceleradores de datacenter; una RTX 4090, una A100 o una H100 no aportan ninguna ventaja práctica frente a CPU, y el autor no publica medidas en GPU. Cualquier portátil o servidor con 2 GB de RAM libre ejecuta la variante int8.
- Cabe en GPU de consumo, en iGPU modernas y en móviles y navegadores mediante ONNX Runtime Web; el autor recomienda WASM en lugar de WebGPU para el archivo 4-bit.
- Opciones de despliegue: PyTorch con `transformers` (`pipeline` de `token-classification`); ONNX Runtime en CPU con el script `pii_infer.py`; paquete Python `schift-ko-pii` (descarga inicial de unos 600 MB y segmentación automática de textos largos); paquete npm `@schift-io/doc-redact` con `OnnxNERBackend` y ONNX Runtime Web o Node; inferencia directa desde el Hub con la URL `resolve/main/`.
- Consideración de throughput: al trabajar por fragmentos de 512 tokens, el coste por documento crece linealmente con la longitud; la segmentación la resuelven los paquetes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cobertura de entidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schift-ko-pii-ax-v1 | 148,7 M (fp32), int8 y 4-bit ONNX | 512 tokens por fragmento | Persona y dirección en coreano, incluidos spans parcialmente enmascarados y lotes catastrales | Schift License v2.1 (gratuita para investigación, educación, personal y ONG; contrato para empresas grandes y organismos públicos) | Hugging Face Hub; paquetes `schift-ko-pii` y `@schift-io/doc-redact` |
| skt/A.X-Encoder-base | 149 M (según la model card del propio modelo) | no disponible en la información proporcionada | Modelo base de propósito general; no es un detector de PII | Apache 2.0 | Hugging Face Hub |
| Modelos de NER coreanos de propósito general en el pipeline `token-classification` | no disponible | no disponible | NER genérico (persona, organización, lugar); no cubren enmascarado parcial ni direcciones abreviadas | no disponible | Hugging Face Hub |

No se ha dispuesto de datos comparativos de rendimiento de terceros para esta ficha; la comparación con el modelo base y con servicios de NER de terceros no puede cuantificarse con la información disponible. La diferencia funcional frente a un NER genérico es el uso de límites exactos de carácter, la cobertura de spans parcialmente enmascarados y de números de parcela, y la disponibilidad de exportaciones cuantizadas para ejecución local.

## Limitaciones y advertencias

- Solo coreano: se entrenó exclusivamente con texto coreano; no detecta direcciones en inglés y puede perder nombres en inglés.
- JSON con escapes: si los caracteres coreanos se convierten a `\uXXXX` (comportamiento por defecto de `json.dumps` en Python), el modelo no detecta nada. Hay que usar `ensure_ascii=False` o pasar el texto ya deserializado.
- Falsos positivos en tablas: sílabas sueltas en celdas de tabla pueden etiquetarse como nombre (se cita como ejemplo `이 사 갑`); la causa es el entrenamiento con nombres OCR espaciados como `김 영 호`.
- Las direcciones institucionales se etiquetan igual que las personales, por lo que una política de redacción debe filtrarlas si no se desean ocultar.
- En páginas del boletín con abundantes marcas de enmascarado, la cobertura de direcciones baja a alrededor del 80 %.
- Alcance limitado: solo persona y dirección; nombres de organizaciones, fechas e identificadores no se detectan, lo que obliga a combinar el modelo con las reglas de la librería para los demás tipos de PII.
- Riesgo de alucinación y de omisión en fronteras de span: la revisión manual de 160 fragmentos halló discrepancias de límites en direcciones de aproximadamente el 30 % de los casos, lo que puede dejar caracteres sin redactar si el reemplazo se hace con los offsets del modelo.
- Incertidumbre del conjunto de evaluación: el 0,990 del banco de pruebas está sobrestimado respecto al rendimiento en documentos nuevos (0,950 en el boletín) porque comparte fuente con el entrenamiento.
- Licencia con umbral empresarial: el uso profesional por empresas de más de 1 millón de dólares de facturación anual o más de 50 empleados, y por organismos públicos, exige contrato separado con schift.io; el modelo base skt/A.X-Encoder-base mantiene Apache 2.0.
- Compatibilidad de aceleración: el archivo 4-bit no funciona correctamente en WebGPU según la documentación; usar WASM. No hay medidas publicadas de rendimiento en GPU.
- Caveat de producción: los umbrales están calibrados por archivo (0,475 fp32, 0,625 int8, 0,725 4-bit) para una precisión superior a 0,95 en el conjunto de calibración de 976 casos; cambiarlos o mezclar formatos sin recalibrar desplaza el compromiso precisión/cobertura. Para procesar textos de más de 512 tokens hay que segmentar y vigilar que las entidades no queden cortadas en la frontera entre fragmentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schift-io/schift-ko-pii-ax-v1
- Modelo base: https://huggingface.co/skt/A.X-Encoder-base
- Dataset de entrenamiento: https://huggingface.co/datasets/schift-io/schift-pii-bench-v4
- Paquete Python `schift-ko-pii`: instalación con `pip install schift-ko-pii` (no se proporciona URL del repositorio en la información disponible)
- Paquete npm `@schift-io/doc-redact`: https://www.npmjs.com/package/@schift-io/doc-redact
- Licencia (Schift License v2.1): archivo LICENSE en el repositorio del modelo; contacto comercial: hello@schift.io
- NOTICE del modelo base (Apache 2.0): archivo NOTICE en el repositorio del modelo
- Script de inferencia ONNX: `pii_infer.py` y configuración de etiquetas y umbrales en `pii_config.json`, ambos en el repositorio del modelo
