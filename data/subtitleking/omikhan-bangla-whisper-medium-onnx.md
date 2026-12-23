# subtitleking/omikhan-bangla-whisper-medium-onnx

## Resumen

`subtitleking/omikhan-bangla-whisper-medium-onnx` es una conversion a ONNX del checkpoint `OmiKhan/bangla-asr-whisper-medium`, un modelo Whisper medium ajustado para reconocimiento automatico del habla (ASR) en bengali (bangla). El autor original, OmiKhan, lo entreno sobre aproximadamente 300 horas de audio en bengali, y subtitleking ha realizado unicamente la conversion de formato para permitir la inferencia en navegador mediante Transformers.js y WebGPU.

La relevancia de esta version radica en su empaquetado: el encoder se exporta en fp16 y el decoder en cuantizacion 4-bit (MatMul, bloque 32, simetrico) con past key values fusionados, lo que reduce el repositorio a 1,1 GB y hace viable ejecutar ASR en el dispositivo del usuario sin enviar audio a un servidor. El modelo se usa en produccion en Wolfcaps, un generador de subtitulos gratuito que procesa el video localmente.

El modelo conserva el vocabulario BPE bengali propio del checkpoint original, con archivos `tokenizer.json`, `vocab.json` y `merges.txt` en el formato estandar de Whisper para que Transformers.js pueda leerlos. La licencia es Apache-2.0 y el unico idioma soportado es el bengali.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper medium (encoder-decoder transformer) |
| Parametros totales | no disponible (arquitectura Whisper medium, en torno a 769 M en el checkpoint original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s (estandar de Whisper); no se especifica contexto adicional |
| Tipos de cuantizacion | encoder fp16; decoder 4-bit MatMul (bloque 32, simetrico) con past key values |
| Idiomas soportados | bengali (bn) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_fp16.onnx`, `decoder_model_merged_q4.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper medium de OpenAI, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El checkpoint base fue ajustado por OmiKhan sobre aproximadamente 300 horas de audio en bengali, lo que le dota de un vocabulario BPE especifico para ese idioma en lugar de reutilizar el vocabulario multilingue original de Whisper.

La conversion realizada por subtitleking usa Optimum ONNX export en modo `automatic-speech-recognition-with-past`. El encoder se exporta en fp16 con entradas y salidas en fp32, mientras que el decoder fusionado (con past key values) se cuantiza a 4-bit mediante MatMul con bloques de 32 y cuantizacion simetrica. El proceso es reproducible con el directorio `tools/convert-whisper/` del repositorio SubtitleKing. Ademas, se ajusto `generation_config.json` para que `suppress_tokens` parta de la lista estandar de Whisper pero elimine los 17 ids que en este vocabulario corresponden a subpalabras bengalies (en Whisper estandar esos ids son simbolos como ` {` o ` @`). No se dispone de informacion sobre el dataset exacto de entrenamiento, si hubo RLHF/DPO ni sobre innovaciones tecnicas adicionales del ajuste original.

## Capacidades

- Reconocimiento automatico del habla en bengali (transcripcion de audio a texto).
- Inferencia en navegador mediante Transformers.js y WebGPU, sin envio de audio a servidores externos.
- Ejecucion con cuantizacion 4-bit en el decoder, lo que reduce el peso del modelo a 1,1 GB en disco.
- Vocabulario BPE bengali propio con tokens especiales y de timestamp estandar de Whisper (mismos ids que el checkpoint original).
- No escribe timestamps dentro de una ventana de 30 s (limitacion documentada por el autor de la conversion).
- No se documentan capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento extendido.

## Casos de uso

- Generacion de subtitulos en bengali en el navegador: el modelo se integra en Wolfcaps para transcribir videos localmente sin subir el archivo, lo que es adecuado por su empaquetado ONNX + WebGPU y su tamano reducido (1,1 GB).
- Transcripcion de reuniones o entrevistas en bengali en entornos con privacidad estricta: al ejecutarse en el dispositivo, el audio no abandona el equipo, cumpliendo requisitos de confidencialidad.
- Herramientas educativas de aprendizaje de bengali: transcripcion de material audiovisual para generar apuntes o subtitulos accesibles en escuelas y universidades.
- Procesamiento por lotes de archivos de audio en local: integrable en scripts con ONNX Runtime o Transformers.js para transcribir colecciones de grabaciones sin coste de API.
- Accesibilidad para contenido en bengali: generacion de subtitulos para videos de creadores o medios que publican en ese idioma, con la ventaja de no requerir infraestructura de servidor.
- Prototipado de aplicaciones web de ASR: al estar disponible en formato ONNX y con transformers.js, permite validar rapidamente demos de reconocimiento de voz en bengali en el navegador.
- Integracion en pipelines de subtitulado profesional: el modelo puede servir como etapa inicial de transcripcion automatica que luego se revisa manualmente, aprovechando la ventana de 30 s estandar de Whisper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,1 GB y el decoder esta cuantizado a 4-bit, por lo que el uso de memoria deberia ser moderado, pero no se han publicado cifras exactas.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo esta pensado para WebGPU en navegador, lo que implica GPUs integradas o dedicadas compatibles con WebGPU en el cliente.
- Cabe en GPU de consumo: si, en principio, al estar disenado para ejecutarse en navegador con WebGPU y con decoder 4-bit; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js con WebGPU (objetivo principal), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| subtitleking/omikhan-bangla-whisper-medium-onnx | Whisper medium (aprox. 769 M en el original) | ventanas de 30 s | bengali | Apache-2.0 | ONNX (fp16 + 4-bit) | Hugging Face, 59 descargas |
| OmiKhan/bangla-asr-whisper-medium | Whisper medium (aprox. 769 M) | ventanas de 30 s | bengali | Apache-2.0 | checkpoint original (no ONNX) | Hugging Face |
| Whisper medium original (OpenAI) | aprox. 769 M | ventanas de 30 s | multilingue | MIT | PyTorch / ONNX / GGUF | Ampliamente disponible |

La comparativa se limita a estos tres porque no se han proporcionado datos de otros modelos bengali comparables. La diferencia clave frente al checkpoint original es el formato ONNX cuantizado para navegador; frente a Whisper medium original, el ajuste especifico en bengali y el vocabulario BPE propio.

## Limitaciones y advertencias

- El modelo solo soporta bengali; no debe usarse para otros idiomas.
- No escribe timestamps dentro de una ventana de 30 s, lo que limita la granularidad temporal de los subtitulos.
- El vocabulario BPE es propio del checkpoint original; decodificar con el tokenizer estandar de Whisper produce texto sin sentido, segun advierte la model card.
- El ajuste de `suppress_tokens` es necesario para evitar suprimir subpalabras bengalies; usar la configuracion estandar de Whisper degradaria la salida.
- Riesgo de alucinacion propio de los modelos Whisper en audio ruidoso o silencioso; no se documentan medidas especificas para mitigarlo.
- No se han publicado benchmarks que permitan evaluar la calidad frente a alternativas.
- La licencia Apache-2.0 permite uso comercial, pero el credito del modelo corresponde a OmiKhan; subtitleking solo cambio el formato.
- El modelo esta pensado para inferencia en navegador con WebGPU; el rendimiento en otros entornos no esta documentado.
- El repositorio tiene 59 descargas y 0 likes, por lo que el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/subtitleking/omikhan-bangla-whisper-medium-onnx
- Checkpoint original: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium
- Perfil del autor original: https://huggingface.co/OmiKhan
- Transformers.js: https://github.com/huggingface/transformers.js
- Aplicacion Wolfcaps: https://wolfcaps.com
- Generador de subtitulos en bengali: https://wolfcaps.com/bangla-subtitle-generator
