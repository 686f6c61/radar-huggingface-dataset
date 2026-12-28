# ttsfree/mirror-codebucketsolutions-bolo-syspin-bhojpuri-female

## Resumen

`ttsfree/mirror-codebucketsolutions-bolo-syspin-bhojpuri-female` es un espejo de los ficheros de inferencia de un modelo de síntesis de voz (text-to-speech) para bhojpuri con voz femenina. No es un modelo nuevo: reproduce sin modificar los artefactos que el servicio TTSFree4U descarga del repositorio original `codebucketsolutions/bolo-syspin-bhojpuri-female`, con el fin de que las voces sigan funcionando si el repositorio de origen se mueve o desaparece.

El modelo original es una conversión a formato ONNX de los pesos VITS del proyecto SYSPIN (SPIRE Lab, Indian Institute of Science, Bengaluru) para la voz femenina en bhojpuri, publicados en `SYSPIN/vits_Bhojpuri_Female`. La conversión, realizada con las herramientas del proyecto bolo (`export_syspin.py`), no reentrena ni modifica los pesos, y está pensada para servidores de voz sin PyTorch basados en sherpa-onnx.

Su relevancia es acotada pero práctica: permite desplegar TTS en bhojpuri (código ISO `bho`) en entornos ligeros, sin dependencias de PyTorch, usando un único fichero `model.onnx` de unos 114 MB. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño total de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech extremo a extremo, checkpoint Coqui convertido a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye un único `model.onnx` de 114.191.954 bytes) |
| Idiomas soportados | bhojpuri (`bho`) |
| Licencia | MIT (pesos); datos de entrenamiento CC BY 4.0 (corpus SYSPIN) |
| Formato de pesos | ONNX (`model.onnx`, SHA-256 `5a7076780cf31ef6ec7e58d881bc5f550a34b581a09d75636e0590df5ebbca4b`) |

## Arquitectura y entrenamiento

Se trata de un modelo VITS, una arquitectura generativa de texto a voz que combina un codificador de texto, un prior variacional y un decodificador vocoder en un único flujo entrenado de extremo a extremo. Los pesos proceden del checkpoint `SYSPIN/vits_Bhojpuri_Female` (revisión `515673623a546c4c43175a33fbecbb022ca127db`) y fueron exportados a ONNX mediante `tools/voices/export_syspin.py` del proyecto bolo. La conversión de formato no implica reentrenamiento ni cambios en los pesos.

Los datos de entrenamiento provienen del corpus SYSPIN del IISc, publicado bajo licencia CC BY 4.0. El número de horas de audio, la composición del dataset y si hubo etapas de ajuste adicional no están disponibles en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en bhojpuri con voz femenina.
- Generación de audio a partir de texto mediante un único fichero ONNX, ejecutable con sherpa-onnx sin PyTorch.
- Integración con el servidor de voz bolo (`bolo pull syspin-bho-female`).
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo TTS, no un modelo de lenguaje.
- No dispone de capacidades de visión, audio de entrada ni modo de razonamiento.
- Capacidades multilingües: solo bhojpuri según la model card del origen.

## Casos de uso

- Síntesis de voz para aplicaciones en bhojpuri: generar locuciones a partir de texto para interfaces, avisos o contenidos en esta lengua usando el fichero ONNX con sherpa-onnx, sin necesidad de instalar PyTorch.
- Servidores de voz ligeros en producción: desplegar el modelo con bolo (`bolo pull syspin-bho-female`) en entornos con recursos limitados, aprovechando que la inferencia se hace sobre ONNX y el artefacto pesa unos 114 MB.
- Locución de contenidos educativos o informativos en bhojpuri: convertir guiones de texto en audio para materiales divulgativos o noticias locales, con una voz femenina consistente.
- Accesibilidad y lectura de texto: integrar el modelo en lectores de pantalla o servicios de lectura en voz alta para usuarios de bhojpuri.
- Archivado y continuidad de servicio: mantener una copia verificada por SHA-256 de los ficheros de inferencia para que las voces sigan operativas si el repositorio de origen cambia de ubicación.
- Pruebas de integración de pipelines TTS: usar el modelo como voz de referencia en tests de servidores compatibles con sherpa-onnx, al ser un artefacto pequeño y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto ONNX ocupa 114.191.954 bytes (aproximadamente 114 MB), por lo que el requisito de memoria es reducido.
- GPU recomendadas: no disponible. Al ser un modelo VITS exportado a ONNX para sherpa-onnx, no requiere GPU necesariamente.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del fichero ONNX es plausible su ejecución en CPU y en GPU de consumo, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: sherpa-onnx y el servidor bolo (`bolo pull syspin-bho-female`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de estas características.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-codebucketsolutions-bolo-syspin-bhojpuri-female` | VITS (ONNX) | bhojpuri | ONNX | MIT (pesos), CC BY 4.0 (datos) | Hugging Face (espejo) |
| `codebucketsolutions/bolo-syspin-bhojpuri-female` | VITS (ONNX) | bhojpuri | ONNX | MIT | Hugging Face (origen del espejo) |
| `SYSPIN/vits_Bhojpuri_Female` | VITS (checkpoint Coqui) | bhojpuri | checkpoint Coqui | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo sin modificación: los derechos pertenecen a los autores originales (SYSPIN, SPIRE Lab, IISc) y el espejo no añade ninguna licencia nueva.
- Licencia MIT permisiva para uso comercial, siempre que se conserve el aviso de copyright y la atribución al proyecto SYSPIN y al corpus CC BY 4.0.
- Idioma limitado a bhojpuri; no hay datos sobre cobertura de dialectos, registros o calidad fuera del dominio de entrenamiento.
- Al ser un modelo TTS, no debe usarse para tareas de generación de texto, razonamiento o agentes.
- Riesgo de alucinación no aplicable en el sentido habitual; sí existe riesgo de pronunciación incorrecta o artefactos de audio en entradas fuera de distribución, aunque no hay documentación al respecto.
- No se han publicado métricas objetivas de calidad (MOS, WER, RTF) en la información disponible.
- El repositorio espejo tiene 0 descargas y 0 likes en el momento de la consulta, lo que no implica una valoración de calidad, pero indica una adopción mínima.
- El nombre de la voz y su asignación de género provienen del proyecto TTSFree4U, no necesariamente de los autores originales.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-codebucketsolutions-bolo-syspin-bhojpuri-female
- Repositorio de origen de la conversión: https://huggingface.co/codebucketsolutions/bolo-syspin-bhojpuri-female
- Modelo original SYSPIN: https://huggingface.co/SYSPIN/vits_Bhojpuri_Female
- Proyecto bolo: https://github.com/cb-Sigma/bolo
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
- Licencia CC BY 4.0 del corpus SYSPIN: https://creativecommons.org/licenses/by/4.0/
- TTSFree: https://ttsfree.com/
- TTSFree India: https://ttsfree.in/
