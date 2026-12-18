# software-mansion/cohere-transcribe-2.0-nano-ExecuTorch

## Resumen

Cohere Transcribe 2.0 nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por CohereLabs, aqui distribuido en formato ExecuTorch por Software Mansion para su ejecucion en dispositivo (on-device) a traves de la libreria React Native ExecuTorch. El modelo base es `CohereLabs/cohere-transcribe-2.0-nano`, y esta exportacion proporciona programas `.pte` listos para ejecutarse en moviles, con variantes para distintos backends de aceleracion (XNNPACK, Vulkan, QNN y MLX).

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada (8da4w, a16w4 y 4-bit weights) de un modelo ASR multilingue de 14 idiomas que cabe en ~300 MiB por fichero, permitiendo transcripcion en tiempo real en dispositivos sin GPU dedicada. El modelo procesa hasta 35 segundos de audio por pasada y expone dos metodos (`encode` y `decode`), donde `encode` devuelve tambien las salidas de las cabezas de alineamiento para generar timestamps a nivel de palabra.

No se dispone de informacion sobre arquitectura interna, numero de parametros totales ni datos de entrenamiento en la informacion proporcionada; la ficha refleja unicamente los datos disponibles en el repositorio y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base ASR de CohereLabs; exportado a ExecuTorch) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventana de audio: 35 s por pasada) |
| Tipos de cuantizacion | 8da4w (XNNPACK, Vulkan); a16w4 (QNN); 4-bit weights fp16 (MLX) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (programas compilados); tokenizadores JSON |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base (tipo de encoder/decoder, atencion, numero de capas o dimensiones). Lo que si se detalla es la estructura de la exportacion a ExecuTorch: cada variante `.pte` expone dos metodos, `encode` (que tambien devuelve las salidas de las cabezas de alineamiento para timestamps de palabra) y `decode`. La variante XNNPACK emplea cuantizacion 8da4w con el decoder, projector y cabeza de salida en 8da8w y el resto de lineales en 8da4w (grupo 32). Las variantes QNN usan activaciones de 16 bits y pesos de 4 bits, y las variantes MLX usan fp16 con pesos de 4 bits.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF/DPO. El exportador utilizado esta disponible en el repositorio `executorch-export-recipes` de software-mansion-labs.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion de audio de hasta 35 segundos por pasada.
- Generacion de timestamps a nivel de palabra mediante las cabezas de alineamiento devueltas por `encode` (requiere `alignment_tokenizer.json`).
- Ejecucion on-device en dispositivos moviles mediante React Native ExecuTorch.
- Soporte de multiples backends de aceleracion: XNNPACK (CPU), Vulkan (encoder en GPU), QNN (Hexagon NPU, arquitecturas v73, v75, v79, v81) y MLX (encoder en Apple Silicon).
- No se indica soporte de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles: el modelo cabe en ~300 MiB y se ejecuta on-device con XNNPACK, permitiendo transcribir grabaciones de hasta 35 s sin enviar audio a la nube y preservando la privacidad.
- Subtitulado y generacion de transcripciones con marcas de tiempo: usando `encode` con las cabezas de alineamiento y `alignment_tokenizer.json` se obtienen timestamps por palabra, utiles para subtitulos o indexacion de audio.
- Asistentes de voz offline en Android de gama alta: la variante QNN a16w4 aprovecha el NPU Hexagon (v73/v75/v79/v81) para reducir consumo energetico y latencia en tareas de dictado.
- Aplicaciones iOS/macOS con aceleracion MLX: la variante MLX 4w ejecuta el encoder en Apple Silicon con pesos de 4 bits, adecuada para apps nativas que requieren transcripcion local.
- Procesamiento por lotes de audio corto en servidores edge: las variantes Vulkan o XNNPACK permiten desplegar transcripcion multilingue en dispositivos sin GPU dedicada, con throughput adecuado para colas de audio de hasta 35 s.
- Accesibilidad y dictado multilingue: soporte de 14 idiomas con una unica exportacion, util para apps de accesibilidad que necesitan cambiar de idioma sin descargar modelos adicionales.

## Benchmarks y rendimiento

Datos de WER (CER para ko/ja) con greedy decoding, idioma conocido y modo limpio, segun la model card:

| Precision | en | fr | de | ko | ja |
|---|---|---|---|---|---|
| fp32 | 11.3 | 6.6 | 8.4 | 5.1 | 4.2 |
| Fichero XNNPACK | 11.1 | 6.3 | 8.4 | 5.6 | 4.2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los ficheros `.pte` ocupan entre ~301 MiB (MLX) y ~343 MiB (Vulkan); el repo completo pesa 2.7 GB. El consumo en ejecucion depende del backend y del runtime ExecuTorch, pero el modelo esta disenado para caber en memoria de moviles.
- GPU recomendadas: no aplica GPU de escritorio; los backends objetivo son CPU (XNNPACK), GPU movil via Vulkan, NPU Hexagon (QNN v73/v75/v79/v81) y Apple Silicon (MLX).
- Cabe en GPU consumer: no es el objetivo; el modelo esta pensado para ejecucion on-device en moviles y portatiles Apple.
- Opciones de despliegue: React Native ExecuTorch (runtime ExecuTorch v1.6.0); tambien puede cargarse en un runtime ExecuTorch propio siguiendo la nota de compatibilidad del repositorio de PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada. Nota importante: los ficheros se publican para ExecuTorch v1.6.0 y no hay garantia de compatibilidad hacia adelante con runtimes anteriores.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas (parametros, contexto, rendimiento, licencia y disponibilidad de otros modelos ASR). Se indica expresamente "no disponible".

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios especificos (acentos, ruido, audio de baja calidad).
- Riesgo de alucinacion en transcripciones: no se documenta en la model card; el WER de referencia (11.3 en ingles en fp32) indica errores no despreciables en condiciones limpias.
- Ventana de audio limitada a 35 segundos por pasada; audios mas largos requieren segmentacion manual.
- Los ficheros QNN son especificos por arquitectura Hexagon y no existe variante para v69.
- Compatibilidad restringida a ExecuTorch v1.6.0; runtimes anteriores pueden fallar al cargar los `.pte`.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano` por si impone restricciones adicionales.
- El modelo es exclusivamente ASR; no soporta generacion de texto, razonamiento, codigo ni vision.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/cohere-transcribe-2.0-nano-ExecuTorch
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentacion de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Exportador (executorch-export-recipes): https://github.com/software-mansion-labs/executorch-export-recipes/tree/main/exporter_models/cohere_transcribe
