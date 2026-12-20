# Xylolabs/KV1-1.2B-GGUF

## Resumen
KV1-1.2B-GGUF es la version cuantizada en formato GGUF de klein-ml/KV1-1.2B, un modelo de 1.170.340.608 parametros (~1,2B) derivado de LiquidAI/LFM2.5-1.2B-Instruct mediante un proceso de entrenamiento con cuantizacion consciente del KV-cache (KV-cache quantization-aware training) orientado a una cache de 2 bits. La conversion a GGUF y las cuantizaciones no-BF16 con matriz de importancia (imatrix) las ha realizado Xylolabs, que publica el repositorio con 8.408 descargas acumuladas.

El modelo resuelve el problema del coste de memoria en inferencia local de modelos pequenos: al reducir el peso a 0,483-1,246 GB segun cuantizacion y disenar la cache KV para 2 bits, permite ejecutar un modelo conversacional en hardware muy modesto (CPU o GPU consumer) con llama.cpp. Es relevante porque demuestra que la cuantizacion agresiva del KV-cache puede aplicarse con entrenamiento especifico y no solo como post-procesado, manteniendo una fidelidad medible frente al BF16 de referencia.

La arquitectura subyacente es de tipo LFM2 (familia de Liquid AI), segun las etiquetas y la model card, aunque no se detallan parametros de contexto ni composicion del entrenamiento en la informacion disponible. El repositorio ocupa 10,8 GB en total, correspondiente a los distintos ficheros de cuantizacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia Liquid AI; detalles internos no disponibles) |
| Parametros totales | 1.170.340.608 (~1,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (mas BF16 de referencia) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0, Licensor: Liquid AI, Inc.) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Tamano de fichero | 0,483 GB (Q2_K) a 1,246 GB (Q8_0) |
| Repositorio | 10,8 GB |
| Libreria | gguf / llama-cpp |
| Modelo base | klein-ml/KV1-1.2B (derivado de LiquidAI/LFM2.5-1.2B-Instruct) |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM2.5-1.2B-Instruct, de la familia LFM2 de Liquid AI, y ha sido adaptado por klein-ml con entrenamiento consciente de la cuantizacion del KV-cache para soportar una cache de 2 bits. Xylolabs ha convertido los pesos a GGUF y ha cuantizado los ficheros no-BF16 con su propia matriz de importancia (imatrix), lo que explica la disponibilidad de cuantizaciones IQ4_XS junto a las K-quants clasicas.

Un detalle tecnico importante: el llama.cpp estandar no implementa la cache KV de 2 bits del checkpoint original; ejecuta los pesos con los tipos de cache que soporta (por ejemplo, f16, q8_0, q4_0). Para usar la cache de 2 bits real hay que recurrir al runtime descrito en la model card de klein-ml. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional en un modelo de ~1,2B parametros.
- Inferencia local en CPU o GPU de gama baja mediante llama.cpp.
- Ejecucion con cache KV comprimida a 2 bits (con runtime compatible), lo que reduce drasticamente la memoria de contexto.
- Etiquetas de la model card: `conversational`, `text-generation`, `endpoints_compatible`.
- Soporte de cuantizacion desde Q2_K hasta Q8_0 con degradacion medible y graduada.
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso
- Asistentes conversacionales en local: con cuantizacion Q4_K_M (0,731 GB) el modelo cabe en cualquier portatil y puede gestionar dialogos en llama.cpp sin GPU dedicada, lo que lo hace adecuado para prototipos de chatbot offline.
- Inferencia en dispositivos edge con poca RAM: la variante Q2_K (0,483 GB) permite ejecutar el modelo en entornos con menos de 1 GB de memoria para pesos, util en Raspberry Pi o moviles con llama.cpp.
- Evaluacion de tecnicas de cuantizacion de KV-cache: el repositorio publica curvas de divergencia KL y acuerdo top-1 frente al BF16, lo que lo convierte en banco de pruebas para investigar el impacto de la cache de 2 bits.
- Generacion de texto en pipelines de CI/CD con requisitos de latencia baja y sin acceso a API externa: al ser un GGUF de 1,2B, la carga es rapida y el coste de inferencia es minimo.
- Fine-tuning y destilacion de modelos pequenos: sirve como punto de partida cuantizado para experimentos de adaptacion con LoRA sobre modelos de ~1B.
- Despliegue en entornos con restricciones de red o privacidad: al ejecutarse 100% en local con llama.cpp, no requiere enviar datos a servicios externos, adecuado para prototipos de procesamiento de texto sensible.
- Comparativa de fidelidad entre cuantizaciones: la tabla de KL/top-1 por tamano permite elegir el punto de equilibrio entre memoria y calidad para una aplicacion concreta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente al GGUF BF16, medidas en fragmentos de 512 tokens de WikiText-2, texto de chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 0,483 GB | 0,489100 | 65,603% | 0,364506 | 73,882% | 0,530517 | 65,275% |
| Q3_K_M | 0,600 GB | 0,121888 | 81,426% | 0,081154 | 87,588% | 0,118618 | 83,118% |
| IQ4_XS | 0,663 GB | 0,047491 | 88,235% | 0,033110 | 91,608% | 0,047569 | 88,451% |
| Q4_K_S | 0,700 GB | 0,035893 | 89,833% | 0,024449 | 92,559% | 0,034045 | 90,686% |
| Q4_K_M | 0,731 GB | 0,032203 | 90,147% | 0,022258 | 93,127% | 0,030316 | 91,176% |
| Q5_K_M | 0,843 GB | 0,009376 | 94,716% | 0,006321 | 96,275% | 0,009376 | 94,853% |
| Q6_K | 0,963 GB | 0,004100 | 96,446% | 0,002398 | 97,892% | 0,003592 | 96,902% |
| Q8_0 | 1,246 GB | 0,000844 | 98,402% | 0,000539 | 99,039% | 0,000835 | 98,333% |

## Requisitos de hardware
- VRAM/RAM para pesos: entre 0,483 GB (Q2_K) y 1,246 GB (Q8_0); con overhead de runtime, aproximadamente 0,6-1,5 GB.
- Cache KV: con cache de 2 bits (runtime de klein-ml) el consumo de contexto es minimo; con llama.cpp estandar se usan caches f16/q8_0/q4_0, lo que anade memoria proporcional a la longitud de contexto (no se publica la longitud de contexto del modelo).
- GPU recomendadas: cualquier GPU consumer con >=2 GB de VRAM (GTX 1050, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas y en muchas integradas.
- Opciones de despliegue: llama.cpp (requiere build con soporte LFM2), llama-cli, servidor llama-server; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| KV1-1.2B-GGUF (este) | ~1,2B | no disponible | GGUF Q2_K a Q8_0 | lfm1.0 (uso comercial si ingresos < 10M USD) | Cache KV 2 bits con QAT |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | safetensors | lfm1.0 | Modelo original sin adaptacion de cache |
| klein-ml/KV1-1.2B | ~1,2B | no disponible | safetensors | lfm1.0 | Version base con QAT de KV-cache |
| Otros GGUF de ~1B (p. ej. Llama 3.2 1B, Qwen2.5 0.5B) | 0,5-1,2B | no disponible en la fuente | GGUF | variable | Alternativas de tamano similar; comparativa no disponible en la informacion proporcionada |

## Limitaciones y advertencias
- La licencia lfm1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de USD; por encima se requiere licencia aparte de Liquid AI.
- El llama.cpp estandar no implementa la cache KV de 2 bits del checkpoint; el beneficio de memoria de contexto solo se obtiene con el runtime especifico de klein-ml.
- Requiere una build de llama.cpp con soporte LFM2; versiones antiguas pueden no cargar el modelo.
- La cuantizacion Q2_K pierde bastante fidelidad (65,6% de top-1 en WikiText-2 frente al BF16); para produccion conviene Q4_K_M o superior.
- Riesgo de alucinacion esperable en un modelo de ~1,2B; no se documentan evaluaciones de seguridad ni de sesgo.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni capacidades de tool calling, por lo que no debe asumirse su uso en tareas agenticas o multilingues sin validacion previa.
- El modelo es una conversion cuantizada de terceros; la responsabilidad sobre el entrenamiento original recae en klein-ml y Liquid AI.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kv1-1.2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos de precision por tamano: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/accuracy-by-size.csv
- Benchmarks completos: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/NOTICE
