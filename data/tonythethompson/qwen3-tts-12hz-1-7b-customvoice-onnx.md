# tonythethompson/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX es una exportación a formato ONNX del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Se trata de un espejo comunitario no oficial publicado por tonythethompson que empaqueta los pesos PyTorch originales en grafos ONNX para su ejecución local con ONNX Runtime. No es un modelo entrenado desde cero, sino una conversión de precisión y formato del modelo base.

El modelo resuelve la generación de voz sintética multilingüe a partir de texto, utilizando voces predefinidas integradas que se seleccionan por nombre en el momento de la inferencia, sin necesidad de audio de referencia. El códec opera a 12 Hz y el vocoder produce audio a 24 kHz. Con 28 capas de transformer y un hidden size de 2048, la variante de 1.7B está orientada a una calidad de síntesis superior a la versión de 0.6B cuando el presupuesto de VRAM y cómputo lo permite.

Su relevancia radica en facilitar el despliegue local de un TTS de calidad en entornos que dependen de ONNX Runtime, como aplicaciones C#/.NET, permitiendo inferencia sin GPU de gama alta en algunos casos y sin depender del ecosistema PyTorch. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Talker LM (28 capas, 16 cabezas de atencion, 8 cabezas KV, hidden=2048), Code Predictor (5 capas, hidden=1024) y vocoder BigVGAN |
| Parametros totales | ~1.7B (heredados del modelo base Qwen3-TTS-12Hz-1.7B-CustomVoice) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32/FP16 y variantes cuantizadas segun los nombres de fichero en `onnx/` |
| Idiomas soportados | Multilingue (conjunto de idiomas no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo + ficheros `.data`), embeddings en `.npy`, tokenizador BPE en `vocab.json` y `merges.txt` |

## Arquitectura y entrenamiento

La arquitectura se compone de tres subsistemas. El Talker LM es un transformer de 28 capas con 16 cabezas de atencion, 8 cabezas KV y dimensión oculta de 2048, exportado en dos grafos separados: `talker_prefill.onnx` (prefill) y `talker_decode.onnx` (decodificacion de un paso), cada uno de aproximadamente 5,3 GB. El Code Predictor, con 5 capas y hidden=1024, genera los grupos de codebook 1-15. El vocoder realiza dequantizacion RVQ, pasa por un transformer y termina en un decodificador BigGan, convirtiendo el códec de 12 Hz en audio de 24 kHz. La KV cache en decodificacion usa formato apilado `(num_layers, B, num_kv_heads, T, head_dim)`.

No se dispone de datos sobre el entrenamiento del modelo base (volumen de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. Este repositorio es una exportación ONNX del modelo upstream `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` (revisión `0c0e3051f131929182e2c023b9537f8b1c68adfe`), empaquetado a partir de la revisión `a2b73f56ffec086c75f154024d5fc7f391f228af`. No se documenta una receta de entrenamiento ni innovaciones técnicas adicionales más allá de la conversión a ONNX.

## Capacidades

- Síntesis de voz multilingüe a partir de texto con salida a 24 kHz (códec de 12 Hz).
- Selección de voces predefinidas integradas por nombre: `serena`, `vivian`, `uncle_fu`, `ryan`, `aiden`, `ono_anna`, `sohee`, `eric` y `dylan`.
- Inferencia local mediante ONNX Runtime, compatible con distintos execution providers.
- No requiere audio de referencia; las voces se eligen directamente por nombre.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni clonación de voz en esta variante (la clonación requeriría la variante Base con ECAPA-TDNN).

## Casos de uso

- Aplicaciones de escritorio .NET/C#: el modelo se integra mediante ONNX Runtime en proyectos como ElBruno.QwenTTS, permitiendo generar voz en local con el execution provider deseado y sin dependencias de PyTorch.
- Asistentes y chatbots con salida de voz: se selecciona una voz predefinida por nombre para dar respuesta hablada a texto generado, con salida a 24 kHz.
- Generación de locuciones para vídeo y contenidos: distintos personajes predefinidos permiten dar voz a guiones multilingües de forma reproducible.
- Sistemas de accesibilidad (lectura de pantalla en voz alta): síntesis de texto a voz en entornos locales con presupuesto de cómputo acotado.
- Narración y audiolibros con múltiples voces: combinando las nueve identidades integradas para diferenciar personajes, sin necesidad de grabar referencias.
- Integración en pipelines de servicios sin GPU: al ejecutarse con ONNX Runtime puede desplegarse en CPU (con latencia mayor) o GPU según el execution provider elegido, y validarse por separado en cada proveedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que este espejo no publica benchmarks de paridad independientes y que debe validarse sobre el execution provider objetivo antes de uso en producción.

## Requisitos de hardware

- El par de grafos del Talker (`talker_prefill.onnx` + `talker_decode.onnx`) ocupa aproximadamente 10,6 GB en disco (unos 5,3 GB cada uno); el repositorio completo ocupa 8,2 GB. La VRAM necesaria en GPU es proporcionalmente mayor que en la variante 0,6B.
- Se recomienda GPU con al menos ~12 GB de VRAM para la variante FP16; para FP32 serían necesarios considerablemente más de 12 GB. No se publican cifras exactas de pico de VRAM.
- No se ha confirmado el funcionamiento en GPU de consumo concretas en la información disponible; el aviso del autor señala que el modelo es grande y requiere VRAM sustancial en GPU.
- Opciones de despliegue: ONNX Runtime (Python o .NET, mediante el proyecto ElBruno.QwenTTS o integraciones propias). No se mencionan soporte de vLLM, llama.cpp, Ollama o TGI para este repositorio ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX (este) | ~1.7B | No disponible | Apache 2.0 | ONNX / ONNX Runtime | ONNX Runtime |
| Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX | ~0.6B | No disponible | Apache 2.0 | ONNX / ONNX Runtime | ONNX Runtime |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (upstream) | ~1.7B | No disponible | Apache 2.0 | PyTorch | PyTorch |

La variante 0.6B ONNX está pensada para presupuestos de VRAM y cómputo más ajustados, con menor calidad de síntesis que la 1.7B. El modelo upstream en PyTorch es la fuente de verdad; este repositorio añade el empaquetado ONNX sin nuevos términos de licencia. No se documentan comparativas cuantitativas de rendimiento entre las variantes.

## Limitaciones y advertencias

- Modelo muy grande: requiere VRAM sustancial para inferencia en GPU; el par Talker ocupa ~10,6 GB en disco.
- El conjunto de voces predefinidas es fijo; añadir voces nuevas requiere la variante Base con clonación ECAPA-TDNN.
- No hay evaluación de calidad documentada en este repositorio y no se publican benchmarks independientes; hay que validar sobre el execution provider objetivo antes de producción.
- Riesgo de contenido engañoso: aunque CustomVoice limita la clonación arbitraria al usar identidades predefinidas, la voz sintetizada puede resultar creíble para oyentes.
- Responsabilidad legal: los usuarios deben cumplir las leyes aplicables sobre medios sintéticos en su jurisdicción y divulgar el audio generado por IA donde se espere voz humana.
- No se detalla la lista de idiomas soportados ni la estructura de longitudes de contexto, por lo que el alcance multilingüe debe verificarse empíricamente.
- Licencia Apache 2.0 sin restricciones comerciales adicionales, heredera del modelo original.

## Enlaces

- Repositorio ONNX: https://huggingface.co/tonythethompson/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Variante 0.6B ONNX: https://huggingface.co/tonythethompson/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX
- Proyecto externo de uso (C#/.NET): https://github.com/elbruno/ElBruno.QwenTTS
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
