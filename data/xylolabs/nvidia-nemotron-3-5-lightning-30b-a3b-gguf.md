# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF es la cuantización Q4_K_M del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B en formato BF16, publicada por Xylolabs para su uso con llama.cpp. El modelo base lo desarrolla NVIDIA y emplea una arquitectura híbrida Mamba2 con mezcla de expertos (MoE), con 32.913.266.240 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). Está orientado a generación de texto conversacional y razonamiento.

La relevancia de esta ficha reside en que ofrece una vía práctica de ejecutar un modelo MoE de 33.000 millones de parámetros en hardware de consumo: el archivo Q4_K_M ocupa 25,266 GB y, gracias a la activación dispersa de solo ~3.000 millones de parámetros, mantiene un rendimiento de inferencia muy superior al de un modelo denso del mismo tamaño. El repositorio incluye además una matriz de importancia (imatrix.gguf) y datos de precisión frente a los pesos BF16.

La cuantización conserva el tokenizador y la plantilla de chat originales del modelo de NVIDIA, lo que permite usarla con los mismos prompts. Los idiomas declarados son inglés y coreano. La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mamba2 y mezcla de expertos (MoE) |
| Parametros totales | 32.913.266.240 (32,9 B) |
| Parametros activos | ~3 B (sufijo A3B) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (no se detalla el maximo nativo en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_M (formato publicado); la model card compara ademas IQ2_XXS, IQ2_M, IQ3_XXS, IQ3_S, IQ4_NL, MXFP4_MOE, Q3_K_XL, Q4_K_S, Q4_K_XL, Q5_K_S, Q5_K_M, Q5_K_XL, Q6_K_XL, Q8_0, Q8_K_XL de Unsloth, y Q2_K, IQ4_XS, Q3_K_S, Q4_0, Q2_K_L, IQ3_XS, Q3_K_M, Q3_K_L, IQ3_M, Q4_1, Q6_K de bartowski |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (Q4_K_M, 25,266 GB) + imatrix.gguf (55,326 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas de atención con capas Mamba2 (modelo de espacio de estados) y una capa de mezcla de expertos. El tag `mamba2` de la model card confirma el uso de esta arquitectura híbrida, que reduce el coste de atención en contextos largos y mejora el throughput. Con 32,9 B de parámetros totales y ~3 B activos por token, el modelo sigue un esquema de activación dispersa que abarata la inferencia frente a un denso equivalente.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización de Xylolabs se generó con llama.cpp (commit cd959bae) e incluye una matriz de importancia propia; la model card reporta métricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 sobre WikiText-2, lo que permite evaluar la pérdida de precisión de cada variante de cuantización.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat original.
- Razonamiento y respuesta a instrucciones en inglés y coreano.
- Capacidad de ejecución en CPU/GPU mixta mediante llama.cpp.
- Compatibilidad con la plantilla Jinja (`--jinja`) para aplicar el chat template del modelo.
- Soporte de contexto de 32K según la guía de hardware de la model card.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local: desplegar el GGUF Q4_K_M con llama.cpp en una estación de trabajo con una RTX 4090 (24 GB) para mantener conversaciones multi-turno con 32K de contexto sin depender de la nube.
- Generación de texto en coreano: usar el modelo para redactar, resumir o traducir contenido en coreano, uno de los dos idiomas declarados, en entornos con requisitos de privacidad.
- Procesamiento por lotes en CPU: ejecutar el modelo con offload parcial en servidores sin GPU dedicada, aprovechando la activación de solo ~3 B de parámetros por token para obtener un throughput aceptable.
- Prototipado de aplicaciones de chat: integrar el GGUF en un backend llama.cpp o en un servidor compatible con la API de endpoints para validar flujos conversacionales antes de migrar a la versión BF16 en producción.
- Investigación sobre cuantización: usar la tabla de precisión (KL y top-1 frente a BF16) y la imatrix incluida para estudiar el impacto de distintas cuantizaciones en un MoE híbrido Mamba2.
- Evaluación de modelos híbridos SSM/MoE: comparar el comportamiento de Mamba2 + MoE frente a transformers densos en tareas de lenguaje largo, con la ventaja de poder ejecutarlo en hardware de consumo.
- Despliegue en el borde: servir el modelo en equipos con 32 GB de VRAM (RTX 5090) o con 24 GB usando offload, para tareas de generación de texto de baja latencia sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente a los pesos BF16 sobre WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q4_K_M (esta ficha) | 25,266 GB | 0,006790 | 96,598 % | 0,011575 | 95,618 % |
| Unsloth UD-Q4_K_M | 25,266 GB | 0,007124 | 96,583 % | 0,011387 | 95,500 % |
| Unsloth UD-Q5_K_M | 30,215 GB | 0,005251 | 96,956 % | 0,008161 | 96,480 % |
| Unsloth Q8_0 | 35,005 GB | 0,003920 | 97,446 % | 0,007593 | 96,696 % |
| bartowski Q4_K_M | 25,477 GB | 0,014316 | 95,137 % | 0,018150 | 94,392 % |
| bartowski Q2_K | 18,913 GB | 0,054323 | 90,010 % | 0,059083 | 89,539 % |

La cuantización de Xylolabs Q4_K_M obtiene mejor KL que la equivalente de bartowski y un rendimiento cercano a la de Unsloth, con un tamaño idéntico.

## Requisitos de hardware

- VRAM estimada para inferencia: 25,266 GB para el archivo Q4_K_M completo; con offload parcial puede ejecutarse en GPUs de 24 GB.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) con offload y contexto de 32K; RTX 5090 (32 GB) para cargar el modelo completo; A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con offload y en RTX 5090 sin offload.
- Opciones de despliegue: llama.cpp (commit cd959bae o posterior), con `llama-cli -m ... --jinja -c 8192 -ngl 99`; también es compatible con servidores que consuman GGUF vía llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---:|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B (esta ficha, Q4_K_M) | 32,9 B | ~3 B | 32K | OpenMDW 1.1 | GGUF |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 32,9 B | ~3 B | no disponible | OpenMDW 1.1 | safetensors BF16 |
| Cuantizaciones alternativas del mismo modelo (Unsloth, bartowski) | 32,9 B | ~3 B | 32K | OpenMDW 1.1 | GGUF |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otras familias; la comparación se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Pérdida de precisión por cuantización: aunque el KL frente a BF16 es bajo (0,006790 en WikiText-2), existe degradación frente a los pesos originales, especialmente en contextos de razonamiento complejo.
- Idiomas limitados: solo inglés y coreano declarados; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas en la información disponible.
- Sesgos: no se detallan sesgos conocidos en la model card; deben evaluarse empíricamente antes de usar en producción.
- Licencia OpenMDW 1.1: revisar los términos completos antes de uso comercial, ya que impone condiciones específicas de atribución y distribución.
- Contexto: la guía de hardware menciona 32K, pero no se confirma el máximo nativo del modelo base en la información disponible.
- Compatibilidad: requiere llama.cpp en el commit cd959bae o posterior; versiones anteriores pueden no soportar la arquitectura Mamba2 híbrida.
- Sin datos de tool calling ni agentes: no se documentan capacidades de función calling, por lo que no debe asumirse su disponibilidad en pipelines de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia OpenMDW 1.1: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF/blob/main/LICENSE
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
