# Shokou1/looped-qwen4-report

## Resumen

Este repositorio no contiene un modelo entrenado, sino un informe técnico ("Sparse-Loop Hybrid: A Technical Report") de Yian Wang, investigador independiente, publicado en diciembre de 2026. El documento estudia la técnica de "local-layer looping": ejecutar más de una vez un bloque contiguo de capas intermedias de un transformer con los mismos pesos, a cambio de aumentar la latencia de decodificación para intentar mejorar el razonamiento y la calidad en contexto largo. El trabajo se divide en dos fases: un estudio de entrenamiento controlado sobre Qwen3.5-4B y una implementación en tiempo de inferencia sobre Qwen4-35B-A3B mediante un parche a llama.cpp.

La relevancia del informe reside en que documenta resultados negativos de forma exhaustiva: el bucle aprendido en la fase de entrenamiento apenas mezcla un 1,6 % de la señal de la segunda pasada y no se separa del ruido de decodificación, mientras que en la fase de inferencia el bucle completo degrada GPQA Diamond de 81/198 a 65/198 con un coste adicional del 6,7 % en latencia. El repositorio en sí pesa 0,0 GB y no aloja pesos; los modelos derivados (2× y 3× sobre Qwen4-35B) se enlazan en repositorios separados.

El autor libera con licencia CC-BY-4.0 el informe (17 páginas en formato arXiv), el paquete de evidencia con 225 elementos medidos y las instrucciones de reproducción. Es un documento de investigación, no un artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (informe técnico); los modelos estudiados son transformer híbrido Gated DeltaNet + atención dispersa con MoE (Qwen4-35B-A3B) y transformer con Gated DeltaNet + GQA (Qwen3.5-4B) |
| Parámetros totales | No aplica al repositorio; Qwen4-35B-A3B referenciado con 35B totales y 3B activos (según nomenclatura), Qwen3.5-4B con 4B |
| Parámetros activos | No disponible con precisión (el nombre A3B sugiere ~3B activos en el MoE de Qwen4) |
| Longitud de contexto | No disponible en el informe; las mediciones se hicieron a 1.024 y 4.096 tokens |
| Tipos de cuantización | Los modelos enlazados usan cuantizaciones Q4 y Q3 (según nombres de repositorio: 2× Q4, 3× Q4, 2× Q3, 3× Q3) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No aplica al repositorio (0,0 GB); los modelos enlazados se ejecutan vía llama.cpp, presumiblemente en GGUF |

## Arquitectura y entrenamiento

El informe describe dos esfuerzos. El primero, SLH (Sparse-Loop Hybrid), reentrena el 50 % central de las 32 capas de Qwen3.5-4B (12 capas Gated DeltaNet y 4 de atención con grouped-query) como una segunda pasada, comparando seis variantes controladas bajo un mismo protocolo de datos, optimizador y evaluación: pasada única con LoRA estándar, KV de segunda pasada independiente frente a compartida, KV con ventana, enrutamiento FFN por token y "ticks" de inactividad aprendidos. Con un presupuesto de 128 actualizaciones, la compuerta aprendida converge a tanh γ ≈ 0,0150–0,0166 (≈1,6 % de mezcla de la segunda pasada) y ninguna variante se separa del control de KV compartido (p ≥ 0,5). El enrutamiento FFN por token añade un 9,7 % de latencia de decodificación con una tasa de paso del 37,1 % y 1,186× FLOPs teóricos de FFN, sin beneficio medible.

El segundo esfuerzo aplica la misma idea en inferencia sobre Qwen4-35B-A3B, un modelo de 40 capas con Gated DeltaNet y atención dispersa (QSA), mezcla de expertos, embedding n-gram de 20B, cabeza MTP de borrador y codificador visual. Un parche a llama.cpp reejecuta las capas 20–23 (indexadas desde cero) dos o tres veces, con estado KV de QSA, indexador y estado recurrente/convolucional de Gated DeltaNet independientes por pasada. Un coeficiente de escritura opcional controla cómo entra la pasada extra en la capa 24; la cabeza MTP oficial y el proyector visual siguen siendo utilizables.

## Capacidades

- El repositorio en sí no es un modelo ejecutable: es un informe técnico con evidencia reproducible.
- Los modelos derivados enlazados (2× y 3× sobre Qwen4-35B) heredan las capacidades del modelo base: generación de texto, razonamiento, código y visión.
- Soporte de entrada de imagen verificado en el runtime looped: todas las variantes leen "42" y tres formas coloreadas; la transcripción exacta de texto renderizado en fuente regular ("QWEN4 37") funciona.
- La cabeza MTP oficial de Qwen4 permanece operativa en el runtime parcheado.
- No se documentan capacidades de tool calling, agentes ni multilingüismo específicas del bucle; dependen del modelo base.
- El informe no describe un modo "thinking" ni etiquetas think propias.

## Casos de uso

- Evaluación de técnicas de recurrencia en profundidad: el paquete de evidencia (225 elementos con cita textual, localizador y nivel de confianza) permite a un equipo de investigación auditar y replicar el estudio sin reentrenar.
- Estudio de resultados negativos en arquitecturas híbridas: útil para quien planee implementar layer looping y quiera evitar el camino ya descartado (enrutamiento FFN por token, ticks de inactividad).
- Referencia para parches de llama.cpp: el repositorio de GitHub incluye los parches de runtime, lanzadores y scripts de sonda para reproducir el bucle 2×/3× sobre Qwen4-35B-A3B.
- Análisis de coste-calidad en inferencia local: las mediciones en RTX 5090 Laptop (24 GB) a 14,11 ms/token frente a 13,22 ms/token permiten dimensionar el sobrecoste del bucle en hardware de consumo.
- Investigación sobre atención dispersa y estado recurrente: el informe detalla el mantenimiento independiente de estado QSA, indexador y Gated DeltaNet por pasada, relevante para quienes diseñen runtimes con estado por capa.
- Docencia y divulgación sobre metodología experimental: el protocolo controlado con presupuesto fijo de 128 actualizaciones y pruebas de McNemar sirve como ejemplo de diseño de ablaciones rigurosas.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Latencia de decodificación, Qwen4 2× | 13,223 → 14,105 ms/token (+6,67 %); 75,63 → 70,90 tok/s |
| Caché extra por pasada a 4K | 8 MiB (KV de QSA) + 2 MiB (indexador) + 6,29 MiB (GDN) = 16,29 MiB |
| GPQA Diamond, 2× a fuerza completa | 81/198 → 65/198 (19 ganadas, 35 perdidas; McNemar exacto p = 0,040, sin corrección) |
| GPQA Diamond, 2× a media fuerza | 73/198 |
| GPQA Diamond, 3× (subconjunto de 156 ítems) | 54 frente a 66 en 1× sobre los mismos 156 ítems (p = 0,134) |
| SLH, compuerta final del bucle entrenado | tanh γ = 0,0150–0,0166 (≈1,6 % de mezcla); ninguna variante se separa del control (p ≥ 0,5) |
| Enrutamiento FFN por token (variante D) | +9,7 % de latencia de decodificación, tasa de paso 37,1 %, 1,186× FLOPs teóricos de FFN |
| Eficiencia de tokens en reparación de código | 3,7 % menos tokens de salida con el mismo número de tests superados |
| Entrada de imagen | Todas las variantes leen "42" y tres formas coloreadas; transcripción exacta de "QWEN4 37" |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; las mediciones se realizaron en una RTX 5090 Laptop con 24 GB, suficiente para el modelo Qwen4-35B-A3B en cuantización Q4 y Q3 con el bucle 2×/3×.
- GPU recomendadas: RTX 5090 Laptop (24 GB) como referencia medida; no se documentan pruebas en A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo: sí, según la evidencia (RTX 5090 Laptop con 24 GB ejecutando las variantes Q4 y Q3).
- Opciones de despliegue: llama.cpp con el parche del autor; los modelos se distribuyen como pesos para ese runtime. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 13,22 ms/token (75,63 tok/s) en pasada única y 14,11 ms/token (70,90 tok/s) en 2×, medidos en RTX 5090 Laptop a contexto corto (1.024/4.096 tokens).
- Coste de memoria: 16,29 MiB adicionales de caché por pasada a 4K de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sparse-Loop Hybrid (este informe) | No aplica (informe) | No disponible | Resultados negativos documentados | CC-BY-4.0 | Hugging Face (0,0 GB) |
| Qwen4-35B-A3B (base del bucle) | 35B totales, ~3B activos | No disponible en el informe | GPQA Diamond 81/198 en 1× | No disponible en el informe | Pesos oficiales referenciados |
| Qwen3.5-4B (base del estudio SLH) | 4B | No disponible en el informe | No se reportan benchmarks del base | No disponible en el informe | Pesos oficiales referenciados |

No se dispone de comparaciones con otros informes técnicos de layer looping en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un informe y un paquete de evidencia; no puede desplegarse como modelo.
- Los resultados de Qwen4 son de una sola semilla y contexto corto (1.024/4.096 tokens); el bucle a fuerza completa es una regresión de calidad medida con un coste del +6,7 % en decodificación.
- El estudio SLH se limita a una inicialización y a un presupuesto de 128 actualizaciones; las decisiones de "mantener" las variantes E y F son, según el propio autor, aparentes y no concluyentes.
- Riesgo de alucinación: no evaluado en el informe; depende del modelo base y de la degradación medida en GPQA.
- Idiomas soportados: no disponibles; no se documenta comportamiento multilingüe.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero cubre el informe y la evidencia, no los pesos de Qwen4-35B-A3B, cuya licencia debe consultarse por separado.
- El parche a llama.cpp es específico de esta arquitectura y de las capas 20–23; no es una solución genérica de layer looping.
- El coste de caché por pasada (16,29 MiB a 4K) crece con el contexto y puede limitar despliegues en GPU con poca VRAM.

## Enlaces

- Repositorio del informe: https://huggingface.co/Shokou1/looped-qwen4-report
- Modelo 2× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b
- Modelo 3× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q4
- Modelo 2× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-2x-q3
- Modelo 3× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q3
- Repositorio GitHub con código y evidencia: https://github.com/ShokouP/looped-qwen4
- Paper (PDF): https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Paper (HTML): https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.html
- Evidencia numérica: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/evidence/numbers.json
