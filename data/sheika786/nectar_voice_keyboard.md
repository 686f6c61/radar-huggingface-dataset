# Sheika786/nectar_voice_keyboard

## Resumen

Nectar Voice Keyboard es un repositorio de artefactos de inferencia publicado por el usuario Sheika786 en Hugging Face, concebido como almacen de descarga para la aplicacion homonima Nectar Voice Keyboard. No se trata de un modelo unico entrenado por el autor, sino de un paquete de modelos de terceros convertidos a formatos ONNX y GGUF para ejecucion en dispositivo (on-device): identificacion de idioma, reconocimiento de voz por idioma, traduccion, correccion de texto y un modelo de lenguaje pequeno para generacion conversacional.

El conjunto agrupa componentes de procedencias muy distintas: el identificador de idioma VoxLingua107 ECAPA de SpeechBrain, los modelos de reconocimiento de voz FastConformer Hybrid Large PC de NVIDIA para ingles y arabe, IndicConformer 600M de AI4Bharat para lenguas indicas, los traductores IndicTrans2 y OPUS-MT de Helsinki-NLP, y Qwen2.5-0.5B-Instruct en cuantizacion q4_k_m como motor de texto. El recuento de parametros en safetensors asciende a 630.167.424, cifra que corresponde al agregado de los componentes y no a una arquitectura unica.

Su relevancia es practica: documenta un pipeline completo de voz a texto y traduccion que funciona sin conexion, con manifiestos de integridad (sha256) para cada fichero y licencias heterogeneas recogidas en el directorio LICENSES. El repositorio tiene 16,2 GB y, en el momento de la consulta, cero descargas y cero likes, lo que sugiere un proyecto reciente o de distribucion interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: ECAPA-TDNN (idioma), FastConformer Hybrid Large (ASR), IndicConformer (ASR), transformer encoder-decoder (traduccion), Qwen2.5 (LLM) |
| Parametros totales | 630.167.424 (agregado de componentes, segun safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del componente; Qwen2.5-0.5B-Instruct soporta contexto largo, pero el repo no lo declara) |
| Tipos de cuantizacion | ONNX int8 (ASR y traduccion), GGUF q4_k_m (Qwen2.5-0.5B-Instruct), ONNX sin cuantizar (VoxLingua107) |
| Idiomas soportados | Ingles, arabe y lenguas indicas (via IndicConformer e IndicTrans2); lista completa no disponible |
| Licencia | multiple (Apache-2.0, CC BY 4.0, MIT segun componente; ver LICENSES/) |
| Formato de pesos | ONNX y GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: redistribuye pesos ya entrenados por sus autores originales, convertidos a ONNX (y en un caso a GGUF) para inferencia local. La identificacion de idioma usa VoxLingua107 ECAPA, una red ECAPA-TDNN entrenada sobre el corpus VoxLingua107. El reconocimiento de voz se cubre con FastConformer Hybrid Large PC de NVIDIA (variantes en ingles y arabe, con atencion hibrida convolucional-transformer) e IndicConformer 600M de AI4Bharat para lenguas indicas, este ultimo en version ONNX int8 derivada del repositorio de Docglasses-AI.

La traduccion se resuelve con IndicTrans2 (direcciones indico-ingles e ingles-indico, variante destilada de 200M) y con OPUS-MT de Helsinki-NLP para el par arabe-ingles. La correccion de texto y la generacion conversacional recaen en Qwen2.5-0.5B-Instruct en GGUF q4_k_m, sin modificaciones respecto al original. No se documentan datos de entrenamiento propios, procesos de RLHF ni innovaciones tecnicas del autor; la aportacion consiste en la conversion de formatos, la cuantizacion y el empaquetado con verificacion de integridad mediante manifiestos sha256.

## Capacidades

- Identificacion automatica de idioma en audio mediante VoxLingua107 ECAPA.
- Reconocimiento de voz en ingles y arabe (FastConformer Hybrid Large PC) y en lenguas indicas (IndicConformer 600M).
- Traduccion indico-ingles e ingles-indico (IndicTrans2) y arabe-ingles (OPUS-MT).
- Correccion de texto posterior a la transcripcion.
- Generacion de texto conversacional y asistencia basica con Qwen2.5-0.5B-Instruct.
- Ejecucion completamente offline en dispositivo, sin dependencia de servicios en la nube.
- Verificacion de integridad de cada fichero mediante sha256 antes de su uso.
- Soporte de tool calling y function calling: no disponible de forma explicita (Qwen2.5-0.5B-Instruct lo soporta en su formato original, pero el repo no lo declara).
- Capacidades de agente multi-paso: no disponible.

## Casos de uso

- Dictado por voz sin conexion: la aplicacion transcribe audio en local con FastConformer o IndicConformer, lo que permite usar el teclado en entornos sin red o con requisitos de privacidad estrictos.
- Traduccion en tiempo real de conversaciones: el pipeline encadena identificacion de idioma, ASR, traduccion (IndicTrans2 u OPUS-MT) y correccion de texto para ofrecer traduccion de voz a texto en dispositivos moviles.
- Accesibilidad: personas con dificultades motoras pueden introducir texto hablado en ingles, arabe o lenguas indicas sin depender de servicios externos.
- Aplicaciones de campo: tecnicos o personal sanitario en zonas sin cobertura pueden dictar y traducir notas en el propio dispositivo.
- Procesamiento de audio sensible: al ejecutarse on-device, el audio no sale del terminal, lo que encaja con requisitos de proteccion de datos (RGPD) en entornos sanitarios o legales.
- Prototipado de asistentes de voz multilingues: el repositorio sirve como base para construir un pipeline ASR + traduccion + LLM pequeno sin infraestructura de servidor.
- Generacion de respuestas o correcciones breves: Qwen2.5-0.5B-Instruct puede completar o reformular el texto transcrito antes de insertarlo en el campo de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; al ejecutarse en dispositivo (movil o portatil) el consumo depende del componente cargado simultaneamente.
- Componentes individuales: Qwen2.5-0.5B-Instruct en q4_k_m ocupa aproximadamente 0,4 GB; IndicConformer 600M en int8 ronda los 0,6 GB; FastConformer Hybrid Large PC en int8 se situa en el orden de 0,5-0,7 GB, aunque estas cifras no estan declaradas en el repositorio.
- GPU recomendadas: no disponible; el diseno apunta a CPU y aceleradores moviles (ONNX Runtime, posiblemente NNAPI/CoreML), no a GPU de datacenter.
- Cabe en GPU de consumo: si, cualquier GPU con 4 GB o mas puede alojar los componentes por separado; el repo no documenta requisitos de GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo de los artefactos), llama.cpp u Ollama para el componente GGUF; vLLM y TGI no son adecuados para estos formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Nectar Voice Keyboard (este repo) | 630 M agregados | no disponible | multiple | Pipeline on-device ASR + traduccion + LLM |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio | MIT | ASR multilingue unico |
| SeamlessM4T v2 (Meta) | ~2.300 M | no disponible | CC BY-NC 4.0 | Traduccion speech-to-speech y speech-to-text |
| Qwen2.5-0.5B-Instruct (Alibaba) | 494 M | 32 K (segun model card original) | Apache-2.0 | LLM conversacional |

La comparativa es aproximada: Nectar Voice Keyboard no es un modelo unico sino un conjunto de artefactos, por lo que la comparacion directa con modelos monolíticos resulta limitada. Frente a Whisper, este repo ofrece modularidad por idioma y verificacion de integridad, pero cubre menos lenguas. Frente a SeamlessM4T, carece de soporte speech-to-speech y su licencia es mas permisiva en algunos componentes. Frente a Qwen2.5-0.5B-Instruct, el componente LLM es identico; la diferencia esta en el empaquetado del pipeline.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: los pesos pertenecen a SpeechBrain, NVIDIA, AI4Bharat, Helsinki-NLP y Alibaba Cloud, y los autores originales no respaldan este repositorio.
- Cobertura linguistica limitada: ingles, arabe y lenguas indicas; el resto de idiomas no esta documentado.
- Licencias heterogeneas: conviven Apache-2.0, CC BY 4.0 y MIT; es imprescindible revisar LICENSES/ antes de un uso comercial, y CC BY 4.0 exige atribucion.
- El recuento de parametros (630 M) es un agregado y no debe interpretarse como tamano de un unico modelo.
- Riesgo de alucinacion en el componente LLM (Qwen2.5-0.5B-Instruct), especialmente en tareas de correccion o generacion abierta.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad ASR ni de traduccion en este empaquetado.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.
- La fecha de creacion indicada (2026-12-09) es futura respecto a la mayoria de referencias, lo que conviene verificar antes de adoptarlo en produccion.
- No se documentan sesgos especificos; los modelos subyacentes heredan los sesgos de sus datasets originales (VoxLingua107, Common Voice, datasets indicos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sheika786/nectar_voice_keyboard
- Licencias del repositorio: https://huggingface.co/Sheika786/nectar_voice_keyboard/tree/main/LICENSES
- VoxLingua107 ECAPA: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- NVIDIA FastConformer Hybrid Large PC (ingles): https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_pc
- NVIDIA FastConformer Hybrid Large PC (arabe): https://huggingface.co/nvidia/stt_ar_fastconformer_hybrid_large_pc_v1.0
- IndicConformer 600M multilingual: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- IndicConformer ONNX int8 (Docglasses-AI): https://huggingface.co/Docglasses-AI/indic-conformer-600m-sherpa-onnx-int8
- IndicTrans2 (repositorio): https://github.com/AI4Bharat/IndicTrans2
- Helsinki-NLP OPUS-MT: https://huggingface.co/Helsinki-NLP
- Qwen2.5-0.5B-Instruct GGUF: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
