# noorfatima4428/qwen2.5-0.5b-urdu-en-sft-lora

## Resumen

Qwen2.5-0.5B Urdu-English SFT LoRA es un adaptador LoRA de ajuste supervisado (SFT) para el modelo base Qwen2.5-0.5B, desarrollado por noorfatima4428 en el marco de un proyecto de la asignatura CS 417 de NUST SEECS. El adaptador se aplica sobre un modelo previamente sometido a preentrenamiento continuo (CPT) en urdu, también distribuido como adaptador LoRA, y su objetivo es dotar a un modelo de 0,5 mil millones de parámetros de capacidad conversacional bilingüe urdu-inglés.

El modelo resuelve el problema de la escasa competencia en urdu de los modelos pequeños de propósito general: parte de Qwen2.5-0.5B, lo somete a CPT con 30 millones de tokens (75 % en urdu) y después a SFT con 39.106 ejemplos de chat bilingües. El resultado es un adaptador de 0,2 GB que reduce la perplejidad en urdu de 13,20 a 5,77 y eleva la puntuación de un juez automático de 2,24 a 3,64 sobre 5.

Es relevante ahora porque demuestra que es posible adaptar un modelo de menos de mil millones de parámetros a un idioma de bajos recursos con un presupuesto de cómputo muy reducido (2,6 h en 2 × T4 para CPT y 2,0 h para SFT) y porque publica una ablación rigurosa sobre la proporción óptima de datos en urdu. La licencia es exclusivamente de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptadores LoRA |
| Parámetros totales | 0,5 mil millones (modelo base); el adaptador LoRA es un subconjunto |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantización | No disponible (los pesos se distribuyen en safetensors; el ejemplo de uso emplea fp32 y bf16) |
| Idiomas soportados | Urdu (ur) e inglés (en) |
| Licencia | Research-use-only (other) |
| Formato de pesos | safetensors (adaptador PEFT + `token_rows.safetensors`) |
| Rango LoRA | r 64, alpha 128, dropout 0,05 |
| Módulos adaptados | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Tamaño del repositorio | 0,2 GB |
| Librería | peft |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer decoder-only de Qwen2.5-0.5B, sobre la que se aplican dos etapas de adaptación con LoRA. La primera es un preentrenamiento continuo (CPT) con predicción del siguiente token sobre 30,0 millones de tokens: 22,5 millones en urdu procedentes de un corpus propio de la Assignment 1 y 7,5 millones en inglés de replay extraídos de HuggingFaceFW/fineweb (75 % urdu). Se usó rango LoRA 64, alpha 128, dropout 0,05, longitud de secuencia 1024, 65.536 tokens por paso durante 457 pasos, tasa de aprendizaje 0,0002 con 3 % de warmup, semilla 1337 y precisión mixta fp16 sobre 2 × T4 (2,6 h). El adaptador se fusionó en el modelo base en bf16.

La segunda etapa es un ajuste supervisado (SFT) con LoRA sobre 39.106 ejemplos de chat bilingües (12,05 millones de tokens, 48 % urdu por tokens, 2.197 multiturno) en la plantilla ChatML de Qwen, con la pérdida calculada solo sobre los turnos del asistente. Se entrenaron 2 épocas con 64 conversaciones por paso (1224 pasos), tasa 0,0002, longitud máxima 1024 y semilla 1337 (2,0 h). Una innovación destacable es el entrenamiento explícito de las filas de embedding de los tokens `<|im_start|>` y `<|im_end|>`: en Qwen2.5-0.5B base esas filas no están entrenadas y, con la capa de salida atada, LoRA por sí solo no puede enseñar al modelo a terminar su turno. Los datos de SFT se descontaminaron contra las indicaciones de evaluación.

## Capacidades

- Generación de texto conversacional bilingüe urdu-inglés en plantilla ChatML.
- Respuesta a instrucciones y mantenimiento de conversaciones multiturno (2.197 ejemplos multiturno en el entrenamiento).
- Preguntas y respuestas, resumen y traducción (con calidad limitada, ver limitaciones).
- Generación en el idioma del prompt: el 100 % de las respuestas de prueba se emitieron en el idioma solicitado.
- Terminación correcta de turno gracias a las filas de embedding entrenadas de los tokens de control.
- No dispone de tool calling ni function calling documentados.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del multiturno conversacional.

## Casos de uso

- Chatbot de atención al cliente en urdu para organizaciones de Pakistán: el modelo mantiene conversaciones multiturno en urdu con contexto de 1024 tokens, suficiente para interacciones breves de soporte, y puede desplegarse en hardware muy modesto.
- Asistente de escritura bilingüe: redacción y reescritura de textos cortos en urdu e inglés, aprovechando la reducción de perplejidad en urdu (de 13,20 a 5,77) frente al modelo base.
- Resumen de documentos breves en urdu: el modelo obtiene un chrF++ de 30,6 frente a resúmenes de referencia, superior al 26,4 del modelo sin CPT, lo que lo hace útil para resúmenes de noticias o informes cortos.
- Prototipado e investigación académica: al ser un adaptador LoRA de 0,2 GB con licencia de investigación, sirve como banco de pruebas para estudiar adaptación de modelos pequeños a idiomas de bajos recursos.
- Traducción asistida urdu-inglés en entornos de investigación: con puntuaciones de juez de 2,83 (a urdu) y 3,67 (a inglés) sobre 5, es adecuado para borradores que un humano revisa después.
- Experimentación educativa: reproducible en 2 × T4 en menos de 5 horas de cómputo total, útil para cursos y proyectos de estudiantes que quieran replicar el pipeline CPT + SFT.
- Generación de datos sintéticos en urdu para aumentar corpus de entrenamiento de otros modelos, siempre dentro del ámbito de investigación que permite la licencia.

## Benchmarks y rendimiento

Perplejidad de test sobre texto reservado (urdu: split de test del corpus; inglés: FineWeb reservado), 1 millón de tokens cada uno, fp32. Juez: google/gemma-4-12B-it en 4 bits puntuando 72 prompts (36 urdu, 36 inglés) en precisión, fluidez y seguimiento de instrucciones, escala 1-5. Decodificación greedy, hasta 512 tokens nuevos.

| Modelo | PPL urdu | PPL inglés | Juez global | Juez urdu | Juez inglés | En idioma |
|---|---|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B (base) | 13,20 | 20,79 | 2,24 | 1,27 | 3,21 | 76 % |
| Qwen2.5-0.5B-Instruct | 14,18 | 22,15 | 2,65 | 1,40 | 3,93 | 90 % |
| Solo CPT | 5,13 | 20,78 | - | - | - | - |
| **Este modelo (CPT + SFT)** | 5,77 | 23,29 | 3,64 | 3,36 | 3,92 | 100 % |
| Solo SFT, sin CPT (ablación) | 8,37 | 23,56 | 3,54 | 3,10 | 4,01 | 100 % |

Ablación de la proporción de urdu en CPT (perplejidad tras CPT solo):

| Proporción urdu | PPL urdu | PPL inglés |
|---|---|---|
| 50 % | 5,42 (-58,9 %) | 20,50 (-1,4 %) |
| 75 % | 5,13 (-61,2 %) | 20,78 (-0,0 %) |
| 100 % | 4,93 (-62,7 %) | 23,63 (+13,7 %) |

El efecto del CPT antes del SFT, medido como diferencia pareada por prompt del juez, es de +0,26 en urdu (intervalo del 95 %: +0,05 a +0,49) y -0,08 en inglés (-0,24 a +0,06); la perplejidad en urdu es un 31 % menor. El chrF++ en resumen urdu es 30,6 frente a 26,4 sin CPT.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 para el modelo base de 0,5B, más el adaptador LoRA (0,2 GB); en bf16 o fp16, alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en 2 × T4.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), y previsiblemente llama.cpp u Ollama tras convertir a GGUF, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el adaptador requiere cargar Qwen2.5-0.5B, fusionar el adaptador CPT en bf16, inyectar las filas de embedding de `token_rows.safetensors` y después aplicar este adaptador SFT; sin las filas de embedding el modelo no termina sus turnos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL urdu | Juez urdu | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (CPT + SFT) | 0,5B | 1024 | 5,77 | 3,36 | Research-use-only | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 (nativo Qwen2.5) | 13,20 | 1,27 | Apache 2.0 (Qwen2.5) | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 (nativo Qwen2.5) | 14,18 | 1,40 | Apache 2.0 | Hugging Face |
| Solo SFT, sin CPT (ablación del autor) | 0,5B | 1024 | 8,37 | 3,10 | Research-use-only | Hugging Face |

La ventaja principal frente a Qwen2.5-0.5B-Instruct es la competencia en urdu (juez 3,36 frente a 1,40), a costa de una perplejidad en inglés algo mayor (23,29 frente a 22,15) y de una licencia mucho más restrictiva.

## Limitaciones y advertencias

- Modelo de 0,5B: afirma hechos falsos con frecuencia; el juez detectó alucinaciones en el 66 % de las respuestas de preguntas y respuestas y de resumen.
- Traducción débil: 2,83 sobre 5 hacia urdu y 3,67 hacia inglés (Qwen2.5-0.5B-Instruct: 1,03 y 3,03).
- Algunas respuestas en urdu se repiten; 1 de las 72 respuestas de prueba alcanzó el límite de 512 tokens.
- Sin ajuste de seguridad más allá de lo que contiene el propio corpus de instrucciones.
- Licencia research-use-only: no permite uso comercial.
- El corpus de CPT en urdu incluye texto que puede ser solo para investigación y no está publicado, lo que impide reproducir el entrenamiento completo.
- El juez automático es un modelo de 12B en 4 bits que lee urdu con menos fiabilidad que inglés, y sus puntuaciones no se validaron contra evaluaciones humanas.
- La longitud de contexto efectiva es de 1024 tokens, muy inferior a la ventana nativa de Qwen2.5.
- El adaptador no funciona de forma autónoma: requiere el modelo base, el adaptador CPT y las filas de embedding entrenadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-sft-lora
- Modelo fusionado para uso sin peft: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-chat
- Adaptador CPT previo: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-cpt-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo base instructivo: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de replay en inglés: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Juez de evaluación: https://huggingface.co/google/gemma-4-12B-it
