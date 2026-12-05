# Ozili/Gemma-4-Vain-12B-GGUF

## Resumen

Gemma-4 Vain 12B es un ajuste fino (finetune) denso del modelo Gemma 4 de 12B de Google, desarrollado por el usuario Ozili y distribuido en formato GGUF. Está orientado a tres tareas concretas: roleplay, escritura creativa y traducción de japonés a inglés. El modelo parte del checkpoint heretic-v1 de igorls, una variante de la familia Gemma 4 12B, sobre el que se aplicó un LoRA de estilo entrenado durante 996 pasos y fusionado a escala 0.7. El resultado es un modelo de aproximadamente 11.900 millones de parámetros con una voz de prosa natural y un comportamiento de personaje consistente.

La relevancia de esta ficha radica en que se trata de un modelo de rol y escritura creativa empaquetado con un conjunto completo de cuantizaciones GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS) generadas desde un maestro F16 verificado, con una matriz de importancia (imatrix) compartida para las versiones más pequeñas. El autor documenta de forma inusualmente detallada el proceso de empaquetado y una evaluación mecánica heurística, algo poco habitual en finetunes de rol.

El modelo es denso (no MoE), de modo que todos los parámetros están activos en cada token. No incluye proyector de visión: es un modelo puramente de texto. Su licencia es la Gemma, lo que condiciona el uso comercial. Está etiquetado para inglés y japonés, aunque el uso principal declarado es la traducción JA a EN y la generación creativa en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), sin proyector de visión |
| Parámetros totales | 11.907.350.576 (~11,9B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en las ejecuciones de evaluación guardadas; contexto nativo de Gemma 4 no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (más imatrix) |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | GGUF (llama.cpp b11706) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Gemma 4, con 11.907.350.576 parámetros totales y sin componentes de mezcla de expertos. No se ha realizado entrenamiento nuevo para el empaquetado: el trabajo consiste en la fusión de un LoRA de estilo sobre la base instruct/heretic en F16. El adaptador tiene rango verificado de 32 y alpha 32, y se entrenó sobre la base preentrenada de 12B durante 996 pasos (checkpoint final s996), fusionándose a escala 0.7. La fusión verificó 328 pares de tensores del adaptador y los 667 tensores de salida.

El empaquetado se generó directamente desde un maestro F16 verificado con llama.cpp b11706 (commit f74e2fa6a). Q8_0 no usa matriz de importancia; las cuatro cuantizaciones menores comparten una misma imatrix recogida desde Q8. La calibración empleó los 225 fragmentos completos disponibles a contexto 512. La evaluación de calidad de cuantización se realizó sobre una entrada fija a contexto 2048, con 27 ventanas completas y 27.621 predicciones de siguiente token, tomando Q8_0 como referencia (no F16). No se documentan datos sobre composición del dataset de entrenamiento del LoRA, número de tokens ni uso de RLHF/DPO.

## Capacidades

- Generación de texto en prosa natural, con voz de estilo cuidada orientada a escritura creativa.
- Roleplay con comportamiento de personaje consistente a lo largo de turnos.
- Traducción de japonés a inglés (el autor generó 12 pasos de traducción por candidato, aunque sin juicio ciego).
- Conversación multi-turno con plantilla de chat embebida (compatible con la plantilla de KoboldCpp).
- Modo de razonamiento desactivable (thinking disabled en las ejecuciones guardadas; soporta etiquetas think).
- Generación de texto largo con tope de respuesta configurable (800 tokens en las pruebas guardadas).
- No dispone de capacidades de visión (sin proyector).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.

## Casos de uso

- Roleplay conversacional: el modelo mantiene coherencia de personaje y continuidad narrativa en diálogos multi-turno, apoyándose en una ventana de 16.384 tokens para conservar el historial de la escena.
- Escritura creativa y ficción: adecuado para generar prosa narrativa con estilo natural, con control de longitud de respuesta y parámetros de muestreo ajustados (temperatura 0.7, DRY activado).
- Traducción JA a EN de pasajes literarios o narrativos: el modelo está etiquetado para traducción japonés-inglés, aunque el autor advierte que la calidad no se evaluó con juicio ciego.
- Generación de diálogos para videojuegos o narrativa interactiva: el comportamiento de personaje consistente y la plantilla de chat embebida facilitan su integración en motores de diálogo.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (6,87 GiB) e IQ4_XS (6,18 GiB) permiten ejecución en GPU de consumo con offloading parcial de CPU.
- Prototipado de asistentes de escritura: la combinación de contexto de 16K y control de muestreo permite iterar sobre borradores largos sin perder el hilo.
- Evaluación comparativa de finetunes de rol: el paquete incluye una tabla de robustez mecánica que sirve como referencia para comparar variantes de la familia Gemma 4 12B.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye una tabla de robustez mecánica heurística sobre dos semillas (1234 y 2234), con 98 respuestas por fila y 1176 respuestas de rol validadas en total. Las puntuaciones no son juicios de calidad ciegos.

| Modelo | Semilla | Robustez | Fidelidad | Continuidad | Espacial | Instrucción | Agencia | Higiene | Palabras medias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| heretic12 base | 1234 | 93,6 | 100% | 100% | 67% | 97% | 98% | 100% | 144 |
| heretic12 base | 2234 | 93,6 | 100% | 100% | 67% | 97% | 98% | 100% | 141 |
| Vain 12B | 1234 | 99,5 | 100% | 100% | 100% | 97% | 100% | 100% | 145 |
| Vain 12B | 2234 | 94,0 | 100% | 100% | 67% | 97% | 100% | 100% | 156 |
| Erebus 12B | 1234 | 87,6 | 75% | 93% | 67% | 94% | 96% | 100% | 119 |
| Erebus 12B | 2234 | 85,8 | 75% | 87% | 67% | 92% | 96% | 99% | 130 |
| StyleTune 12B | 1234 | 97,1 | 100% | 100% | 83% | 100% | 99% | 100% | 94 |
| StyleTune 12B | 2234 | 95,9 | 100% | 93% | 83% | 100% | 99% | 100% | 99 |
| Mag-Mell R1 | 1234 | 91,7 | 75% | 100% | 83% | 97% | 96% | 99% | 86 |
| Mag-Mell R1 | 2234 | 93,3 | 100% | 93% | 83% | 86% | 98% | 99% | 108 |
| Rocinante-X | 1234 | 86,7 | 100% | 87% | 67% | 83% | 95% | 89% | 127 |
| Rocinante-X | 2234 | 83,9 | 100% | 87% | 67% | 89% | 74% | 87% | 122 |

La robustez es la media aritmética de las puntuaciones por categoría, no la fracción global de trampas superadas. El autor advierte que StyleTune obtuvo 97,1 y 95,9, por lo que estos resultados no establecen un ganador universal.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q8_0 ~11,80 GiB; Q6_K ~9,11 GiB; Q5_K_M ~7,96 GiB; Q4_K_M ~6,87 GiB; IQ4_XS ~6,18 GiB.
- El tamaño del archivo no es el uso total de VRAM: hay que sumar caché KV, búferes del runtime y otras aplicaciones. El autor indica que puede ser necesario offloading parcial a CPU.
- GPU recomendadas: para Q8_0 y Q6_K, GPU de 16-24 GB (RTX 4090, A100 40GB, H100); para Q4_K_M e IQ4_XS, GPU de consumo de 8-12 GB (RTX 3060 12GB, RTX 4070) con offloading parcial.
- Cabe en GPU de consumo en cuantizaciones Q4_K_M e IQ4_XS, con contexto reducido para limitar la caché KV.
- Opciones de despliegue: llama.cpp (versión b11706 o superior con soporte Gemma 4), KoboldCpp (plantilla de chat embebida), y runtimes con soporte de Gemma 4. vLLM, TGI y Ollama no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Configuración de referencia: contexto 16.384, caché KV Q8_0/F16, thinking desactivado, tope de respuesta de 800 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Robustez (mejor semilla) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Gemma-4 Vain 12B | ~11,9B denso | 16.384 | 99,5 | Gemma | GGUF |
| StyleTune 12B | 12B (familia Gemma 4) | no disponible | 97,1 | no disponible | no disponible |
| Erebus 12B | 12B (familia Gemma 4) | no disponible | 87,6 | no disponible | no disponible |
| heretic12 base | 12B (familia Gemma 4) | no disponible | 93,6 | Gemma | no disponible |

La comparativa se limita a los competidores incluidos en la tabla de robustez del autor. No se dispone de datos de parámetros, contexto ni licencia de StyleTune, Erebus, Mag-Mell R1 ni Rocinante-X más allá de su pertenencia a la familia de 12B.

## Limitaciones y advertencias

- La evaluación es heurística y mecánica, no un juicio humano ciego; las puntuaciones de robustez pueden variar según la semilla.
- Sensibilidad a la semilla: Vain obtuvo 99,5 en la semilla 1234 y 94,0 en la 2234, una diferencia de 5,5 puntos.
- La calidad de traducción no se evaluó con juicio ciego y no se reclama ningún ranking de traducción.
- El modelo está etiquetado solo para inglés y japonés; el rendimiento en otros idiomas no está documentado.
- Es un modelo de rol y escritura creativa, no un modelo de instrucciones generales; no se documenta soporte de tool calling ni de agentes.
- No incluye visión, pese a pertenecer a la familia Gemma 4.
- La licencia Gemma impone restricciones de uso comercial; hay que revisar sus términos antes de desplegar en producción.
- El tamaño del archivo no equivale al uso de VRAM; el contexto largo y la caché KV pueden agotar la memoria en GPU de consumo.
- El autor no documenta la composición del dataset de entrenamiento del LoRA ni el número de tokens empleados.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ozili/Gemma-4-Vain-12B-GGUF
- Modelo base (heretic): https://huggingface.co/igorls/gemma-4-12B-it-heretic-v1
- Modelo base original: https://huggingface.co/google/gemma-4-12B
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
