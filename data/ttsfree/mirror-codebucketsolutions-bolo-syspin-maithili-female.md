# ttsfree/mirror-codebucketsolutions-bolo-syspin-maithili-female

## Resumen

`ttsfree/mirror-codebucketsolutions-bolo-syspin-maithili-female` es un espejo no modificado de un modelo de síntesis de voz (text-to-speech) en maithili, una lengua indoaria hablada en Bihar y Nepal, con voz femenina. El modelo original procede del proyecto SYSPIN del SPIRE Lab (Indian Institute of Science, Bengaluru) y es una conversión a ONNX de un checkpoint VITS de Coqui, realizada por el proyecto bolo para funcionar con sherpa-onnx sin depender de PyTorch.

El repositorio lo mantiene el usuario `ttsfree` para que las voces del servicio TTSFree4U sigan funcionando si el repositorio de origen se mueve. El único fichero es `model.onnx`, de 114.229.590 bytes (unos 114 MB), verificado por SHA-256 contra el origen. La licencia de los pesos es MIT y los datos de entrenamiento (corpus SYSPIN) están bajo CC BY 4.0.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de despliegue de un único idioma de bajos recursos. Interesa a quienes construyan TTS para maithili en entornos sin GPU o con requisitos estrictos de licencia permisiva, ya que MIT permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech generativo, checkpoint Coqui VITS convertido a ONNX) |
| Parametros totales | no disponible (tamano del fichero ONNX: 114.229.590 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `model.onnx` sin variantes cuantizadas) |
| Idiomas soportados | maithili (`mai`) |
| Licencia | MIT (pesos); CC BY 4.0 (corpus de entrenamiento) |
| Formato de pesos | ONNX (`.onnx`) |

## Arquitectura y entrenamiento

Se trata de un VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura generativa de TTS que combina un codificador de texto, un codificador de variación posterior y un decodificador con flujos normalizadores, entrenado de forma adversarial y con pérdida de reconstrucción. El archivo es una conversión de formato de un checkpoint de Coqui VITS a ONNX realizada con `tools/voices/export_syspin.py` del proyecto bolo; los pesos no se reentrenaron ni se modificaron.

Los datos de entrenamiento son el corpus SYSPIN del IISc, distribuido bajo CC BY 4.0. No se han publicado en la información disponible el número de tokens o de horas de audio, la composición del dataset ni detalles de anotación prosódica. No hay información sobre RLHF, DPO u otras técnicas de ajuste con preferencias.

## Capacidades

- Síntesis de voz (text-to-speech) en maithili con voz femenina.
- Conversión de texto a audio mediante inferencia ONNX, ejecutable en `sherpa-onnx` sin PyTorch.
- Integración con el servidor de voz `bolo` mediante `bolo pull syspin-mai-female`.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes multi-paso.
- Multilingüismo: limitado a maithili según la model card del origen (`language: mai`).

## Casos de uso

- Sistemas de megafonía y avisos públicos en maithili: el modelo genera locuciones a partir de texto y el fichero ONNX de 114 MB puede ejecutarse en CPU en dispositivos embebidos o servidores modestos dentro de centros educativos y administraciones locales.
- Servidor de voz sin PyTorch: flujos de trabajo que usan `sherpa-onnx` y quieren evitar las dependencias de PyTorch pueden incorporar el modelo directamente con `bolo pull syspin-mai-female`, reduciendo el tamaño de la imagen de despliegue.
- Aplicaciones de lectura para personas con discapacidad visual: integración en herramientas de accesibilidad para convertir texto maithili en audio, aprovechando la licencia MIT para uso comercial sin fricción.
- Locución de materiales didácticos: generación de audio para contenidos escolares en maithili, con el corpus SYSPIN como referencia cultural y lingüística de la región.
- Prototipado de interfaces conversacionales en lengua local: combinación con un ASR en maithili para construir asistentes de voz en aplicaciones administrativas o de atención ciudadana.
- Telefonía y sistemas IVR: síntesis de respuestas pregrabadas dinámicamente en maithili; el tamaño reducido del ONNX y la ausencia de GPU permiten desplegarlo en infraestructura de bajo coste.
- Archivado y preservación lingüística: generación de audio de referencia para documentación de maithili con una licencia permisiva que permite redistribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras de benchmark. El fichero ONNX ocupa unos 114 MB, por lo que la huella en memoria es del orden de cientos de MB, apta para CPU y para GPU integradas.
- GPU recomendadas: no se especifican en la documentación. Al ser un modelo ONNX de 114 MB, puede ejecutarse en CPU y en cualquier GPU discreta o integrada con soporte ONNX Runtime; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, y también en CPU y en dispositivos embebidos, por su tamano.
- Opciones de despliegue: `sherpa-onnx` (motor principal, sin PyTorch) y el servidor `bolo` (`https://github.com/cb-Sigma/bolo`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS VITS.
- Latencia y throughput: no disponible; no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-codebucketsolutions-bolo-syspin-maithili-female` | VITS + ONNX | Maithili | MIT | ONNX | Hugging Face |
| `SYSPIN/vits_Maithili_Female` (origen) | VITS Coqui | Maithili | MIT | checkpoint Coqui | Hugging Face |
| Meta MMS-TTS | VITS | Multilingue (incluye lenguas indoarias) | CC BY-NC 4.0 | PyTorch / ONNX | Hugging Face |
| `codebucketsolutions/bolo-syspin-maithili-female` | VITS + ONNX | Maithili | MIT | ONNX | Hugging Face |

Los cuatro modelos pertenecen a la misma familia de TTS para maithili; no se han publicado métricas comparativas (MOS, WER, RTF) en la información disponible. La diferencia clave frente a MMS-TTS es la licencia: MIT permite uso comercial, mientras que MMS-TTS restringe a uso no comercial.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo, pero al ser una voz femenina única entrenada en el corpus SYSPIN, la prosodia y la calidad pueden variar según el registro del texto de entrada.
- Riesgo de alucinación: no aplica en el sentido de un LLM, aunque en TTS puede haber artefactos o pronunciaciones incorrectas ante palabras fuera del dominio del corpus (préstamos, nombres propios, números).
- Cobertura lingüística: únicamente maithili (`mai`). No se documenta soporte de code-switching con hindi o inglés.
- Licencia: los pesos son MIT, pero los datos de entrenamiento son CC BY 4.0, lo que exige atribución al distribuir el modelo o sus derivados. La model card del origen cita además otros modelos de la familia bolo con licencias distintas (Meta MMS-TTS, CC BY-NC 4.0, solo no comercial) que conviene no confundir con este.
- Es un espejo de un repositorio de terceros: el mantenimiento depende del autor del espejo y del origen. Cualquier retirada del repositorio o cambio de la revisión fijada (`fb0fc6ae735ec754a77634e93f8792b28367d8ea`) afecta a la reproducibilidad.
- Pipeline tag no declarado en Hugging Face para este espejo, aunque la model card del origen indica `text-to-speech`. Conviene verificar la composición del repositorio antes de integrarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ttsfree/mirror-codebucketsolutions-bolo-syspin-maithili-female
- Repositorio de origen (bolo, conversión ONNX): https://huggingface.co/codebucketsolutions/bolo-syspin-maithili-female
- Modelo original SYSPIN: https://huggingface.co/SYSPIN/vits_Maithili_Female
- Proyecto bolo: https://github.com/cb-Sigma/bolo
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
- Licencia CC BY 4.0 (corpus SYSPIN): https://creativecommons.org/licenses/by/4.0/
- Conversiones ONNX de MMS-TTS (referencia de la familia, no de este modelo): https://huggingface.co/willwade/mms-tts-multilingual-models-onnx
