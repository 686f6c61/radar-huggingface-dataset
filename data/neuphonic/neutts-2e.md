# neuphonic/neutts-2e

## Resumen

NeuTTS-2E es un modelo de síntesis de voz (text-to-speech) desarrollado por Neuphonic, especializado en habla expresiva con control de emociones. Está construido sobre la arquitectura Qwen3 y se distribuye en formato safetensors con un total de 236 millones de parámetros, lo que lo sitúa en la gama de modelos TTS ligeros aptos para inferencia en hardware modesto. Su propuesta diferencial es la generación de voz emocionalmente expresiva, con etiquetas de emoción que permiten modular el tono afectivo de la locución.

El modelo está orientado a un único idioma, inglés, y se publica bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales. El repositorio ocupa aproximadamente 0,5 GB y el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. Con más de 1.100 descargas y 52 likes en el Hub, es un modelo relativamente reciente y en fase de adopción temprana.

Su relevancia actual radica en la creciente demanda de voces sintéticas naturales y controlables para asistentes, audiolibros, videojuegos y agentes conversacionales, donde la expresividad emocional marca la diferencia frente a los TTS planos tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (transformer); detalles internos del pipeline TTS no disponibles |
| Parametros totales | 236.039.680 (~236 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura basada en Qwen3, según los metadatos del repositorio. En el contexto de un sistema TTS, esto sugiere que el backbone transformer de Qwen3 actúa como componente generador de tokens acústicos o de representaciones intermedias, aunque la model card no detalla el pipeline completo (codec de audio, vocoder, tokenizador fonético, etc.). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable es el soporte explícito de emociones ("emotion", "emotions", "expressive-tts", "emotional-tts" en los tags), lo que indica que el modelo acepta etiquetas o condicionamiento emocional para controlar la prosodia y el afecto de la voz generada. No se han publicado detalles técnicos sobre cómo se implementa dicho condicionamiento.

## Capacidades

- Síntesis de voz a partir de texto en inglés (pipeline text-to-speech).
- Generación de habla expresiva con control de emociones mediante etiquetas de emoción.
- Voz emocionalmente modulable, orientada a locuciones con carga afectiva (alegría, tristeza, enfado, etc., según la nomenclatura de etiquetas del modelo).
- No se documenta soporte de clonación de voz, tool calling, agentes ni capacidades multimodales en la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Audiolibros y narración expresiva: el modelo puede generar capítulos narrados con matices emocionales según el contenido de cada escena, aprovechando su control de emociones para diferenciar diálogos y narración.
- Asistentes de voz para atención al cliente: permite locuciones con tono empático o neutro según el contexto de la conversación, mejorando la percepción de naturalidad frente a TTS planos.
- Videojuegos y doblaje procedural: generación dinámica de líneas de diálogo de personajes con emociones variables sin necesidad de grabar cada variante.
- Contenido para redes y marketing: producción rápida de locuciones publicitarias con distintos registros emocionales para pruebas A/B.
- Accesibilidad y lectura de pantalla: síntesis de voz para aplicaciones de lectura asistida con entonación más natural y adaptable al estado emocional del texto.
- Prototipado de agentes conversacionales: integración en pipelines de voz (ASR + LLM + TTS) donde se requiere una capa de síntesis ligera (236 M de parámetros) desplegable en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 236 M de parámetros, en fp16 el peso ocupa aproximadamente 0,5 GB; en cuantizaciones de 8 bits o 4 bits el consumo sería aún menor (estimación orientativa, no confirmada por la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) debería ser suficiente; también GPU de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: no disponible en la información proporcionada; al usar safetensors y arquitectura Qwen3, es plausible su integración en frameworks estándar, pero no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NeuTTS-2E | ~236 M | No disponible | Ingles | Apache 2.0 | TTS expresivo con control de emociones |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede complicar pipelines automatizados.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al ser un modelo reciente y con pocas descargas, la evidencia pública es limitada.
- Riesgo de alucinación o artefactos acústicos no evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated.
- No se detallan requisitos de hardware, latencia ni compatibilidad con frameworks de despliegue, lo que exige validación propia antes de llevarlo a producción.
- El control emocional depende de etiquetas cuyo conjunto exacto y comportamiento no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/neuphonic/neutts-2e
