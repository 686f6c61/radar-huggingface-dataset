# olnnn/NemoChonk-Nano-95B-EMEANS

## Resumen

NemoChonk-Nano-95B-EMEANS es un conjunto de tres cuantizaciones GGUF del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer de tipo MoE (mixture of experts) de 95.193.471.631 parámetros totales con 6,7B activos y 512 expertos enrutados (10 activos por token), publicado por el usuario olnnn. El modelo base lo desarrolla Mistral AI y emplea expertos enrutados en formato nativo MXFP4.

Las cuantizaciones utilizan un esquema propietario denominado E-Means (tipos EM-MX8, EM-Q3 y EM-Q2_L) que **no funciona con llama.cpp estándar**: requiere un fork específico, `olsn-bit/llama.cpp-emeans` en su versión `v0.6.0-emeans`. El interés de la publicación radica en que ofrece reducciones de tamaño de entre 13,5 y 20 GB frente a los pesos oficiales (58,02 GB) con métricas de KL-divergence y perplejidad medidas de forma explícita en tres niveles de calidad.

Las tres variantes se diferencian por el compromiso calidad/tamaño: EM-MX8 (44,55 GB), EM-SMP (41,33 GB, recomendada por el autor) y EM-Compact (37,81 GB). Todas se han cuantizado sobre una calibración de 163.840 tokens equilibrada en cuatro dominios (texto web, código Python, Alpaca y código políglota), con las capas densas, compartidas y de atención en Q8_0 y embeddings/salida en Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); 512 expertos, 10 activos por token, según la model card |
| Parametros totales | 95.193.471.631 (95,2B) |
| Parametros activos | 6,7B (A7B según el nombre y la model card) |
| Longitud de contexto | No disponible en la información proporcionada; los ejemplos de despliegue usan `-c 32768` y `-c 16384` |
| Tipos de cuantizacion | E-Means propietario: EM-MX8 (MXFP4 nativo en las 8 capas MoE más sensibles + 20 capas EM-Q3), EM-Q3 y EM-Q2_L (en EM-Compact, 14 capas EM-Q3 + 14 capas EM-Q2_L), más Q8_0 en capas densas/compartidas/atención y Q4_0 en embeddings/salida |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tres archivos: EM-MX8 de 44,55 GB, EM-SMP de 41,33 GB y EM-Compact de 37,81 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso de tipo MoE de 95,2B parámetros con 6,7B activos y arquitectura de 512 expertos enrutados, de los cuales se activan 10 por token. Los expertos enrutados operan en precisión nativa MXFP4 en los pesos oficiales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de alineación como RLHF o DPO, ya que la model card disponible describe exclusivamente el proceso de cuantización, no el preentrenamiento.

La innovación técnica del autor es el esquema de cuantización E-Means, con dos elementos propietarios: la técnica **LDLQ + AW-LS** (denominada en la model card "160K balanced 4-domain healed") y una segunda dimensión de reparación en 2D para EM-Compact. La calibración usa 163.840 tokens (80 × 2048) de cuatro dominios equilibrados (`wt2_train`, `python_code`, `alpaca-cleaned` y `polyglot_code`), sin contaminación del conjunto de test y con verificación de `delta_bytes == 0` in-place sobre EM-SMP.gguf. El autor declara haber realizado un A/B en la fase 3 entre LAD y JEPA (LAD puro frente a LAD + JEPA-cos, LAD + JEPA-MSE y JEPA solo, con semillas emparejadas {0,1}) y una auditoría ciega con resultado de 94/100 PASS.

## Capacidades

- Generación de texto en modo conversacional (`conversational` en la model card).
- Razonamiento y generación de código: la evaluación incluye un conjunto específico de código (`official_code.klb`, 3 × 512 tokens) además del conjunto de texto web WT2 (5 × 1024 tokens).
- Capacidad de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada; los idiomas no figuran en los metadatos.
- Modalidades adicionales (visión, audio): no disponible en la información proporcionada.
- Compatibilidad de endpoints: la etiqueta `endpoints_compatible` sugiere compatibilidad con la API de endpoints de Hugging Face.

## Casos de uso

- Despliegue en GPU de 48 GB o más: con EM-SMP (41,33 GB) se puede cargar totalmente en memoria en una A100-80GB o H100 y servir con `llama-server -ngl 99 -c 32768 -fa on`, obteniendo un prefill de 1.539,2 tok/s y una generación de 90,46 tok/s medidos en A100-80GB.
- Servicio en GPU consumer de gama alta: EM-Compact (37,81 GB) permite ejecutar el modelo con offload de los pesos MoE a CPU y caché de expertos en GPU (`-cmoe --moe-cache-mib 6500`), viable en tarjetas de 12 GB o más según las instrucciones del autor.
- Evaluación de cuantizaciones en investigación: el conjunto de datos de la model card (perplejidad, KL-divergence, Top-1 y router match frente a los pesos oficiales) proporciona una referencia reproducible para comparar esquemas de cuantización de MoE en modelos de ~100B.
- Servidores de código en producción con restricciones de VRAM: la variante con mejor fidelidad en código (EM-MX8, PPL 5,1840 y KLD 0,02804 frente a los 5,1981 / 0,0 del oficial) es la opción más indicada cuando el código es la carga predominante.
- Chat conversacional en entornos de memoria acotada: EM-SMP es la variante recomendada por el autor como equilibrio diario, con una pérdida de fidelidad modesta (KLD 0,03916 en WT2) y 16,7 GB menos que los pesos oficiales.
- Experimentación con E-Means y llama.cpp: el repositorio sirve como caso de prueba completo para el fork `llama.cpp-emeans`, incluidos rendimientos comparados de prefill y decodificación.
- Prototipado en CPU o AMD: el fork del motor ofrece binarios para Windows/Linux con soporte de CPU, AMD y NVIDIA sin necesidad de instalar CUDA Toolkit ni ROCm SDK.

## Benchmarks y rendimiento

Evaluación end-to-end en A100-80GB (CUDA `sm_80`) con `llama-perplexity --kl-divergence` frente a los ficheros KL oficiales (`5×1024` para WT2 y `3×512` para código):

| Modelo | Tamano | WT2 PPL | WT2 KLD (menor mejor) | WT2 Top-1 | Code PPL | Code KLD (menor mejor) | Code Top-1 | pp2048 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Oficial MXFP4 + BF16 (referencia) | 58,02 GB | 6,9333 | 0,00000 | 100,00% | 5,1981 | 0,00000 | 100,00% | 1.838,3 | 87,78 |
| EM-MX8 (160K) | 44,55 GB | 7,0534 | 0,03137 | 90,84% | 5,1840 | 0,02804 | 92,55% | 1.645,6 | 91,74 |
| EM-SMP (160K) | 41,33 GB | 7,0970 | 0,03916 | 90,14% | 5,2041 | 0,03524 | 90,85% | 1.539,2 | 90,46 |
| EM-Compact (160K, 2D) | 37,81 GB | 7,2263 | 0,05052 | 89,04% | 5,3373 | 0,04275 | 92,16% | 1.558,6 | 92,69 |
| ISTA GSQ-RCO IQ3_XXS | 37,01 GB | 7,1766 | 0,05382 | 88,22% | 5,3226 | 0,04360 | 90,33% | 1.901,5 | 98,34 |

Segunda tabla, con vocabulario de 262K en PyTorch (el autor advierte de no mezclarla con la medición anterior) y capas no MoE en BF16:

| Variante | Tamano | WT2 KLD | WT2 Top-1 | Code KLD | Code Top-1 | Router Agree |
|---|---:|---:|---:|---:|---:|---:|
| EM-MX8 | 44,55 GB | 0,0254 | 93,00% | 0,0140 | 96,42% | 93,52% |
| EM-SMP | 41,33 GB | 0,0342 | 92,32% | 0,0200 | 95,27% | 92,64% |
| EM-Compact | 37,81 GB | 0,0476 | 91,65% | 0,0282 | 93,71% | 91,85% |
| ISTA IQ3_XXS | 37,01 GB | 0,0488 | 90,28% | 0,0280 | 94,46% | 90,98% |
| Strata Ultra | 50,70 GB | 0,0264* | 91,89% | 0,0036* | 98,44% | no disponible |
| Strata Compact | 38,15 GB | 0,1421* | 82,13% | 0,0399* | 93,13% | no disponible |

\* Mediciones end-to-end con top-64 LB, según la model card.

Datos de velocidad adicionales de los tres E-Means en `v0.6.0-emeans` (MIN_TOK=128): EM-MX8 con pp512 = 1.628,9 ± 17,1 y tg128 = 91,74 ± 0,26; EM-SMP con pp512 = 1.523,4 ± 16,3 y tg128 = 90,46 ± 0,20; EM-Compact con pp512 = 1.545,9 ± 16,8 y tg128 = 92,69 ± 0,24.

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de tarea en la información disponible.

## Requisitos de hardware

- VRAM para carga completa: al menos 48 GB según el propio ejemplo del autor (`Full GPU (48 GB+ VRAM)`); los pesos ocupan 44,55 GB (EM-MX8), 41,33 GB (EM-SMP) o 37,81 GB (EM-Compact), más el espacio de contexto y la caché KV.
- GPU recomendadas: A100-80GB y H100 para carga total; los benchmarks de la model card se midieron en A100-80GB con CUDA `sm_80`. El motor ofrece binarios para NVIDIA, AMD y CPU.
- GPU consumer: sí es posible con la combinación de offload de expertos MoE a CPU y caché de expertos en GPU (`-cmoe --moe-cache-mib 6500`); el autor menciona explícitamente el caso de una GPU de 12 GB o más con EM-Compact.
- Opciones de despliegue: exclusivamente `llama.cpp-emeans` (fork `olsn-bit/llama.cpp-emeans`, release `v0.6.0-emeans`), con binarios precompilados para Windows y Linux sin CUDA Toolkit ni ROCm SDK. No es compatible con `llama.cpp` estándar, vLLM, Ollama ni TGI.
- Latencia y throughput estimados en A100-80GB: prefill de 1.539 a 1.646 tok/s con ventana de 2048; generación de 90,5 a 92,7 tok/s. El prefill de EM-SMP mejora 3,10× frente a la versión anterior del motor (496,7 tok/s).

## Comparativa con modelos similares

| Modelo | Tamano | WT2 KLD | Code KLD | Router Agree | Licencia | Motor |
|---|---:|---:|---:|---:|---|---|
| EM-MX8 (este) | 44,55 GB | 0,03137 | 0,02804 | 93,52% | Apache-2.0 | llama.cpp-emeans |
| EM-SMP (este) | 41,33 GB | 0,03916 | 0,03524 | 92,64% | Apache-2.0 | llama.cpp-emeans |
| EM-Compact (este) | 37,81 GB | 0,05052 | 0,04275 | 91,85% | Apache-2.0 | llama.cpp-emeans |
| ISTA GSQ-RCO IQ3_XXS | 37,01 GB | 0,05382 | 0,04360 | 90,98% | No disponible | No disponible |
| Strata Ultra | 50,70 GB | 0,0264* | 0,0036* | no disponible | No disponible | No disponible |
| Strata Compact | 38,15 GB | 0,1421* | 0,0399* | no disponible | No disponible | No disponible |
| Oficial MXFP4 + BF16 | 58,02 GB | 0,00000 | 0,00000 | 100% (referencia) | Apache-2.0 | llama.cpp estándar |

\* Valores end-to-end con top-64 LB. Frente a Strata Compact, EM-Compact ofrece un KLD de WT2 casi tres veces menor con un tamaño prácticamente idéntico. Frente a ISTA IQ3_XXS, las tres variantes E-Means mejoran el KLD en ambos dominios, aunque ISTA presenta mayor velocidad de prefill (1.901,5 tok/s frente a 1.539–1.646).

## Limitaciones y advertencias

- **Compatibilidad de motor**: los GGUF no funcionan en llama.cpp estándar; sin el fork `llama.cpp-emeans` v0.6.0 o posterior, los ficheros son inutilizables. Esto condiciona cualquier integración existente basada en llama.cpp, Ollama o vLLM.
- **Licencia**: los pesos del modelo base se publican como Apache-2.0, pero la información sobre atribuciones o avisos adicionales del fork de cuantización no está disponible; conviene revisar los términos del repositorio antes de uso comercial.
- **Idiomas**: no se declara ningún idioma soportado en los metadatos. No debe asumirse un buen rendimiento multilingüe sin evaluarlo.
- **Riesgo de alucinación**: no disponible en la información proporcionada; no se han publicado evaluaciones de sesgo, toxicidad o robustez.
- **Deriva de calidad**: las mediciones muestran un Top-1 de coincidencia con los logits oficiales de entre el 89% y el 93%, es decir, existe degradación medible frente a los pesos completos; en tareas de código sensible conviene validar con la variante EM-MX8.
- **Reproducibilidad de benchmarks**: la model card advierte explícitamente de que las mediciones en PyTorch con vocabulario de 262K no deben mezclarse con las mediciones end-to-end de Roland CUDA; los números no son directamente comparables entre tablas.
- **Adopción mínima**: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el conjunto de cuantizaciones E-Means no parece contar con validación independiente fuera de la auditoría declarada por el propio autor (94/100 PASS).
- **Contexto no documentado**: no se especifica la longitud máxima de contexto soportada por el modelo base; los valores de `-c 32768` y `-c 16384` de los ejemplos son ajustes de despliegue, no una especificación verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olnnn/NemoChonk-Nano-95B-EMEANS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor llama.cpp-emeans (release v0.6.0-emeans): https://github.com/olsn-bit/llama.cpp-emeans/releases/tag/v0.6.0-emeans
- Repositorio llama.cpp-emeans: https://github.com/olsn-bit/llama.cpp-emeans
- Fichero EM-MX8: https://huggingface.co/olnnn/NemoChonk-Nano-95B-EMEANS/resolve/main/NemoChonk-Nano-95B-EM-MX8.gguf
- Fichero EM-SMP: https://huggingface.co/olnnn/NemoChonk-Nano-95B-EMEANS/resolve/main/NemoChonk-Nano-95B-EM-SMP.gguf
- Fichero EM-Compact: https://huggingface.co/olnnn/NemoChonk-Nano-95B-EMEANS/resolve/main/NemoChonk-Nano-95B-EM-Compact.gguf
