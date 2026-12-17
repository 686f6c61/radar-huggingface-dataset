# softsay/SenseVoiceSmall-sherpa-onnx-int8

## Resumen

SenseVoiceSmall-sherpa-onnx-int8 es una distribucion cuantizada a int8 en formato ONNX del modelo de reconocimiento automatico del habla (ASR) SenseVoice Small, desarrollado originalmente por el equipo FunAudioLLM de Tongyi Lab (Alibaba Group). El repositorio lo publica el usuario softsay como artefacto de despliegue para sherpa-onnx, la libreria de inferencia en produccion de Next-gen Kaldi, y se utiliza como el modelo detras del nivel "Fast" de la aplicacion SoftSay.

El modelo resuelve la transcripcion de voz a texto con un coste computacional muy bajo: el archivo `model.int8.onnx` ocupa aproximadamente 239 MB (0,2 GB el repositorio completo), lo que permite ejecutarlo en CPU y en dispositivos con recursos limitados sin necesidad de GPU dedicada. Se distribuye junto a `tokens.txt` para la tokenizacion, y las etiquetas del repositorio indican soporte multilingue y de reconocimiento de emociones y eventos acusticos, aunque la model card no detalla la lista exacta de idiomas.

Su relevancia actual radica en que ofrece un pipeline ASR listo para produccion y portable (ONNX Runtime via sherpa-onnx) bajo la licencia FunASR Model Open Source License 1.1, sin reentrenamiento ni ajuste fino por parte de softsay: los pesos son los originales de SenseVoice Small, unicamente convertidos y cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base SenseVoice Small, familia FunAudioLLM) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 (ONNX quantizado) |
| Idiomas soportados | no disponible en la informacion proporcionada (las etiquetas del repo no enumeran idiomas) |
| Licencia | funasr-model-license-1.1 (FunASR Model Open Source License Agreement v1.1, Copyright Alibaba Group) |
| Formato de pesos | ONNX (`model.int8.onnx`, 239.233.841 bytes) + `tokens.txt` (315.894 bytes) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura, datos de entrenamiento ni proceso de alineacion en la informacion proporcionada. La model card indica explicitamente que softsay no ha entrenado el modelo y que los pesos no han sido reentrenados ni ajustados: se trata de una conversion del modelo original FunAudioLLM/SenseVoiceSmall a ONNX con cuantizacion int8, empaquetada para sherpa-onnx.

El modelo base SenseVoice Small pertenece a la familia SenseVoice de FunAudioLLM (Tongyi Lab, Alibaba Group), orientada a reconocimiento de voz y tareas relacionadas como deteccion de emociones y eventos acusticos segun las etiquetas del repositorio. Cualquier innovacion tecnica concreta del modelo original (tipo de encoder, atencion, datos de entrenamiento) no esta documentada en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, tarea principal declarada en `pipeline_tag`.
- Ejecucion en inferencia ONNX Runtime a traves de sherpa-onnx, con pesos cuantizados a int8.
- Etiquetas del repositorio que sugieren reconocimiento multilingue y deteccion de emociones/eventos acusticos en el modelo base, aunque sin detalle en la model card.
- Despliegue local y offline: el modelo se descarga desde la aplicacion SoftSay y se ejecuta en el dispositivo.
- No se documenta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: al ser un modelo int8 de ~239 MB ejecutable en CPU via sherpa-onnx, permite transcribir grabaciones sin enviar audio a la nube, util en entornos con requisitos de privacidad.
- Subtitulado y transcripcion de contenido audiovisual: integrable en pipelines de procesado de video donde se necesita ASR de bajo coste y baja latencia en CPU.
- Asistentes de voz en aplicaciones de escritorio y movil: el tamano reducido y el formato ONNX lo hacen adecuado para apps que necesitan reconocimiento de voz embebido sin GPU.
- Atencion al cliente telefonica: como capa ASR en sistemas IVR o de analitica de llamadas, transcribiendo conversaciones para su posterior analisis o enrutado.
- Sistemas de accesibilidad: dictado por voz para usuarios con discapacidad motriz en herramientas ofimaticas, con ejecucion local.
- Analitica de audio y moderacion: transcripcion masiva de grabaciones para busqueda por texto, indexacion o deteccion de contenido sensible, aprovechando el bajo coste por hora de audio en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente; el modelo esta pensado para ejecucion en CPU con ONNX Runtime. El archivo de pesos ocupa ~239 MB, por lo que la memoria RAM necesaria para cargarlo es del orden de unos pocos cientos de MB (no se proporciona cifra oficial).
- GPU recomendadas: no se especifican; al ser un modelo int8 de ~0,2 GB puede ejecutarse en cualquier GPU consumer si se usa un backend ONNX con aceleracion, pero el caso de uso declarado es CPU.
- Cabe en cualquier equipo consumer: si, incluso en dispositivos de gama baja, Raspberry Pi o moviles, dado el tamano del artefacto.
- Opciones de despliegue: sherpa-onnx (libreria declarada en el repo), ONNX Runtime; compatible con los bindings de sherpa-onnx para C++, Python, Android, iOS, etc. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR ONNX).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SenseVoiceSmall-sherpa-onnx-int8 (este) | no disponible | no disponible | ONNX int8 (~239 MB) | FunASR Model License 1.1 | Conversion int8 para sherpa-onnx, sin reentrenar |
| FunAudioLLM/SenseVoiceSmall (original) | no disponible | no disponible | pesos originales (no detallado) | FunASR Model License 1.1 | Modelo base del que deriva esta distribucion |
| Whisper small (referencia de categoria) | ~244 M | 30 s de audio por ventana | multiples (safetensors, GGUF, ONNX) | MIT | ASR multilingue de OpenAI; datos no verificados en esta ficha |

Nota: los datos de Whisper small se incluyen solo como referencia de categoria y no provienen de la informacion proporcionada; no se dispone de comparativas de rendimiento oficiales para este artefacto.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks ni de calidad de transcripcion (WER) para esta conversion int8 en la informacion disponible.
- La cuantizacion int8 puede introducir una degradacion de precision frente a los pesos originales en float; no se cuantifica dicha perdida en la model card.
- La lista de idiomas soportados no esta documentada en la informacion proporcionada; no asumir cobertura multilingue sin verificar el modelo base.
- Riesgo de alucinacion y errores en audio con ruido, acentos o dominios tecnicos: no se documentan evaluaciones al respecto.
- La licencia FunASR Model Open Source License 1.1 impone condiciones especificas para uso comercial; es necesario revisar el texto completo en `LICENSE` antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de terceros (softsay) y no una publicacion oficial de Alibaba, por lo que la trazabilidad y el mantenimiento dependen del autor.
- No se documenta soporte de puntuacion, diarizacion de hablantes ni marcas de tiempo; verificar en sherpa-onnx si el pipeline las ofrece.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/softsay/SenseVoiceSmall-sherpa-onnx-int8
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Repositorio SenseVoice (GitHub): https://github.com/FunAudioLLM/SenseVoice
- Aplicacion SoftSay: https://softsay.ai
- Licencia: archivo `LICENSE` en el repositorio (FunASR Model Open Source License Agreement v1.1)
