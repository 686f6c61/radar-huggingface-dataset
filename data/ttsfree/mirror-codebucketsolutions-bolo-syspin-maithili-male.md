# ttsfree/mirror-codebucketsolutions-bolo-syspin-maithili-male

## Resumen

`ttsfree/mirror-codebucketsolutions-bolo-syspin-maithili-male` es un espejo (mirror) de los ficheros de ejecución que el proyecto TTSFree4U descarga del repositorio original `codebucketsolutions/bolo-syspin-maithili-male`. Se trata, por tanto, de un paquete de inferencia para síntesis de voz (text-to-speech) en maithili (código ISO `mai`), una voz masculina derivada del modelo `SYSPIN/vits_Maithili_Male` del proyecto SYSPIN (SPIRE Lab, Indian Institute of Science, Bengaluru).

Técnicamente no es un modelo de lenguaje: es un checkpoint VITS convertido a ONNX (114.242.646 bytes, aproximadamente 0,1 GB) para ejecutarse con `sherpa-onnx` dentro del servidor de voz `bolo`, que funciona sin PyTorch. Los pesos originales se publican bajo licencia MIT y los datos de entrenamiento (corpus SYSPIN) bajo CC BY 4.0. El mirror no añade licencia nueva ni modifica los pesos; solo conserva una copia verificada por SHA-256 para que las voces sigan funcionando si el repositorio de origen se mueve.

Su relevancia es acotada pero práctica: permite desplegar TTS de maithili en entornos sin GPU y sin dependencias de PyTorch, algo poco común para una lengua de bajos recursos como el maithili. No hay datos publicados de arquitectura interna, número de parámetros ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech), exportado a ONNX; runtime sherpa-onnx |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye un único `model.onnx` de 114.242.646 bytes |
| Idiomas soportados | maithili (`mai`) |
| Licencia | MIT (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx`), verificado con SHA-256 `0fcb00691727cbce3be706dbb79b3cdd10bbfcda8c48e7c01dd55fd418d00cf3` |

## Arquitectura y entrenamiento

El modelo subyacente es un VITS (end-to-end text-to-speech con generador condicional y discriminador adversarial) entrenado por el proyecto SYSPIN del SPIRE Lab (IISc Bengaluru). El archivo distribuido aquí es una conversión de formato de un checkpoint Coqui VITS a ONNX, realizada con la herramienta `tools/voices/export_syspin.py` del proyecto bolo. Según la model card, los pesos no se reentrenaron ni se modificaron en el proceso de conversión; únicamente se cambió el formato para poder ejecutarse con `sherpa-onnx` sin PyTorch.

Los datos de entrenamiento provienen del corpus SYSPIN text-to-speech (IISc), publicado bajo CC BY 4.0. No se especifican en la información disponible el número de horas de audio, la composición del dataset, el número de tokens de texto ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables habitualmente a VITS). La revisión de origen fijada es `9ce92c60a8301257874c444338d93d6c3477c295` del repositorio `SYSPIN/vits_Maithili_Male`, y el mirror fija a su vez la revisión `fd04c59ef17c3236119f45f60582abaec5d4cdfe` de `codebucketsolutions/bolo-syspin-maithili-male`.

## Capacidades

- Síntesis de voz (texto a audio) en maithili, voz masculina.
- Ejecución en runtime ONNX mediante `sherpa-onnx`, sin dependencias de PyTorch.
- Integración con el servidor de voz `bolo` mediante el comando `bolo pull syspin-mai-male`.
- Distribución ligera (0,1 GB) apta para contenedores y despliegues en CPU.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües más allá del maithili.

## Casos de uso

- Servidores de voz autoalojados para maithili: desplegar `bolo` con `sherpa-onnx` y servir síntesis de voz en CPU, sin GPU ni PyTorch, para una lengua con pocos recursos.
- Lectura de contenidos en maithili: convertir noticias, artículos o documentación a audio para usuarios que prefieren escuchar antes que leer.
- Accesibilidad en aplicaciones regionales: generar avisos hablados en maithili para personas con discapacidad visual o baja alfabetización, aprovechando la licencia MIT para integrarlo en productos propios.
- Sistemas de megafonía y avisos automatizados: anuncios en estaciones, centros sanitarios o administraciones locales en la región de Bihar y Nepal donde se habla maithili.
- Educación y aprendizaje de idiomas: producir material de escucha en maithili a partir de texto, con un único modelo de 0,1 GB fácil de empaquetar.
- Asistentes conversacionales en dispositivos de baja potencia: al ser ONNX y sin PyTorch, cabe en entornos embebidos o Raspberry Pi para respuestas habladas en maithili.
- Redundancia y continuidad de servicio: usar este mirror como copia verificada por SHA-256 si el repositorio de origen deja de estar disponible, manteniendo las voces operativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El archivo `model.onnx` ocupa 114.242.646 bytes (unos 0,1 GB); la VRAM necesaria para inferencia es coherente con ese tamaño, aunque no se publica una cifra oficial (no disponible).
- Al ejecutarse con `sherpa-onnx`, puede funcionar en CPU sin GPU dedicada; no requiere PyTorch.
- No se especifican GPU recomendadas (no disponible). Cualquier GPU consumer es suficiente en términos de memoria, pero no hay datos verificados de compatibilidad o aceleración.
- Opciones de despliegue: `sherpa-onnx` a través del servidor `bolo` (`bolo pull syspin-mai-male`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-...-maithili-male` (este) | VITS TTS (copia de SYSPIN) | Maithili | ONNX (0,1 GB) | MIT (pesos), CC BY 4.0 (datos) | Hugging Face, runtime sherpa-onnx/bolo |
| `codebucketsolutions/bolo-syspin-maithili-male` | VITS TTS (original de la conversión) | Maithili | ONNX | MIT | Hugging Face, runtime sherpa-onnx/bolo |
| `SYSPIN/vits_Maithili_Male` | VITS TTS (checkpoint original) | Maithili | Coqui VITS | MIT | Hugging Face |
| Meta MMS-TTS (voz «Sita» citada en el proyecto) | VITS TTS (mms-tts) | Multilingüe (incluye maithili) | ONNX (conversión de terceros) | CC BY-NC 4.0 (no comercial) | Hugging Face |

## Limitaciones y advertencias

- El repositorio no añade licencia propia: todos los derechos permanecen en los autores originales; la licencia MIT del proyecto SYSPIN cubre los pesos y el corpus SYSPIN está bajo CC BY 4.0, por lo que se exige atribución.
- La model card advierte de que la voz «Sita» del proyecto TTSFree4U procede de Meta MMS-TTS bajo CC BY-NC 4.0 y es solo para uso no comercial; debe retirarse antes de planes publicitarios o de pago. Esta limitación no aplica a esta voz maithili masculina, pero conviene verificar cada voz del catálogo antes de monetizar.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación aplicable a un TTS: no disponible; no se documentan errores de pronunciación ni calidad percibida.
- Cobertura idiomática reducida al maithili; no es un modelo de lenguaje y no genera texto.
- No hay datos de parámetros, cuantizaciones alternativas, requisitos de VRAM ni benchmarks publicados; para producción conviene validar la calidad de audio y la latencia en el hardware objetivo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y la fecha de creación/actualización es 2026-12-30; se trata de un paquete de reciente publicación sin validación comunitaria.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/ttsfree/mirror-codebucketsolutions-bolo-syspin-maithili-male
- Repositorio de origen de la conversión: https://huggingface.co/codebucketsolutions/bolo-syspin-maithili-male
- Modelo original SYSPIN: https://huggingface.co/SYSPIN/vits_Maithili_Male
- Proyecto bolo: https://github.com/cb-Sigma/bolo
- TTSFree4U: https://ttsfree4u.vercel.app
- Licencia CC BY 4.0 del corpus SYSPIN: https://creativecommons.org/licenses/by/4.0/
