# ryusei-46/audioseal-16bits-ONNX

## Resumen

AudioSeal 16 bits ONNX es una exportación al formato ONNX de los dos componentes principales de AudioSeal 0.2, el sistema de marcado de agua (watermarking) de audio desarrollado por Meta: el generador `audioseal_wm_16bits` y el detector `audioseal_detector_16bits`. No se trata de un modelo de lenguaje ni de un modelo generativo de audio, sino de una pareja generador-detector diseñada para insertar y verificar una marca imperceptible de 16 bits en señales de audio, lo que permite identificar audio sintético o rastrear su procedencia.

Este repositorio concreto (`ryusei-46/audioseal-16bits-ONNX`) no es un desarrollo original: es una copia sin modificar de la exportación publicada en `DarumaHQ/audioseal-onnx` (commit `55477a4c93a98fd9c38f59173d506c7e9a803589`), fijada como fuente de descarga estable para una herramienta web de lectura y doblaje que se ejecuta en el navegador. El autor lo mantiene para garantizar la reproducibilidad de las descargas.

Los grafos ONNX (opset 17) funcionan en CPU mediante onnxruntime y onnxruntime-web (WASM), lo que los hace aptos para inferencia en el navegador sin GPU. El generador ocupa unos 58,8 MB y el detector unos 34,7 MB, con una licencia MIT heredada del modelo original de Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de audio para watermarking (generador y detector separados); arquitectura interna no detallada en la información disponible |
| Parámetros totales | No disponible (tamaños de fichero: generador 58.818.989 bytes, detector 34.662.285 bytes) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa ventanas de audio de hasta 10 segundos (T múltiplo de 320) |
| Tipos de cuantización | Exportación ONNX en fp32 (f32); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (independiente del idioma; opera sobre señal de audio) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo original AudioSeal (Meta, 2024) se compone de un generador que produce una señal de marca de agua y un detector que estima, muestra a muestra, la presencia de dicha marca y decodifica el mensaje de 16 bits embebido. La información disponible no detalla la arquitectura interna (capas, tipo de bloques convolucionales o atencionales) ni el volumen o composición del dataset de entrenamiento, por lo que estos datos se consideran no disponibles.

La innovación relevante de AudioSeal es su diseño de detección localizada: el detector devuelve una probabilidad por muestra (`prob` de forma `[B, T]`), lo que permite localizar fragmentos marcados dentro de una señal más larga, además de recuperar los 16 bits del mensaje (`bits` de forma `[B, 16]`). Esta exportación a ONNX conserva esa interfaz de entrada/salida y añade compatibilidad con ejecución en CPU y en navegador mediante WASM.

## Capacidades

- Inserción de marcas de agua inaudibles de 16 bits en audio mono a 16 kHz (generador: `audio` f32 `[B, 1, T]` + `message` i64 `[B, 16]` → `watermark` f32 `[B, 1, T]`).
- Detección de marcas de agua con probabilidad por muestra (detector: `audio` f32 `[B, 1, T]` → `prob` f32 `[B, T]` y `bits` f32 `[B, 16]`).
- Recuperación del mensaje de 16 bits embebido para verificar autenticidad o trazabilidad.
- Procesamiento por ventanas de hasta 10 segundos, con relleno a múltiplos de 320 muestras y recorte posterior.
- Uso con audio de otras frecuencias de muestreo: se genera la marca sobre la versión remuestreada a 16 kHz y se vuelve a la frecuencia original antes de sumarla.
- Ejecución en CPU (onnxruntime) y en navegador (onnxruntime-web WASM).
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.

## Casos de uso

- Trazabilidad de audio sintético: insertar una marca de 16 bits en audio generado por TTS o clonación de voz para poder atribuir su origen y detectar uso no autorizado.
- Herramientas de lectura y doblaje en navegador: el propio autor usa esta copia como fuente fijada para su herramienta web (Media Tools), verificando marcas en el cliente sin servidor.
- Verificación de integridad de contenido: comprobar si un fragmento de audio distribuido conserva la marca original y si los 16 bits coinciden con los esperados.
- Moderación de plataformas: detectar audio marcado como sintético antes de su publicación, combinando el umbral de probabilidad con la coincidencia de bits.
- Investigación en watermarking: banco de pruebas reproducible para evaluar robustez del detector frente a recodificación, ruido o recortes.
- Pipelines de postproducción: marcar automáticamente locuciones generadas y auditar lotes mediante el detector en CPU, sin necesidad de GPU.
- Análisis forense de medios: localizar qué tramos de una grabación larga contienen marca, gracias a la salida de probabilidad por muestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: ambos grafos funcionan con onnxruntime; el generador (≈58,8 MB) y el detector (≈34,7 MB) caben holgadamente en memoria RAM convencional.
- GPU: no se documenta requisito de GPU; al ser modelos pequeños, una GPU consumer (por ejemplo, RTX 4090) no es necesaria y la información no aporta cifras de aceleración.
- Navegador: compatible con onnxruntime-web (WASM), por lo que puede ejecutarse en el cliente sin aceleración dedicada.
- Despliegue: onnxruntime, onnxruntime-web; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ryusei-46/audioseal-16bits-ONNX | Watermarking de audio (generador + detector) | ≈93,5 MB en total (ONNX) | ONNX opset 17 | MIT | Hugging Face |
| facebook/audioseal | Watermarking de audio (original) | No disponible | Pesos PyTorch | MIT | Hugging Face / GitHub |
| DarumaHQ/audioseal-onnx | Exportación ONNX de AudioSeal | No disponible | ONNX | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo oficial de Meta: es una copia no modificada de una exportación de terceros; el README de este repositorio es el único texto redactado por su autor.
- El audio debe ser mono a 16 kHz para la inferencia directa; otras frecuencias requieren remuestreo y reconstrucción de la señal marcada.
- La longitud de las ventanas está limitada a 10 segundos y `T` debe ser múltiplo de 320, con relleno y recorte manual.
- La detección basada solo en el umbral de probabilidad puede dar falsos positivos en tonos puros o acordes; se recomienda combinar con la coincidencia de los 16 bits.
- No se documentan sesgos, tasas de alucinación ni evaluación de robustez frente a ataques (compresión, filtrado, recorte) en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright original incluido en el fichero `LICENSE`.
- Al ser una copia fijada a un commit concreto, no recibirá actualizaciones del modelo original salvo que el autor las sincronice manualmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryusei-46/audioseal-16bits-ONNX
- Exportación de origen: https://huggingface.co/DarumaHQ/audioseal-onnx
- Modelo original de Meta: https://huggingface.co/facebook/audioseal
- Código de AudioSeal: https://github.com/facebookresearch/audioseal
- Artículo (arXiv): https://arxiv.org/abs/2401.17264
- Herramienta del autor: https://media.tools.ryusei.io/
