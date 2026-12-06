# RaccedAI/Qwen3.8-Flash-Next-Draft-0.8B

## Resumen

Qwen3.8-Flash-Next-Draft-0.8B es un modelo borrador (*draft model*) para decodificación especulativa, desarrollado por RaccedAI como fine-tune del modelo base Qwen3.5-0.8B. Su función no es generar texto de forma autónoma, sino predecir los siguientes tokens que producirá el modelo objetivo Qwen3.8-Flash-Next (un modelo de 180B), acelerando así la inferencia mediante decodificación especulativa. Se distribuye como un fine-tune comunitario, no como un lanzamiento oficial del equipo Qwen.

El modelo se ha entrenado sobre las distribuciones de siguiente token del propio Flash-Next a lo largo de 22,2 millones de tokens generados en respuesta a 24 tipos de prompt distintos. Comparte vocabulario, tokenizador y plantilla de chat con el modelo objetivo, lo que permite integrarlo directamente en llama.cpp como borrador de Flash-Next sin adaptaciones. Con 752 millones de parámetros, está diseñado para ejecutarse en paralelo al modelo grande consumiendo recursos mínimos.

Su relevancia radica en la ganancia medida en tokens aceptados por pase: entre un 2% y un 3% más que el borrador estándar (el Qwen3.5-0.8B sin fine-tune) en texto ordinario, y alrededor de un 8% más cuando el modelo objetivo activa el modo de razonamiento. No obstante, el propio autor advierte que en la práctica la aceleración neta depende en gran medida de la configuración de llama.cpp y del hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM, sin la torre de visión del modelo base) |
| Parámetros totales | 752.393.024 (752M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (568 MB), Q8_0 (812 MB), BF16 (1,52 GB), float32 (3,01 GB) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-0.8B, del que hereda la arquitectura y al que se le ha eliminado la torre de visión del modelo base. Los pesos en `model.safetensors` se cargan en transformers como `Qwen3_5ForCausalLM` en float32. Comparte con el modelo objetivo Qwen3.8-Flash-Next el vocabulario, el tokenizador y la plantilla de chat, condición necesaria para que opere como borrador en decodificación especulativa.

El entrenamiento consistió en una destilación sobre las distribuciones de siguiente token que Flash-Next produjo a lo largo de 22,2 millones de tokens, en respuesta a 24 tipos de prompt distintos. El corpus de entrenamiento combina catorce datasets: WildChat-1M, orca-agentinstruct-1M-v1, ultrachat_200k, Magicoder-OSS-Instruct-75K, oasst2, NuminaMath-CoT, Nemotron-Post-Training-Dataset-v1, smoltalk, aya_dataset, gsm8k, databricks-dolly-15k, billsum, synthetic_text_to_sql y rag-dataset-12000. La cuantización Q4_K_M se generó con una matriz de importancia calculada a partir de 400.000 tokens de prompts de entrenamiento y las respuestas de Flash-Next, empleando además las precisiones por tensor del Q4_K_M de bartowski del modelo base. No se detalla si hubo fases de RLHF o DPO.

## Capacidades

- Predicción de siguiente token especializada en imitar la salida de Qwen3.8-Flash-Next, no generación de texto autónoma.
- Decodificación especulativa: propone borradores de tokens que el modelo objetivo verifica y acepta o rechaza.
- Compatibilidad directa con llama.cpp como borrador de Flash-Next, incluyendo las flags `--spec-type draft-simple`, `--spec-draft-n-max` y `--spec-draft-p-min`.
- Carga en transformers mediante `Qwen3_5ForCausalLM` para otros runtimes.
- Manejo de 24 tipos de prompt distintos, incluyendo conversación, código, matemáticas, resumen, text-to-SQL y RAG.
- Mejora específica en modo de razonamiento del objetivo (thinking): alrededor de un 8% más de tokens aceptados por pase.
- No es un modelo de chat: no debe usarse de forma aislada.

## Casos de uso

- Aceleración de inferencia de Qwen3.8-Flash-Next en producción: se despliega junto al modelo objetivo en llama.cpp para reducir el número de pases necesarios por token generado, con ganancias de entre el 2% y el 8% en tokens aceptados según el tipo de texto.
- Servidores de chat de alto tráfico con modo thinking: cuando el modelo objetivo razona, el borrador aporta su mayor ventaja (7,7%–8,0% más de tokens por pase), lo que resulta adecuado para asistentes que priorizan calidad de razonamiento.
- Despliegue en hardware con VRAM limitada: al ocupar solo 568 MB en Q4_K_M, el borrador puede convivir con el modelo de 180B cuantizado sin desplazar memoria del objetivo.
- Generación de código asistida: el entrenamiento incluye Magicoder-OSS-Instruct-75K y synthetic_text_to_sql, lo que lo hace útil como borrador en pipelines de autocompletado y generación de código sobre Flash-Next.
- Resumen de documentos largos: el corpus incluye billsum y CNN/DailyMail en las pruebas de validación, escenario donde el borrador mantiene ganancias sobre el stock.
- Pipelines de RAG: con rag-dataset-12000 en el entrenamiento, el borrador está optimizado para respuestas basadas en contexto recuperado, reduciendo la latencia en sistemas de pregunta-respuesta documental.
- Evaluación comparativa de estrategias de decodificación especulativa: sirve como referencia para medir el impacto de distintos parámetros (`--spec-draft-n-max`, `--spec-draft-p-min`) en la tasa de aceptación.

## Benchmarks y rendimiento

Tokens por pase sobre 899 respuestas a prompts de los 24 tipos (conjunto held-out). Cada pase del objetivo rinde entre 1 y 5 tokens; se compara el token más probable del borrador con el token que escribió el objetivo.

| Archivo de borrador | Greedy | Temp. 1.0, top-p 0.95, top-k 20 | Igual, thinking activado | Temp. 0.7, top-p 0.8, top-k 20 |
|---|---|---|---|---|
| Respuestas evaluadas | 320 | 320 | 136 | 123 |
| Qwen3.5-0.8B stock, Q4_K_M | 2,826 | 2,667 | 2,402 | 2,843 |
| **Este borrador, Q4_K_M** | **2,908** (+2,9%) | **2,725** (+2,2%) | **2,587** (+7,7%) | **2,904** (+2,2%) |
| Qwen3.5-0.8B stock, Q8_0 | 2,864 | 2,696 | 2,423 | 2,873 |
| **Este borrador, Q8_0** | **2,938** (+2,6%) | **2,751** (+2,0%) | **2,617** (+8,0%) | **2,932** (+2,1%) |

En servidor en vivo (llama-server b12675), con 4 tokens borrador por pase, se aceptó el 49,8% de los 35.536 tokens propuestos sobre 96 prompts held-out. Con borradores de hasta 8 tokens que terminan cuando la certeza del borrador cae por debajo del 90%, se aceptó el 91,1% de los 17.904 propuestos. En un segundo conjunto held-out de seis tipos, el Q4_K_M supera al stock de bartowski en un 2,7% con decodificación greedy y sampler por defecto (398 respuestas), y en un 7,3% con thinking (230 respuestas).

## Requisitos de hardware

- VRAM estimada para el borrador: 568 MB en Q4_K_M, 812 MB en Q8_0, 1,52 GB en BF16 y 3,01 GB en float32.
- El borrador se suma a la VRAM del modelo objetivo (Qwen3.8-Flash-Next de 180B), por lo que el requisito real es el del objetivo más aproximadamente 0,6 GB.
- GPU recomendadas: depende del objetivo; el borrador en sí cabe en cualquier GPU consumer. Para servir Flash-Next se necesitan configuraciones multi-GPU de gama alta (A100, H100 o equivalentes).
- Cabe en GPU consumer: sí, el borrador por sí solo; el objetivo de 180B no.
- Opciones de despliegue: llama.cpp (llama-server, build b12675 o posterior; b12110 no carga los archivos), transformers con `Qwen3_5ForCausalLM`.
- Latencia y throughput: el autor reporta que, en su máquina de referencia, llama.cpp ejecutó el objetivo a 0,70 de su velocidad con este borrador bajo las flags recomendadas, y a la mitad de su velocidad con 4 tokens en cada pase. No se aportan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Draft-0.8B | 752M | Borrador fine-tuneado para Flash-Next | no disponible | qwen-community-1.0 | Hugging Face |
| Qwen3.5-0.8B (stock) | ~0,8B | Borrador genérico sin fine-tune | no disponible | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next | 180B | Modelo objetivo | no disponible | no disponible | Hugging Face |

La comparación directa con el stock Qwen3.5-0.8B muestra la ventaja del fine-tune: +2,9% en greedy y +7,7% en thinking con Q4_K_M. No se dispone de datos de otros borradores específicos para Flash-Next.

## Limitaciones y advertencias

- No es un modelo de chat ni debe usarse de forma aislada; su única función es servir como borrador de Qwen3.8-Flash-Next.
- Es un fine-tune comunitario, no un lanzamiento oficial del equipo Qwen; el soporte y la validación corren a cargo del autor.
- La aceleración neta es modesta y puede ser negativa si se configura mal: con 4 tokens en cada pase, el autor midió una caída a la mitad de velocidad del objetivo.
- Requiere llama.cpp build b12675 o posterior; la build b12110 no carga los archivos GGUF.
- Los intervalos de confianza de las ganancias son amplios (±0,3 a ±0,6 puntos, ±0,9 con thinking), por lo que las mejoras en texto ordinario son pequeñas en términos absolutos.
- La licencia qwen-community-1.0 impone restricciones que deben revisarse antes de uso comercial; la model card la etiqueta como "other".
- No se especifican los idiomas soportados ni la longitud de contexto.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un borrador, los errores se filtran por la verificación del objetivo, pero pueden afectar a la tasa de aceptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RaccedAI/Qwen3.8-Flash-Next-Draft-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF del objetivo (bartowski): https://huggingface.co/bartowski/Qwen3.8-Flash-Next-GGUF
- GGUF del base (bartowski): https://huggingface.co/bartowski/Qwen_Qwen3.5-0.8B-GGUF
- Dataset CNN/DailyMail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Paper referenciado (arXiv): 2602.23881
