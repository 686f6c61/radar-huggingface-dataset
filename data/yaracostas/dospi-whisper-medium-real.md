# yaracostas/DOSPI-Whisper-Medium-Real

## Resumen

DOSPI-Whisper-Medium-Real (M2) es un modelo experimental de reconocimiento automático del habla (ASR) para castellano y gallego, desarrollado por el autor yaracostas en el marco del proyecto académico DOSPI. Se trata de un fine-tuning completo de `openai/whisper-medium` orientado al dictado de contenido médico, partiendo de una selección de Common Voice 27 en ambos idiomas.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper Medium, con 763.857.920 parámetros totales, y ha sido reentrenado durante tres épocas sobre aproximadamente 9,49 horas de audio (6.017 audios de entrenamiento y 632 de validación). El objetivo declarado es estudiar la adaptación del ASR generalista al dominio médico en un contexto bilingüe castellano-gallego.

Su relevancia es acotada: se trata de un modelo de investigación con cero descargas y sin licencia declarada, cuyos resultados deben interpretarse únicamente como evidencia preliminar sobre un test reducido de 150 grabaciones de habla leída. La model card es explícita al señalar que no está validado para decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de hasta 30 segundos por segmento (arquitectura Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (castellano), gl (gallego) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Medium: un encoder transformer que procesa espectrogramas mel logarítmicos de audio y un decoder autorregresivo que genera tokens de texto, con capacidad de transcripción y traducción multitarea y detección de idioma. El fine-tuning es completo (no LoRA ni adaptadores), durante tres épocas, con tasa de aprendizaje 1e-5, semilla 42, batch por dispositivo 4 y acumulación de gradientes 4 (batch efectivo 16), seleccionando el checkpoint por pérdida de validación. El entrenamiento se realizó en una GPU A100 del CESGA.

Los datos provienen de una selección de Common Voice 27 en castellano y gallego, de dominio general y no específicamente médico. La model card menciona además un corpus sintético DOSPI ES-GL con separación por grupos de frase original y comprobación de coincidencias de texto normalizado, y separación de hablantes entre entrenamiento y validación en los datos reales. No se documenta el uso de RLHF ni DPO, ni innovaciones técnicas adicionales más allá del propio fine-tuning supervisado.

## Capacidades

- Transcripción de voz a texto en castellano y gallego, con selección de idioma mediante el parámetro `language` en `generate`.
- Procesamiento de audio mono a 16 kHz con segmentos de hasta 30 segundos.
- Adaptación declarada al dominio de dictado médico (términos clínicos, lectura de frases médicas).
- Detección de idioma y tareas multitarea heredadas de Whisper (transcripción y traducción), aunque el fine-tuning se ha orientado a transcripción.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio más allá del ASR ni modo thinking.

## Casos de uso

- Dictado médico asistido: transcripción de frases clínicas leídas en castellano o gallego, aprovechando el ajuste sobre contenido médico y la ventana de 30 segundos por segmento.
- Documentación clínica estructurada: conversión de notas dictadas por personal sanitario a texto para su revisión y edición posterior, siempre con supervisión humana dada la advertencia de la model card.
- Investigación en ASR bilingüe castellano-gallego: uso como baseline ajustado en experimentos académicos sobre adaptación de dominio y comparación con Whisper Medium original.
- Evaluación de pipelines de postprocesamiento numérico: el modelo sirve para medir el efecto de la normalización de números en la transcripción, tal como se documenta en la evaluación del proyecto.
- Prototipado de asistentes de voz en entornos sanitarios de habla hispana y gallega, con validación adicional obligatoria antes de cualquier uso real.
- Generación de datos de entrenamiento o evaluación para otros sistemas ASR en el dominio médico, usando las transcripciones como referencia preliminar sujeta a corrección.

## Benchmarks y rendimiento

Resultados del test independiente de 150 grabaciones humanas (75 por idioma) de lectura de frases médicas. Métricas en porcentaje; menor es mejor.

| Modelo | WER original | CER original | WER postprocesado | CER postprocesado |
|---|---:|---:|---:|---:|
| Whisper Medium base (M0) | 16,87 % | 5,97 % | 14,29 % | 3,84 % |
| M2 (este modelo) | 8,59 % | 2,73 % | 7,48 % | 1,78 % |

El postprocesamiento de números se aplicó solo en la evaluación y no está incorporado al modelo. La model card advierte que los resultados corresponden a este test concreto, de habla leída y tamaño reducido, y no demuestran eficacia clínica ni significación estadística.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB solo para pesos, más memoria de activaciones y decodificación; en fp16 en torno a 1,5-2 GB.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; para inferencia son suficientes GPUs de gama media.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM en fp16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090 con holgura).
- Opciones de despliegue: `transformers` con PyTorch (documentado en la model card), y en principio pipelines compatibles con Whisper como vLLM, TGI o llama.cpp/whisper.cpp, aunque no se documenta su uso con este checkpoint concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DOSPI-Whisper-Medium-Real | 763.857.920 | 30 s por segmento | es, gl | no disponible | Hugging Face, 0 descargas |
| openai/whisper-medium | 769 M aprox. | 30 s por segmento | multilingüe (99 idiomas) | MIT (modelo base) | Hugging Face, ampliamente usado |
| openai/whisper-small | 244 M aprox. | 30 s por segmento | multilingüe | MIT (modelo base) | Hugging Face, ampliamente usado |

La comparación directa de rendimiento solo está disponible frente a Whisper Medium base en el test del proyecto (ver sección de benchmarks). No se dispone de datos frente a otros fine-tunings médicos en castellano o gallego en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no validado para decisiones clínicas ni para uso diagnóstico.
- Riesgo de errores en términos médicos, números, negaciones y nombres de medicamentos, con impacto potencial grave en contextos sanitarios.
- El test de evaluación es reducido (150 grabaciones) y de habla leída; no representa todos los acentos, entornos acústicos ni situaciones clínicas reales.
- Sesgos conocidos: no documentados explícitamente, aunque la selección de Common Voice condiciona la distribución de hablantes y acentos.
- Limitación de idioma: solo castellano y gallego; el rendimiento en otras variedades o idiomas no está evaluado.
- Limitación de contexto: segmentos de audio de hasta 30 segundos, sin soporte documentado para audio más largo.
- Licencia no disponible: los permisos de redistribución de pesos y las condiciones de los datos de entrenamiento deben confirmarse antes de cualquier uso, incluido el comercial. La model card no concede licencia adicional.
- El postprocesamiento numérico usado en la evaluación no está incorporado al modelo; los usuarios deben aplicarlo por separado si lo necesitan.
- Cero descargas y cero likes en Hugging Face: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/yaracostas/DOSPI-Whisper-Medium-Real)
- [Código, metodología y métricas](https://github.com/yaracostas/piia2-26/tree/main/entregas/cu-13-sintese-voz/dataset_sintetico)
- [Corpus sintético DOSPI ES-GL](https://huggingface.co/datasets/yaracostas/DOSPI-Synthetic-Medical-Speech-ES-GL)
- [Modelo base openai/whisper-medium](https://huggingface.co/openai/whisper-medium)
