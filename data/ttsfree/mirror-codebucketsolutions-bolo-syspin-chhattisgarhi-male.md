# ttsfree/mirror-codebucketsolutions-bolo-syspin-chhattisgarhi-male

## Resumen
Mirror del modelo de sintesis de voz (text-to-speech) `bolo-syspin-chhattisgarhi-male`, una voz masculina en chhattisgarhi (codigo ISO `hne`) desarrollada originalmente por el proyecto SYSPIN del SPIRE Lab del Indian Institute of Science (IISc), Bengaluru. El modelo convierte texto en audio mediante una arquitectura VITS exportada a ONNX para su uso en el servidor de voz `bolo`, que funciona con sherpa-onnx sin depender de PyTorch.

Este repositorio, mantenido por `ttsfree`, es un mirror no modificado de los ficheros de runtime que la aplicacion TTSFree4U descarga del repositorio original `codebucketsolutions/bolo-syspin-chhattisgarhi-male`, creado para garantizar la continuidad del servicio si el repositorio origen se mueve. El artefacto principal es un unico `model.onnx` de 114 203 482 bytes (aproximadamente 114 MB).

Su relevancia es acotada pero concreta: cubre una lengua de bajos recursos (chhattisgarhi) y ofrece un formato ONNX directamente desplegable en entornos sin GPU y sin PyTorch, con licencia MIT en los pesos y corpus de entrenamiento bajo CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (coqui) convertido a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no basado en contexto de texto) |
| Tipos de cuantizacion | no disponible (artefacto ONNX de precision no especificada) |
| Idiomas soportados | chhattisgarhi (codigo `hne`) |
| Licencia | MIT (pesos); corpus de entrenamiento CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx`, 114 203 482 bytes, SHA-256 `0fbba31b5a7cf8df07f5170ac7579f87e218e9ab9daa435d06687ad7092e3085`) |

## Arquitectura y entrenamiento
El modelo original es un checkpoint Coqui VITS de la voz `syspin-hne-male`, publicado en `SYSPIN/vits_Chhattisgarhi_Male` (revision `881673cd1f9a8367121ab3cf3f36ee582b0021d2`). La conversion a ONNX se realizo con el script `tools/voices/export_syspin.py` del proyecto `bolo` (`https://github.com/cb-Sigma/bolo`), sin reentrenar ni modificar los pesos. Este mirror a su vez fija la revision `db5ab9743979328d262f724b966a68ec40d8fa2e` del repositorio intermedio `codebucketsolutions/bolo-syspin-chhattisgarhi-male`.

Los datos de entrenamiento son el corpus SYSPIN de sintesis de voz del IISc, licenciado bajo CC BY 4.0. No se dispone de informacion sobre numero de tokens, horas de audio, composicion del dataset ni si se aplicaron fases de ajuste fino adicionales. La arquitectura VITS combina un codificador de texto, un prior variacional y un decodificador neuronal de audio con diseno no autorregresivo, lo que permite inferencia en una sola pasada.

## Capacidades
- Sintesis de voz (text-to-speech) en chhattisgarhi (`hne`) con voz masculina.
- Generacion de audio a partir de texto en un unico fichero ONNX, sin dependencias de PyTorch.
- Compatibilidad con sherpa-onnx y con el servidor de voz `bolo` (`bolo pull syspin-hne-male`).
- Ejecucion en CPU: no requiere GPU para la inferencia.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.
- No soporta agentes, modo de razonamiento ni capacidades multimodales.

## Casos de uso
- Locucion para aplicaciones en chhattisgarhi: integrar `model.onnx` con sherpa-onnx para leer avisos, menus o mensajes en esta lengua con una voz masculina nativa, en entornos sin GPU.
- Accesibilidad en movil y dispositivos embebidos: al ser un fichero ONNX de unos 114 MB y funcionar sobre CPU, es viable incrustarlo en aplicaciones Android o Raspberry Pi para lectura en voz alta en chhattisgarhi.
- Sintesis sin frameworks pesados: el requisito de no usar PyTorch simplifica el despliegue en contenedores ligeros o entornos con restricciones de dependencias.
- Continuidad de servicios existentes: este mirror mantiene operativa la aplicacion TTSFree4U aunque el repositorio original cambie de ubicacion, gracias a las revisiones fijadas y a las sumas SHA-256 verificadas.
- Prototipado de contenido educativo: generar audios de apoyo para materiales en chhattisgarhi a partir de texto, con licencia MIT en los pesos si el uso es comercial.
- Investigacion en TTS de bajos recursos: usar la voz `syspin-hne-male` como referencia o linea base al comparar tecnicas de sintesis en lenguas poco representadas, siempre citando el corpus CC BY 4.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia sobre CPU: el modelo usa sherpa-onnx y no requiere GPU; el fichero ONNX ocupa aproximadamente 114 MB.
- VRAM estimada: no disponible; si se ejecuta con respaldo GPU via ONNXRuntime, la huella seria inferior a 0,5 GB en FP32, pero no hay cifras confirmadas en la informacion disponible.
- GPU recomendadas: no disponibles; no es un caso de uso que requiera datos como A100, H100 o RTX 4090.
- GPU consumer: innecesaria; el modelo esta pensado para ejecucion en CPU.
- Opciones de despliegue: sherpa-onnx y el servidor `bolo` (`bolo pull syspin-hne-male`); vLLM, llama.cpp, Ollama y TGI no aplican a un modelo TTS VITS en ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bolo-syspin-chhattisgarhi-male` (este) | VITS ONNX | no disponible | no aplica | MIT (corpus CC BY 4.0) | Hugging Face + `bolo` |
| `SYSPIN/vits_Chhattisgarhi_Male` | VITS (Coqui) | no disponible | no aplica | MIT | Hugging Face |
| `codebucketsolutions/bolo-syspin-chhattisgarhi-male` | VITS ONNX | no disponible | no aplica | MIT | Hugging Face |
| Voces `mms-tts-multilingual-models-onnx` (ej. Budhiyarin, MMS-TTS) | VITS (Meta MMS-TTS) | no disponible | no aplica | CC BY-NC 4.0 (no comercial) | Hugging Face |

## Limitaciones y advertencias
- Alcance idiomatico muy estrecho: solo chhattisgarhi (`hne`); no debe esperarse una pronunciacion correcta en castellano ni en otras lenguas.
- Licencia: los pesos de esta voz son MIT, pero el corpus SYSPIN del que derivan es CC BY 4.0, por lo que se exige atribucion al proyecto SYSPIN, al SPIRE Lab (IISc) y al corpus CC BY 4.0.
- Atencion a otras voces del mismo ecosistema: la model card del mirror advierte de que la voz Budhiyarin procede de Meta MMS-TTS con licencia CC BY-NC 4.0 (solo uso no comercial); no confundir con la voz SYSPIN aqui descrita, que es MIT.
- Este repositorio es un mirror; cualquier actualizacion del repositorio original puede no reflejarse automaticamente. Verificar siempre la revision fijada y las sumas SHA-256 indicadas.
- No hay datos publicados sobre calidad del audio (MOS), latencia, limite de longitud de texto ni comportamiento en entornos ruidosos.
- Riesgo de alucinacion textual irrelevante: es un TTS, no un modelo de lenguaje; no genera contenido nuevo, pero la calidad prosaica empeora con fonetizacion inadecuada del chhattisgarhi.
- No apto para clonacion de voz ni para control de emociones o estilos: es una voz fija (masculina, chhattisgarhi).
- No se ha verificado compatibilidad con otros runtimes ONNX distintos de sherpa-onnx.

## Enlaces
- Mirror en Hugging Face: https://huggingface.co/ttsfree/mirror-codebucketsolutions-bolo-syspin-chhattisgarhi-male
- Repositorio origen intermedio: https://huggingface.co/codebucketsolutions/bolo-syspin-chhattisgarhi-male
- Modelo VITS original: https://huggingface.co/SYSPIN/vits_Chhattisgarhi_Male
- Proyecto bolo: https://github.com/cb-Sigma/bolo
- TTSFree4U: https://ttsfree4u.vercel.app
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
