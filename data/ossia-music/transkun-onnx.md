# ossia-music/transkun-onnx

## Resumen

Transkun v2 ONNX (Ossia) es una exportación independiente y autocontenida a ONNX (opset 18, FP32) del modelo Transkun v2.0.1 de Yujia Yan, un sistema de transcripción automática de piano basado en Neural Semi-CRF. El paquete lo publica la organización ossia-music para permitir inferencia local en CPU dentro de la aplicación Ossia, sin depender del entorno PyTorch original ni de código Python en tiempo de ejecución.

El modelo resuelve la transcripción de audio de piano a eventos MIDI (nota, onset, offset y velocidad), una tarea clásica de MIR (Music Information Retrieval). El autor reporta un F1 de notas de 0,984 sobre el conjunto MAESTRO. La relevancia de esta ficha radica en que el export ONNX incluye no solo el grafo principal sino también las cabezas de atributos, las tablas de filtros mel y ventanas de análisis, y un mapa de símbolos, lo que permite reproducir la inferencia completa en entornos nativos (Rust, C++, etc.) con paridad numérica verificada frente al modelo PyTorch original.

El repositorio ocupa 0,1 GB y contiene cinco ficheros: dos grafos ONNX (`transkun.onnx` de 52,7 MB y `transkun-heads.onnx` de 3,4 MB) y tres tablas binarias en FP32/INT32. No se proporcionan datos sobre arquitectura interna detallada, número de parámetros totales ni longitud de contexto en el sentido de modelos de lenguaje, ya que se trata de un modelo de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neural Semi-CRF (transcripción de piano sobre representación tiempo-frecuencia) |
| Parametros totales | no disponible (repo de 0,1 GB; grafo principal de 52,7 MB en FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de análisis de 4096 muestras; entrada `[1, T, 229, 6]`) |
| Tipos de cuantizacion | FP32 (export ONNX opset 18) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT (código y pesos upstream); dataset MAESTRO con CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (opset 18) + tablas binarias FP32/INT32 (`freq2mels.f32`, `windows.f32`, `symbols.i32`) |

## Arquitectura y entrenamiento

El modelo upstream es Transkun v2.0.1, una red de transcripción de piano con decodificación Neural Semi-CRF. La entrada del grafo principal es un tensor `featuresBatch` de forma `[1, T, 229, 6]`, es decir, T marcos temporales con 229 bandas mel y 6 ventanas de análisis (1 Hann más 5 gaussianas aprendidas). El grafo produce dos salidas: `S [T, T, 90]`, una matriz de puntuaciones sobre 90 símbolos (mapa `[-64, -67, 21..108]`), y `ctx [90, T, 256]`, representaciones contextuales por símbolo. Las cabezas de atributos (`transkun-heads.onnx`) reciben `attr [N, 768]` y devuelven `velLogits [N, 128]` y `ofRaw [N, 4]`, es decir, la distribución de velocidad MIDI y las predicciones de onset/offset.

El entrenamiento se realizó sobre el dataset MAESTRO, según indica la model card. No se detallan en la información disponible el número de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de audio). La innovación técnica destacable es la decodificación Neural Semi-CRF, que modela explícitamente las transiciones entre eventos de nota, y la exportación ONNX autocontenida con tablas de front-end embebidas que permiten inferencia sin Python.

## Capacidades

- Transcripción automática de audio de piano a eventos MIDI (nota, onset, offset, velocidad).
- Decodificación Neural Semi-CRF sobre 90 símbolos con representaciones contextuales por símbolo.
- Predicción de velocidad MIDI en 128 niveles mediante `velLogits`.
- Predicción de onset y offset mediante `ofRaw`.
- Inferencia en CPU con latencia reportada de 0,84 s para T=691 en el grafo principal.
- Paridad numérica verificada frente al modelo PyTorch original (correlación 1,000000, error relativo <= 5,04e-5).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de audio, no de lenguaje).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de grabaciones de piano en aplicaciones de escritorio: el export ONNX permite ejecutar la transcripción completa en CPU local dentro de Ossia sin dependencias de PyTorch, adecuado para usuarios que necesitan convertir audio a MIDI en su propia máquina.
- Generación de partituras MIDI a partir de interpretaciones: el modelo predice nota, onset, offset y velocidad, lo que permite exportar directamente a ficheros MIDI para edición posterior en DAW o software de notación.
- Análisis de interpretación pianística: la predicción de velocidad MIDI en 128 niveles y la precisión de onset/offset (mediana 0,260 ms, máximo 0,781 ms en la validación) permiten estudiar dinámica y articulación de intérpretes.
- Integración en pipelines nativos en Rust o C++: al ser un paquete ONNX autocontenido con tablas binarias, se puede integrar en un worker nativo sin runtime Python, como demuestra la validación end-to-end en Rust con F1=1,0000 sobre una grabación real de 30 s.
- Herramientas de práctica musical y feedback: la transcripción en tiempo casi real (0,84 s para T=691 en CPU) permite comparar la ejecución del estudiante con una partitura de referencia.
- Investigación en MIR reproducible: los scripts de exportación (`checkpoints.json`, `export.py`, `validate.py`, `requirements.lock`) y los hashes SHA-256 permiten reproducir y auditar el proceso de exportación.
- Archivado y preservación de grabaciones: conversión de audio histórico de piano a MIDI para indexación y búsqueda.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| F1 de notas (MAESTRO) | 0,984 | Reportado por el autor upstream para Transkun v2.0.1 |
| Correlación `S` y `ctx` (T=64, 200, 691) | 1,000000 | Validación ONNX vs PyTorch |
| Error relativo máximo (grafo principal) | <= 5,04e-5 | T=691 |
| Correlación `velLogits` y `ofRaw` (N=1, 16, 128) | 1,000000 | Validación de cabezas |
| Error relativo máximo (cabezas) | <= 6,03e-7 | Validación de cabezas |
| Acuerdo argmax de velocidad | 100% | Validación de cabezas |
| F1 end-to-end (grabación real 30 s, Rust) | 1,0000 (165/165 notas) | Paridad con worker Rust |
| Acuerdo exacto de velocidad MIDI | 100,00% (165/165) | Paridad con worker Rust |
| Diferencia de onset/offset | mediana 0,260 ms / máx. 0,781 ms | <= 0,5 tick MIDI |
| Latencia CPU (T=691) | 0,84 s | Grafo principal |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo de transcripción de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el grafo principal pesa 52,7 MB en FP32 y las cabezas 3,4 MB, por lo que la huella de memoria es reducida y compatible con CPU.
- GPU recomendadas: no se especifican; el export está preparado para inferencia local en CPU.
- Cabe en consumer GPU: sí, por el tamaño reducido de los grafos (52,7 MB + 3,4 MB), aunque no se proporcionan requisitos mínimos de GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración nativa en Rust/C++ mediante el paquete ONNX autocontenido, y el worker Rust de referencia incluido en la validación.
- Latencia y throughput estimados: 0,84 s en CPU para T=691 en el grafo principal; no se reporta throughput para otros valores de T.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transkun v2 ONNX (Ossia) | no disponible (52,7 MB FP32) | no disponible (ventana 4096) | F1 0,984 en MAESTRO | MIT (upstream); dataset CC BY-NC-SA 4.0 | Hugging Face (onnx) |
| Transkun v2.0.1 PyTorch (upstream) | no disponible | no disponible | F1 0,984 en MAESTRO | MIT | GitHub Yujia-Yan/Transkun |
| Otros modelos de transcripción de piano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada más allá del propio upstream PyTorch, que es el modelo de referencia frente al que se valida la exportación.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para piano; no se garantiza su funcionamiento en otros instrumentos o en audio polifónico general.
- El dataset de entrenamiento MAESTRO tiene licencia CC BY-NC-SA 4.0, lo que puede restringir el uso comercial de los pesos derivados; la model card recomienda revisar los términos upstream antes de evaluar uso comercial.
- La licencia MIT del código y los pesos upstream no anula las restricciones del dataset de entrenamiento.
- No se proporcionan datos sobre sesgos, tasas de alucinación ni comportamiento en dominios fuera de distribución.
- La longitud de contexto en el sentido de modelos de lenguaje no aplica; la ventana de análisis es de 4096 muestras y la entrada es `[1, T, 229, 6]`, con T variable.
- No se reportan idiomas soportados porque el modelo procesa audio, no texto.
- El export está fijado a FP32 y opset 18; no se ofrecen versiones cuantizadas (INT8, FP16) en el repositorio.
- La validación se realizó con el modelo PyTorch sin modificar; cualquier cambio en el pipeline de preprocesado (filtros mel, ventanas) debe respetar las tablas binarias incluidas para mantener la paridad.

## Enlaces

- Hugging Face: https://huggingface.co/ossia-music/transkun-onnx
- Upstream Transkun (GitHub): https://github.com/Yujia-Yan/Transkun
- Ossia (GitHub): https://github.com/micooz/ossia
- Scripts de exportación: incluidos en el repositorio bajo `scripts/` (`checkpoints.json`, `export.py`, `validate.py`, `requirements.lock`, `README.md`)
