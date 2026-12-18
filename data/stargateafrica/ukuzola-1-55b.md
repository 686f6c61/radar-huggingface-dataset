# StargateAfrica/Ukuzola-1.55B

## Resumen

Ukuzola-1.55B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Stargate Africa, una entidad sudafricana centrada en tecnología del lenguaje para lenguas africanas. Se trata de un ajuste fino (finetune) de OpenAI Whisper Large v3 orientado a las lenguas nguni: zulú (isiZulu), xhosa (isiXhosa), ndebele (isiNdebele) y suazi (Siswati), con especial atención a acentos, patrones de habla y usos lingüísticos de Sudáfrica.

El modelo se presenta como la variante nguni y la más capaz de la familia Ukuzola de Stargate Africa, con 1,55 mil millones de parámetros. Su relevancia radica en cubrir un vacío histórico: las lenguas nguni están escasamente representadas en los sistemas ASR comerciales y de código abierto, pese a sumar aproximadamente 28 millones de hablantes nativos. La liberación está pensada para investigación académica y evaluación no comercial, con acceso restringido (gated) y licencia propia.

Es importante señalar que, en el momento de redactar esta ficha, la model card indica que los archivos del modelo de 1,55B se subirán por separado y el repositorio aparece con un tamaño de 0,0 GB, por lo que los pesos no están todavía disponibles públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3) |
| Parametros totales | 1,55B (según denominación del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper Large v3 usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | GGML/GGUF (formato ggml-Ukuzola-1.55B.bin citado en el ejemplo de inferencia) |
| Idiomas soportados | Zulú (zu), xhosa (xh), ndebele (nr), suazi (ss) |
| Licencia | Stargate Africa Research and Academic Licence (uso no comercial; comercial requiere autorización escrita) |
| Formato de pesos | GGML (.bin) y presumiblemente safetensors (no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de OpenAI Whisper Large v3, una arquitectura transformer encoder-decoder diseñada para transcripción y traducción de voz, con una ventana de audio de 30 segundos por segmento. Ukuzola-1.55B es un ajuste fino de ese modelo base sobre datos de habla de las cuatro lenguas nguni, con énfasis en acentos y patrones de habla sudafricanos.

La model card no detalla el número de tokens de audio empleados en el ajuste fino, la composición del dataset, ni si se aplicaron técnicas de refuerzo (RLHF/DPO) o de aumentación de datos. Tampoco se documentan innovaciones técnicas específicas más allá del ajuste fino del modelo base. La inferencia de ejemplo se realiza mediante PyWhisperCPP, lo que confirma compatibilidad con el ecosistema whisper.cpp.

## Capacidades

- Reconocimiento automático del habla (ASR) en zulú, xhosa, ndebele y suazi.
- Transcripción de audio con marcas de tiempo opcionales (el ejemplo usa `no_timestamps=True`).
- Procesamiento de segmentos de audio de hasta 30 segundos, con capacidad de concatenar transcripciones por segmentos.
- Soporte multilingüe limitado a las cuatro lenguas nguni objetivo; no se documenta detección automática de idioma.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada más allá de la transcripción, ni modo de razonamiento (thinking).
- Compatibilidad con el formato GGML de whisper.cpp, lo que permite ejecución en CPU y GPU de consumo.

## Casos de uso

- Investigación académica en ASR para lenguas nguni: el modelo sirve como base para evaluar la precisión de transcripción en zulú, xhosa, ndebele y suazi, y para comparar con otros sistemas en datasets sudafricanos.
- Transcripción de entrevistas y corpus orales en ciencias sociales: investigadores pueden transcribir grabaciones de campo en lenguas nguni para análisis cualitativo, con la ventaja de un modelo ajustado a acentos locales.
- Evaluación comparativa de tecnologías de voz para políticas lingüísticas: instituciones sudafricanas pueden usar el modelo para medir la cobertura de ASR en lenguas oficiales y justificar inversiones en tecnología lingüística.
- Prototipado de aplicaciones educativas no comerciales: integración en herramientas de aprendizaje de lenguas nguni o en proyectos de accesibilidad para comunidades con baja alfabetización digital.
- Documentación de patrimonio oral: transcripción de cuentos, canciones y tradiciones orales en zulú, xhosa, ndebele y suazi para archivos digitales.
- Desarrollo de líneas base (baselines) para futuros modelos: al ser un finetune de Whisper Large v3, permite comparar el impacto del ajuste fino específico frente al modelo original en tareas de ASR nguni.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks están pendientes de publicación y que los resultados de la versión anterior no se trasladan a esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, Whisper Large v3 (1,55B) en precisión completa requiere del orden de 6-10 GB de VRAM; en cuantización GGML de 8 bits o inferior puede reducirse a 2-4 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, cabría esperar buen rendimiento en A100, H100, RTX 4090, RTX 3090 y GPUs con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares, así como en CPU mediante whisper.cpp.
- Opciones de despliegue: PyWhisperCPP / whisper.cpp (documentado en la model card); no se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ukuzola-1.55B | 1,55B | 30 s por segmento (Whisper) | zu, xh, nr, ss | Research and Academic (no comercial sin permiso) | Gated; pesos pendientes de subida |
| OpenAI Whisper Large v3 | 1,55B | 30 s por segmento | ~99 idiomas (incluye zu, xh) | MIT | Abierta |
| Whisper Large v3 Turbo | 809M | 30 s por segmento | ~99 idiomas | MIT | Abierta |
| Modelos ASR comerciales (Google, Azure) | No disponible | No disponible | Cobertura variable de lenguas nguni | Propietaria | API comercial |

La principal diferencia frente a Whisper Large v3 es el ajuste fino específico para las cuatro lenguas nguni y acentos sudafricanos, a cambio de una licencia restrictiva y acceso gated. Frente a soluciones comerciales, Ukuzola ofrece transparencia y posibilidad de inspección, pero con restricciones de uso comercial.

## Limitaciones y advertencias

- Licencia restrictiva: uso exclusivamente de investigación, académico y no comercial; cualquier uso comercial requiere permiso escrito previo de Stargate Africa NPC.
- Acceso gated: requiere aceptar términos y proporcionar organización y uso previsto.
- Pesos no disponibles todavía: la model card indica que los archivos del modelo de 1,55B se subirán por separado; el repositorio figura con 0,0 GB.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión (WER) en las lenguas objetivo.
- Cobertura lingüística limitada a cuatro lenguas nguni; no se documenta soporte para otras lenguas sudafricanas (afrikáans, sesotho, setsuana, etc.).
- Riesgo de alucinación y errores de transcripción inherente a los modelos Whisper, especialmente en audio con ruido, acentos no representados en el ajuste o segmentos largos.
- Sesgos potenciales derivados de la distribución del dataset de ajuste fino, no documentada.
- No apta para producción comercial sin autorización expresa.
- Ventana de audio de 30 segundos por segmento, lo que exige segmentación previa para audios largos.

## Enlaces

- Hugging Face: https://huggingface.co/StargateAfrica/Ukuzola-1.55B
- Términos y condiciones del modelo: https://stargateafrica.org/model-terms
- Contacto para acceso comercial: contact@stargateafrica.org
- PyWhisperCPP (repositorio de inferencia): https://github.com/absadiki/pywhispercpp
- Modelo base: https://huggingface.co/openai/whisper-large-v3
