# tlwu/NemoChonk-Nano-95B-A7B-DFlash2

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2 es un modelo borrador (drafter) de decodificación especulativa DFlash 2 para el modelo objetivo Mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario tlwu en Hugging Face y se entrenó desde cero sobre las propias salidas del modelo objetivo, con aproximadamente 1.000 millones de tokens de datos generales y fases posteriores de ajuste en contexto largo, código y contextos agénticos extensos. Propone 15 tokens borrador por paso (bloque de 16, causal dentro del bloque).

No es un modelo autónomo: no genera texto por sí mismo, sino que se ejecuta junto al modelo objetivo, que le proporciona el tokenizador, los embeddings de tokens, la LM head y las características de las capas intermedias. Su interés práctico radica en que acelera la generación del modelo objetivo con muy poca sobrecarga de memoria: 560 millones de parámetros en BF16 (1,12 GB) y una caché KV acotada por ventana deslizante de 2.048 tokens, con unos 11,2 MiB por petición con independencia de la longitud del contexto. La licencia es la Mistral 5 Ecosystem Open Weight License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | 5 capas decodificadoras estilo Qwen3 (q/k RMSNorm, RoPE θ 10.000 sobre posiciones borrador); atención con 16 cabezas de consulta, 2 cabezas KV, dimensión de cabeza 128 y ventana deslizante de 2.048 en todas las capas; MLP con activación SiLU-gated e intermedio de 6.144 |
| Parámetros totales | 560M (checkpoint BF16 de 1,12 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2.048 tokens por capa; el modelo objetivo define el contexto efectivo |
| Tipos de cuantización | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador emplea cinco capas decodificadoras tipo Qwen3 con convoluciones dinámicas por capa (tamaño de kernel 2, grupo 16) en atención y MLP. Consume características del objetivo: lecturas normalizadas de mezclador de las capas 5, 21, 39 y 57, más la lectura final (72), concatenadas (15.360) y proyectadas mediante `fc`. El bloque de borrador tiene 16 filas (el token ancla más 15 posiciones enmascaradas con el token de máscara 999). Incorpora un selector de candidatos de rango 256 y top-K 32 candidatos por posición, que puntúa una retícula de 15 × 32 × 32 de candidatos sucesivos. La configuración DFlash 2 se guarda en `config.json` bajo `dflash_config`; con `tap_mode: readout`, cada identificador de `target_layer_ids` nombra la entrada normalizada del mezclador de esa capa objetivo, y 72 nombra la lectura final que alimenta la LM head.

El entrenamiento es completamente on-policy: NemoChonk generó todas las respuestas (25 % greedy, 75 % muestreadas con T=1 y min-p 0,005). Se estructuró en tres fases: (1) desde cero con 118.167 secuencias y 480,5 millones de tokens (388,5 millones generados), 2 épocas y unos 1.000 millones de tokens vistos en 8.440 pasos; (2) contexto largo con 13.892 rollouts sobre prompts de 1K a 28K tokens en 1.600 pasos; (3) código y agéntico con 109.184 secuencias en 3.899 pasos, incluyendo prompts de programación competitiva, SQL, agentes y trayectorias largas. La descontaminación se hizo con 13-gramas de palabras frente a SPEED-Bench v1.1, LiveCodeBench v6 y los seis conjuntos estándar de evaluación. El objetivo es la KL directa de la distribución T=1 del objetivo hacia el borrador sobre todo el vocabulario, con pesos de posición exp(−(j−1)/7), más una KL restringida a candidatos para el selector; AdamW con calentamiento del 2 % y decaimiento hasta el 5 % del pico.

## Capacidades

- Decodificación especulativa: propone hasta 15 tokens borrador por paso con bloque causal de 16 filas.
- No genera texto de forma autónoma; requiere el modelo objetivo para tokenizador, embeddings y LM head.
- Selector de candidatos con rejilla de 15 × 32 × 32 para puntuar secuencias de borradores sucesivos.
- Caché KV acotada por ventana deslizante: 5.120 bytes por token en BF16, unos 11,2 MiB por petición a cualquier longitud de contexto.
- Entrenado específicamente para contexto largo (1K–28K tokens), finalización de código de repositorio, selección de mejor respuesta e instrucciones sobre documentos largos.
- Entrenado para contextos agénticos extensos (trayectorias de SWE-smith, r2egym, andamiaje de repositorios, nl2bash, etc.).
- No dispone de tool calling, visión, audio ni modo de razonamiento propios: esas capacidades pertenecen al modelo objetivo.

## Casos de uso

- Aceleración de inferencia del modelo objetivo en producción: el borrador se ejecuta junto a NemoChonk-Nano-95B-A7B-Preview para reducir el número de pasos de verificación, con un factor de aceptación (AL) agrupado de 3,094 a T=1,0 y 3,481 en greedy según la model card.
- Servicio de chat multi-turno con concurrencia: con 4 peticiones concurrentes y generación hasta EOS con tope de 8.192 tokens, el borrador mantiene unos 11,2 MiB de caché KV por petición, lo que permite escalar la concurrencia sin inflar la memoria.
- Razonamiento matemático y problemas de competición: en GSM8K, MATH-500 y AIME 2026 obtiene AL de 4,085, 3,116 y 2,480 a T=1,0 respectivamente, por encima de la cabeza MTP del objetivo con 3 tokens borrador.
- Generación de código en pipelines de desarrollo: con AL de 3,081 en HumanEval y 2,948 en MBPP a T=1,0, es adecuado para autocompletado y finalización de repositorio donde la latencia por token es crítica.
- Agentes de larga duración: entrenado con trayectorias agénticas de 2K a 27K tokens, puede acelerar bucles de agente con muchas llamadas sucesivas al modelo objetivo.
- Procesamiento de documentos largos: la fase 2 incluyó continuación de libros, ordenación de secciones y selección de mejor respuesta sobre prompts de hasta 28K tokens, útil en resumen y QA sobre documentos extensos.
- Evaluación comparativa de decodificación especulativa: sirve como referencia reproducible para medir factores de aceptación con la configuración DFlash 2 frente a cabezas MTP u otros borradores.

## Benchmarks y rendimiento

Resultados de aceptación (AL = tokens de salida / pasos de verificación) medidos en ONNX Runtime GenAI Engine sobre H200, 15 tokens borrador por paso, concurrencia 4, esfuerzo de razonamiento alto y generación hasta EOS con tope de 8.192 tokens (16.384 en AIME). T=1,0 usa top-k 20 y top-p 0,95. Se compara con la cabeza MTP propia del objetivo con 3 tokens borrador (MTP-3).

| Conjunto | Llamadas | AL, T=1,0 | AL, greedy | MTP-3 AL, T=1,0 | MTP-3 AL, greedy |
|---|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 4,085 | 4,434 | 2,538 | 2,648 |
| MATH-500 | 500 | 3,116 | 3,479 | 2,554 | 2,703 |
| AIME 2026 | 30 | 2,480 | 3,020 | 2,362 | 2,539 |
| HumanEval | 164 | 3,081 | 3,475 | 2,398 | 2,615 |
| MBPP | 257 | 2,948 | 3,304 | 2,342 | 2,533 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,536 | 2,855 | 2,168 | 2,339 |
| Agrupado (6 conjuntos) | 2.430 | 3,094 | 3,481 | 2,430 | 2,585 |

Notas de la model card: el turno 2 de MT-Bench reproduce la propia respuesta del turno 1; 67 de los prompts comparten tres o más 13-gramas de palabras con un prompt de entrenamiento y eliminarlos cambia el AL agrupado como máximo en 0,005 (3,092 / 3,486). El AL depende del arnés, los prompts y los ajustes de muestreo, por lo que no es comparable entre model cards con configuraciones distintas.

## Requisitos de hardware

- VRAM del borrador: 1,12 GB en BF16 para el checkpoint de 560M parámetros; la caché KV añade unos 11,2 MiB por petición en BF16 gracias a la ventana deslizante de 2.048.
- La memoria dominante es la del modelo objetivo (NemoChonk-Nano-95B-A7B-Preview), no la del borrador; no se dispone de cifras de VRAM del objetivo en la información proporcionada.
- GPU de referencia en las mediciones: H200; el entrenamiento se realizó en 7× H200 (7,9 h + 1,75 h + 3,75 h por fase).
- Encaje en GPU de consumo: no disponible; el borrador por sí solo es pequeño, pero depende del modelo objetivo.
- Motor de despliegue validado: ONNX Runtime GenAI Engine (con caché en anillo). Otros motores como vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles como valores absolutos; el beneficio se expresa como factor de aceptación (AL agrupado de 3,094 a T=1,0 y 3,481 en greedy).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento (AL agrupado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-DFlash2 (este) | 560M (borrador) | Ventana deslizante 2.048; contexto del objetivo | 3,094 (T=1,0) / 3,481 (greedy) | Mistral 5 Ecosystem Open Weight | Hugging Face (tlwu) |
| Cabeza MTP del objetivo (MTP-3) | no disponible | no disponible | 2,430 (T=1,0) / 2,585 (greedy) | La del modelo objetivo | Integrada en el objetivo |
| Otros borradores DFlash 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa publicada es frente a la cabeza MTP-3 del propio modelo objetivo, que el borrador supera en todos los conjuntos evaluados. No hay datos de otros borradores de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El modelo no genera texto por sí solo: sin el modelo objetivo no es funcional.
- Requiere que el motor pase las características correctas: con `tap_mode: readout`, cada entrada de `target_layer_ids` debe ser la entrada normalizada del mezclador de la capa objetivo; si el motor pasa salidas de capa, el borrador recibe características erróneas y el rendimiento se degrada.
- El factor de aceptación depende del arnés, los prompts y los ajustes de muestreo; los valores publicados no son comparables con los de otras model cards.
- Riesgo de alucinación: no aplica de forma directa porque el borrador no produce la salida final, pero una aceptación incorrecta podría degradar la calidad si el motor de verificación no es exacto.
- Sesgos conocidos: no disponibles; el borrador hereda la distribución del modelo objetivo y de los datos on-policy generados por él.
- Idiomas soportados: no disponibles en la información proporcionada.
- Restricciones de licencia: Mistral 5 Ecosystem Open Weight License; es necesario revisar sus términos para uso comercial y redistribución.
- El recuento de parámetros de la ficha de Hugging Face no está verificado; las cifras de tamaño proceden de la model card.
- El modelo se creó y actualizó el 22 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
