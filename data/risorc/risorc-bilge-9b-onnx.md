# risorc/risorc-Bilge-9B-ONNX

## Resumen

risorc-Bilge-9B-ONNX es una exportación y cuantización no oficial del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (Turquía). El repositorio, publicado por el usuario risorc, convierte los pesos originales a formato ONNX con cuantización de 4 bits (int4) para su ejecución en CPU mediante ONNX Runtime GenAI. No se ha realizado ningún entrenamiento ni ajuste fino adicional: únicamente conversión de formato y cuantización.

El modelo original es un transformer de 9.000 millones de parámetros con soporte para turco (tr) e inglés (en). Al tratarse de un modelo base sin plantilla de chat, su función principal es la continuación de texto y el aprendizaje en contexto mediante few-shot. La cuantización int4 reduce el tamaño del repositorio a 7,7 GB, lo que permite ejecutar el modelo en CPU con aproximadamente 9-10 GB de RAM, sin necesidad de GPU.

Su relevancia radica en que facilita el despliegue de un modelo de 9B en entornos sin acelerador gráfico, usando el ecosistema ONNX Runtime GenAI, y en que ofrece una alternativa cuantizada para evaluación en turco, un idioma con menos recursos que el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base, sin plantilla de chat) |
| Parametros totales | 9B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (pesos de 4 bits, ejecución en CPU) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (Apache-2.0 con términos adicionales) |
| Formato de pesos | ONNX (variante cpu-int4, 7,67 GB) |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer de 9.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM. No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. El modelo es de tipo base, lo que significa que no ha sido ajustado para seguir instrucciones ni para mantener conversaciones: su comportamiento esperado es la continuación de texto.

La versión aquí descrita es una conversión a ONNX generada con la herramienta `onnxruntime_genai.models.builder` con los parámetros `-p int4 -e cpu`. Se trata de una cuantización de pesos a 4 bits sin entrenamiento posterior. El formato de tokens utiliza `<|im_start|>` como token de inicio (BOS, id 0) y `<|im_end|>` como token de fin de texto (id 1).

## Capacidades

- Generación de texto por continuación (modelo base, no instruct).
- Razonamiento matemático básico, medido con GSM8K en turco (53,00 en el subconjunto de 100 problemas con la versión int4).
- Soporte de few-shot learning mediante ejemplos en el prompt.
- Capacidades multilingües limitadas a turco e inglés.
- No dispone de plantilla de chat ni de modo de razonamiento explícito.
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente.
- No se ha documentado soporte de visión ni audio.

## Casos de uso

- Continuación de texto en turco: el modelo puede generar texto coherente a partir de un prefijo en turco, útil para tareas de autocompletado o generación de contenido donde no se requiera un asistente conversacional.
- Evaluación de modelos en CPU: al ejecutarse con ONNX Runtime GenAI en CPU con 9-10 GB de RAM, sirve para probar y comparar el rendimiento de un modelo de 9B en entornos sin GPU.
- Preguntas y respuestas mediante few-shot: aunque no tiene plantilla de chat, se pueden incluir varios ejemplos de pregunta-respuesta en el prompt para obtener respuestas estructuradas.
- Generación de código y números con parámetros ajustados: según las notas del autor, para números y código debe usarse sin repetition penalty, lo que permite tareas de generación de código o cálculos simples.
- Investigación sobre cuantización: el repositorio incluye scripts y datos de benchmarks de cuantización, útil para estudiar el impacto de int4 en el rendimiento de modelos de 9B.
- Despliegue en entornos con recursos limitados: con 7,67 GB de pesos y 9-10 GB de RAM, es adecuado para servidores sin GPU o para prototipos en máquinas de desarrollo.

## Benchmarks y rendimiento

| Variante | Tamaño (GB) | Gen tok/s (EPYC 7C13, máquina cargada: cota inferior) | GSM8K-TR, primeros 100 problemas |
|---|---:|---:|---:|
| ONNX-int4-cpu | 7,67 | 14,44 | 53,00 (n=100) |

El modelo en BF16 sobre el conjunto completo de 1.319 problemas obtiene 57,54. El subconjunto de 100 problemas es una prueba preliminar, no una comparación precisa. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para la variante cpu-int4; requiere aproximadamente 9-10 GB de RAM.
- GPU recomendadas: no disponible (la variante publicada está orientada a CPU).
- Cabe en GPU de consumo: no disponible para esta variante; el modelo base de 9B en BF16 requeriría aproximadamente 18 GB de VRAM, por lo que cabría en GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: ONNX Runtime GenAI (variante cpu-int4), con el ejemplo de código proporcionado en la model card.
- Latencia y throughput: 14,44 tokens/s en un EPYC 7C13 con la máquina cargada (cota inferior).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| risorc-Bilge-9B-ONNX | 9B | No disponible | GSM8K-TR 53,00 (n=100) | bilge-community-1.0 | Hugging Face (ONNX int4) |
| BILGEM-AI/Bilge-9B-base | 9B | No disponible | GSM8K-TR 57,54 (completo) | bilge-community-1.0 | Hugging Face (original) |
| Alternativas de 9B en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no mantiene conversaciones ni sigue instrucciones de forma nativa; requiere few-shot para tareas de pregunta-respuesta.
- La cuantización int4 degrada el rendimiento respecto al modelo en BF16 (53,00 frente a 57,54 en GSM8K-TR, aunque la comparación no es directa por el tamaño de la muestra).
- El uso de repetition_penalty de 1,1 hace colapsar la puntuación de GSM8K-TR de 57,5 a menos de 1, según las notas del autor.
- Es una cuantización no oficial de la comunidad: no está creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- La licencia bilge-community-1.0 incluye términos de uso aceptable adicionales a Apache-2.0; deben revisarse antes de uso comercial.
- El contexto máximo no está documentado, lo que limita la planificación de tareas de contexto largo.
- Solo soporta turco e inglés; no hay datos sobre otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-ONNX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Colección de cuantizaciones de risorc: https://huggingface.co/risorc
- Datos y scripts de benchmarks: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Sitio del cuantizador: https://risorc.com
