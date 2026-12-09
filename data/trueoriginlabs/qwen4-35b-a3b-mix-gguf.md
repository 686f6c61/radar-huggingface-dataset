# trueoriginlabs/Qwen4-35B-A3B-Mix-GGUF

## Resumen

Qwen4-35B-A3B-Mix-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario comunitario trueoriginlabs en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una reconstrucción del modelo original en BF16 mediante llama.cpp con una receta de cuantización por capas que busca acercarse mucho más al modelo original que un Q4_K_M estándar, manteniendo la posibilidad de ejecutarse en una GPU de 10 GB de VRAM con 32 GB de RAM de sistema.

El modelo base es un transformer de mezcla de expertos (MoE) con 56.376.690.560 parámetros totales según los safetensors reales, del cual solo se activan unos pocos de los 10.240 expertos enrutados por token. La receta de cuantización asigna Q8_0 al núcleo siempre activo (atención, experto compartido, hiperconexiones, embeddings y salida), Q4_K a las proyecciones gate y up de los expertos enrutados, Q5_K a las proyecciones down, y Q8_0 a la tabla n-gram. El resultado es un archivo de 44,9 GB con 6,36 bits por peso.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización mixta guiada por matriz de importancia que puede interesar a quien quiera exprimir modelos MoE grandes en hardware de consumo; por otro, advierte de que se trata de una build no oficial, sin evaluación a nivel de tarea (coding, reasoning) y con cifras de rendimiento medidas en un único equipo. El modelo conserva la modalidad image-text-to-text del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con experto compartido, hiperconexiones y capa MTP de borrador |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | No disponible de forma explícita; el modelo base se denomina 35B-A3B y usa unos pocos de los 10.240 expertos enrutados por token |
| Longitud de contexto | Hasta 64k tokens en la configuración medida con Strata; no se especifica el máximo oficial del modelo base |
| Tipos de cuantizacion | Mixta: Q8_0 (núcleo, embeddings, output, tabla n-gram), Q4_K (ffn_gate_exps, ffn_up_exps), Q5_K (ffn_down_exps); media de 6,36 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal de 44,9 GB y proyector de visión mmproj en F16 de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE: un núcleo pequeño se ejecuta en cada token y solo se activan unos pocos de los 10.240 expertos enrutados por token. La model card menciona además componentes específicos como hiperconexiones, un experto compartido, una tabla n-gram por capas (`per_layer_token_embd`) y una capa MTP (multi-token prediction) que el autor reutiliza como borrador especulativo en Strata. No se detallan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO).

La innovación de esta publicación no está en el entrenamiento sino en la cuantización. Se construyó directamente desde los safetensors BF16 originales con llama.cpp build 13043 (commit `6606b17dd`), usando una matriz de importancia calculada con `llama-imatrix` sobre unos 156k tokens de texto de calibración renderizado en el formato de chat propio de Qwen4 (aproximadamente 25% automatización/scripts, 20% scraping web, 25% escritura, 25% razonamiento/conocimiento, 5% misceláneo). Las proyecciones gate y up de los expertos enrutados se cuantizaron a Q4_K y las down a Q5_K, ambas guiadas por la matriz de importancia; 19 de los 10.240 expertos enrutados (0,19%) nunca se activaron durante la calibración y se cuantizaron sin ponderación de importancia. Por recuento de pesos, unos 23,3 B están en Q8_0, 22,0 B en Q4_K y 11,0 B en Q5_K. La tabla `per_layer_token_embd` se dejó en Q8_0 porque sus filas de 128 anchos descartan los K-quants.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte del formato de chat propio de Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al proyector de visión mmproj incluido en F16.
- Razonamiento y conocimiento general, según la composición del corpus de calibración (25% razonamiento/conocimiento).
- Generación de código y escritura de scripts, también presente en el corpus de calibración.
- Escritura de prosa y documentos largos.
- Decodificación especulativa mediante la capa MTP del modelo como borrador (solo en el motor Strata; no incluida en el repositorio).
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes o modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistencia de código en local: el modelo puede generar scripts y código en una máquina de consumo con GPU de 10 GB y 32 GB de RAM, con velocidades medidas de 124,1 tok/s en prompts de código usando el helper MTP en Strata.
- Resumen de documentos largos: con contexto de hasta 64k tokens y una velocidad de lectura de prompt de aproximadamente 3.850–3.960 tok/s, es adecuado para resumir documentos de ~8k tokens y producir salidas cortas.
- Escritura y redacción asistida: la velocidad de 131,7 tok/s en prosa y la calibración con un 25% de escritura lo hacen utilizable para borradores y edición de textos.
- Razonamiento y respuesta a preguntas: el corpus de calibración incluye un 25% de razonamiento/conocimiento, y la velocidad en prompts de razonamiento es de 132,7 tok/s con helper.
- Automatización de tareas y scripting: el 25% del corpus de calibración son automatizaciones y scripts, lo que encaja con generación de utilidades y pipelines.
- Experimentación con cuantización mixta: la receta y las métricas KLD publicadas sirven como referencia para quien quiera replicar o ajustar cuantizaciones guiadas por matriz de importancia en modelos MoE.
- Prototipado de aplicaciones multimodal imagen-texto: el proyector mmproj en F16 permite probar flujos de imagen y texto sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor lo indica explícitamente: solo se midió divergencia KL y perplejidad frente al BF16 de referencia.

| Build | Tamano | KLD media | KLD mediana | KLD 99% | Mismo token top | Perplejidad vs BF16 |
|---|---|---|---|---|---|---|
| Mix (este repo) | 44,9 GB | 0,0523 ± 0,0013 | 0,0027 | 0,815 | 93,68 ± 0,17% | +0,31% (3,238 vs 3,228) |
| Q4_K_M (baseline) | 36,1 GB | 0,1557 ± 0,0032 | 0,0106 | 2,195 | 89,04 ± 0,22% | +4,83% (3,384 vs 3,228) |

Estas cifras provienen de un único texto de prueba de unos 40k tokens (78 fragmentos de 512 tokens) sin solapamiento con el corpus de calibración, y deben interpretarse como comparación entre ambas builds, no como benchmark general.

Rendimiento medido en un equipo concreto (RTX 3080 de 10 GB, i9-11900K, 32 GB DDR4-3600, NVMe), con el modelo completo de 44,9 GB fuera de VRAM y de RAM, transmitiendo expertos desde memoria del sistema:

| Prompt | Strata con helper MTP | Strata sin helper | Lectura de prompt |
|---|---|---|---|
| Código (400 tokens de salida) | 124,1 ± 3,0 tok/s | 97,1 ± 2,3 tok/s | — |
| Prosa (400 tokens de salida) | 131,7 ± 3,9 tok/s | 107,5 ± 1,4 tok/s | — |
| Razonamiento (400 tokens de salida) | 132,7 ± 6,4 tok/s | 112,7 ± 6,0 tok/s | — |
| Resumen de documento de ~8k tokens (128 de salida) | 106,7 ± 6,8 tok/s | 99,3 ± 3,6 tok/s | ~3.850–3.960 tok/s |

Con muestreo (temperatura 0,6, top-p 0,95, top-k 20) el helper mantiene 108–130 tok/s. Entre el 77% y el 85% de las consultas a expertos se sirvieron desde la caché en GPU (unos 3,3 GiB de VRAM) y entre el 67% y el 84% de las conjeturas del helper fueron aceptadas, emitiendo 1,8–2,5 tokens por paso. En sesiones reales de Claude Code con prompts de ~10k tokens se midieron 100–115 tok/s. En llama.cpp build 13043 (CUDA) con `llama-bench` se midió sin helper, aunque la tabla de resultados de llama.cpp aparece truncada en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,3 GiB de VRAM para la caché de expertos en Strata, más 542 MiB para el helper MTP re-cuantizado a IQ4_NL, sobre una GPU de 10 GB. El archivo completo (44,9 GB) no cabe en VRAM.
- RAM de sistema: 32 GB en la configuración medida; el modelo completo tampoco cabe en RAM y los expertos se transmiten desde disco y memoria según se necesitan.
- GPU recomendadas: RTX 3080 de 10 GB es la plataforma medida; no se documentan pruebas con A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en el sentido de que la mayor parte del modelo reside en RAM y solo una caché de expertos en VRAM; no cabe entero en ninguna GPU de consumo.
- Opciones de despliegue: llama.cpp (build 13043, CUDA) y Strata v0.2.29 (cargado como modelo personalizado, no soportado oficialmente). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: limitados por el ancho de banda de memoria (DDR4 y PCIe), no por el cómputo de la GPU; cifras concretas en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD media vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Mix (este repo) | 56,4 B totales (MoE) | Hasta 64k en la config medida | 0,0523 | Apache 2.0 | GGUF comunitario en HF |
| Q4_K_M baseline del mismo modelo | 56,4 B totales (MoE) | No disponible | 0,1557 | Apache 2.0 | Build de referencia del autor |
| Qwen/Qwen4-35B-A3B (BF16 original) | 56,4 B totales (MoE) | No disponible | Referencia (0) | Apache 2.0 | Pesos oficiales en HF |

No se dispone en la información proporcionada de comparaciones con otros modelos de la misma categoría (por ejemplo, otros MoE de tamaño similar de otros fabricantes), por lo que la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- Build no oficial: no está afiliada ni respaldada por Alibaba ni por el equipo de Qwen.
- Sin evaluaciones a nivel de tarea: no hay resultados de coding, reasoning ni suites estándar; las métricas KLD y perplejidad provienen de un único texto de prueba de ~40k tokens.
- El helper MTP que acelera la inferencia en Strata no está incluido en el repositorio y Strata no lista oficialmente este GGUF; se cargó como modelo personalizado y debe tratarse como una ruta no soportada.
- Las salidas de Strata no son idénticas bit a bit entre ejecuciones en la GPU medida, con variación de unos pocos puntos porcentuales.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una build comunitaria conviene verificar la licencia y condiciones del modelo base Qwen4-35B-A3B.
- En producción, el rendimiento depende fuertemente del ancho de banda de memoria y del almacenamiento; los números publicados corresponden a un único equipo y no deben extrapolarse sin medir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trueoriginlabs/Qwen4-35B-A3B-Mix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
