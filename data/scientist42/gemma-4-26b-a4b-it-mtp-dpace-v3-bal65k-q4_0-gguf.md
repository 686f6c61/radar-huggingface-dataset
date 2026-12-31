# Scientist42/gemma-4-26B-A4B-it-mtp-dpace-v3-bal65k-Q4_0-GGUF

## Resumen

El artefacto `Scientist42/gemma-4-26B-A4B-it-mtp-dpace-v3-bal65k-Q4_0-GGUF` no es un modelo de lenguaje completo, sino un *drafter* de Multi-Token Prediction (MTP) de 4 capas y 277 MiB en formato GGUF, distribuido por el usuario Scientist42 como complemento para decodificación especulativa sobre `google/gemma-4-26B-A4B-it` (y su variante cuantizada con QAT). Resuelve un problema muy concreto de `llama.cpp`: cuando el drafter recorta su cabeza de salida a 65.536 filas sin mapa `d2t`, solo conserva los IDs más bajos del rango Latin-1 y pierde hasta un 15,23 % de tokens alemanes (OOV), lo que rompe la cadena de aceptación y anula la aceleración.

La contribución del autor es un mapa entero `d2t` equilibrado de 65.536 filas que cubre inglés, alemán, código, matemáticas, JSON y tokens STEM, reduciendo el OOV alemán al 2,73 % sin aumentar la VRAM ni los FLOPs del drafter. La decodificación especulativa con rechazo exacto garantiza una distribución de salida idéntica a la del modelo objetivo (TVD = 0), de modo que la mejora es de rendimiento y no de calidad.

Es relevante ahora porque permite obtener ganancias de throughput de entre el 10 % y el 15 % en alemán y hasta 1,49x sobre decodificación plana a 128 tokens de contexto con un único RTX 3090, sin tocar los pesos del modelo objetivo ni sacrificar cobertura multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MTP de 4 capas como drafter de decodificacion especulativa (selector `--spec-type draft-mtp` en llama.cpp); modelo objetivo Gemma-4-26B-A4B-it, arquitectura no detallada en la informacion disponible |
| Parametros totales | 66.649.600 parametros (metadatos del Hub; corresponde al drafter, no al modelo objetivo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens declarados en el drafter (`context_length = 262,144`); validado hasta 57,3K tokens en las pruebas del autor |
| Tipos de cuantizacion | Q4_0 (artefacto principal); el modelo objetivo recomendado usa UD-Q4_K_XL y el autor cita KV cache en Q8_0 (`-ctk q8_0 -ctv q8_0 -ctkd q8_0 -ctvd q8_0`) |
| Idiomas soportados | en, de (segun la model card y los tags); el mapa `d2t` cubre tambien codigo, matematicas, JSON y STEM |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: tamano del repo 0,6 GB; descargas 744; likes 1; creado el 2026-12-25 y actualizado el 2026-12-28. Modelos base declarados: `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` y `google/gemma-4-26B-A4B-it`.

## Arquitectura y entrenamiento

El drafter es una red de 4 capas que predice varios tokens hacia delante (horizonte K, con K=3 como valor recomendado por el autor) y que el modelo objetivo verifica en una sola pasada hacia delante por lotes sobre las K+1 posiciones. El rechazo exacto garantiza TVD = 0: los pesos del modelo objetivo no se modifican y la distribución final es matemáticamente idéntica a la decodificación sin especulación. La cabeza de salida está proyectada sobre un subconjunto de 65.536 filas del vocabulario objetivo de V = 262.144 tokens, con ancho oculto d = 2.816.

La innovación técnica principal es sustituir el recorte ascendente por defecto de `llama.cpp` (que conserva únicamente los IDs más bajos, hasta `token_id <= 94.298`) por un mapa `d2t` entero equilibrado entre dominios. Con Q4_0 a 0,5625 bytes por peso, la cabeza completa de 262.144 filas mueve unos 396 MiB por paso de borrador (1,19 GiB por los tres pasos con K=3), frente a unos 99 MiB con la cabeza compacta de 65.536 filas (4x menos tráfico). Mantener la matriz en 65.536 x 2.816 evita el sobrecoste de ancho de banda de `lm_head` que penaliza a inglés y código en un 3,65 %. No se detalla en la información disponible el proceso de entrenamiento del drafter (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Acelerar la generación de texto del modelo objetivo `gemma-4-26B-A4B-it-qat` mediante decodificación especulativa MTP con rechazo exacto y salida sin pérdida de calidad.
- Borrador multilingüe con cobertura equilibrada de inglés, alemán, código, matemáticas, JSON y tokens STEM mediante el mapa `d2t` embebido.
- Reducir el OOV alemán del 15,23 % al 2,73 % manteniendo la precisión Top-1 alemana en k=1 (70,12 % frente a 61,52 % del baseline ascendente y 71,68 % de la referencia completa de 262K).
- Escalado estable con el contexto: la aceptación aguantan sin caída desde 128 hasta 57,3K tokens (3,05 a 3,28 tokens por ronda) y el artefacto declara ventana de 262.144 tokens.
- Uso en decodificación codiciosa (temperatura 0) y con muestreo por defecto (T=1.0, k=64, p=0.95).
- Incluye un sidecar opcional `g4_26b_dpace_v3_d2t_bal65k_sidecar.gguf` de 37 MiB con el mismo mapa `d2t`, para separar la tabla del drafter principal.

## Casos de uso

- Inferencia de baja latencia en residencia local con `llama-server`: cargar el modelo objetivo `gemma-4-26B-A4B-it-qat-UD-Q4_K_XL.gguf` y añadir el drafter con `-md`, logrando un 1,49x de velocidad de decodificación a 128 tokens de contexto y manteniendo calidad exacta.
- Despliegue multilingüe alemán-inglés: el mapa `d2t` equilibrado elimina 12,5 puntos de OOV alemán y sube la aceptación E[tau_4] de 2,284 a 2,641, con +10,12 % de tok/s en prosa alemana codiciosa frente al baseline ascendente.
- Generación de código y JSON en pipelines de agentes: en el conjunto EN_CODE el rendimiento se mantiene plano (−0,09 % frente al ascendente) y supera en +4,10 % a la referencia de 262K, por lo que el artefacto no penaliza cargas de trabajo técnicas.
- Contextos largos (RAG con ventanas de decenas de miles de tokens): la aceptación se mantiene en 3,05–3,28 tokens por ronda hasta 57,3K tokens sin caída medible, adecuada para rescate documental extenso.
- Servidor compartido en una GPU de gama de consumo: el drafter ocupa 277 MiB en Q4_0 (más 37 MiB si se usa sidecar) y permite acelerar sobre un único RTX 3090 de 24 GB con KV cache cuantizada en Q8_0 y `VmSwap = 0 kB`.
- Integración con el ecosistema Hugging Face y llama.cpp: formato GGUF estándar, compatible con `--jinja` para plantillas de chat y cuantizaciones del modelo objetivo disponibles en Unsloth.
- Comparativas reproducibles de técnicas de decodificación especulativa: las pruebas AB/BA contrabalanceadas con 6 pares y p = 0,0312 sirven como plantilla metodológica para validar otras variantes de drafter.

## Benchmarks y rendimiento

Los datos siguientes son los publicados por el autor en la model card. Ningún otro resultado de benchmarks (MMLU, HumanEval, GSM8K, etc.) está disponible en la información proporcionada.

### Vocabulario y aceptación (N = 2.048 tokens retenidos)

| Métrica | Ascendente 65K baseline | Equilibrado 65K (este artefacto) | Referencia completa 262K |
|---|---:|---:|---:|
| OOV en prosa alemana | 15,23 % | 2,73 % | 0,00 % |
| Precisión Top-1 alemana (k=1) | 61,52 % | 70,12 % (+8,59 pp) | 71,68 % |
| E[tau_4] en prosa alemana | 2,284 | 2,641 (+15,65 %) | 2,728 |
| Delta no alemán (código/matemáticas/JSON) | 0,00 pp | −0,39 a +0,39 pp | 0,00 pp |

### Puerta AB/BA contrabalanceada (6 pares)

| Conjunto de prompts | Modo | Ascendente 65K | Equilibrado 65K | Referencia 262K | Diferencia frente a ascendente |
|---|---|---:|---:|---:|---:|
| Prosa alemana (DE_PURE) | Greedy (temp=0) | 318,90 tok/s | 351,17 tok/s | 339,22 tok/s | +10,12 % (6/6, p=0,0312) |
| Mezcla alemán/inglés (DE_MIX) | Greedy | 344,20 tok/s | 364,83 tok/s | 352,36 tok/s | +5,99 % (6/6, p=0,0312) |
| Inglés y código (EN_CODE) | Greedy | 504,08 tok/s | 503,61 tok/s | 483,79 tok/s | −0,09 % (plano; +4,10 % frente a 262K) |
| Prosa alemana (DE_PURE) | T=1,0, k=64, p=0,95 | 351,19 tok/s | 380,02 tok/s | n/a | +8,22 % (6/6, p=0,0312) |
| Mezcla alemán/inglés (DE_MIX) | T=1,0, k=64, p=0,95 | 323,53 tok/s | 340,34 tok/s | n/a | +5,20 % (6/6, p=0,0312) |
| Inglés y código (EN_CODE) | T=1,0, k=64, p=0,95 | 460,86 tok/s | 461,18 tok/s | n/a | +0,08 % (plano) |

### Aceptación en contexto largo (K=3, greedy)

| Longitud de contexto | Decodificación plana (tok/s) | Equilibrado 65K K=3 (tok/s) | Aceleración | E[tau] medido |
|---:|---:|---:|---:|---:|
| 128 | 326,28 | 487,17 | 1,49x | 3,20 |
| 16,4K | 277,77 | 380,77 | 1,37x | 3,2 (sin dato completo) |

Instalación de medida reportada: RTX 3090 de 24 GB, KV cache en Q8_0, `VmSwap = 0 kB`.

## Requisitos de hardware

- VRAM del drafter: 277 MiB en Q4_0; 37 MiB adicionales si se usa el sidecar `g4_26b_dpace_v3_d2t_bal65k_sidecar.gguf`.
- VRAM total: depende del modelo objetivo, no del drafter. Las pruebas del autor se ejecutaron con un RTX 3090 de 24 GB y el objetivo `gemma-4-26B-A4B-it-qat-UD-Q4_K_XL.gguf` con KV cache en Q8_0 y `VmSwap = 0 kB`.
- GPU recomendadas: por los datos disponibles, RTX 3090 de 24 GB es la única configuración valida documentada. No hay datos para A100, H100 ni otras consumer GPUs.
- Cabe en consumer GPU: si, al menos en la arquitectura de 24 GB probada por el autor (RTX 3090). No se han publicado pruebas en GPUs de 8, 12 o 16 GB.
- Opciones de despliegue: `llama.cpp` en modo servidor (`llama-server`) con los parámetros `--spec-type draft-mtp --spec-draft-n-max 3 --spec-draft-p-min 0`, `-ngl 99 -ngld 99`, `-fa on`, `-ctk q8_0 -ctv q8_0 -ctkd q8_0 -ctvd q8_0`, `-c 32768` y `--jinja`. No hay datos para vLLM, TGI u Ollama.
- Latencia y throughput estimados: hasta 504 tok/s en codificación greedy de inglés y código, 487 tok/s a 128 tokens de contexto con K=3 (1,49x sobre decodificación plana), 351–380 tok/s en prosa alemana según modo de muestreo, todo sobre RTX 3090.

## Comparativa con modelos similares

| Aspecto | Este drafter equilibrado 65K | Drafter ascendente 65K (baseline) | Drafter completo 262K |
|---|---|---|---|
| Parametros / tamaño | 277 MiB, cabeza de 65.536 filas | Cabeza compacta por defecto (65.536 filas ascendentes) | Cabeza completa 262.144 filas (~396 MiB por paso) |
| OOV en alemán | 2,73 % | 15,23 % | 0,00 % |
| Top-1 alemana k=1 | 70,12 % | 61,52 % | 71,68 % |
| E[tau_4] alemán | 2,641 | 2,284 | 2,728 |
| Velocidad en alemán (greedy) | 351,17 tok/s | 318,90 tok/s | 339,22 tok/s |
| Velocidad en inglés/código | 503,61 tok/s | 504,08 tok/s | 483,79 tok/s |
| Coste en VRAM extra | +0 MiB frente al ascendente | 0 | Mayor ancho de banda de `lm_head` |
| Licencia | apache-2.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face, GGUF | integrado en llama.cpp (sin mapa `d2t`) | no disponible como artefacto separado |

No se han documentado modelos comparables fuera de estas tres variantes del mismo drafter.

## Limitaciones y advertencias

- No es un modelo autónomo: no puede generar texto por sí solo, requiere el modelo objetivo `gemma-4-26B-A4B-it` o su variante QAT en GGUF y un `llama.cpp` que soporte `--spec-type draft-mtp`.
- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgo del drafter.
- Riesgo de alucinación: la decodificación especulativa tiene TVD = 0, por lo que el texto final conserva exactamente la distribución del modelo objetivo; la alucinación no se atenúa ni se agrava por el drafter, pero tampoco se corrige.
- Cobertura de idiomas declarada solo en inglés y alemán; el resto de idiomas del vocabulario del modelo objetivo no está validado en el mapa `d2t`.
- El rendimiento medido corresponde a una única GPU (RTX 3090) con Q8_0 KV y hasta 16,4K tokens de contraste completo; los datos de contexto muy largo son parciales en la model card (la tabla aparece truncada en 57,3K).
- La validación estadística se hace sobre 6 pares con p = 0,0312, un diseño contrabalanceado pequeño; cambios de versión de `llama.cpp` o de archivo MMProj/KV cache pueden alterar los resultados.
- Licencia apache-2.0 declarada por el autor del drafter, pero el modelo subyacente Gemma tiene sus propias condiciones de uso; revisar la combinación antes de uso comercial.
- Verificar las sumas SHA-256 publicadas antes de desplegar; el archivo principal se llama `mtp-gemma-4-26B-dpace-v3-d2t-bal65k-Q4_0.gguf` mientras el repositorio tiene ID con `bal65k-Q4_0-GGUF`.

## Enlaces

- Hugging Face: https://huggingface.co/Scientist42/gemma-4-26B-A4B-it-mtp-dpace-v3-bal65k-Q4_0-GGUF
- Modelo base (QAT): `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`
- Modelo base (instruido): `google/gemma-4-26B-A4B-it`
- Referencia de cuantizaciones del objetivo citada en la model card: `unsloth/gemma-4-26B-A4B-it-qat-GGUF` (`gemma-4-26B-A4B-it-qat-UD-Q4_K_XL.gguf`)
- `llama.cpp` (upstream, sin enlace específico proporcionado en la información disponible)
- Suma SHA-256 del drafter principal: `6eb378821ed03361e541f1dc4b049f58fcc70d7f5a4758c1217e9640f7e28d94`
- Suma SHA-256 del sidecar: `2bb3303021899926f9fd0d6cdbb686e305efc0167d3f4e1c306bbaf8b47625f2`
