# ukisai/Swift-Bonsai-2-GGUF

## Resumen

Swift-Bonsai-2-GGUF es una variante afinada (finetune) del modelo ternario Ternary Bonsai 2 27B de Prism ML, publicada por ukisai y distribuida en formato GGUF para llama.cpp. Su propuesta principal es la eficiencia en razonamiento: segun la model card, reduce en un 39,8 % los tokens de "thinking" generados y obtiene una puntuacion un 0,19 % superior al modelo base, es decir, mantiene la precision con trazas de razonamiento mas cortas.

El modelo procede de una arquitectura de cuantizacion ternaria (1-bit y 2-bit), lo que permite empaquetar un modelo de aproximadamente 26.900 millones de parametros en ficheros de 5,947 GB (PTQ1_0, 1 bit) y 7,206 GB (PQ2_0, 2 bit). Esto lo hace desplegable en GPUs de consumo y en entornos con VRAM limitada, un punto relevante frente a los modelos densos de tamano equivalente en precision completa.

La correccion de Swift se ha fusionado directamente en los pesos ternarios, por lo que cada fichero GGUF es un modelo completo sin adaptadores ni parches adicionales, con el mismo tamano que los packs del modelo base. La licencia es Apache 2.0 y el modelo se publica como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cuantizado en ternario (base Ternary Bonsai 2 27B); detalles internos de capas no disponibles |
| Parametros totales | 26.895.998.464 (aprox. 26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1-bit / ternario) y PQ2_0 (2-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Prism ML Ternary Bonsai 2 27B, un modelo cuyos pesos estan cuantizados en ternario (valores de baja precision empaquetados en formatos PTQ1_0 y PQ2_0). El proceso de ukisai consiste en identificar tokens marcadores de razonamiento que, segun su analisis, disparan "overthinking" en los rollouts de razonamiento del modelo, y afinarlo penalizando el uso de esos tokens durante el razonamiento. El resultado son trazas de pensamiento mas cortas con una precision equivalente al base.

La correccion se ha fusionado en los pesos ternarios, de modo que no se requiere ningun adaptador, parche ni flag extra en tiempo de inferencia. El repositorio incluye dos packs: PTQ1_0 (version anterior de Swift, 5,947 GB) y PQ2_0 (pesos fusionados actualizados, 7,206 GB). No se han detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento (etiquetas think) orientado a trazas mas concisas.
- Reduccion de tokens de razonamiento (39,8 % segun la model card) manteniendo la precision del base.
- Evaluado en tareas de razonamiento cientifico (GPQA-Diamond), conocimiento en chino (C-Eval), seguimiento de instrucciones (IFBench) y matematicas competitivas (AIME 2025).
- Capacidad conversacional (tag conversational en el Hub).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; solo se menciona C-Eval como benchmark en chino.
- Vision y audio: no disponible.

## Casos de uso

- Razonamiento en entornos con VRAM limitada: el pack de 1 bit (5,947 GB) permite ejecutar un modelo de ~27 B en GPUs de consumo, util para prototipado y pruebas locales de razonamiento sin infraestructura de datacenter.
- Pipelines de razonamiento con coste de tokens controlado: la reduccion del 39,8 % de tokens de pensamiento abarata la inferencia en tareas donde el modelo genera cadenas de razonamiento largas, como analisis de problemas o verificacion de hipotesis.
- Evaluacion comparativa de cuantizacion ternaria: el par PTQ1_0/PQ2_0 permite medir el compromiso entre tamano (1,26 GB de diferencia) y precision en tareas como GPQA o AIME.
- Despliegue local con llama.cpp: al ser GGUF puro y sin adaptadores, se integra directamente en llama.cpp, Ollama o servidores compatibles con endpoints para servir generacion de texto en local.
- Asistencia conversacional experimental: con el tag conversational y soporte de endpoints, puede usarse en prototipos de chat multi-turno donde el coste de inferencia sea critico.
- Investigacion sobre eficiencia de razonamiento: el enfoque de penalizar tokens marcadores de overthinking es replicable y sirve como referencia para estudiar la relacion entre longitud de traza y precision.

## Benchmarks y rendimiento

La model card reporta resultados comparando el modelo base Ternary Bonsai 2 27B con Swift, con protocolos de repeticiones (tres ejecuciones completas de GPQA-Diamond y cinco de C-Eval, IFBench y AIME 2025). Los porcentajes concretos por benchmark no estan disponibles en el extracto proporcionado; solo se indica la mejora agregada: 39,8 % menos tokens de razonamiento y 0,19 % mas de puntuacion que el base.

| Benchmark | Base | Swift | Reduccion de tokens |
|---|---|---|---|
| GPQA-Diamond | no disponible | no disponible | no disponible |
| C-Eval | no disponible | no disponible | no disponible |
| IFBench | no disponible | no disponible | no disponible |
| AIME 2025 | no disponible | no disponible | no disponible |
| Agregado (model card) | referencia | +0,19 % | -39,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para PTQ1_0 y 7,2 GB para PQ2_0 en pesos, mas overhead de contexto y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para el pack de 1 bit y 10 GB o mas para el de 2 bit, segun el contexto utilizado.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama, y servidores compatibles con endpoints; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Bonsai-2-GGUF (este) | ~26,9 B | no disponible | 1-bit y 2-bit ternario | Apache 2.0 | GGUF en Hugging Face |
| Ternary Bonsai 2 27B (base) | ~26,9 B | no disponible | 1-bit y 2-bit ternario | no disponible | GGUF en Hugging Face |
| Alternativas densas de ~27 B en 4-bit | ~27 B | variable | 4-bit | variable | amplia |

La comparativa con modelos densos de tamano similar no esta disponible con datos concretos en la informacion proporcionada; la diferencia principal frente al base es la reduccion de tokens de razonamiento con precision equivalente.

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor; no se recomienda como base de produccion sin validacion propia.
- La reduccion de tokens de razonamiento puede degradar tareas que requieren cadenas de pensamiento muy largas; la model card solo reporta el agregado de benchmarks.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no disponibles; solo hay evidencia de evaluacion en chino (C-Eval) y en ingles (GPQA, IFBench, AIME).
- Longitud de contexto: no disponible, lo que limita planificar despliegues con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base de Prism ML, no detallada en la informacion disponible.
- Los pesos ternarios de 1 bit y 2 bit implican una perdida de precision frente a cuantizaciones de 4 bits o superiores; el impacto exacto por tarea no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ukisai/Swift-Bonsai-2-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Web del autor: https://ukisai.com
- Pagina del producto Swift: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-Bonsai-2-GGUF/blob/main/LICENSE
- Fichero PTQ1_0: https://huggingface.co/ukisai/Swift-Bonsai-2-GGUF/resolve/main/Swift-Bonsai-2-PTQ1_0.gguf
- Fichero PQ2_0: https://huggingface.co/ukisai/Swift-Bonsai-2-GGUF/resolve/main/Swift-Bonsai-2-PQ2_0.gguf
