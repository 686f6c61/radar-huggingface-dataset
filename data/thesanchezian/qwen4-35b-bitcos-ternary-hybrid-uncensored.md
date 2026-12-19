# TheSanchezian/Qwen4-35B-Bitcos-Ternary-Hybrid-Uncensored

## Resumen

Qwen4-35B-Bitcos-Ternary-Hybrid-Uncensored es una cuantización híbrida ternaria (sub-2 bits) del modelo MoE Qwen4-35B-A3B en su variante "heretic" (sin censura), publicada por el usuario TheSanchezian. El modelo base tiene 35.000 millones de parámetros totales con 3.000 millones activos por token, y esta versión comprime el checkpoint BF16 original (unos 70 GB) hasta un repositorio de 26 GB que se ejecuta en una única GPU de 16 GB con un pico de VRAM medido de 13,60-14,83 GB.

La propuesta técnica es una compresión ternaria híbrida con recuperación mediante self-distillation contra el modelo padre BF16, acompañada de una cabeza de decodificación especulativa MTP (multi-token prediction) también ternaria que añade 0,26 GB de VRAM. El autor reporta una retención del 93,6% frente a FP16 en protocolo emparejado, una ventana de contexto validada de 1.000.017 tokens (prueba NIAH de 1M superada) y velocidades de decodificación de 73-145 tok/s en una Intel Arc A770 de 16 GB.

Es relevante porque demuestra que un MoE de 35B puede servirse en hardware de consumo con VRAM muy limitada manteniendo métricas de código y matemáticas cercanas a las del modelo completo, aunque con un runtime propio basado en OpenCL/Level Zero y no en los stacks estándar (vLLM, llama.cpp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con capas QSA y 40 capas MoE segun el autor |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.017 tokens validados (prueba NIAH de 1M superada); configuracion por defecto de 8K en el servidor de ejemplo |
| Tipos de cuantizacion | Ternaria híbrida sub-2 bits con self-distillation; draft INT4 para el lm_head; tablas opcionales engram_int4 en DDR4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 26,0 GB) con runtime propio en Python/OpenCL |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales y 3B activos por token, derivado de `aimeri/Qwen4-35B-A3B-heretic`, una variante sin censura de la familia Qwen4. La cuantización aplicada por TheSanchezian es una compresión ternaria híbrida propietaria, entrenada con self-distillation contra el padre BF16 para recuperar capacidad tras la compresión. No se publican detalles del dataset de entrenamiento original del modelo base ni del proceso de destilación (número de tokens, composición, uso de RLHF/DPO), por lo que esos datos quedan como no disponibles.

La innovación destacable es la inclusión de una cabeza MTP (multi-token prediction) ternaria de 0,26 GB que actúa como decodificación especulativa, combinada con PLD (prompt lookup decoding) y muestreo lossless de Leviathan. El autor reporta que esta combinación eleva la velocidad de decodificación de 88,1 tok/s en modo raw M=1 hasta 123,8-145 tok/s en greedy y 116,1 tok/s con muestreo a temperatura 1,0. El runtime es propio, escrito sobre OpenCL/Intel Level Zero, con prefill de 770,1 tok/s a M=512 y 614,0 tok/s a 16K.

## Capacidades

- Generación de texto en contexto largo, con ventana validada de más de 1 millón de tokens y recuperación exacta de passkeys en pruebas NIAH.
- Razonamiento matemático en modo think-HIGH: 86,67% en AIME 2025 y 90,00% en AIME 2026 (pass@1 con tope de 32K tokens de pensamiento).
- Generación de código: 90,85% pass@1 en HumanEval (164 problemas completos) y 53,14% en LiveCodeBench v6 con tope de 32K (69,53% sin tope).
- Tool calling / function calling: 82,69% de aprobación AST/schema en BFCL-52, con 100% en llamadas simples, 69,2% en múltiples, 76,9% en paralelas y 84,6% en irrelevancia.
- Seguimiento de instrucciones con formato estricto: 76,89% P-Strict y 83,69% I-Strict en IFEval (541 prompts).
- Modo de razonamiento extendido (think-HIGH) con etiquetas think, y decodificación especulativa MTP integrada.
- Variante "uncensored" del modelo padre, orientada a reducir rechazos en contenido sensible.
- Capacidades multimodales (visión, audio): no disponibles según la información proporcionada.

## Casos de uso

- Asistente de código en estación de trabajo con GPU de 16 GB: el modelo cabe en una Intel Arc A770 o en GPUs consumer equivalentes con 13,6-14,8 GB de VRAM y ofrece 90,85% en HumanEval, suficiente para autocompletado, generación de funciones y refactorización local sin depender de la nube.
- Procesamiento de documentos extensos con recuperación exacta: la ventana validada de 1.000.017 tokens permite ingerir contratos, expedientes o bases de código completas y recuperar pasajes concretos (passkey de 7 dígitos recuperada con éxito en NIAH a 50% de profundidad) con 13,60 GB de VRAM fija.
- Agentes con tool calling en local: el 82,69% en BFCL-52 y el 100% en llamadas simples lo hacen adecuado para pipelines de agentes que invocan APIs, aunque las llamadas paralelas (76,9%) requieren validación adicional en producción.
- Automatización de razonamiento matemático y análisis cuantitativo: 86,67% en AIME 2025 y 90,00% en AIME 2026 en modo think-HIGH permiten usarlo para resolución de problemas, verificación de cálculos y generación de informes técnicos con pasos intermedios.
- Evaluación de modelos sin censura en investigación: la variante heretic permite estudiar comportamientos de modelos sin filtros de rechazo en entornos controlados, con licencia Apache 2.0 que facilita la reproducibilidad académica.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en una sola GPU local con runtime OpenCL, es apto para sectores que no pueden enviar datos a APIs externas, siempre que se acepte el stack propietario del autor.
- Servidor compatible con OpenAI en LAN: el runtime incluye un endpoint `/v1/chat/completions`, lo que permite integrarlo como backend local en herramientas que ya hablan el protocolo OpenAI sin reescribir clientes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado V1 | Velocidad media | Notas |
|---|---|---|---|---|
| BFCL-52 | AST / Schema Pass | 82,69% (43/52, temp=0.6) / 80,77% (temp=0.0) | 114,3 tok/s | simple 100%, multiple 69,2%, parallel 76,9%, irrelevance 84,6% |
| IFEval (541) | P-Strict / I-Strict | 76,89% / 83,69% | 82,5 tok/s | P-Loose 79,48%, I-Loose 85,49% |
| HumanEval (164) | pass@1 | 90,85% (temp=0.0) / 90,24% (temp=0.6) | 125,3 tok/s | paridad cercana a BF16 en código |
| LiveCodeBench v6 (175) | pass@1 (Think-HIGH, tope 32K) | 53,14% (93/175) / 69,53% sin tope (89/128) | 86,8 tok/s | Easy 95,3%, Med 63,5%, Hard 23,8% (41,5% sin tope) |
| AIME 2025 (30) | pass@1 (Think-HIGH) | 86,67% (26/30) | 75,6 tok/s | 5/30 con tope alcanzado, 12.063 tokens de pensamiento de media |
| AIME 2026 (30) | pass@1 (Think-HIGH) | 90,00% (27/30) | 73,4 tok/s | combinado AIME 2025+2026: 88,33% |
| GPQA-Diamond (198) | pass@1 (Think-HIGH) | 76,77% (152/198) / 86,14% sin tope | 92,0 tok/s | 32/198 con tope alcanzado |
| 1M NIAH | Passkey exacta (50% profundidad) | PASS (1.000.017 tokens) | 429,5 pre / 74,5 dec | recuperación de 7 dígitos a 13,60 GB de VRAM |

El autor indica una retención del 93,6% en protocolo emparejado frente a FP16 (87,2% bruto, 93,7% sobre respuestas no truncadas) comparando con las tarjetas BF16 de 131K. No se han publicado resultados de benchmarks adicionales fuera de los reportados por el autor.

## Requisitos de hardware

- VRAM estimada: 13,60-14,83 GB según configuración (13,67 GB a 8K, 14,20 GB con MTP ternario y draft INT4, 14,40 GB a 32K, 14,83 GB en pruebas LCB/AIME/GPQA).
- GPU recomendadas: Intel Arc A770 16 GB (hardware de validación del autor, con 0,000 GB de spill WDDM en Windows 11). No se reportan pruebas en A100, H100 ni RTX 4090.
- GPU consumer: cabe en GPUs de 16 GB (Arc A770) según los datos del autor; no hay confirmación de funcionamiento en RTX 4090 u otras consumer con runtime estándar.
- RAM del sistema: ~14 GB con engram_int4 opcional en DDR4 (~11,5 GB de tablas más overhead); ~2,5 GB con `--no-engram`.
- Opciones de despliegue: runtime propio `runtime/qwen4_server.py` sobre OpenCL / Intel Level Zero con endpoint compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 88,1 tok/s raw M=1 (11,36 ms/tok), 71,6-77,6 tok/s end-to-end sin especulación, 123,8-145 tok/s con MTP ternario + PLD, 116,1 tok/s con muestreo lossless a temperatura 1,0; prefill de 770,1 tok/s a M=512 y 614,0 tok/s a 16K.
- Contexto de 1M: requiere KV sparse en CPU (11,20 GB) además de la VRAM fija de 13,60 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-Bitcos-Ternary-Hybrid-Uncensored (esta ficha) | 35B total / 3B activos | 1.000.017 tokens validados | HumanEval 90,85%, AIME 2025 86,67%, BFCL-52 82,69% | Apache 2.0 | Hugging Face, runtime propio OpenCL |
| aimeri/Qwen4-35B-A3B-heretic (modelo padre BF16) | 35B total / 3B activos | 131K según tarjetas de referencia | Referencia BF16 (~70 GB), retención de esta cuantización del 93,6% emparejado | no disponible en la información proporcionada | Hugging Face |
| Alternativas cuantizadas INT4 de Qwen4-35B-A3B | 35B total / 3B activos | no disponible | El autor compara contra "tiers INT4 / BF16 de referencia" sin detallar modelos concretos | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con modelos concretos de otros autores más allá del padre BF16 citado.

## Limitaciones y advertencias

- El autor reconoce un hueco pendiente de aproximadamente 5,7 puntos porcentuales en IFEval strict-format y truncamientos por el tope de 32K tokens de pensamiento (32/198 en GPQA-Diamond y 47/175 en LCB v6), que la hoja de ruta V2 pretende corregir.
- La cuantización ternaria híbrida es propietaria y no está documentada en detalle; la reproducibilidad del proceso de compresión y de la destilación no está garantizada.
- El runtime es propio (Python + OpenCL / Intel Level Zero) y no se integra con vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue a entornos con ese stack y complica la portabilidad a GPUs NVIDIA o AMD.
- La validación de hardware se limita a una Intel Arc A770 16 GB; no hay datos de rendimiento en otras GPUs.
- El contexto de 1M requiere KV sparse en CPU (11,20 GB), por lo que el requisito real de memoria del sistema es elevado.
- Al ser una variante "uncensored" derivada de un modelo heretic, el riesgo de generar contenido sensible o inapropiado es mayor; no se documentan evaluaciones de seguridad ni filtros.
- Riesgo de alucinación no cuantificado: no se han publicado métricas de factualidad ni de calibración.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe más allá de lo que herede el modelo base.
- Licencia Apache 2.0 declarada, pero el autor no detalla restricciones adicionales derivadas del modelo padre ni del proceso de cuantización.
- El repositorio tiene 366 descargas y 2 likes en el momento de la consulta, con una validación externa muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/TheSanchezian/Qwen4-35B-Bitcos-Ternary-Hybrid-Uncensored
- Modelo base: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
