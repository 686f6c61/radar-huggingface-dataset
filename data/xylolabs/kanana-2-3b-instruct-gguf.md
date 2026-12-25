# Xylolabs/kanana-2-3b-instruct-GGUF

## Resumen

Kanana-2-3B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo kakaocorp/kanana-2-3b-instruct, un pequeno modelo de lenguaje (SLM) de 3.509 millones de parametros desarrollado por Kakao y convertido por Xylolabs. Su proposito es ofrecer capacidades de generacion de texto e instrucciones con un modelo compacto, apto para despliegue en hardware modesto mediante llama.cpp.

Esta cuantizacion emplea imatrix y cubre un rango de precisiones que va desde Q8_0 (3,73 GB) hasta Q3_K_M (1,79 GB), con mediciones de degradacion frente al modelo original en BF16. Es relevante ahora porque permite ejecutar localmente un modelo de 3B con contexto de hasta 32.768 tokens en GPUs de consumo o incluso CPU.

El modelo base fue preentrenado desde cero en clusters de TPU y posteriormente ajustado con supervised fine-tuning y aprendizaje por refuerzo para mejorar el seguimiento de instrucciones y el razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 3.508.972.032 (~3,51 mil millones) |
| Parametros activos | No disponible (no es MoE segun la informacion) |
| Longitud de contexto | Hasta 32.768 tokens de forma nativa en la serie Kanana-2 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, IQ4_NL, IQ4_XS, Q3_K_M |
| Idiomas soportados | No disponible (la serie Kanana destaca el coreano; no se detallan idiomas) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible sobre la serie Kanana-2 indica que el modelo de 3B fue preentrenado desde cero en clusters de TPU y mejorado mediante post-entrenamiento con supervised fine-tuning y reinforcement learning. La serie incluye variantes de 3B, 1,3B y 0,9B, y la version de 1,3B se deriva del 3B mediante un pipeline de cascade pruning y distillation. La informacion no detalla la arquitectura completa del modelo 3B ni datos concretos del volumen de entrenamiento.

Como innovacion destacable de la serie se menciona Sliding Window Attention (SWA) con un esquema hibrido 3:1 de capas de ventana deslizante y atencion completa, con un tamano de ventana de 1024 que reduce el uso de KV-cache hasta aproximadamente un 72,7% a 32K de contexto. Se aplica YaRN a las capas de atencion completa y se mantiene RoPE en las capas SWA. Tambien se incorpora el tokenizer Kanana-2, que mejora la eficiencia de tokenizacion del coreano en mas de un 30% respecto a la generacion anterior. No se indica si estas innovaciones aplican integramente al modelo 3B o tambien a las variantes pruned.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones (pipeline text-generation).
- Razonamiento y ajuste por reinforcement learning para mejorar el comportamiento de instrucciones.
- Soporte nativo de contextos largos de hasta 32.768 tokens en la serie Kanana-2.
- Capacidades multilingues con mejoras especificas en tokenizacion del coreano (otros idiomas no detallados).
- Compatible con endpoints y despliegue en llama.cpp mediante el formato GGUF.
- No se reportan capacidades de vision, audio, tool calling ni modo think en la informacion disponible.

## Casos de uso

- Asistente conversacional local: desplegado via llama.cpp o Ollama, el modelo gestiona conversaciones de varios turnos con una ventana de hasta 32K tokens, adecuado para entornos sin conexion.
- Generacion de texto en aplicaciones embebidas: con cuantizaciones IQ4_XS o Q3_K_M de menos de 2 GB, puede ejecutarse en portatiles, mini-PCs o dispositivos de memoria limitada.
- Procesamiento de documentos largos: los 32K tokens de contexto permiten resumir o responder preguntas sobre articulos, contratos o manuales extensos.
- Aplicaciones centradas en coreano: el tokenizer mejorado reduce el coste de tokenizacion y el numero de tokens necesarios para texto coreano.
- Pruebas y prototipado en CI/CD: la ligereza del modelo permite ejecutar validaciones automaticas de generacion de texto en pipelines sin GPUs de datacenter.
- Educacion e investigacion: util como modelo de referencia compacto para estudiar cuantizacion, calidad frente a BPW y despliegue local.

## Benchmarks y rendimiento

La informacion proporcionada incluye comparativas de precision de las cuantizaciones frente a BF16, medidas con llama.cpp (b13270, -ngl 99) en NVIDIA DGX Spark sobre WikiText-2, chat y texto reservado. No se incluyen resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 3,73 GB | 0,00274 | 97,53% | 6/7 |
| Xylolabs Q6_K | 2,88 GB | 0,01430 | 94,25% | 7/7 |
| Xylolabs Q5_K_M | 2,51 GB | 0,04687 | 89,91% | 6/7 |
| Xylolabs Q5_K_S | 2,46 GB | 0,05216 | 89,31% | 6/7 |
| Xylolabs IQ4_NL | 2,07 GB | 0,20128 | 79,78% | 6/7 |
| Xylolabs IQ4_XS | 1,98 GB | 0,21001 | 79,45% | 6/7 |
| Xylolabs Q3_K_M | 1,79 GB | 1,01824 | 57,83% | 5/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB con IQ4_XS, 2,5 GB con Q5_K_M, 2,9 GB con Q6_K y 3,7 GB con Q8_0, mas overhead de KV-cache.
- GPU recomendadas: no se especifican GPU concretas; las mediciones se hicieron en NVIDIA DGX Spark con llama.cpp y -ngl 99.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones Q5 y superiores, o alrededor de 2-3 GB para IQ4_XS/Q3_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y formatos compatibles con endpoints GGUF; no se listan vLLM, TGI ni Ollama explicitamente en la informacion proporcionada.
- Latencia y throughput: no disponibles; el model card solo indica que las mediciones de calidad se hicieron con llama.cpp b13270 en DGX Spark.

## Comparativa con modelos similares

No se dispone de una tabla comparativa con modelos competidores en la informacion proporcionada; el model card menciona un BENCHMARKS.md con una tabla rival y numeros en bruto, pero no se incluyen esos datos. Los unicos modelos comparables mencionados son las otras variantes de la serie Kanana-2 (1,3B y 0,9B), que no coinciden en tamano ni en arquitectura de cuantizacion presentada. Datos de rendimiento frente a modelos de 3B de otros fabricantes: no disponibles.

## Limitaciones y advertencias

- Los datos de calidad de las cuantizaciones muestran una degradacion notable por debajo de 4,5 bpw: Q3_K_M baja al 57,83% de Top-1 y el KL medio supera 1,0, por lo que no es recomendable para produccion.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que limita la evaluacion comparativa.
- La licencia es Kanana Open License Agreement, no estandar; hay que revisar el archivo LICENSE antes de uso comercial o redistribucion.
- Riesgo de alucinacion y sesgos: inherentes a un modelo de 3B; no se detallan evaluaciones de seguridad ni sesgos en la informacion.
- Idiomas soportados no detallados; el enfoque de la serie es el coreano, con posible rendimiento inferior en otros idiomas.
- El uso de KV-cache reducido via SWA se describe para la serie Kanana-2, pero no se confirma explicitamente su aplicacion al modelo 3B cuantizado.
- La licencia indica que no se usaron datos de usuarios de Kakao en entrenamiento ni post-entrenamiento, dato relevante para auditoria.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/Xylolabs/kanana-2-3b-instruct-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Repositorio Xylolabs (referenciado en assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks y numeros en bruto (referenciados en el model card): BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio del modelo.
