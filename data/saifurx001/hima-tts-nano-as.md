# saifurx001/hima-tts-nano-as

## Resumen

hima-tts-nano-as es un modelo experimental de síntesis de voz (text-to-speech) para asamés, desarrollado por el usuario saifurx001. Se trata de un ajuste fino mediante LoRA sobre el modelo hindi Prahaladha/hima-tts-nano-hi, entrenado con el corpus IndicTTS_Assamese del IIT Madras. El modelo ofrece dos voces (femenina y masculina) y genera audio a 24 kHz. Con 61,8 millones de parámetros totales y un repositorio de 0,3 GB, está pensado como una prueba de concepto más que como un sistema listo para producción.

La relevancia de este modelo radica en su carácter pionero: el asamés es un idioma con muy pocos recursos en el ámbito del TTS open source, y este trabajo demuestra que es posible adaptar un modelo base entrenado en hindi y telugu a un nuevo idioma con un presupuesto de entrenamiento reducido (3.000 pasos en una GPU de Apple). No obstante, el propio autor advierte que la pronunciación y la inteligibilidad no se han medido por falta de un sistema ASR en asamés, y que el tokenizador del modelo base carece de piezas para este idioma, lo que degrada la calidad esperada.

El modelo se distribuye con licencia "other" (ver sección de licencia) y depende tanto de la licencia del modelo base como de la del corpus Indic TTS. Es, por tanto, una ficha orientada a investigadores que quieran evaluar la viabilidad de adaptaciones lingüísticas de bajo coste, no a desarrolladores que busquen un TTS comercial listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en el modelo base hima-tts-nano-hi (arquitectura no detallada en la informacion disponible); ajuste fino LoRA de rango 32 mas cabecera flow |
| Parametros totales | 61.854.849 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Asamés (as) |
| Licencia | Other (see-license-section); sujeto a la licencia del modelo base y a la Licencia de Uso de Indic TTS |
| Formato de pesos | safetensors |
| Parametros entrenables (LoRA) | Aproximadamente 5 millones |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces | 2 (Female, Male) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del TTS hindi Prahaladha/hima-tts-nano-hi mediante LoRA de rango 32 más la cabecera flow, con aproximadamente 5 millones de parámetros entrenados sobre un total de 61,8 millones. El entrenamiento se realizó en fp32 durante 3.000 pasos en una GPU de Apple, utilizando la herramienta hima-finetune del autor del modelo base. No se documenta en la información disponible la arquitectura interna del modelo base (transformer, difusión, flow matching u otra), por lo que este dato debe consultarse en la ficha del modelo original.

Los datos de entrenamiento provienen del corpus SPRINGLab/IndicTTS_Assamese (base de datos Indic TTS del IIT Madras): 16.358 clips, aproximadamente 25,6 horas, con un hablante femenino y uno masculino. El reparto por voz fue de 15.050 clips de entrenamiento, 490 de validación y 818 de test, y el autor afirma que los clips de test nunca se usaron en el entrenamiento. No se menciona el uso de RLHF ni DPO; el ajuste se limita al entrenamiento supervisado sobre el corpus.

La innovación técnica principal es la adaptación cross-lingüe de un TTS hindi/telugu al asamés con un coste computacional muy bajo. Sin embargo, el propio autor señala una limitación estructural: el tokenizador del modelo base no contiene piezas para asamés, por lo que el texto se procesa como bytes en bruto (aproximadamente 3 veces más tokens), lo que previsiblemente degrada la pronunciación frente a las voces hindi y telugu del modelo original.

## Capacidades

- Síntesis de voz en asamés a partir de texto, con salida de audio a 24 kHz.
- Dos voces seleccionables: Female y Male.
- Estilo de habla de lectura de estudio (read speech), adecuado para frases y párrafos escritos.
- Generación de audio mediante la API del paquete hima_tts incluido en el repositorio (clase TTS, método say).
- No se documenta soporte de tool calling ni function calling (no aplica a un modelo TTS).
- No se documenta soporte de agentes ni razonamiento multi-paso (no aplica).
- No se documenta capacidad multilingüe: el modelo está etiquetado únicamente para asamés.
- No se documentan capacidades de clonación de voz, control de prosodia, emoción ni audio de entrada.

## Casos de uso

- Evaluación de adaptación cross-lingüe: investigadores que estudien cómo se comporta un TTS entrenado en hindi/telugu al transferirse a asamés con LoRA de bajo rango pueden usar este modelo como caso de estudio reproducible (3.000 pasos, GPU de Apple, corpus público).
- Generación de audiolibros experimentales en asamés: el modelo puede leer texto escrito con las dos voces disponibles, aunque la calidad de pronunciación debe validarse auditivamente antes de cualquier uso real.
- Pruebas de accesibilidad para contenido asamés: prototipos de lectura de pantalla o de artículos web en asamés, siempre con revisión humana de la inteligibilidad.
- Investigación sobre tokenizadores multilingües: el caso ilustra el impacto de un tokenizador sin piezas para el idioma destino (procesamiento por bytes, ~3x más tokens), útil para diseñar futuros TTS multilingües.
- Generación de material de evaluación: los 818 clips de test reservados y las 40 frases sintetizadas por voz permiten construir conjuntos de evaluación para TTS en asamés mientras no exista un ASR en este idioma.
- Docencia y divulgación: ejemplo práctico de fine-tuning LoRA de un modelo TTS con presupuesto reducido, útil en cursos de procesamiento de habla o de IA open source.
- Prototipado de asistentes de voz en asamés: integrable en demos de conversación por voz siempre que se acepte la limitación de pronunciación y se advierta al usuario final.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 818 clips de test reservados (40 frases sintetizadas por voz):

| Metrica | Female | Male | Referencia |
|---|---|---|---|
| Similitud de hablante | 0,58 | 0,55 | No disponible |
| Duracion vs audio real | 1,03x | 1,03x | 1,00x ideal |
| Tomas marcadas (flagged) | 2% | 0% | 0% ideal |
| Test loss | −0,24 (global) | −0,24 (global) | 0,43 en el modelo base antes del entrenamiento |

El autor indica explícitamente que la pronunciación y la inteligibilidad no se midieron por la ausencia de un sistema ASR en asamés. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 61,8 millones de parámetros en fp32, el peso de los parámetros ronda los 250 MB, por lo que la huella de memoria es modesta, pero no se documenta el consumo total del pipeline.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una GPU de Apple, lo que sugiere que la inferencia es viable en hardware de consumo, aunque no se especifica.
- ¿Cabe en GPU de consumo? Muy probablemente sí por tamaño de parámetros, pero no hay confirmación oficial en la información disponible.
- Opciones de despliegue: el repositorio incluye el paquete hima_tts (clase TTS), que debe añadirse a sys.path; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hima-tts-nano-as | 61,8 M | Asamés | 2 | Other (see-license-section) | Hugging Face, 12 descargas |
| Prahaladha/hima-tts-nano-hi (modelo base) | No disponible | Hindi (y telugu, según el autor) | No disponible | Other | Hugging Face |
| Otros TTS open source para lenguas de la India | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos con otros TTS para asamés ni de alternativas equivalentes con las que contrastar parámetros, contexto o rendimiento. La comparación más directa es con el modelo base hindi, del que este modelo hereda arquitectura y licencia.

## Limitaciones y advertencias

- Pronunciación e inteligibilidad no medidas: el autor no pudo evaluarlas por falta de ASR en asamés; recomienda escuchar las muestras de samples/ antes de confiar en el modelo.
- Tokenizador inadecuado: el modelo base no tiene piezas para asamés, por lo que el texto se procesa como bytes (~3x más tokens), lo que previsiblemente empeora la pronunciación frente a las voces hindi y telugu.
- Solo dos voces y estilo de lectura de estudio: no hay variedad de estilos, emociones ni hablantes.
- Modelo experimental: el propio autor lo califica como tal; no está validado para producción.
- Licencia restrictiva y en cascada: la licencia "other" remite a la sección de licencia; además deben respetarse la licencia del modelo base y la Licencia de Uso de Indic TTS del IIT Madras, y citar el proyecto Indic TTS original.
- Riesgo de alucinación en TTS: no aplica en el sentido de texto inventado, pero sí existe riesgo de pronunciaciones incorrectas o ininteligibles no detectadas por las métricas publicadas.
- Idiomas: únicamente asamés; no se documenta soporte de otros idiomas ni de mezcla de idiomas.
- Datos de rendimiento limitados: las métricas publicadas (similitud de hablante, duración, tomas marcadas, test loss) no cubren calidad perceptual ni inteligibilidad.
- Advertencia de uso comercial: al depender de la licencia del modelo base y del corpus Indic TTS, el uso comercial requiere revisar ambas licencias antes de su explotación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saifurx001/hima-tts-nano-as
- Modelo base: https://huggingface.co/Prahaladha/hima-tts-nano-hi
- Dataset de entrenamiento: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Assamese
- Herramienta de fine-tuning: https://github.com/Prahaladha-Reddy/hima-finetune
- Licencia de uso de Indic TTS: https://www.iitm.ac.in/donlab/indictts/downloads/license.pdf
