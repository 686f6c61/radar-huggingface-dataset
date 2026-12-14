# strangelab/pix2text-mfr-onnx-cache

## Resumen

pix2text-mfr-onnx-cache es una exportación a ONNX del modelo original Pix2Text MFR (Math Formula Recognition) de BreezeDeus, publicada por Strange Lab. Su objetivo no es mejorar la calidad de reconocimiento, sino reducir la latencia de decodificación mediante la reutilización del estado de atención (KV cache) durante la transcripción de imágenes de fórmulas a LaTeX. Mantiene intactos el vocabulario de 1.200 tokens, el encoder y el tokenizer del checkpoint original, y conserva los pesos del decoder en FP32, añadiendo únicamente una capa de caché ONNX.

El modelo resuelve un problema muy concreto: la inferencia de OCR matemático en entornos con recursos limitados, especialmente en el navegador mediante ONNX Runtime Web. Según las mediciones del autor, la latencia mediana en CPU Apple M4 cae de 186 ms a 92 ms por recorte de fórmula, y en Chromium WASM de 757 ms a 365 ms, sin alterar ninguna de las 32 cadenas LaTeX de referencia del conjunto de prueba.

Es relevante para desarrolladores que integran reconocimiento de fórmulas en aplicaciones web o pipelines ligeros, ya que ofrece una mejora de rendimiento de aproximadamente 2x sobre el checkpoint original con licencia MIT y compatibilidad directa con la librería Pix2Text 1.1.7. El repo ocupa 0,1 GB y está pensado como reemplazo directo del modelo base en configuraciones que soporten decodificación con caché.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder transformer (exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (vocabulario de decoder de 1.200 tokens) |
| Tipos de cuantizacion | no disponible (decoder en FP32; exportacion ONNX) |
| Idiomas soportados | no disponible (salida en LaTeX, independiente del idioma natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`decoder_model_merged.onnx`, encoder y tokenizer compatibles con el publicador original) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del checkpoint original `breezedeus/pix2text-mfr`, que emplea una arquitectura vision-encoder-decoder para reconocimiento de fórmulas matemáticas. El encoder procesa la imagen del recorte de fórmula y el decoder genera la secuencia LaTeX token a token usando un vocabulario de 1.200 tokens. Strange Lab no reentrena ni modifica los pesos: reutiliza el checkpoint MIT de BreezeDeus y añade un grafo ONNX con soporte de caché de atención (`decoder_model_merged.onnx`), que permite reutilizar el estado KV entre pasos de decodificación.

La innovación técnica es la decodificación con caché KV en el runtime ONNX, que evita recalcular las atenciones previas en cada paso autoregresivo. El encoder y el tokenizer coinciden con los archivos del publicador original, de modo que la salida LaTeX es idéntica a la del modelo base en las pruebas realizadas. No se documentan detalles sobre el dataset de entrenamiento original (número de tokens, composición, uso de RLHF/DPO), por lo que esos datos deben consultarse en la model card de `breezedeus/pix2text-mfr`.

## Capacidades

- Reconocimiento de fórmulas matemáticas a partir de imágenes recortadas, con salida en LaTeX.
- Transcripción con el vocabulario original de 1.200 tokens del checkpoint Pix2Text MFR.
- Decodificación con caché KV en ONNX Runtime, con aceleración tanto en CPU nativa como en WASM (navegador).
- Compatibilidad con la librería Pix2Text 1.1.7 mediante `LatexOCR` y configuración `use_cache: True`.
- Integración en navegador a través de OCR Buddy 2.6.1 (build cache-aware) y ONNX Runtime Web.
- Decisiones de abstención preservadas respecto al modelo original (verificadas en las 32 pruebas).
- No soporta tool calling, agentes, visión general, audio ni modo thinking: es un modelo especializado de OCR de fórmulas.

## Casos de uso

- Digitalización de apuntes y libros de matemáticas: el modelo convierte recortes de fórmulas en LaTeX para su inclusión en editores científicos, con latencia de 92 ms por fórmula en CPU M4, adecuada para procesar lotes de cientos de ecuaciones en segundos.
- Edición colaborativa de documentos científicos en el navegador: al ejecutarse en Chromium WASM con 365 ms por recorte, permite pegar una captura de fórmula y obtener LaTeX sin enviar la imagen a un servidor.
- Aplicaciones web offline-first: al ser un paquete ONNX de 0,1 GB, puede empaquetarse en una PWA que reconozca fórmulas sin conexión, usando ONNX Runtime Web y el decoder con caché.
- Generación automática de bancos de ejercicios: un pipeline puede extraer fórmulas de PDFs escaneados y producir ficheros LaTeX listos para renderizar con KaTeX o MathJax.
- Indexación de contenido matemático: convertir fórmulas de artículos a LaTeX para búsqueda semántica o para alimentar bases de datos de expresiones matemáticas.
- Herramientas de accesibilidad: transcribir fórmulas de materiales educativos a texto LaTeX que pueda ser leído por lectores de pantalla o convertido a MathML.
- Integración en editores Markdown/Jupyter: un plugin que llame a `LatexOCR` con `use_cache: True` para insertar ecuaciones a partir de capturas de pantalla, con la ventaja de mantener la salida idéntica al modelo original.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre 32 recortes congelados de UniMER-Test:

| Metrica | Modelo original | Version con cache |
|---|---|---|
| Mediana nativa en CPU M4 (ms por recorte, warm) | 186 | 92 |
| Mediana en Chromium WASM (ms por recorte) | 757 | 365 |
| Cadenas LaTeX identicas al original | 32/32 | 32/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que la tarea del modelo es OCR de fórmulas y no razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU y en WASM, y el repo ocupa 0,1 GB, por lo que es viable en equipos sin GPU dedicada.
- GPU recomendadas: no se documentan; el caso de uso principal es CPU (Apple M4) y navegador.
- Cabe en GPU consumer: no disponible, pero por tamaño (0,1 GB) es compatible con cualquier GPU consumer si se configura el proveedor CUDA de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider y otros proveedores), ONNX Runtime Web (WASM) en navegador, librería Pix2Text 1.1.7, y OCR Buddy 2.6.1 en builds cache-aware.
- Latencia y throughput: mediana de 92 ms por recorte en CPU M4 con dos hilos de ONNX Runtime; 365 ms por recorte en Chromium WASM. No se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pix2text-mfr-onnx-cache | no disponible | no disponible | OCR de formulas a LaTeX con cache KV en ONNX | MIT | Hugging Face (strangelab) |
| breezedeus/pix2text-mfr | no disponible | no disponible | OCR de formulas a LaTeX (checkpoint original) | MIT | Hugging Face (breezedeus) |
| strangelab/pix2text-mfr-1.5-onnx-cache | no disponible | no disponible | Version con cache para MFR 1.5 | MIT | Hugging Face (strangelab) |

No se dispone de datos de benchmarks comparativos con otros modelos de OCR matemático (por ejemplo, LaTeX-OCR o Nougat) en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce fórmulas matemáticas recortadas; no está diseñado para texto general, tablas ni documentos completos.
- La salida está limitada al vocabulario LaTeX de 1.200 tokens del checkpoint original, lo que puede restringir símbolos poco frecuentes.
- Las métricas de latencia proceden de un conjunto de 32 recortes y de un hardware concreto (Apple M4 y Chromium WASM); no deben generalizarse sin validación propia.
- El decoder en navegador requiere una build cache-aware de OCR Buddy; las builds estándar no aprovechan `decoder_model_merged.onnx`.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe; al ser un modelo de OCR, los errores se manifiestan como LaTeX incorrecto o malformado.
- La licencia MIT permite uso comercial, pero conviene conservar los avisos de copyright del checkpoint original de BreezeDeus.
- Un recorte alcanzó el límite de generación en ambas ejecuciones, lo que indica que fórmulas muy largas pueden truncarse.
- No se dispone de información sobre el dataset de entrenamiento original ni sobre su composición, lo que limita la evaluación de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-onnx-cache
- Modelo base original: https://huggingface.co/breezedeus/pix2text-mfr/tree/bea257edb2653f2ae413b084f2ac0e8299d08df0
- Version con cache para MFR 1.5: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Decoder ONNX para integradores web: https://huggingface.co/strangelab/pix2text-mfr-onnx-cache/blob/main/decoder_model_merged.onnx
- Mediciones y limitaciones (README): https://huggingface.co/strangelab/pix2text-mfr-onnx-cache/blob/7b5c34d7ac68f2d4cd574bc5fc4fbb8e17588f84/README.md
- Dataset UniMER-Test: https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
- Codigo fuente de OCR Buddy: https://github.com/Fanfulla/OCR-buddy/tree/ff41a02637e5c84c183bac29270d50aa8137b7b2
