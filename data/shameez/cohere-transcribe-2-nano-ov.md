# shameez/cohere-transcribe-2-nano-ov

## Resumen

`shameez/cohere-transcribe-2-nano-ov` es una conversión no oficial a OpenVINO IR del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, desarrollado por Cohere Labs (Cohere) y publicado bajo licencia Apache 2.0. Se trata de un modelo de 450 millones de parámetros con soporte de marcas de tiempo a nivel de palabra ("word timestamps") para 14 idiomas, pensado para transcripción local sin envío de datos a servidores externos.

La conversión fue realizada por el usuario `shameez` para la aplicación de escritorio Scrybe (Windows), que ejecuta el modelo localmente mediante OpenVINO sobre NPU, GPU o CPU. Los grafos están divididos y editados para el runtime propietario de Scrybe: el encoder se separa en un tronco (`nano_trunk`) y cabezas de frontera de palabra (`nano_heads`), y el decoder es "stateful" con caché KV y entradas de atención cruzada como estados de OpenVINO.

Es relevante porque demuestra un flujo completo de cuantización y despliegue local de un modelo ASR moderno en hardware de consumo, con verificación de integridad (SHA-256) y pruebas de autocomprobación, aunque no es un reemplazo directo del checkpoint original para uso con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (según el checkpoint base `cohere-transcribe-2.0-nano`; detalles internos no disponibles en la información) |
| Parametros totales | ~450 M (según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (pesos convertidos a OpenVINO IR en FP16) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); tokenizers en `tokenizer.json` y `openvino_tokenizer.*` |

## Arquitectura y entrenamiento

La información disponible describe la arquitectura de la conversión, no los detalles de entrenamiento del checkpoint original. El modelo base es un ASR de 450 M de parámetros con encoder y decoder transformer, con cabezas de frontera de palabra para producir marcas de tiempo a nivel de palabra. En esta conversión OpenVINO, el encoder se divide en `nano_trunk` (tronco) y `nano_heads` (cabezas de frontera de palabra), donde las cinco convoluciones punto a punto de la cabeza de frontera se reescriben como multiplicaciones matriciales equivalentes. El decoder (`nano_decoder`) es stateful, con caché KV y entradas de atención cruzada como estados de OpenVINO.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO. La conversión se realizó con OpenVINO 2026.4.1, openvino_tokenizers 2026.4.1.0, PyTorch 2.15.0, Transformers 5.27.1 y Python 3.12, mediante scripts reproducibles (se verificó que re-ejecutar los pasos de freeze y tokenizers produce archivos idénticos byte a byte). El checkpoint fuente es el commit `bb5db01cc62986c11ea68c7e141ca95a262cc35b`.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de marcas de tiempo a nivel de palabra ("word timestamps") mediante cabezas de frontera de palabra.
- Ejecución local en NPU, GPU o CPU mediante OpenVINO, sin envío de datos a servicios externos.
- Autocomprobación de integridad y salida esperada por dispositivo (`selftest.json` y archivos `selftest_*`).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción local en aplicaciones de escritorio: integración en la app Scrybe (Windows) para transcribir audio sin conexión, usando OpenVINO en NPU/GPU/CPU y verificando SHA-256 de cada archivo antes de ejecutar.
- Actas de reuniones con marcas de tiempo: el modelo produce timestamps por palabra, lo que permite generar actas sincronizadas y navegables en grabaciones de reuniones (los self-tests usan el AMI Meeting Corpus).
- Subtitulado y alineación de audio: los word timestamps facilitan la creación de subtítulos con tiempos precisos por palabra para vídeo o podcast.
- Dictado multilingüe: soporte de 14 idiomas para aplicaciones de dictado o notas de voz en entornos corporativos con requisitos de privacidad (procesamiento 100 % local).
- Indexación y búsqueda de audio: transcripción por lotes de archivos de audio para construir índices de texto buscables en archivos históricos o grabaciones de atención al cliente.
- Evaluación de hardware de inferencia: los archivos `selftest_*` permiten validar que un equipo concreto (NPU, GPU o CPU) produce las salidas esperadas antes de desplegar la aplicación.
- Prototipado de pipelines ASR en Python: aunque los grafos no cargan con Transformers, los scripts de conversión y el `nano_export.json` documentan puertos, estados y ajustes de OpenVINO por dispositivo, útiles como referencia para conversiones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,9 GB; los pesos en FP16 suman aproximadamente 0,9 GB (`nano_trunk.bin` ~757 MB, `nano_decoder.bin` ~151 MB, `nano_heads.bin` ~3,9 MB), por lo que la inferencia cabe en menos de 1 GB de memoria de dispositivo más el overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos; el runtime usa OpenVINO sobre NPU, GPU o CPU del PC.
- Cabe en GPU de consumo: sí, por tamaño (sub-1 GB en FP16), aunque no se detallan modelos concretos probados.
- Opciones de despliegue: OpenVINO 2026.4.1 (obligatorio) con openvino_tokenizers 2026.4.1.0; no es compatible con Transformers ni se han probado otros runtimes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `shameez/cohere-transcribe-2-nano-ov` | ~450 M | No disponible | 14 | Apache 2.0 | OpenVINO IR | Conversión no oficial para Scrybe; no carga con Transformers |
| `CohereLabs/cohere-transcribe-2.0-nano` | ~450 M | No disponible | 14 | Apache 2.0 | PyTorch (safetensors, presumiblemente) | Checkpoint original; recomendado para otros usos |
| Otras alternativas ASR | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información |

## Limitaciones y advertencias

- No es una versión oficial de Cohere: Cohere no ha revisado ni respaldado estos archivos.
- Los grafos están divididos y editados para el runtime de Scrybe; no cargan con Transformers y no se han probado otros runtimes.
- Requiere versiones específicas: OpenVINO 2026.4.1 y openvino_tokenizers 2026.4.1.0.
- Uso previsto limitado a la app Scrybe (Windows); para cualquier otro uso se recomienda partir del checkpoint original.
- Riesgo de alucinación en transcripción: no se documentan tasas de error (WER) ni evaluaciones publicadas.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el archivo `NOTICE` documenta los cambios realizados.
- Los datos de autocomprobación derivan del AMI Meeting Corpus (CC BY 4.0), con dos fragmentos recortados (5,88 s y 10,40 s); no representan condiciones de audio arbitrarias.
- Repositorio con muy poca tracción (40 descargas, 0 likes) y creado en diciembre de 2026; sin mantenimiento documentado más allá de la actualización inicial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shameez/cohere-transcribe-2-nano-ov
- Checkpoint base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
