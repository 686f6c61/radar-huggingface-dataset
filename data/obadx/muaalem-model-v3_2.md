# obadx/muaalem-model-v3_2

## Resumen

Muaalem model v3_2 es un modelo de reconocimiento automatico del habla (ASR) especializado en arabe coranico, desarrollado por el usuario obadx y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo preentrenado facebook/w2v-bert-2.0, un transformer de tipo wav2vec-BERT orientado a tareas de audio. El modelo resuelve un problema muy concreto: la deteccion y correccion automatica de errores de pronunciacion (tajwid) en el recitado del Coran por parte de estudiantes.

El modelo tiene 605.754.251 parametros (aproximadamente 606 millones) y se distribuye en formato safetensors con un tamano de repositorio de 2,4 GB. Su pipeline declarado es automatic-speech-recognition y esta disenado exclusivamente para el idioma arabe. La relevancia actual radica en que aplica aprendizaje profundo a una tarea tradicionalmente reservada a la transmision oral (mushafahah), ofreciendo una herramienta de asistencia para el aprendizaje del Coran.

El modelo se presenta en el articulo "Automatic Pronunciation Error Detection and Correction of the Holy Quran's Learners Using Deep Learning" (arXiv:2509.00094) y se distribuye bajo la licencia Quran Muaalem License (QML) v1.0, una variante de Apache 2.0 con condiciones adicionales de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec-BERT (transformer sobre representaciones de audio), fine-tune de facebook/w2v-bert-2.0 |
| Parametros totales | 605.754.251 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | QML-1.0 (Quran Muaalem License v1.0, Apache 2.0 con condiciones adicionales) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,4 GB |
| Pipeline | automatic-speech-recognition |
| Metrica declarada | CER (character error rate) |
| Dataset de entrenamiento | obadx/muaalem-annotated-v3 |

## Arquitectura y entrenamiento

El modelo se basa en facebook/w2v-bert-2.0, una arquitectura que combina el preentrenamiento auto-supervisado de wav2vec 2.0 con el diseno de codificador de BERT aplicado a caracteristicas acusticas. Sobre esta base, obadx realiza un ajuste fino para la tarea especifica de reconocimiento y evaluacion de recitacion coranica. La etiqueta del repositorio "multi_level_ctc" sugiere el uso de CTC (Connectionist Temporal Classification) a multiples niveles para la alineacion y clasificacion de fonemas o niveles de recitacion.

El entrenamiento se realizo sobre el dataset obadx/muaalem-annotated-v3, anotado especificamente para esta tarea. La model card no proporciona detalles sobre el numero de tokens, la composicion exacta del dataset, el regimen de entrenamiento (precision fp16/bf16, hiperparametros) ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Toda esta informacion figura como "More Information Needed" en la model card.

## Capacidades

- Reconocimiento automatico del habla en arabe coranico (recitacion del Coran).
- Deteccion automatica de errores de pronunciacion en el recitado de estudiantes.
- Correccion de errores de pronunciacion (tajwid) segun el articulo asociado.
- Clasificacion multi-nivel mediante CTC (etiqueta multi_level_ctc).
- Evaluacion mediante CER (character error rate) como metrica principal.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue: unicamente arabe.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Aplicacion de aprendizaje del Coran para estudiantes: el modelo recibe una grabacion de audio del recitado y detecta desviaciones de pronunciacion, permitiendo al estudiante corregir errores de tajwid sin depender exclusivamente de un profesor presencial.
- Plataforma de evaluacion automatica de recitacion: integrada en un servicio web, permite puntuar la calidad del recitado y generar informes de errores por fonema o nivel de recitacion.
- Herramienta de apoyo para profesores de Coran: el modelo preanaliza las grabaciones de los alumnos y senala los pasajes problematicos, reduciendo el tiempo de revision manual.
- Investigacion en procesamiento de habla arabe: sirve como modelo de referencia para experimentos de ASR especializado y deteccion de errores de pronunciacion en dominios religiosos.
- Aplicaciones moviles de memorizacion (hifz): el modelo puede validar fragmentos recitados y confirmar la correccion antes de avanzar en la memorizacion.
- Sistemas de transcripcion de recitaciones coranicas: genera transcripciones alineadas con el texto coranico para archivo, busqueda o subtitulado de grabaciones.
- Evaluacion de calidad en produccion de audio religioso: verificacion automatica de recitaciones grabadas para publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica la metrica CER como metrica de evaluacion, pero la seccion de resultados figura como "More Information Needed".

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,4 GB solo para pesos, mas memoria de activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: aproximadamente 1,2-1,5 GB para pesos, con overhead adicional segun la longitud del audio de entrada.
- Cabe en GPUs de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060).
- GPU recomendadas para produccion: NVIDIA T4, L4, A10G, A100 o H100 para procesamiento por lotes de alta concurrencia.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatible (etiqueta endpoints_compatible en Hugging Face); no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obadx/muaalem-model-v3_2 | 605,7 M | no disponible | arabe | QML-1.0 | Hugging Face |
| facebook/w2v-bert-2.0 | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| Whisper (variantes) | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a aspectos estructurales; muaalem-model-v3_2 es un fine-tune especializado de w2v-bert-2.0, por lo que su ambito es mas estrecho (arabe coranico) frente a modelos ASR multilingues de proposito general.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en arabe coranico; su rendimiento fuera de ese dominio no esta documentado y probablemente sea deficiente.
- La model card incluye un aviso de IA explicito: el modelo puede cometer errores y es solo una ayuda, no un sustituto de un profesor autorizado, ya que el Coran se transmite oralmente (mushafahah).
- Riesgo de alucinacion o de falsos positivos/negativos en la deteccion de errores de pronunciacion; no se documentan tasas de error en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.
- Restricciones de licencia: QML-1.0 exige aviso de IA para usuarios finales, uso conforme a la sharia, prohibicion de anuncios y rastreo, y una via de acceso gratuito cuando corresponda. Las condiciones adicionales no pueden eliminarse.
- El uso comercial esta permitido bajo las condiciones de QML-1.0, pero requiere revision legal previa para garantizar el cumplimiento.
- La model card esta mayoritariamente sin completar (secciones "More Information Needed"), lo que limita la evaluacion de riesgos y la reproducibilidad del entrenamiento.
- No se documentan limitaciones de contexto ni de longitud de audio soportada.

## Enlaces

- Hugging Face: https://huggingface.co/obadx/muaalem-model-v3_2
- Articulo (paper): https://huggingface.co/papers/2509.00094
- arXiv del articulo: https://arxiv.org/abs/2509.00094
- Dataset de entrenamiento: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Licencia (LICENSE en el repositorio): https://huggingface.co/obadx/muaalem-model-v3_2/blob/main/LICENSE
- Aviso de atribucion (NOTICE en el repositorio): https://huggingface.co/obadx/muaalem-model-v3_2/blob/main/NOTICE
- Referencia metodologica citada (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
