# Xylolabs/Hy4-GGUF

## Resumen
Hy4 GGUF es una version cuantizada en formato GGUF del modelo tencent/Hy4, un modelo multimodal de tipo image-text-to-text con arquitectura MoE desarrollado por Tencent y cuantizado por Xylolabs. El modelo base tiene aproximadamente 769.907 millones de parametros segun los metadatos del Hub y esta disenado para tareas conversacionales y de comprension de imagen y texto.

Xylolabs publica 13 shards en distintos niveles de cuantizacion (de Q8_0 a IQ2_XXS) junto con proyectores de vision en Q8_0 y BF16, pensados para ejecutarse en llama.cpp con el build de vision experimental del PR 32517. La relevancia practica de esta publicacion radica en que acerca un modelo MoE multimodal de gran escala a equipos con VRAM limitada: la variante IQ2_XXS ocupa 219,36 GB y puede repartirse entre GPU y RAM del host, mientras que Q8_0 alcanza 818,5 GB.

El repositorio registra 10.134 descargas y 3 likes, y esta bajo la Tencent Hy License Version 1.0, no licencia abierta estandar. El modelo soporta ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 769.907.408.797 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ3_S, IQ2_XXS; proyectores de vision Q8_0 y BF16 |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License Version 1.0) |
| Formato de pesos | GGUF (13 shards); imatrix de calibracion: Hy4.imatrix.gguf |
| Tamano del repo | 2474.9 GB |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento
El modelo es un MoE multimodal del modelo base tencent/Hy4 (commit c10c0de5), con pipeline image-text-to-text: procesa texto e imagenes y genera respuestas de texto. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de esta publicacion reside en la cuantizacion: Xylolabs genera variantes Q8_0, Q6_K, Q4_K_M, IQ3_S e IQ2_XXS con un imatrix de calibracion, manteniendo los proyectores de vision en Q8_0 y BF16. La cuantizacion usa una tabla de precision frente a BF16 medida en WikiText-2, chat y texto held-out, lo que permite elegir el nivel de compresion en funcion de la memoria disponible.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y texto (image-text-to-text) mediante el proyector de vision mmproj.
- Razonamiento multi-paso y uso en pipelines de agentes segun el material proporcionado (el autor sugiere ejecutar agentes de codigo sobre el modelo).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, audio ni modos de razonamiento tipo etiquetas think en la informacion disponible.
- No se documentan capacidades especificas de matematicas o generacion de codigo mas alla de lo implicito en su uso conversacional.

## Casos de uso
- Analisis de imagenes en entornos con memoria limitada: con IQ2_XXS (219,36 GB) puede repartirse entre GPU y RAM del host, permitiendo procesar imagenes con un modelo de 769B en servidores de 256 GB de RAM o en configuraciones multi-GPU.
- Atencion al cliente multilingue en ingles y chino: el modelo soporta ambos idiomas y tiene una ventana de contexto al menos de 8K segun los ejemplos de arranque, suficiente para conversaciones multi-turno.
- Investigacion sobre cuantizacion de MoE multimodales: los datos de KL y top-1 frente a BF16 permiten evaluar el impacto de cada nivel de cuantizacion en tareas de texto.
- Despliegue on-premise en clústeres H100/H200/B200: las variantes IQ2_XXS e IQ3_S caben en 1-3 GPUs de datacenter, lo que facilita servir el modelo sin exponerlo a APIs externas.
- Evaluacion de calidad de cuantizaciones en texto held-out: el repositorio incluye CSV y manifiesto con hashes para reproducir mediciones de KL y top-1.
- Integracion con llama.cpp en flujos de desarrollo: el build de vision del PR 32517 y llama-mtmd-cli permiten ejecutar el modelo localmente para prototipado y pruebas de concepto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 818,5 GB | 0,0373 | 94,6% | 0,1187 | 93,3% | 0,0173 | 96,0% |
| Q6_K | 638,3 GB | 0,0431 | 93,8% | 0,1235 | 92,8% | 0,0188 | 95,5% |
| Q4_K_M | 464,1 GB | 0,0920 | 90,8% | 0,1590 | 91,3% | 0,0408 | 93,8% |
| IQ3_S | 328,0 GB | 0,3237 | 82,8% | 0,2851 | 87,3% | 0,1535 | 88,1% |
| IQ2_XXS | 219,4 GB | 0,8881 | 70,1% | 0,5610 | 80,7% | 0,4522 | 80,3% |

## Requisitos de hardware

| Hardware | Cuantizacion | Tamano | Reparto |
|---|---|---:|---|
| GPU 24 GB | IQ2_XXS | 219,36 GB | -ngl 5, 17,5 GB GPU / 201,9 GB RAM, host 256 GB |
| GPU 32 GB | IQ2_XXS | 219,36 GB | -ngl 8, 25,7 GB GPU / 193,6 GB RAM, host 256 GB |
| H100 (80 GB) | IQ2_XXS | 219,36 GB | 3 GPUs |
| RTX PRO 6000 (96 GB) | IQ2_XXS | 219,36 GB | -ngl 30, 86,2 GB GPU / 133,1 GB RAM, host 192 GB |
| Mac Studio (256 GB) | IQ2_XXS | 219,36 GB | Memoria unificada |
| Mac Studio (512 GB) | IQ3_S | 328,03 GB | Memoria unificada |
| H200 (141 GB) | IQ2_XXS | 219,36 GB | 2 GPUs |
| B200 (180 GB) | IQ3_S | 328,03 GB | 2 GPUs |
| B300 (288 GB) | IQ2_XXS | 219,36 GB | 1 GPU |

- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) sin descargar la mayor parte del modelo a RAM del host; con IQ2_XXS y 256 GB de RAM es viable con offload parcial.
- Opciones de despliegue: llama.cpp (build de vision del PR 32517, llama-cli y llama-mtmd-cli), con soporte CUDA mediante -DGGML_CUDA=ON y limite de --ubatch-size a 8192.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Todos los shards (13) deben mantenerse juntos; se carga el shard 1 como punto de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4 GGUF (este) | 769,9B | no disponible | GGUF cuantizado | tencent-hy-license | Hugging Face, llama.cpp PR 32517 |
| tencent/Hy4 | 769,9B | no disponible | pesos completos | tencent-hy-license | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion IQ2_XXS degrada notablemente la fidelidad: KL de 0,8881 en WikiText-2 y top-1 del 70,1% frente a BF16, lo que puede afectar tareas sensibles.
- La cuantizacion Q6_K y Q4_K_M tienen solapamiento entre el texto de calibracion y el texto de chat de prueba (marcado con daga en la model card); las metricas de chat deben interpretarse con cautela.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia Tencent Hy License Version 1.0 no es una licencia abierta estandar; es necesario revisar sus restricciones para uso comercial antes de desplegar en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El soporte de vision requiere un build no fusionado de llama.cpp (PR 32517); la estabilidad de esa rama no esta garantizada.
- El repo ocupa 2474,9 GB, lo que exige planificacion de almacenamiento considerable incluso si solo se descargan algunas cuantizaciones.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Hy4-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/hy4-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de vision de Hy4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32517
- Licencia: https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/LICENSE
- Benchmarks: https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/BENCHMARKS.md
- Manifiesto de ficheros: https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/MANIFEST
