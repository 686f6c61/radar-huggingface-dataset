# niruai/Dory2.0-4B-GGUF

## Resumen

Dory2.0-4B-GGUF es la versión cuantizada en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B, publicada por NIRU AI, un laboratorio independiente de investigación en IA con sede en India orientado a la ejecución de modelos en dispositivos de borde (teléfonos, portátiles y hardware de bajo coste). El modelo base pertenece a NVIDIA y emplea una arquitectura híbrida "looped" (recurrencia latente): 14 capas de entrada, 24 capas intermedias que se repiten y 14 capas de salida.

Con 4.116.202.816 parámetros (aproximadamente 4,1 mil millones) y una ventana de contexto de 256K tokens, el modelo está diseñado para generación de texto y conversación en inglés. La relevancia de esta publicación radica en que ofrece cuantizaciones guiadas por matriz de importancia (imatrix) con métricas explícitas de fidelidad frente a BF16 (KLD), permitiendo ejecutar un modelo de 4B con contexto muy largo en hardware de gama media o baja.

La publicación incluye además un binario precompilado de `llama.cpp` (CUDA 7.5 / T4) y una matriz de importancia fusionada, porque la arquitectura looped requiere soporte específico que todavía no está integrado en la rama principal de `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con recurrencia latente (looped): 14 capas de entrada + 24 capas intermedias repetidas + 14 capas de salida |
| Parametros totales | 4.116.202.816 (~4,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K; más matriz de importancia imatrix para cuantizaciones personalizadas |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida con recurrencia latente ("looped"): ejecuta 14 capas de entrada, repite el mismo bloque de 24 capas intermedias un número configurable de veces y finaliza con 14 capas de salida. El recuento de repeticiones se controla mediante el parámetro `dory2.num_loops`: con valor 1 se procesan 52 capas por token (mínimo coste computacional), con valor 2 se procesan 76 capas por token (valor recomendado por defecto) y con valor 4 se alcanza la máxima precisión (valor por defecto dentro del GGUF si no se pasa una sobrescritura). Cambiar el número de bucles modifica el cómputo por token sin alterar los pesos ni el tamaño del fichero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización se realizó con `llama-quantize` guiado por una matriz de importancia fusionada (307 tensores rastreados, 8.000 chunks, `k=2`, `v2_clean_cot`), y las métricas de fidelidad se midieron con `llama-perplexity --kl-divergence` frente a los logits BF16 de NVIDIA (BF16 PPL = 5,9385, 50 chunks, `n_ctx=512`, `dory2.num_loops=2`, CUDA 7.5 / T4).

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento con coste computacional ajustable mediante el número de bucles (`dory2.num_loops`), lo que permite intercambiar latencia por precisión.
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Ejecución en dispositivos de borde mediante GGUF y `llama.cpp`.
- Soporte de cuantizaciones de 2 a 8 bits con calidad graduada y medible (KLD frente a BF16).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistente conversacional local en portátiles: con la cuantización Q4_K_M (2,69 GB, 95,2% de fidelidad) el modelo cabe en equipos con 8 GB de RAM y ofrece conversación multi-turno sin depender de la nube.
- Procesamiento de documentos largos en el borde: la ventana de 256K tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o manuales completos en un único contexto, algo poco habitual en modelos de 4B.
- Despliegue en teléfonos y hardware de bajo coste: con IQ3_S (1,94 GB, 85,5% de fidelidad) o Q3_K_M (2,19 GB, 88,3%) el modelo es viable en dispositivos con memoria limitada, que es el objetivo declarado de NIRU AI.
- Prototipado de aplicaciones de chat en inglés: el formato GGUF y la compatibilidad con `llama-server` permiten levantar un endpoint HTTP local para pruebas de integración sin infraestructura GPU dedicada.
- Ajuste de latencia frente a precisión en producción: el parámetro `dory2.num_loops` permite servir el mismo fichero de pesos con 52, 76 o más capas por token según el presupuesto de cómputo disponible.
- Evaluación y cuantización personalizada: la matriz de importancia incluida (`Dory2.0-4B-imatrix.gguf`, 8,49 MB) permite generar cuantizaciones propias con `llama-quantize --imatrix` adaptadas a un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de fidelidad de cuantización (KLD frente a BF16), que no constituyen benchmarks de precisión:

| Fichero | Tipo | Tamano | Fidelidad frente a BF16 (KLD) |
|---|---|---|---|
| Dory2.0-4B-Q8_0.gguf | Q8_0 | 4,39 GB | 99,9% (0,001293) |
| Dory2.0-4B-Q6_K.gguf | Q6_K | 3,39 GB | 99,5% (0,005465) |
| Dory2.0-4B-Q5_K_M.gguf | Q5_K_M | 3,03 GB | 98,6% (0,014558) |
| Dory2.0-4B-Q4_K_M.gguf | Q4_K_M | 2,69 GB | 95,2% (0,049380) |
| Dory2.0-4B-Q3_K_M.gguf | Q3_K_M | 2,19 GB | 88,3% (0,124182) |
| Dory2.0-4B-IQ3_M.gguf | IQ3_M | 2,11 GB | 87,6% (0,132209) |
| Dory2.0-4B-IQ3_S.gguf | IQ3_S | 1,94 GB | 85,5% (0,156475) |
| Dory2.0-4B-Q3_K_S.gguf | Q3_K_S | 1,94 GB | 84,9% (0,164107) |
| Dory2.0-4B-IQ3_XS.gguf | IQ3_XS | 1,92 GB | 84,7% (0,166161) |
| Dory2.0-4B-Q2_K.gguf | Q2_K | 1,72 GB | 71,7% (0,332091) |

La fidelidad se calcula como e^(-KLD) × 100% y es un indicador aproximado de coincidencia de probabilidades, no una medida de precisión en razonamiento o benchmarks.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamaño del fichero más 1–2 GB adicionales para el contexto. Con Q4_K_M (2,69 GB) se necesitan unos 4–5 GB totales; con Q8_0 (4,39 GB) unos 6–7 GB.
- GPU recomendadas: el binario precompilado se distribuye para CUDA 7.5 / T4, lo que apunta a NVIDIA T4 como referencia de validación.
- GPU de consumo: las cuantizaciones de 2 a 4 bits (Q2_K, IQ3_XS, IQ3_S, Q3_K_M, Q4_K_M) son compatibles con GPU de consumo con 6–8 GB de VRAM; las de 5 a 8 bits requieren más memoria.
- Opciones de despliegue: `llama.cpp` (binario precompilado incluido o rama `nemotron-academia` de `shan18/llama.cpp` fijada al commit `c7a2009584dce855eb7dece379010e89f1ceb521`), con herramientas `llama-cli`, `llama-server`, `llama-quantize` y `llama-imatrix`. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste por token crece con `dory2.num_loops` (52, 76 o más capas por token).

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparativa de rendimiento con alternativas. A continuación se compara únicamente en términos de parámetros, contexto y licencia con modelos de tamaño similar, indicando los datos no disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Dory2.0-4B-GGUF (niruai) | ~4,1B | 256K | OpenMDW-1.1 | Sí |
| Qwen2.5-3B-Instruct | ~3B | 32K (nativo) | Apache 2.0 | Sí |
| Llama 3.2 3B Instruct | ~3B | 128K | Llama 3.2 Community | Sí |
| Phi-3.5-mini-instruct | ~3,8B | 128K | MIT | Sí |

Rendimiento comparado: no disponible. La ventaja diferencial de Dory2.0-4B-GGUF es la ventana de 256K tokens, superior a la de los modelos de su rango de tamaño listados.

## Limitaciones y advertencias

- El modelo solo está entrenado y documentado para inglés; no se garantiza calidad en otros idiomas.
- La arquitectura looped requiere soporte específico: el GGUF estándar no basta. Hasta que se integre en una versión de `llama.cpp` (`ggml-org/llama.cpp#32766`), es necesario usar el binario precompilado o compilar la rama `nemotron-academia` de `shan18/llama.cpp` en el commit indicado.
- Las cuantizaciones de 2 y 3 bits (Q2_K con 71,7% de fidelidad, IQ3_XS con 84,7%) implican pérdida de calidad apreciable; Q2_K está etiquetada explícitamente como "expect noticeable quality loss".
- Los formatos IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS e IQ2_XXS no se incluyen porque `llama-quantize` requiere una entrada de matriz de importancia para `loop_cond_down.weight` en esos formatos de muy bajo bit.
- Las métricas de fidelidad (KLD) no miden precisión en razonamiento ni en benchmarks; no deben interpretarse como calidad de tarea.
- La licencia OpenMDW-1.1 aparece como "other" en el Hub; deben revisarse las condiciones del modelo base de NVIDIA antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines que requieran llamadas a funciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/niruai/Dory2.0-4B-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW-1.1 (referenciada en la model card): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Issue de soporte en llama.cpp: `ggml-org/llama.cpp#32766`
- Rama de compilación: `shan18/llama.cpp`, rama `nemotron-academia`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`
- Instagram de NIRU AI: https://www.instagram.com/niruailab
