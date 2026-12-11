# nepalgetonline/ngo-nepali-edge-1.7b

## Resumen

ngo-nepali-edge-1.7b es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-1.7B, desarrollado por Nepal Get Online (usuario `nepalgetonline`) para tareas de nepali de negocios en dispositivos de gama baja. El objetivo es claro: ofrecer las mismas cuatro tareas especializadas que su hermano mayor `ngo-nepali-llm-4b` (transliteración romanizada a devanagari, conversión a nepali formal con honoríficos, traducción EN↔NE con glosario fijo y generación de mensajes cortos de tienda/WhatsApp) en un modelo que quepa y funcione en un Android económico con menos de 4 GiB de RAM, sin compilaciones personalizadas de llama.cpp.

El modelo tiene 1.720.574.976 parámetros (1,7B) y se distribuye bajo licencia Apache-2.0 en safetensors bf16, adaptador LoRA, GGUF Q4_K_M (calibrado con imatrix nepali) y Q8_0, además de MLX 4-bit y 8-bit. Su GGUF Q4_K_M ocupa 1,03 GiB y alcanza 8,11 tok/s en un Redmi con MediaTek Helio G85 (CPU, 6 hilos), con un pico de RAM de aproximadamente 1,61 GiB. Es un especialista acotado, no un chatbot generalista, y así lo declara el autor.

La relevancia actual reside en la combinación de tamaño reducido, licencia permisiva y soporte en herramientas estándar (llama.cpp upstream y mlx-lm), lo que permite desplegar asistencia lingüística nepali offline en hardware de consumo. El autor reconoce explícitamente que un modelo mayor de Himalaya AI (E2B) le supera en precisión de honoríficos (91,55% frente a 89,20%), en salida limpia, chrF++ y exact match, pero pierde en cumplimiento de glosario (81,65% frente a 55,05%) con un archivo 3,4 veces más grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B), ajuste fino mediante LoRA |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q4_K_M (imatrix nepali), GGUF Q8_0, MLX 4-bit, MLX 8-bit |
| Idiomas soportados | Nepali (devanagari y entrada romanizada), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX, adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7B parámetros bajo licencia Apache-2.0, y se ajusta mediante LoRA en precisión bf16 con r=32, α=64, dropout 0,05, aplicado a las 28 capas del modelo base. El entrenamiento emplea 34.865 millones de parámetros entrenables (2,026% del total), ejecutado con `mlx-lm 0.31.2` en una Apple M5 Max de 128 GB. El schedule comprende 3 épocas (3.480 iteraciones), batch efectivo de 16, LR coseno de 1e-4 a 2e-6 y un pico de memoria de 19,06 GB. El checkpoint publicado corresponde a la iteración 2320 (2,0 épocas), el punto de menor pérdida de validación (0,277); la pérdida repuntó en la tercera época (0,296 al final), por lo que se descartó.

Los datos de entrenamiento son los mismos 9.662 registros que el modelo de 4B (9.281 de entrenamiento y 381 de validación): 4.865 filas propias de Nepal Get Online, 3.997 filas de `CohereLabs/aya_dataset` (Apache-2.0) y 800 de `Saugatkafley/Nepali-Roman-Transliteration` (MIT). Se excluyeron explícitamente FLORES, IndicAlign y filas de benchmarks para evitar contaminación. La cuantización Q4_K_M se calibró con un imatrix específico de nepali, lo que según el autor mantiene el GGUF de 4 bits a la altura de bf16 en glosario, honoríficos y salida limpia; la versión MLX 4-bit sin calibrar perdió 11,01 puntos porcentuales de glosario.

## Capacidades

- Generación de texto conversacional en nepali (devanagari) e inglés.
- Transliteración de nepali romanizado a devanagari con registro formal (तपाईं).
- Conversión de nepali casual o traducido automáticamente a nepali de negocios respetuoso con honoríficos.
- Traducción bidireccional inglés ↔ nepali con glosario fijo (glossary-locked).
- Redacción de mensajes cortos para tienda, WhatsApp y sitios web.
- Ejecución en dispositivo (on-device) en Android de gama baja mediante llama.cpp upstream, sin compilación personalizada.
- Soporte de inferencia con `enable_thinking=False` para respuestas directas sin etiquetas think.
- Compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente por WhatsApp en nepali: el modelo gestiona mensajes cortos multi-turno con registro respetuoso, adecuado para respuestas rápidas donde la latencia de 8,11 tok/s en móvil es suficiente para textos breves.
- Traducción de catálogo de tienda EN↔NE con terminología fija: el cumplimiento de glosario del 81,65% en Q4_K_M permite mantener coherencia de marcas y términos comerciales en fichas de producto.
- Corrección de estilo en comunicaciones comerciales: convierte borradores casuales o salidas de traducción automática en nepali formal con honoríficos, útil para correos y avisos a clientes.
- Transliteración de mensajes romanizados: normaliza entradas escritas en caracteres latinos (frecuentes en chat nepali) a devanagari estándar para su publicación o archivo.
- Asistente offline en terminales punto de venta o dispositivos de campo: al ocupar 1,03 GiB en Q4_K_M y requerir unos 1,61 GiB de RAM pico, puede ejecutarse en Android económico sin conexión.
- Prototipado y evaluación de pipelines de NLP nepali: al ser Apache-2.0 y compatible con llama.cpp y mlx-lm, sirve como componente base en pruebas de integración antes de escalar al modelo de 4B.
- Generación de respuestas automáticas en sitios web de comercios nepaleses: mensajes breves de confirmación, bienvenida o soporte con registro formal.

## Benchmarks y rendimiento

Rendimiento en dispositivo (Redmi 2606FRN72Y, MediaTek Helio G85, CPU ARM de 8 núcleos, 3,59 GiB RAM, Android 17, llama-bench arm64-v8a, Q4_K_M, solo CPU):

| Hilos | pp64 (tok/s) | pp128 (tok/s) | Generacion tg64 (tok/s) | RAM pico |
|---:|---:|---:|---:|---:|
| 2 | 11,14 ± 1,39 | 12,86 ± 0,23 | 5,66 ± 0,27 | — |
| 4 | 20,37 ± 0,17 | 21,15 ± 0,04 | 7,23 ± 0,08 | 1,61 GiB |
| 6 | 28,06 ± 0,56 | 28,81 ± 0,70 | 8,11 ± 0,09 | ~1,61 GiB |

Una generación real en el teléfono (4 hilos) alcanzó 6,30 tok/s sin errores de memoria ni cuelgues. El tokenizador de Qwen3 consume aproximadamente un token por carácter devanagari (6,262 tokens por palabra nepali en su benchmark, frente a 2,327 de Gemma 4), lo que a 8,11 tok/s equivale a unas 1,30 palabras nepali por segundo.

Benchmark de negocios nepali de 250 filas (mismos prompts retenidos, decodificación greedy, `enable_thinking=False` y scorer determinista):

| Modelo | Glosario | Honorificos | Tamano de archivo |
|---|---:|---:|---:|
| ngo-nepali-edge-1.7b Q4_K_M | 81,65% | 89,20% | 1,03 GiB |
| Himalaya AI E2B | 55,05% | 91,55% | 3,4× mayor (3,43 GB) |

El modelo E2B de Himalaya AI supera a este en honoríficos, salida limpia, chrF++ y exact match; el autor no proporciona en la información disponible los valores numéricos de esas métricas para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,61 GiB de RAM pico con GGUF Q4_K_M en CPU; el archivo Q4_K_M ocupa 1,03 GiB. Con Q8_0 y bf16 los requisitos aumentan proporcionalmente (no se detallan cifras exactas en la información disponible).
- GPU recomendadas: no se especifican en la información disponible; el modelo está validado en CPU ARM (MediaTek Helio G85) y en Apple Silicon mediante mlx-lm (entrenado en M5 Max).
- Cabe en GPU de consumo: sí, por tamaño (1,7B), aunque no se aportan mediciones en GPU dedicada; también cabe en móviles Android económicos con 3,59 GiB de RAM.
- Opciones de despliegue: llama.cpp upstream (GGUF Q4_K_M/Q8_0), mlx-lm (MLX 4-bit/8-bit), transformers con safetensors, text-generation-inference y endpoints compatibles.
- Latencia y throughput: 8,11 tok/s de generación y 28,06 tok/s de procesamiento de prompt (pp64) con 6 hilos en Helio G85; 6,30 tok/s en generación real con 4 hilos. Aproximadamente 1,30 palabras nepali por segundo en ese dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Glosario (bench 250) | Honorificos | Licencia | Formato/archivo |
|---|---|---|---|---|---|---|
| ngo-nepali-edge-1.7b | 1,7B | No disponible | 81,65% | 89,20% | Apache-2.0 | GGUF Q4_K_M 1,03 GiB |
| Himalaya AI E2B | No disponible | No disponible | 55,05% | 91,55% | No disponible | 3,43 GB |
| himalayagpt-0.5b-it | 0,5B | No disponible | No disponible | No disponible | No disponible | No carga en llama.cpp upstream (arquitectura `nanochat`) |
| ngo-nepali-llm-4b (mismo autor) | 4B | No disponible | No disponible | No disponible | No disponible | GGUF 5,0 GB |

El modelo se posiciona como la opción de menor huella que mantiene las cuatro tareas del 4B, a costa de precisión en honoríficos frente al E2B de Himalaya AI. El 0.5B de Himalaya AI no es desplegable en llama.cpp upstream según el autor, lo que limita su comparación práctica en el mismo entorno.

## Limitaciones y advertencias

- Es un especialista acotado a cuatro tareas de nepali de negocios; no debe usarse como chatbot generalista ni para dominios fuera de su entrenamiento.
- Rendimiento inferior al E2B de Himalaya AI en honoríficos (89,20% frente a 91,55%), salida limpia, chrF++ y exact match.
- Generación lenta en texto largo: aproximadamente 1,30 palabras nepali por segundo en el teléfono de referencia; adecuado para mensajes cortos, no para documentos extensos.
- El tokenizador de Qwen3 es ineficiente en devanagari (un token por carácter, 6,262 tokens por palabra), lo que agrava la latencia y el consumo de contexto en nepali.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de 1,7B, la fiabilidad en entradas ambiguas o fuera de distribución es limitada.
- Sesgos conocidos: no documentados en la información proporcionada; los datos incluyen conjuntos públicos (aya_dataset, Nepali-Roman-Transliteration) cuyos sesgos no se detallan.
- La cuantización MLX 4-bit sin calibrar pierde 11,01 puntos de glosario; se recomienda usar el GGUF Q4_K_M con imatrix o formatos superiores.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud en producción; conviene validar con el scorer determinista del benchmark antes de desplegar.
- Contexto máximo no especificado en la información disponible; debe consultarse la model card de Qwen3-1.7B para planificar conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-edge-1.7b
- Modelo hermano de 4B: https://huggingface.co/nepalgetonline/ngo-nepali-llm-4b
- Perfil del autor en Hugging Face: https://huggingface.co/nepalgetonline
- Benchmark y leaderboard en vivo: https://nepalgetonline.com/nepali-ai/
- Sitio del autor: https://nepalgetonline.com
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Nepali-Roman-Transliteration: https://huggingface.co/datasets/Saugatkafley/Nepali-Roman-Transliteration
