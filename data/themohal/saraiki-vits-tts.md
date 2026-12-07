# themohal/saraiki-vits-tts

## Resumen

Saraiki VITS TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario themohal y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo multilingüe facebook/mms-tts-urd-script_arabic sobre un corpus propio de saraiki, una lengua indoaria hablada principalmente en el sur de la provincia de Punjab (Pakistán) y en zonas limítrofes de la India. El modelo emplea la arquitectura VITS, un sistema de TTS de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos y un discriminador adversarial para generar audio de forma directa sin necesidad de un vocoder separado.

La relevancia del modelo reside en su enfoque hacia una lengua de bajos recursos (low-resource language) para la que existen muy pocos sistemas de síntesis de voz disponibles. Al partir de un modelo preentrenado en urdu con escritura árabe, el ajuste fino aprovecha el conocimiento fonético y ortográfico previo para adaptarse al saraiki, que comparte sistema de escritura y buena parte del inventario fonológico. El modelo tiene 36,3 millones de parámetros y se distribuye en formato safetensors bajo licencia CC BY-NC 4.0, con acceso restringido que requiere aceptar condiciones en la plataforma.

Con 57 descargas y ningún "me gusta" en el momento de la consulta, se trata de un modelo de nicho, orientado a accesibilidad lingüística y a proyectos de preservación digital del saraiki, más que a un uso generalista en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | 36.296.880 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la longitud se mide en caracteres/fonemas de entrada, no en tokens de contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | saraiki (skr); modelo base entrenado en urdu con escritura árabe |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repositorio | 161,5 GB |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Modelo base | facebook/mms-tts-urd-script_arabic |
| Pipeline | text-to-speech |
| Dataset de entrenamiento | themohal/saraiki-s2s-dataset |

## Arquitectura y entrenamiento

El modelo se basa en VITS, una arquitectura de síntesis de voz de extremo a extremo presentada originalmente por Kim et al. (2021). VITS combina un codificador de texto, un prior variacional condicionado por alineamientos monotónicos, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo, lo que permite generar formas de onda directamente a partir del texto sin un vocoder externo. Esta arquitectura es la empleada por la familia MMS-TTS de Meta, de la que hereda el modelo base facebook/mms-tts-urd-script_arabic.

El ajuste fino se realizó sobre el dataset themohal/saraiki-s2s-dataset, un corpus propio del autor orientado a la tarea speech-to-speech (según el nombre del dataset) o text-to-speech en saraiki. No se dispone de información sobre el número de horas de audio, la composición del corpus, el número de pasos de entrenamiento ni la existencia de etapas de RLHF o DPO (no aplicables habitualmente en TTS). Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste fino supervisado sobre el modelo preentrenado.

## Capacidades

- Síntesis de voz (text-to-speech) en saraiki a partir de texto en escritura árabe.
- Generación directa de formas de onda de audio mediante la arquitectura VITS, sin vocoder separado.
- Aprovechamiento del inventario fonético y ortográfico del urdu heredado del modelo base.
- Adaptación a una lengua de bajos recursos con un corpus específico.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-step (no aplica a un modelo TTS).
- No se documentan capacidades de clonación de voz, control de estilo, emoción ni multilingüismo más allá del saraiki.
- No se documentan modos de "thinking" ni capacidades de visión o audio de entrada.

## Casos de uso

- Accesibilidad para hablantes de saraiki: lectura en voz alta de textos digitales (noticias, documentos, mensajes) para personas con discapacidad visual o dificultades lectoras, aprovechando que el modelo genera audio directamente desde texto en escritura árabe.
- Preservación digital del idioma: generación de audiolibros y archivos sonoros en saraiki para bibliotecas y proyectos lingüísticos, dado el escaso material TTS disponible para esta lengua.
- Contenido educativo: narración automática de materiales didácticos y cuentos infantiles en saraiki para escuelas rurales de Punjab sur, donde los recursos en la lengua local son limitados.
- Interfaces de voz locales: integración en asistentes o sistemas de megafonía en entornos donde el saraiki es la lengua vehicular, siempre que el uso sea no comercial por la licencia.
- Investigación en TTS de bajos recursos: uso como punto de partida (baseline) para experimentos de adaptación de modelos multilingües a lenguas indoarias minoritarias, comparando estrategias de fine-tuning sobre MMS-TTS.
- Prototipado de aplicaciones de traducción voz a voz: combinación con un sistema de traducción automática para generar salida hablada en saraiki en proyectos de investigación sobre pipelines speech-to-speech.
- Documentación etnográfica y de campo: generación de estímulos auditivos controlados en saraiki para estudios de percepción lingüística o pruebas de comprensión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 36,3 millones de parámetros (unos 145 MB en fp32 y unos 73 MB en fp16), por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 1-2 GB de VRAM libre, incluyendo iGPU y CPU.
- GPU recomendadas: cualquier GPU moderna sirve; para baja latencia en producción se puede usar una T4, L4, RTX 3060 o superior. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.), e incluso en CPU para uso no interactivo.
- Opciones de despliegue: transformers (pipeline text-to-speech), endpoints compatibles según los tags del repositorio; no se documentan variantes GGUF para llama.cpp u Ollama (no aplica a TTS), ni integración con vLLM o TGI (orientados a LLM).
- Latencia y throughput estimados: no disponibles. El tamaño del repositorio (161,5 GB) sugiere que incluye checkpoints de entrenamiento o datasets auxiliares, pero no afecta a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| themohal/saraiki-vits-tts | 36,3 M | saraiki | texto en escritura árabe | CC BY-NC 4.0 | gated en HF |
| facebook/mms-tts-urd-script_arabic | ~36 M (VITS) | urdu (escritura árabe) | texto en escritura árabe | CC BY-NC 4.0 | público en HF |
| facebook/mms-tts-hin | ~36 M (VITS) | hindi | texto en devanagari | CC BY-NC 4.0 | público en HF |
| Coqui TTS (modelos VITS multilingües) | variable (~20-80 M) | varias lenguas | texto | MPL 2.0 / otras | público en GitHub/HF |

La comparación se limita a modelos de la misma familia (MMS-TTS) o de arquitectura similar (VITS), ya que no existen modelos TTS públicos específicos para saraiki en el momento de la consulta. El modelo de themohal se diferencia por estar ajustado específicamente para saraiki, mientras que el resto no cubre esa lengua.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Cualquier aplicación en producción con ánimo de lucro requiere una licencia alternativa del autor.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la integración automatizada en pipelines.
- Modelo de nicho con muy pocas descargas (57) y sin validación comunitaria documentada; la calidad de la síntesis no está avalada por benchmarks públicos.
- Riesgo de alucinación en TTS: puede generar pronunciaciones incorrectas, artefactos o audio ininteligible en palabras fuera del vocabulario del corpus de entrenamiento.
- Cobertura limitada al saraiki y a la escritura árabe; no se documenta soporte para otras variedades dialectales ni para transliteraciones latinas.
- Posibles sesgos derivados del corpus de entrenamiento (voces, géneros, edades y registros sobrerrepresentados), no documentados por el autor.
- El tamaño del repositorio (161,5 GB) es desproporcionado para un modelo de 36 M de parámetros, lo que puede indicar la inclusión de checkpoints intermedios o datos; conviene revisar los archivos antes de descargar todo el repositorio.
- No se documentan limitaciones de longitud de entrada ni de calidad en textos largos; se recomienda dividir el texto en frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themohal/saraiki-vits-tts
- Modelo base: https://huggingface.co/facebook/mms-tts-urd-script_arabic
- Dataset de entrenamiento: https://huggingface.co/datasets/themohal/saraiki-s2s-dataset
- Paper de VITS (Kim et al., 2021): https://arxiv.org/abs/2106.06103
- Paper de MMS (Meta AI, 2023): https://arxiv.org/abs/2305.13516
- Repositorio MMS en GitHub: https://github.com/facebookresearch/fairseq/tree/main/examples/mms
