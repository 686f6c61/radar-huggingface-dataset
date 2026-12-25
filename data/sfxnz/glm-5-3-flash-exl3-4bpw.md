# sfxnz/GLM-5.3-Flash-EXL3-4bpw

## Resumen

GLM-5.3-Flash-EXL3-4bpw es una cuantización comunitaria del modelo zai-org/GLM-5.3-Flash-BF16, publicada por el usuario sfxnz. Se trata de un modelo MoE (mixture of experts) multimodal de tipo image-text-to-text, con 87.811 millones de parámetros totales y una arquitectura denominada glm5_next en los metadatos. La cuantización solo afecta a los expertos enrutados (43 capas × 288 expertos × 3 proyecciones, 37.152 proyecciones en total), codificados en EXL3 a 4 bits sobre el codebook `mcg`; el resto de tensores (embeddings, LM head, atención, capas densas 0-2, expertos compartidos, routers, normas y torre de visión) se copian byte a byte desde la fuente BF16.

El objetivo de esta versión es servir el modelo en configuraciones de dos DGX Spark (GPU GB10) con el motor TensorFold 1.2.2, reduciendo el peso de 598,5 GiB (BF16) a unos 175,6 GB en 120 shards. Incluye además soporte de MTP (multi-token prediction) y de vision, con una ventana de contexto extensa que, según la model card, permite pruebas con agujas de 250K y 500K tokens.

Es relevante ahora porque demuestra un flujo reproducible para ejecutar un MoE de gran tamaño en hardware local de dos nodos, con métricas verificadas en el repositorio de la receta: arranque en caliente de 37,9 s, TTFT corto de 134,8 ms y decodificación de 40,30 tok/s en un solo flujo con temperatura estricta de 1,0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer, perfil glm5_next) con MTP y torre de visión |
| Parametros totales | 87.811.119.966 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor nominal; la model card reporta pruebas correctas con agujas de 250K y 500K tokens y un pool KV de hasta 4,00M tokens |
| Tipos de cuantizacion | EXL3 4,00 bpw sobre codebook `mcg` en los expertos enrutados; el resto en BF16 y F32; opcionalmente TensorFold puede empaquetar capas densas y head a 8 bits al cargar (`TF_GLM_DENSE_BITS=8`, `TF_GLM_HEAD_BITS=8`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería declarada: tensorfold), 120 shards, 175.642.102.880 bytes |

## Arquitectura y entrenamiento

La arquitectura es un MoE multimodal con perfil `glm5_next`, según los tags y los metadatos del modelo base GLM-5.3-Flash-BF16. La cuantización conserva el diseño original: 288 expertos enrutados por capa en las capas 3 a 44, cada uno con `gate_proj`, `up_proj` y `down_proj`, más los expertos de la capa MTP (capa 45). Estos expertos se almacenan en EXL3 a 4,00 bpw con `trellis` en I16, `suh` y `svh` en F16 y un marcador `mcg` en I32. Los tensores de embedding, LM head, atención, capas densas 0 a 2, expertos compartidos, routers, normas y la torre de visión mantienen los bytes BF16/F32 de la fuente, con 1.618 tensores no expertos verificados como idénticos byte a byte.

No hay información sobre el corpus de entrenamiento original, número de tokens, uso de RLHF o DPO del modelo base. Sí se documenta el proceso de producción de esta cuantización: obtenida con exllamav3 v1.6.6 y un ensamblador propio a partir de fuentes con licencia MIT sobre la revisión `f9fed3bbc82291073373d67452e9f25317ef7577` del modelo base. El `config.json` añade un bloque `quantization_config` con `quant_method: "exl3"`, `bits: 4`, `codebook: "mcg"` y `head_bits: 16`. Se advierte que TensorFold 1.2.2 exige que `bits` sea el entero JSON 4, por lo que rechazaría el `4.0` que escribe exllamav3 de serie.

## Capacidades

- Generación de texto conversacional y de tipo base, con plantilla de chat incluida (`chat_template.jinja`).
- Capacidades de visión y entrada image-text-to-text (pipeline declarado y torre de visión preservada en BF16).
- Soporte de MTP (multi-token prediction) en la capa 45.
- Contexto largo: la model card reporta pruebas de needles a 250K y 500K tokens y un pool KV de hasta 4,00M tokens en la configuración de dos DGX Spark.
- Soporte de servidor compatible con OpenAI (`/v1`, modelo `glm-5.3-flash`).
- Más de 8 peticiones concurrentes (la receta fija 8 por defecto).
- Capacidades de razonamiento controlado: la model card cita modos "thinking off" en sus mediciones, lo que implica modo de pensamiento configurable.
- Idiomas y function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en clúster de dos DGX Spark: el flujo `./run.sh` de la receta despliega TensorFold 1.2.2, descarga el pack y expone una API de estilo OpenAI; adecuado para equipos con dos GB10 unidos por cable directo que quieren ejecutar un MoE multitarea sin nube.
- Análisis multimodal de documentos: al conservar la torre de visión y el pipeline image-text-to-text, el modelo puede recibir imágenes junto con texto; útil para extracción y Q&A sobre capturas, diagramas o documentos escaneados.
- Asistentes conversacionales con ventana muy grande: las pruebas de agujas a 250K y 500K tokens (1/1 en ambas) y la sesión de 4 × 500K concurrentes con reanudación en Turn-2 (TTFT de 1,6 a 6,1 s) respaldan casos de conversaciones largas con mucho historial o documentos extensos en contexto.
- Generación de código: la model card reporta 54,74 tok/s medianos en decodificación de código (K1, temperatura 1,0 estricta, pico 58,55), lo que hace viable un asistente de completado local; no se documenta soporte de tool calling, así que la integración en pipelines CI/CD requeriría validación adicional.
- Servicio con concurrencia moderada: 67,14 tok/s agregados en C4 y 88,96 tok/s en C8 (greedy, sin modo pensamiento) permiten atender varios usuarios simultáneos en hardware local; adecuado para prototipos de equipos pequeños.
- Evaluación de técnicas de cuantización: el repositorio de la receta incluye evidencia (`evidence/quant/full/verify.txt`, `assemble.txt`) y un ensamblador reproducible, útil para investigadores que comparen EXL3 4 bpw frente a BF16 en calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Lo que sí se publica son métricas de servicio en 2× DGX Spark con TensorFold 1.2.2 (`V6-m4`):

| Metrica | Valor |
|---|---|
| Arranque en caliente | 37,9 s (`loaded in`); 43 s hasta `ready` |
| Pool KV residente (reserva de 10,5 GiB) | 5.984–7.809 páginas FP8 fragmentadas (3,06M–4,00M tokens) |
| TTFT corto | 134,8 ms |
| Decodificación C1 prosa (T=1,0 estricta, sin modo pensamiento) | 40,30 tok/s mediana (pico 42,55) |
| Decodificación C4 prosa agregada | 67,14 tok/s mediana limpia (pico 68,15; mixta 69,43) |
| Decodificación K1 código | 54,74 tok/s mediana (pico 58,55) |
| Prefill en frío 4K / 32K / 162K / 262K | 1.463,5 / 1.622,6 / 1.614,7 / 1.613,8 tok/s |
| Prueba de agujas en contexto largo | 250K 1/1, 500K 1/1, `smoke.py` 10/10 |
| Decodificación greedy (T=0,0) | 43,32 tok/s C1; 75,09 tok/s C4; 88,96 tok/s C8 |

## Requisitos de hardware

- VRAM estimada: el pack ocupa 175,6 GB en 120 shards; con TP=2 en dos DGX Spark, cada rango carga 86,41 GiB de pesos con capas densas en BF16, o 82,87 GiB si las capas densas y el head se empaquetan a 8 bits al cargar.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10) unidos por cable directo, según la receta oficial. No hay datos de otras GPU.
- GPU de consumo: no hay información sobre su viabilidad en GPU de consumo; el tamaño del pack (175,6 GB) excede la VRAM de cualquier GPU consumer individual.
- Opciones de despliegue: TensorFold 1.2.2 con GLM CUDA nativo (único motor documentado para este layout); la receta `./run.sh` construye la imagen y sirve API OpenAI en `http://<head>:8000/v1` con modelo `glm-5.3-flash`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este pack.
- Memoria de contexto: reserva de KV de 10,5 GiB con 5.984–7.809 páginas FP8 (inicio de 3,06M tokens, hasta 4,00M con 5–7 bloques de 524K y `KV_SHARE=16`).
- Latencia y throughput: ver tabla de benchmarks; TTFT corto de 134,8 ms y 40,30 tok/s en un flujo, 67,14 tok/s en cuatro.
- Requisito de formato: TensorFold 1.2.2 solo admite el pack si `bits` es el entero JSON 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfxnz/GLM-5.3-Flash-EXL3-4bpw | 87.811M totales, EXL3 4 bpw en expertos | pruebas a 250K/500K tokens | Métricas de servicio en 2× DGX Spark (ver tabla anterior) | MIT | Hugging Face, 65 descargas, 0 likes |
| zai-org/GLM-5.3-Flash-BF16 | mismos parametros, BF16 (598,5 GiB) | no disponible | no disponible | no disponible | modelo base de esta cuantización |
| sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 | no disponible | no disponible | la model card lo recomienda para máximo throughput de MoE de 763B en vLLM | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada. La propia model card orienta a usar este pack para una pila limpia MIT/Apache-2.0 en 2× DGX Spark con TensorFold, y a DeepSeek-V4.1-Flash-1214-EXL3 si se busca máximo throughput en vLLM.

## Limitaciones y advertencias

- Solo es compatible con TensorFold 1.2.2 con soporte CUDA GLM; otros motores de inferencia no están documentados y exllamav3 no lee este layout directamente.
- El requisito estricto de `bits: 4` como entero JSON implica que algunas herramientas que escriben `4.0` o reescriben el `config.json` pueden invalidar la carga.
- La cuantización a 4 bpw de los expertos enrutados puede degradar la calidad respecto al modelo BF16; no se publican evaluaciones de calidad tipo MMLU o HumanEval que lo cuantifiquen.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación medido.
- No se documenta soporte de tool calling ni de function calling; los casos de agentes requieren validación específica.
- El tamaño del pack (175,6 GB) y los requisitos de TP=2 limitan el despliegue a configuraciones de dos nodos con memoria agregada suficiente.
- Las métricas de rendimiento proceden de un entorno muy controlado (GPU fijadas a 2.200 MHz, host silencioso, `swapout = 0`); en entornos compartidos los números pueden variar.
- Licencia MIT heredada del pack; conviene verificar las condiciones del modelo base GLM-5.3-Flash-BF16 antes de uso comercial, ya que la model card no las detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sfxnz/GLM-5.3-Flash-EXL3-4bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Receta de despliegue 2× DGX Spark: https://github.com/sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark
- Motor TensorFold: https://github.com/ashhart/TensorFold
- DGX Spark Fit Explorer: https://huggingface.co/spaces/sfxnz/dgx-spark-fit-explorer
- Repositorio spark-recipes: https://github.com/sfxnz/spark-recipes
- Herramienta Sparkline: https://github.com/sfxnz/sparkline
- Alternativa mencionada: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3
