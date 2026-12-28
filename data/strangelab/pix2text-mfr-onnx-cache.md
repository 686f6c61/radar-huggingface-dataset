# strangelab/pix2text-mfr-onnx-cache

## Resumen

pix2text-mfr-onnx-cache es una exportación optimizada a ONNX del modelo Pix2Text MFR (Mathematical Formula Recognition) de BreezeDeus, publicada por Strange Lab. Resuelve un problema acotado pero crítico en pipelines de OCR matemático: convertir una imagen recortada de una fórmula en su representación LaTeX, manteniendo la decodificación por debajo de los 100 ms en CPU. El modelo original corresponde a un vision-encoder-decoder especializado en reconocimiento de fórmulas matemáticas con un vocabulario de 1.200 tokens LaTeX.

La aportación técnica de esta ficha no es un modelo nuevo, sino una exportación con estado de atención cacheado en el decodificador, distribuida como paquete ONNX compatible con ONNX Runtime nativo y con ONNX Runtime Web (WASM). Los parámetros FP32 del decodificador no se re-entrenaron ni se cuantizaron: se reutilizan los originales y se añade `decoder_model_merged.onnx`, con lo que se preserva exactamente la salida del checkpoint original (32 de 32 cadenas LaTeX idénticas en la batería de pruebas).

Es relevante porque despliega OCR de fórmulas en navegador y en entornos sin GPU con latencias competitivas (92 ms en Apple M4 y 365 ms en Chromium WASM, frente a 186 ms y 757 ms del decodificador original sin caché), algo útil para editores de ecuaciones web, plataformas educativas y pipelines de digitalización de documentos científicos. El tamaño del repositorio es de 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision encoder-decoder (transformer) en ONNX, con decodificador auto-regresivo y caché de atención |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el vocabulario LaTeX es de 1.200 tokens; ventana de entrada del encoder no especificada) |
| Tipos de cuantización | FP32 en los parámetros del decodificador (sin cuantización adicional documentada); exportación ONNX lista para ONNX Runtime CPU y WASM |
| Idiomas soportados | no disponible (no es un modelo de texto natural; emite vocabulario LaTeX) |
| Licencia | MIT |
| Formato de pesos | ONNX (`decoder_model_merged.onnx` y artefactos ONNX del encoder/tokenizer); paquete compatible con `pix2text` 1.1.7 |

## Arquitectura y entrenamiento

Se trata de un vision-encoder-decoder orientado a reconocimiento de fórmulas: un encoder de imagen procesa el recorte de la fórmula y un decoder transformer auto-regresivo genera la secuencia de tokens LaTeX (vocabulario de 1.200 tokens). Sobre el checkpoint original de BreezeDeus no se ha documentado en la información disponible el número de parámetros, ni los datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineamiento).

La innovación concreta de esta ficha es la inclusión de caché KV en el decodificador: se reutiliza el estado de atención entre pasos de decodificación, lo que reduce el coste por token generado. La exportación mantiene los parámetros FP32 originales, reutiliza el encoder y el tokenizer del publicador original y añade el archivo `decoder_model_merged.onnx` para gestores compatibles con caché (por ejemplo, OCR Buddy 2.6.1 en su build cache-aware). No se ha re-entrenado ni ajustado el modelo; la salida se mantiene idéntica al conjunto original de acuerdo con las mediciones publicadas.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imagen a cadena LaTeX con el vocabulario original de 1.200 tokens.
- Salida opcional de abstención/abstention decisión según el folio de la implementación OCR Buddy, con coincidencia total con el stack original.
- Ejecución en CPU nativa mediante ONNX Runtime y en navegador mediante ONNX Runtime Web (WASM).
- Reutilización de caché KV en el decodificador para acelerar la generación en pasos múltiples.
- Compatibilidad con la librería `pix2text` 1.1.7 mediante `LatexOCR` y el directorio de modelo local.
- Integración con `cnstd`, `cnocr` y la cadena de pipelines de Pix2Text para detección y reconocimiento de fórmulas.
- Soporte multi-idioma natural: no disponible (la salida es LaTeX).
- Tool calling, agentes y razonamiento multi-paso: no disponibles; no aplican a esta tarea.
- Capacidades de visión más allá de OCR de fórmulas: no disponibles.

## Casos de uso

- Editor web de ecuaciones: integrar el decodificador en una aplicación tipo OCR Buddy o MathLive para que el usuario suba un recorte de fórmula y obtenga LaTeX en 365 ms medianos en Chromium WASM, sin salir del navegador.
- Digitalización de artículos científicos: pasar el detector de fórmulas de `cnstd` y encadenar `LatexOCR` con este paquete para convertir las ecuaciones de PDFs escaneados a LaTeX utilizable en arXiv o gestores bibliográficos.
- Herramienta de accesibilidad educativa: conversión de apuntes manuscritos o impresos a LaTeX en tiempo real en equipos sin GPU (portátiles comunes con CPU Apple M4, Intel o AMD), manteniendo latencias sub-segundo.
- Pipelines de corrección y revisión de tesis: extraer fórmulas de manifiestos LaTeX a partir de capturas y comparar cadenas para detectar discrepancias tipográficas con la salida estándar; la fidelidad 32/32 al checkpoint original reduce regresiones.
- Auditoría y verificación de calidad de OCR: usar la coincidencia exacta con el checkpoint original como referencia para validar cambios en el preprocesado de imagen o en el detector de regiones de fórmula.
- Aplicaciones de química y física en navegador: reconocer fórmulas cortas en plataformas de resolución de problemas, con procesamiento local (privacidad) y mediante ONNX Runtime Web sin servidor.
- Automatización de catálogos de documentación técnica: integrar en servicios HTTP con CPU y ejecutar `ocr.recognize("formula.png")` por lotes para digitalizar libros de texto matemáticos.
- Aplicaciones offline en escritorio: distribuir el paquete de 0,1 GB en una app Electron/Tauri que requiera OCR local de fórmulas sin acceso a internet.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (`strangelab-pix2text-original`, 32 recortes congelados de UniMER-Test; los resultados están marcados como `verified: false`).

| Métrica | Decodificador original | Decodificador con caché |
|---|---|---|
| Mediana de reconocimiento, nativo Pix2Text (Apple M4, CPU, 2 hilos ONNX Runtime) | 186 ms | 92 ms |
| Mediana de reconocimiento, Chromium WASM (OCR Buddy 2.6.1 cache-aware) | 757 ms | 365 ms |
| Cadenas LaTeX idénticas al original | 32 / 32 | 32 / 32 |

Notas sobre la medición: incluye warm-up previo; en una imagen ambos caminos alcanzaron el mismo tope de generación. Las cifras proceden de la model card y no han sido verificadas de forma independiente en la información disponible. No se reportan métricas de precisión sobre datasets completos (por ejemplo, exact-match sobre el total de UniMER-Test).

## Requisitos de hardware

- Inferencia en CPU: el paquete está configurado para `device="cpu"` y `CPUExecutionProvider` mediante ONNX Runtime; las mediciones de referencia son de 92 ms por recorte en Apple M4 con dos hilos.
- VRAM estimada: no disponible (el uso documentado es CPU y WASM; el tamaño de parámetros no se publica). Dado el peso del repositorio (0,1 GB), el footprint es muy reducido.
- GPU recomendadas: no documentadas. Al ser un modelo de OCR de fórmulas de un solo recorte, no se requiere GPU; puede ejecutarse en cualquier CPU moderna (Apple M serie, Intel, AMD) y en GPU opcionalmente vía ONNX Runtime.
- Compatibilidad con GPU de consumidor: sí, cabe holgadamente en cualquier GPU de consumidor mediante ONNX Runtime si el integrador lo desea, aunque no hay cifras publicadas para ese modo.
- Opciones de despliegue: Pix2Text 1.1.7 con `optimum` 1.27.0 y `onnxruntime` 1.32.0, ONNX Runtime nativo, ONNX Runtime Web (WASM) en navegador e integración con OCR Buddy 2.6.1 (requiere build cache-aware para aprovechar `decoder_model_merged.onnx`).
- Latencia y throughput: 92 ms medianos por recorte en CPU Apple M4 nativo y 365 ms en Chromium WASM; throughput no documentado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / vocabulario | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| strangelab/pix2text-mfr-onnx-cache | Exportación ONNX con caché KV del MFR original | no disponible | 1.200 tokens LaTeX | 92 ms nativo (M4) y 365 ms WASM en 32 recortes UniMER-Test; coincidencia 32/32 con el original | MIT | Hugging Face (`strangelab/pix2text-mfr-onnx-cache`) |
| breezedeus/pix2text-mfr | Checkpoint original (vision encoder-decoder) | no disponible | 1.200 tokens LaTeX | 186 ms nativo (M4) y 757 ms WASM en las mismas 32 muestras | MIT | Hugging Face (`breezedeus/pix2text-mfr`) |
| strangelab/pix2text-mfr-1.5-onnx-cache | Exportación ONNX con caché para la versión 1.5 del MFR | no disponible | no disponible | no disponible | no especificada en la información disponible | Hugging Face (`strangelab/pix2text-mfr-1.5-onnx-cache`) |

Otros modelos de OCR de fórmulas (LaTeX-OCR, Nougat, UniMERNet, etc.) podrían ser comparables, pero no se dispone de datos en la información proporcionada para realizar una comparación rigurosa.

## Limitaciones y advertencias

- Alcance restringido: el modelo solo produce LaTeX con el vocabulario original de 1.200 tokens; no es un modelo de texto general ni admite tool calling, agentes ni razonamiento multi-paso.
- Sensibilidad al recorte de entrada: está entrenado para recortes de una sola fórmula; el rendimiento fuera de ese dominio (párrafos, tablas, multi-fórmula) no está documentado.
- Verificación de resultados: los benchmarks declarados en el `model-index` figuran como `verified: false` y provienen de una sola fuente (Strange Lab). Conviene reproducirlos antes de decisiones de producción críticas.
- Muestra de evaluación pequeña: 32 recortes congelados de UniMER-Test; no hay métricas de precisión ni cobertura sobre el dataset completo.
- Integración en navegador: el aprovechamiento de la caché requiere un build cache-aware (OCR Buddy 2.6.1 o equivalente); integraciones que no lo soportan usarán `decoder_model_merged.onnx` como un decodificador estándar sin ganancia.
- Sin cuantización documentada: los parámetros mantienen FP32; si se requiere reducir huella o latencia adicional, la cuantización queda a cargo del integrador y sin garantías de fidelidad.
- Idiomas: no se publica información lingüística; la cadena de entrada/salida es puramente simbólica (LaTeX) y no debe evaluarse como un modelo multilingüe.
- Licencia MIT: permite uso comercial y modificación; es necesario conservar la atribución y el aviso de licencia. La información procede de BreezeDeus (entrenamiento) y Strange Lab (exportación ONNX).
- Dependencias versionadas: la documentación fija combinaciones concretas de versiones (pix2text 1.1.7, cnstd 1.2.7.1, cnocr 2.3.2.3, torch 2.7.1, torchvision 0.22.1, transformers 4.52.3, optimum 1.27.0, onnxruntime 1.32.0, huggingface-hub 0.36.0); otras combinaciones no están validadas en la información disponible.
- Generación truncada: en una de las 32 muestras ambos decodificadores alcanzaron el tope de generación, por lo que la salida podría ser incompleta en fórmulas largas o complejas.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/strangelab/pix2text-mfr-onnx-cache
- Model card / mediciones y limitaciones: https://huggingface.co/strangelab/pix2text-mfr-onnx-cache/blob/7b5c34d7ac68f2d4cd574bc5fc4fbb8e17588f84/README.md
- Decodificador con caché (`decoder_model_merged.onnx`): https://huggingface.co/strangelab/pix2text-mfr-onnx-cache/blob/main/decoder_model_merged.onnx
- Licencia MIT: https://huggingface.co/strangelab/pix2text-mfr-onnx-cache/blob/94cf271bd6216eabadbdccf595d17045ccde3438/LICENSE
- Modelo base (Pix2Text MFR de BreezeDeus): https://huggingface.co/breezedeus/pix2text-mfr/tree/bea257edb2653f2ae413b084f2ac0e8299d08df0
- Exportación ONNX con caché para MFR 1.5: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Dataset UniMER (recortes de evaluación): https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
- Código de OCR Buddy (integración cache-aware): https://github.com/Fanfulla/OCR-buddy/tree/ff41a02637e5c84c183bac29270d50aa8137b7b2
