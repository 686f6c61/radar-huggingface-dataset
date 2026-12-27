# Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES

## Resumen

MedGemma 2 E4B IT es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Google como parte de la familia MedGemma, construida sobre la arquitectura Gemma 4 y especializada en comprension de texto e imagen medicos. La variante E4B corresponde a un modelo denso de 4B de parametros con ajuste fino por instrucciones, disponible en Hugging Face como `google/medgemma-2-E4B-it`.

La ficha que nos ocupa, `Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES`, no es el modelo original, sino un empaquetado comunitario cuantizado de ese modelo base para el acelerador NPU Mobilint ARIES (MLA100), compilado con `aries-open-compiler` para los runtimes `aries-open-rt` y `aries-open-driver`. Se distribuye en formato `.mxqpack` dentro de tres bundles independientes: decodificador de texto (W8A16, 8,28 GB), codificador de vision (W8A16, 184 MB) y codificador de audio (W8A8, 313 MB), lo que permite ejecutar inferencia multimodal sobre NPU en lugar de GPU.

Es relevante ahora porque demuestra la viabilidad de desplegar modelos medicos multimodales sobre hardware NPU de bajo consumo (24,3 W y 2,14 J/token medidos en MLA100), con perdida de calidad cuantificada frente a FP32 (KL de 0,0032 en WikiText-2 y 98,8 % de coincidencia top-1) y soporte de agentes de codigo mediante instrucciones tipo slowstart. El repositorio no registra descargas ni likes en el momento au consultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con decodificador de texto, codificador de vision y codificador de audio; empaquetado para NPU Mobilint ARIES (MLA100) |
| Parametros totales | 4B (variante E4B del modelo base; el bundle cuantizado ocupa 8,28 GB en disco) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (texto y vision), W8A8 (audio), esquema Global8 de 8 nucleos con prefill M=64; formato propietario `.mxqpack` |
| Idiomas soportados | en, ko, multilingual (segun tags del repo) |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | `.mxqpack` (bundles separados: `medgemma2_e4b_it_w8a16o16_global8.mxqpack`, `medgemma2_e4b_it_vision_global8_m64.mxqpack`, `medgemma2_e4b_it_audio_global8_m64.mxqpack`) |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 en su variante E4B IT, un modelo denso de 4.000 millones de parametros construido sobre la arquitectura Gemma 4 sin modificaciones en la arquitectura base, segun la model card de Google. Incorpora tres componentes: un decodificador de texto, un codificador de vision y un codificador de audio, lo que permite entrada multimodal imagen-texto y (en esta ficha) audio-texto. La variante IT implica ajuste fino por instrucciones. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, proceso de RLHF/DPO ni innovaciones tecnicas adicionales en la informacion proporcionada; la model card referencia papers en arXiv pero no detalla hiperparametros.

La contribucion especifica de Xylolabs es el proceso de compilacion y cuantizacion para la NPU Mobilint ARIES MLA100: el modelo se compila con `aries-open-compiler` para los runtimes `aries-open-rt` (v0.1.5 o posterior) y `aries-open-driver`, con decodificacion voraz (greedy) y esquema de cuantizacion Global8 con prefill M=64. Se midieron tres bundles de forma independiente y el repo incluye `BENCHMARKS.md` y `MANIFEST` con hashes SHA-256 y salidas de inferencia en vivo. La paridad de silicio frente a FP32 se reporta como 0 ULP para los codificadores de vision y audio, con coseno de 0,9894 en el codificador de audio.

## Capacidades

- Generacion de texto multimodal a partir de imagen y audio (pipeline `image-text-to-text`, con soporte declarado de audio).
- Comprension de imagenes medicas, con codificador de vision cuantizado a W8A16 que logra paridad 0-ULP en silicio (64 tokens, IDs y top-5 exactos).
- Reconocimiento automatico de voz (ASR) en modo verbatim: 13/13 transcripciones correctas en la evaluacion del bundle de audio.
- Razonamiento en contexto medico: 8/8 aciertos en QA de chat frente a la referencia Hugging Face FP32.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko, multilingual).
- Soporte de chat multi-turno mediante el modo `--chat` de `aries-rt`.
- Generacion de codigo y agentes: la model card ofrece un prompt de quickstart para que un agente de codigo ejecute el modelo en `aries-rt`.
- No se menciona tool calling, function calling ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes medicas en el borde: el bundle de vision (184 MB, W8A16) permite clasificar y describir imagenes clinicas sobre hardware NPU de bajo consumo (11,46 tok/s en modo emparejado), util para puestos de diagnostico o dispositivos sin GPU.
- Transcripcion clinica automatizada: el bundle de audio (W8A8, 313 MB) transcribe audio a 16 kHz en 299,7 ms para 3,96 s de WAV (96 tokens), adecuado para dictado medico o registro de consultas en tiempo real.
- Asistente de chat medico en terminal: el modo `--chat` de `aries-rt` permite conversaciones multi-turno con prompts de contexto, aunque la longitud maxima de contexto no esta publicada.
- Despliegue en infraestructura sin GPU: al ejecutarse sobre `/dev/aries0` con un consumo de 24,3 W y 2,14 J/token, encaja en entornos con restricciones termicas o de espacio como cajas de asistencia en planta.
- Prototipos de agentes de codigo que invocan el modelo: el quickstart para agentes permite automatizar la ejecucion de `aries-rt` desde un agente que descarga el modelo y lanza la inferencia.
- Evaluacion de compresion y cuantizacion: investigadores pueden comparar los KL (0,0032 en WikiText-2, 0,0022 en chat) y porcentajes top-1 (98,8 %) frente a FP32 para estudiar cuantizacion W8A16/W8A8 en NPU.
- Generacion de informes multimodales combinando imagen y audio: el runtime admite `--vision-pack` y `--audio-pack`, aunque no se documenta el uso simultaneo de ambos en el mismo comando.
- Educacion y demostraciones sobre IA medica open source en hardware accesible: el repositorio de 8,8 GB cabe en hardware consumer y permite estudiar inferencia multimodal en NPU.

## Benchmarks y rendimiento

Los datos publicados provienen de las mediciones del autor de la ficha (Mobilint MLA100, PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, Global8 a M=64, frente a referencia Hugging Face FP32):

| Bundle | Precision | Tamano | DRAM NPU | Calidad | Rendimiento en MLA100 |
|---|---|---|---|---|---|
| Texto (`w8a16o16_global8`) | W8A16 | 8,28 GB | 4,39 GiB | WikiText-2 KL 0,0032 (98,8 % top-1); chat KL 0,0022 (98,8 % top-1); 8/8 QA | 11,36 tok/s; TTFT@512 2.074 ms; 24,3 W; 2,14 J/tok |
| Audio (`audio_global8_m64`) | W8A8 | 313 MB | 282 MiB | Coseno 0,9894 vs FP32; paridad 0-ULP; 13/13 ASR verbatim | 299,7 ms de codificacion para 96 tokens / WAV de 3,96 s |
| Vision (`vision_global8_m64`) | W8A16 | 184 MB | 164 MiB | Paridad 0-ULP (64 tokens, IDs y top-5 exactos) | 390,5 ms de codificacion; 11,46 tok/s emparejado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para este modelo.

## Requisitos de hardware

- VRAM/hardware objetivo: NPU Mobilint ARIES MLA100 con `/dev/aries0`, PCIe 4.0 x8 y firmware 1.2.8; no es un despliegue sobre GPU.
- Consumo de DRAM de la NPU: 4,39 GiB para el decodificador de texto, 282 MiB para el bundle de audio y 164 MiB para el de vision.
- Memoria del sistema: entorno de referencia con Ryzen 5 9600X y 64 GB DDR5; no se indica el minimo.
- Software: `aries-open-driver` y `aries-rt` v0.1.5 o posterior; descarga con `hf download`.
- Consumo energetico: 24,3 W y 2,14 J/token en el decodificador de texto medido.
- Throughput y latencia: 11,36 tok/s y TTFT@512 de 2.074 ms en texto; 299,7 ms para codificar audio; 390,5 ms para codificar vision; 11,46 tok/s en modo emparejado con vision.
- Opciones de despliegue: solo runtime `aries-rt` (formato `.mxqpack`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- No cabe en GPU consumer porque el formato es exclusivo de NPU ARIES; el modelo base `google/medgemma-2-E4B-it` si podria ejecutarse en GPU en su formato original, aunque esta ficha no proporciona esos datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / destino | Rendimiento publicado |
|---|---|---|---|---|---|
| `Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES` | 4B (E4B) | no disponible | HAI-DEF | `.mxqpack` / NPU MLA100 | 11,36 tok/s, KL 0,0032, 8/8 QA |
| `google/medgemma-2-E4B-it` | 4B (E4B) | no disponible | HAI-DEF | Hugging Face (safetensors presumible; no confirmado) | no disponible |
| `google/medgemma-2-A4B-it` (MoE) | 26B MoE | no disponible | HAI-DEF | Hugging Face | no disponible |
| MedGemma 1.5 | no disponible | no disponible | HAI-DEF | Hugging Face | no disponible |

No se dispone de datos de MMLU, HumanEval ni GSM8K para comparar numericamente; la unica comparativa cuantitativa disponible es frente a la referencia FP32 del mismo modelo base.

## Limitaciones y advertencias

- El modelo esta especializado en dominio medico y puede ser inadecuado para tareas generales; no es un dispositivo medico ni sustituye juicio clinico.
- La licencia Health AI Developer Foundations Terms of Use impone restricciones de uso en la Seccion 3.2, incluyendo la Prohibited Use Policy; redistribuciones deben respetarlas.
- El repositorio es un proyecto comunitario independiente, no afiliado a Mobilint; las marcas ARIES y Mobilint pertenecen a Mobilint, Inc.
- Riesgo de alucinacion: no se reportan tasas medidas de alucinacion; la cuantizacion introduce un KL de 0,0032 en WikiText-2 y 0,0022 en chat respecto a FP32, lo que implica divergencias frente a la referencia original.
- No se publica longitud de contexto, por lo que el uso en documentos largos no esta garantizado.
- Idiomas soportados limitados a en, ko y multilingue generico; no hay confirmacion de rendimiento en castellano.
- Hardware muy especifico: requiere NPU Mobilint ARIES MLA100, `aries-open-driver` y `aries-rt` v0.1.5 o posterior; no funciona en GPU sin recompilacion o conversion a otro formato.
- El runtime `aries-rt` aparece en la quickstart con uso de `--vision-pack` y `--audio-pack` por separado; no se documenta el uso combinado de ambos packs en el mismo comando.
- Sin descargas ni likes registrados en el repositorio (0/0) y creado en diciembre de 2026: no existe evidencia de adopcion por parte de la comunidad.
- Los datos de rendimiento provienen de un unico entorno de referencia (Ryzen 5 9600X, 64 GB DDR5); el throughput puede variar segun la instalacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Repositorio base con commit referenciado: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Repositorio del compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del proyecto: https://github.com/XylolabsInc/npu-benchmarks
- Assets de Xylolabs (referenciados en la model card): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Terminos de la licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Coleccion Hugging Face de MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub oficial de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Contacto y soporte HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma/get-started#contact
- Papers citados en tags (arXiv): 2604.05081, 2405.03162, 2601.13918, 2308.16458, 2410.21591, 2605.20176, 2506.04405, 2505.11733, 2412.19260, 2203.14371, 2009.13081, 2603.09018, 1909.06146, 2511.15718, 2510.01179, 2411.15640, 1605.01397, 2404.05590, 2102.09542
