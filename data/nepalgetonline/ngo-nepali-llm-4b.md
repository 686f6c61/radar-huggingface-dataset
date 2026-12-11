# nepalgetonline/ngo-nepali-llm-4b

## Resumen

ngo-nepali-llm-4b es un ajuste fino (LoRA) del modelo google/gemma-4-E4B-it desarrollado por Nepal Get Online, orientado a tareas de negocio en nepalí. No es un chatbot generalista: es un especialista acotado a cuatro trabajos concretos que las empresas nepalíes realizan a diario, como la transliteración de nepalí romanizado a devanagari, la conversión de registro casual a un nepalí comercial respetuoso (registro तपाईं), la traducción con glosario fijado entre inglés y nepalí, y la redacción de mensajes cortos de tienda y WhatsApp. El modelo se distribuye con licencia Apache-2.0 y soporta nepalí (tanto en devanagari como romanizado) e inglés.

El checkpoint contiene 7.996.156.490 parámetros según los pesos en safetensors (la model card cita 7.518M en el checkpoint base). Se entrenó mediante LoRA en bf16 con r=16 y α=32 sobre todas las capas de lenguaje, con 40,485 millones de parámetros entrenables (0,539 % del total). El modelo se distribuye en tres formatos: safetensors para Transformers, GGUF para llama.cpp y MLX para Apple Silicon.

Su relevancia radica en que aborda un problema práctico y poco cubierto: los modelos base tienden a confundir marcas locales de pago (por ejemplo, convertir Fonepay en PhonePe) y a perder el registro honorífico en nepalí. Este ajuste alcanza un 97,65 % de precisión en honoríficos y un 79,82 % de cumplimiento de glosario en su propio benchmark de 250 filas, frente al 55,05 % de Himalaya AI y el 64,22 % del modelo base sin ajustar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, ajuste LoRA) |
| Parámetros totales | 7.996.156.490 (safetensors); 7.518M en el checkpoint base según model card |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16, GGUF Q4_K_M, GGUF Q8_0, MLX 4-bit, MLX 8-bit |
| Idiomas soportados | nepalí (devanagari y romanizado), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX, adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer de la familia Gemma 4, y se ajusta mediante LoRA en bf16 con r=16, α=32, aplicado a todas las capas de lenguaje. El entrenamiento se realizó con mlx-lm 0.31.2 sobre una Apple M5 Max con 128 GB, con 2 épocas, 2.320 iteraciones, batch efectivo de 16, LR coseno de 5e-5 a 1e-6 y enmascaramiento de tokens del prompt. La pérdida de validación bajó de 2,312 a 0,480 (mejor valor 0,472 en la iteración 1160).

El conjunto de datos consta de 9.662 filas (9.281 de entrenamiento y 381 de validación): 4.865 filas propias de Nepal Get Online, 3.997 de CohereLabs/aya_dataset (Apache-2.0) y 800 de Saugatkafley/Nepali-Roman-Transliteration (MIT). Se excluyeron FLORES, IndicAlign y filas de benchmark, y se verificó que no hubiera solapamiento entre entrenamiento y las 250 filas del benchmark. La innovación principal es la curación del dataset: en la versión v3 se unieron las terminaciones verbales honoríficas en los objetivos y se añadieron 200 mensajes de tienda propios, lo que elevó la precisión de honoríficos del 78,40 % (v2) al 97,65 % (v3).

## Capacidades

- Transliteración de nepalí romanizado a devanagari con registro educado (por ejemplo, «timro saman ready bhayo» → «तपाईंको सामान तयार भयो»).
- Conversión de nepalí casual o traducido automáticamente a nepalí comercial respetuoso, con registro तपाईं, sin palabras en hindi y con ortografía propia.
- Traducción con glosario fijado entre inglés y nepalí (términos como फाराम, भुक्तानी, लिङ्क, डाटा, तपाईं), manteniendo los nombres de marca en latín.
- Redacción y corrección de mensajes cortos de tienda, WhatsApp y web con tono cálido y correcto.
- Generación de texto conversacional en nepalí e inglés.
- Soporte de etiquetas think desactivado en la evaluación (enable_thinking=False).
- No se documenta soporte de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso

- Atención al cliente por WhatsApp: el modelo convierte mensajes romanizados de clientes en respuestas formales en devanagari con registro तपाईं, adecuado para negocios que reciben consultas en nepalí informal.
- Comunicación comercial con clientes: transforma borradores casuales o traducciones automáticas en mensajes de negocio respetuosos y con ortografía consistente, reduciendo el riesgo de sonar descortés.
- Traducción de documentación de producto EN ↔ NE: aplica un glosario fijado para mantener coherencia terminológica en manuales, fichas y páginas web, conservando los nombres de marca en latín.
- Mensajería de tienda y notificaciones: genera mensajes cortos para confirmaciones de pedido, avisos de disponibilidad y promociones con tono cálido y correcto.
- Localización de interfaces y textos web: convierte cadenas de inglés a nepalí respetuoso y con términos de glosario coherentes para menús, formularios y avisos.
- Normalización de datos de entrada: translitera nombres y direcciones escritos en romanizado a devanagari para bases de datos y sistemas internos.
- Formación de equipos: sirve como referencia de estilo para redactores que necesitan ejemplos de registro honorífico correcto en nepalí comercial.

## Benchmarks y rendimiento

Evaluación sobre 250 filas retenidas, misma plantilla de chat de Gemma 4 con enable_thinking=False, decodificación greedy (temperature 0, max_tokens 200) y el mismo scorer determinista. Ours = nepalgetonline/ngo-nepali-llm-4b; Base = google/gemma-4-E4B-it (bf16); Himalaya AI = himalaya-ai/himalaya-gemma-4-e2b-it (E2B).

| Métrica | Ours | Base | Himalaya AI |
|---|---:|---:|---:|
| Cumplimiento de glosario (%) | 79,82 | 64,22 | 55,05 |
| Precisión de honoríficos (%) | 97,65 | no disponible | no disponible |
| Salida limpia (%) | 98,40 | no disponible | 99,60 |
| Ganancia chrF++ sobre base | +1,71 | — | — |

La model card indica que la ganancia chrF++ de +1,71 queda por debajo del objetivo interno de release de +3,0, y que la salida limpia es inferior a la de Himalaya AI (98,40 % frente a 99,60 %). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7.996M parámetros, en bf16 requiere aproximadamente 16 GB de pesos, en GGUF Q8_0 unos 8 GB y en Q4_K_M unos 4-5 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; el entrenamiento se realizó en Apple M5 Max (128 GB), no en GPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más para cuantizaciones Q4_K_M, aunque no está confirmado por el autor.
- Opciones de despliegue: Transformers (safetensors), llama.cpp (GGUF Q4_K_M y Q8_0), MLX en Apple Silicon (4-bit y 8-bit). No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Glosario (%) | Salida limpia (%) | Licencia | Formatos |
|---|---|---|---:|---:|---:|---|---|
| ngo-nepali-llm-4b | Gemma 4 E4B | 7.996M | no disponible | 79,82 | 98,40 | Apache-2.0 | safetensors, GGUF, MLX |
| google/gemma-4-E4B-it | — | 7.518M | no disponible | 64,22 | no disponible | Apache-2.0 | safetensors |
| himalaya-ai/himalaya-gemma-4-e2b-it | Gemma 4 E2B | no disponible | no disponible | 55,05 | 99,60 | no disponible | no disponible |

La comparación directa debe interpretarse con cautela: Himalaya AI se basa en el modelo E2B, más pequeño que el E4B de este ajuste, por lo que la diferencia de tamaño influye en los resultados.

## Limitaciones y advertencias

- Modelo especialista acotado: no debe usarse para respuestas legales, fiscales, de precios o factuales, según advierte el propio autor.
- La salida limpia (98,40 %) es inferior a la de Himalaya AI (99,60 %), lo que indica mayor tasa de artefactos o ruido en la generación.
- La ganancia chrF++ sobre el base (+1,71) queda por debajo del objetivo interno de release (+3,0).
- Riesgo de alucinación en nombres de marcas y entidades locales si el contexto se sale de los cuatro trabajos para los que fue entrenado.
- Las versiones v1 y v2 se evaluaron contra un base de 4 bits en Colab, mientras que la tabla final usa el base bf16; las comparaciones entre ejecuciones no son directamente equivalentes.
- Cobertura lingüística limitada a nepalí e inglés; no se documenta soporte de otros idiomas.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con conversaciones largas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base (Gemma 4) puede tener condiciones adicionales que deben verificarse antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-llm-4b
- Benchmark y leaderboard en vivo: https://nepalgetonline.com/nepali-ai/
- Todos los modelos del autor: https://huggingface.co/nepalgetonline
- Sitio del autor: https://nepalgetonline.com
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Saugatkafley/Nepali-Roman-Transliteration: https://huggingface.co/datasets/Saugatkafley/Nepali-Roman-Transliteration
- Modelo comparado Himalaya AI: https://huggingface.co/himalaya-ai/himalaya-gemma-4-e2b-it
