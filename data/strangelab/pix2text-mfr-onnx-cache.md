# strangelab/pix2text-mfr-onnx-cache

## Resumen

Pix2Text MFR con decodificacion ONNX cacheada es una exportacion optimizada del modelo de reconocimiento de formulas matematicas (MFR, *Mathematical Formula Recognition*) de Pix2Text, desarrollado originalmente por BreezeDeus. El modelo base, `breezedeus/pix2text-mfr`, es un encoder-decoder de vision especializado en transcribir recortes de formulas matematicas a LaTeX. Esta variante, publicada por Strange Lab, mantiene intactos el encoder, el tokenizer y los pesos FP32 del decoder, y anade un grafo ONNX con cache de atencion (KV-cache) para acelerar la decodificacion autoregresiva.

La relevancia de esta ficha no reside en un nuevo modelo de lenguaje, sino en una optimizacion de inferencia: el mismo checkpoint con un decoder cacheado que reduce la latencia de reconocimiento en CPU y en navegador. Segun la model card, en 32 recortes congelados de UniMER-Test el tiempo mediano de reconocimiento en caliente paso de 186 ms a 92 ms en un Apple M4 con dos hilos de ONNX Runtime, manteniendo las 32 cadenas LaTeX identicas.

El paquete esta pensado para integrarse en Pix2Text 1.1.7 y en visores OCR basados en navegador (OCR Buddy), con licencia MIT y un tamano de repositorio de 0,1 GB. No es un modelo generativo de proposito general: es un componente de OCR de formulas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de vision (vision-encoder-decoder) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (vocabulario de 1.200 tokens) |
| Tipos de cuantizacion | no disponible; el decoder conserva parametros FP32 |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`decoder_model_merged.onnx` y ficheros del encoder/tokenizer) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de vision: un encoder procesa la imagen del recorte de formula y un decoder autoregresivo genera la secuencia LaTeX token a token sobre un vocabulario de 1.200 tokens. Strange Lab no reentrena el modelo: reutiliza el checkpoint original de BreezeDeus y exporta el decoder a ONNX anadiendo un mecanismo de cache de atencion que reutiliza el estado del decoder entre pasos de decodificacion, evitando recalcular la atencion completa en cada token generado.

La innovacion tecnica es, por tanto, la decodificacion con KV-cache en ONNX Runtime, compatible con ejecucion en CPU (`CPUExecutionProvider`) y con ONNX Runtime Web WASM para navegador. El encoder y el tokenizer coinciden con los ficheros del publicador original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento de formulas matematicas: transcribe un recorte de imagen de una formula a una cadena LaTeX.
- Salida con vocabulario LaTeX de 1.200 tokens.
- Decodificacion cacheada en ONNX Runtime para reducir latencia en CPU.
- Ejecucion en navegador mediante ONNX Runtime Web WASM (requiere build con soporte de cache).
- Integracion con la libreria Pix2Text mediante `LatexOCR`.
- Capacidad de abtencion: segun la model card, en las pruebas en navegador se mantuvieron las decisiones de abtencion del modelo original.
- No soporta tool calling, agentes, vision general, audio ni razonamiento multi-paso; su alcance es exclusivamente OCR de formulas.

## Casos de uso

- Digitalizacion de apuntes y libros de matematicas: se recortan las formulas de un PDF o imagen y el modelo las convierte a LaTeX para su inclusion en documentos editables, aprovechando la decodificacion cacheada para procesar lotes grandes con menor latencia.
- Edicion de contenido cientifico en web: un editor Markdown o LaTeX puede invocar el modelo en el navegador via ONNX Runtime Web WASM para convertir una formula pegada como imagen en codigo LaTeX sin enviar la imagen a un servidor.
- Construccion de bancos de ejercicios: se extraen formulas de examenes escaneados y se normalizan a LaTeX para alimentar plataformas de practica o generadores de problemas.
- Integracion en pipelines de accesibilidad: conversion de formulas en imagenes a LaTeX para lectores de pantalla y herramientas de texto alternativo en entornos educativos.
- OCR de formulas en aplicaciones de escritorio: el paquete se integra en Pix2Text 1.1.7 con `device="cpu"`, adecuado para herramientas locales que no dispongan de GPU.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU, permite desplegar el reconocimiento de formulas en entornos de bajo coste donde no hay aceleradores dedicados.
- Preprocesado para busqueda matematica: convertir formulas de capturas a LaTeX para indexarlas y permitir busquedas por expresion en repositorios de documentos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones de latencia sobre 32 recortes congelados de UniMER-Test, no metricas de precision frente a otros modelos.

| Entorno | Metrica | Modelo original | Variante con cache |
|---|---|---|---|
| Apple M4, CPU, 2 hilos ONNX Runtime | Tiempo mediano de reconocimiento en caliente | 186 ms | 92 ms |
| Chromium headless, ONNX Runtime Web WASM | Tiempo mediano | 757 ms | 365 ms |

En ambos entornos se conservaron las 32 cadenas LaTeX y, en el caso del navegador, las decisiones de abtencion. Ambas ejecuciones alcanzaron el mismo limite de generacion en una imagen. No se han publicado resultados de benchmarks de precision (por ejemplo, tasas de acierto exacto o distancia de edicion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en CPU.
- GPU recomendadas: no se especifican; el flujo documentado usa `CPUExecutionProvider`.
- Cabe en GPU de consumo: no se ha documentado; el caso de uso principal es CPU y navegador.
- Opciones de despliegue: ONNX Runtime (CPU), ONNX Runtime Web WASM en navegador, Pix2Text 1.1.7 con `LatexOCR`, y builds de OCR Buddy con soporte de cache.
- Latencia: 92 ms de mediana en caliente en Apple M4 con dos hilos (frente a 186 ms sin cache); 365 ms de mediana en Chromium headless con WASM (frente a 757 ms).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| strangelab/pix2text-mfr-onnx-cache | Encoder-decoder de vision ONNX con KV-cache | no disponible | MIT | Hugging Face | Optimizacion de latencia sobre el checkpoint original |
| breezedeus/pix2text-mfr | Encoder-decoder de vision (checkpoint original) | no disponible | MIT | Hugging Face | Modelo base; sin cache ONNX |
| Otros OCR de formulas (p. ej. variantes de LaTeX-OCR) | Encoder-decoder de vision | no disponible | variable | Hugging Face / GitHub | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: solo reconoce formulas matematicas recortadas; no es un modelo de texto general ni de vision general.
- Dependencia de recortes: el rendimiento se ha medido sobre recortes de formula, no sobre paginas completas; la deteccion previa de formulas debe hacerla otro componente (por ejemplo, el detector de Pix2Text).
- Limite de generacion: en una de las 32 imagenes de prueba se alcanzo el limite de generacion, lo que indica que formulas muy largas pueden truncarse.
- Precision no documentada: la model card solo reporta latencia y conservacion de las 32 cadenas de prueba; no hay metricas de exactitud amplias.
- Requisito de build con cache: los integradores en navegador necesitan una build de OCR Buddy con soporte de cache para usar `decoder_model_merged.onnx`; el decoder debe descargarse por separado.
- Idiomas: no disponible; la salida es LaTeX, pero no se documenta el comportamiento ante formulas con texto natural en distintos idiomas.
- Licencia MIT: permite uso comercial, pero conviene conservar los avisos de copyright del checkpoint original de BreezeDeus y del exportador.
- Sin datos de sesgo ni de alucinacion: no se han publicado evaluaciones de sesgo; el riesgo principal es la generacion de LaTeX incorrecto en formulas complejas o imagenes de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-onnx-cache
- Decoder cacheado (`decoder_model_merged.onnx`): https://huggingface.co/strangelab/pix2text-mfr-onnx-cache/blob/main/decoder_model_merged.onnx
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr/tree/bea257edb2653f2ae413b084f2ac0e8299d08df0
- Dataset UniMER-Test: https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
- Codigo fuente de OCR Buddy: https://github.com/Fanfulla/OCR-buddy/tree/ff41a02637e5c84c183bac29270d50aa8137b7b2
- Licencia MIT: https://huggingface.co/strangelab/pix2text-mfr-onnx-cache/blob/main/LICENSE
