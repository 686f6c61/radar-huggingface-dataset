# shakeel143/qwen3-1.7b-sindhi-transliteration

## Resumen

Qwen Sindhi es un ajuste fino mediante QLoRA de Qwen3-1.7B, desarrollado por Shakeel Ahmed y Tooba Ali para el Qwen Local Hackathon 2026. Su tarea principal es la transliteración de roman sindhi (sindhi escrito con caracteres latinos) a sindhi persoárabe (escritura estándar). El modelo resuelve un problema práctico: el roman sindhi carece de una ortografía estandarizada, por lo que una misma palabra puede escribirse de múltiples formas, lo que dificulta su conversión automática a la escritura persoárabe.

El modelo parte de la arquitectura transformer de Qwen3-1.7B, con 1.720.574.976 parámetros, y se distribuye en formato safetensors y GGUF (Q4_K_M, 1,11 GB). Está pensado para inferencia local y offline en hardware de consumo, sin depender de APIs en la nube. La licencia es Apache 2.0 y los idiomas declarados son sindhi e inglés.

La relevancia actual radica en que demuestra que un modelo pequeño de 1,7 mil millones de parámetros, entrenado con 2.000 muestras durante 2 épocas en una única Tesla T4, puede reducir drásticamente los errores de transliteración respecto al modelo base: el CER pasa del 168,77 % al 4,90 % y el WER del 223,11 % al 14,32 %. Es un prototipo de investigación orientado a la preservación y digitalización del sindhi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 384 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos safetensors en precisión original |
| Idiomas soportados | sindhi (sd), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3-1.7B, ajustado con QLoRA (LoRA de rango 32 y alpha 64, con un 1,99 % de parámetros entrenables) usando Unsloth y TRL con SFTTrainer. El entrenamiento se realizó durante 2 épocas sobre 2.000 muestras, con 100 muestras de validación y 100 de evaluación, batch efectivo de 16, learning rate de 2e-4 con scheduler coseno y longitud máxima de secuencia de 384 tokens. Se ejecutó en una única Kaggle Tesla T4 con un pico de VRAM de 4,69 GiB y un tiempo de entrenamiento de 585,96 segundos.

El dataset utilizado es `fahadqazi/sindhi-parallel-scripts`, que proporciona pares paralelos de roman sindhi y sindhi persoárabe. La pérdida de validación descendió de 0,1966 en la época 1 a 0,1622 en la época 2. No se documenta el uso de RLHF ni DPO; el ajuste es supervisado sobre pares de transliteración. La innovación principal es el propio enfoque: adaptar un modelo pequeño multilingüe a una tarea de transliteración con variaciones ortográficas no estandarizadas mediante un conjunto de datos reducido y hardware de gama media.

## Capacidades

- Transliteración de roman sindhi a sindhi persoárabe, incluyendo variaciones ortográficas no estandarizadas del roman sindhi.
- Generación de texto conversacional en sindhi e inglés, heredada del modelo base Qwen3-1.7B.
- Manejo de entradas con palabras de préstamo inglesas, aunque de forma inconsistente.
- Inferencia local y offline mediante GGUF y Ollama, sin envío de datos a APIs externas.
- Compatibilidad con plantilla de chat en configuración non-thinking (sin etiquetas think).
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Digitalización de contenido en roman sindhi: convertir publicaciones de redes sociales, mensajes y textos informales escritos en caracteres latinos a la escritura persoárabe estándar, aprovechando la tolerancia del modelo a variaciones ortográficas.
- Normalización de corpus lingüísticos: procesar grandes volúmenes de texto roman sindhi para construir corpus en escritura persoárabe destinados a investigación lingüística o entrenamiento de otros modelos.
- Aplicaciones de mensajería locales: integrar el modelo en un cliente de chat que traduzca automáticamente los mensajes del usuario de roman sindhi a persoárabe, ejecutándose en el dispositivo sin conexión.
- Herramientas educativas: asistir a hablantes de sindhi en el aprendizaje de la escritura persoárabe mostrando la conversión de sus textos romanos, con la ventaja de funcionar en equipos de 8 GB de RAM.
- Preservación del patrimonio lingüístico: convertir archivos y documentos históricos escritos en roman sindhi a la escritura estándar para su archivo y difusión.
- Procesamiento por lotes en entornos con recursos limitados: desplegar el modelo con llama.cpp u Ollama en servidores modestos o portátiles para tareas de transliteración por lotes, dado su tamaño de 1,11 GB en Q4_K_M.
- Prototipado rápido en investigación: servir como base para experimentos de ajuste fino en otras lenguas de bajos recursos con ortografías no estandarizadas.

## Benchmarks y rendimiento

Evaluación sobre 100 frases no vistas del conjunto de test, estratificadas por longitud, con decodificación greedy y la librería `jiwer`:

| Metrica | Qwen3-1.7B base | Qwen Sindhi ajustado |
|---|---:|---:|
| Character Error Rate (CER) | 168,77 % | 4,90 % |
| Word Error Rate (WER) | 223,11 % | 14,32 % |
| Sentence Exact Match | 0/100 | 16/100 |

Nota: el CER y el WER pueden superar el 100 % cuando las predicciones contienen inserciones sustanciales; son tasas de error, no porcentajes de acierto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento de inferencia reportado: 12,81 tokens/segundo en configuración solo CPU (Windows, Intel Core i5, 8 GB de RAM, sin GPU) con el GGUF Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento QLoRA requirió un pico de 4,69 GiB en una Tesla T4.
- GPU recomendadas: no se documentan; el modelo está optimizado para CPU y hardware de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en cuantización Q4_K_M, aunque no se aportan cifras concretas.
- RAM recomendada: aproximadamente 8 GB según la model card.
- Opciones de despliegue: Ollama (`ollama run hf.co/shakeel143/qwen3-1.7b-sindhi-transliteration:Q4_K_M`), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: 12,81 tokens/segundo en CPU (Intel Core i5, 8 GB de RAM, sin GPU); el rendimiento depende del hardware, la longitud de contexto y la configuración del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Sindhi (este modelo) | 1,72 B | no disponible (entrenamiento a 384 tokens) | Transliteración roman sindhi → persoárabe | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3-1.7B (base) | 1,72 B | no disponible | Generación de texto multilingüe | Apache 2.0 | Hugging Face |
| Alternativas específicas de transliteración sindhi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables especializados en transliteración de sindhi. Frente al modelo base, la mejora medida es de 163,87 puntos porcentuales en CER y 208,79 puntos en WER, con 16 coincidencias exactas de 100 frente a 0 del base.

## Limitaciones y advertencias

- Prototipo de investigación experimental; no está validado para producción crítica.
- Confusión entre caracteres sindhi similares, como ڊ y ڏ.
- Dificultad ocasional para distinguir ر y ڙ.
- Manejo inconsistente de palabras de préstamo inglesas poco frecuentes.
- Sensibilidad a variaciones ortográficas no estándar del roman sindhi.
- Cobertura de evaluación limitada: solo 100 frases de test y una única configuración de decodificación (greedy).
- Longitud máxima de secuencia de entrenamiento de 384 tokens, lo que limita entradas largas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en palabras poco representadas en el dataset.
- Sesgos no documentados en la información disponible; el dataset de origen puede introducir sesgos dialectales o de registro.
- Licencia Apache 2.0: permite uso comercial, pero al ser un prototipo conviene validar la calidad antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shakeel143/qwen3-1.7b-sindhi-transliteration
- Dataset: https://huggingface.co/datasets/fahadqazi/sindhi-parallel-scripts
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- GitHub de Shakeel Ahmed: https://github.com/shakeel143
- GitHub de Tooba Ali: https://github.com/ToobaAli12
- Demo en LinkedIn: https://lnkd.in/p/dTdm_sYM
