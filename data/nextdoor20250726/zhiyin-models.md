# nextdoor20250726/zhiyin-models

## Resumen

Zhiyin-models es un repositorio espejo publicado en Hugging Face por el usuario nextdoor20250726 que agrupa los modelos en formato ONNX empleados por la aplicacion web Sound Weavers (soundweavers-music.github.io). No se trata de un modelo entrenado por el autor del repositorio, sino de una redistribucion de pesos de terceros: Fun-ASR-Nano, MeloTTS, OpenVoice y GPT-SoVITS V5.

Cada uno de estos componentes cubre una funcion distinta dentro de un pipeline de voz y musica: reconocimiento automatico del habla (Fun-ASR-Nano), sintesis de voz (MeloTTS), clonacion y conversion de voz (OpenVoice) y sintesis de voz con clonacion few-shot (GPT-SoVITS V5). El denominador comun es el formato ONNX, pensado para ejecucion en navegador o en entornos sin dependencias de PyTorch.

La relevancia de este repositorio es practica mas que cientifica: sirve como espejo estable de los artefactos ONNX que necesita una aplicacion web concreta. No hay model card tecnica, ni ficha de parametros, ni resultados de benchmarks publicados por el autor del espejo. El tamano total del repositorio es de 1,8 GB y la licencia declarada es "other", remitiendo a las licencias originales de cada modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agregado de varios modelos: ASR, TTS y voice conversion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los artefactos se distribuyen en ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | other (cada submodelo mantiene su licencia upstream, segun assets/ai-models.json del sitio) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni proceso de entrenamiento propio. Se limita a replicar los pesos ONNX de cuatro sistemas de codigo abierto:

- Fun-ASR-Nano: modelo de reconocimiento automatico del habla de la familia Fun-ASR.
- MeloTTS: sintetizador de voz de la familia MyShell/MeloTTS, basado en VITS.
- OpenVoice: sistema de clonacion y conversion de voz de MyShell, con un modelo base y un tone color converter.
- GPT-SoVITS V5: pipeline de TTS con clonacion few-shot que combina un modelo autorregresivo tipo GPT con un decoder SoVITS.

No hay informacion en el repositorio sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas adicionales a las que ya documentan los proyectos upstream. Cualquier dato de arquitectura detallado debe consultarse en las fichas originales de cada modelo.

## Capacidades

- Reconocimiento automatico del habla (Fun-ASR-Nano), presumiblemente orientado a transcripcion de audio en tiempo real o casi real.
- Sintesis de voz multilingue (MeloTTS), con voces preentrenadas para varios idiomas.
- Clonacion de voz y conversion de timbre (OpenVoice), incluyendo control de estilo y tono.
- Sintesis de voz con clonacion few-shot a partir de pocos segundos de referencia (GPT-SoVITS V5).
- Ejecucion en formato ONNX, lo que facilita el despliegue en navegador via onnxruntime-web o en entornos con onnxruntime nativo.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada distinto de ASR, ni modo de razonamiento extendido.

## Casos de uso

- Aplicacion web de musica y voz: el caso original es servir los artefactos ONNX que consume soundweavers-music.github.io, de modo que el navegador pueda ejecutar ASR y TTS sin backend.
- Transcripcion de audio en el cliente: usar Fun-ASR-Nano con onnxruntime-web para subtitular o transcribir grabaciones sin enviar audio a un servidor, reduciendo latencia y coste de infraestructura.
- Lectura de texto en voz alta: MeloTTS permite convertir articulos o notas en audio en el propio navegador, util en aplicaciones de accesibilidad.
- Clonacion de voz para doblaje o podcasting: OpenVoice y GPT-SoVITS V5 permiten generar locuciones con un timbre de referencia concreto, util en produccion de contenido.
- Prototipado de asistentes de voz: combinar ASR y TTS en un pipeline local para validar un asistente conversacional antes de invertir en infraestructura GPU.
- Demos educativas de IA de voz: el formato ONNX y el tamano contenido (1,8 GB en total para los cuatro modelos) facilitan desplegar demos en entornos con recursos limitados.
- Conversion de voz en tiempo real: OpenVoice puede emplearse para cambiar el timbre de una locucion manteniendo el contenido linguistico, util en anonimizacion de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende del submodelo que se cargue en cada momento. El repositorio completo ocupa 1,8 GB en disco.
- GPU recomendadas: no disponible. Al tratarse de modelos ONNX, pueden ejecutarse en CPU con onnxruntime, aunque la latencia sera mayor.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de los artefactos, aunque no hay mediciones publicadas.
- Opciones de despliegue: onnxruntime (nativo), onnxruntime-web (navegador), onnxruntime-genai; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto / tamano | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyin-models (este repo) | Agregado ASR + TTS + VC | ONNX | other (upstream) | 1,8 GB total | Hugging Face |
| Whisper (OpenAI) | ASR | PyTorch, ONNX, GGML | MIT | variantes tiny a large | Hugging Face, OpenAI |
| MeloTTS (repo original) | TTS | PyTorch, ONNX | MIT | varios idiomas | GitHub, Hugging Face |
| GPT-SoVITS (repo original) | TTS few-shot | PyTorch, ONNX | MIT | V1 a V5 | GitHub, Hugging Face |

La comparativa es orientativa: este repositorio no aporta mejoras sobre los proyectos upstream, solo redistribuye sus pesos en ONNX. Para evaluar calidad o rendimiento conviene acudir a las fichas de Whisper, MeloTTS y GPT-SoVITS originales.

## Limitaciones y advertencias

- El repositorio no incluye model card tecnica ni documentacion de parametros, contexto o idiomas; la informacion disponible es minima.
- La licencia "other" obliga a revisar la licencia de cada submodelo upstream antes de cualquier uso comercial; el propio autor remite a assets/ai-models.json del sitio de Sound Weavers.
- Al ser un espejo no oficial, no hay garantia de actualizaciones, soporte ni integridad a largo plazo.
- Riesgo de alucinacion y sesgos: no evaluado en este repositorio; depende de cada submodelo original.
- La clonacion de voz (OpenVoice, GPT-SoVITS) tiene implicaciones legales y eticas claras: suplantacion de identidad, deepfakes y uso no consentido de voces.
- El rendimiento en navegador depende de la implementacion ONNX y del hardware del cliente; no hay mediciones publicadas.
- No se especifican los idiomas cubiertos por cada submodelo en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nextdoor20250726/zhiyin-models
- Sitio que consume los modelos: https://soundweavers-music.github.io/
- Fun-ASR (proyecto upstream, referencia): https://github.com/FunAudioLLM/Fun-ASR
- MeloTTS: https://github.com/myshell-ai/MeloTTS
- OpenVoice: https://github.com/myshell-ai/OpenVoice
- GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
