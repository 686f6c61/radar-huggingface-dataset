# shebxyd/Kaze-4.7B-A530M-MIT-Repaired-GGUF

## Resumen
Kaze-4.7B-A530M-MIT-Repaired-GGUF es el paquete de cuantizaciones GGUF del modelo base shebxyd/Kaze-4.7B-A530M-MIT-Repaired, publicado por el usuario shebxyd bajo licencia MIT. Se trata de un modelo conversacional bilingüe español-inglés construido sobre la arquitectura `qwen2_moe` de tipo Mixture of Experts, con un total declarado de 4,7B de parámetros y 530M activos por token según el nombre del repositorio (dato recuento no verificado por la plataforma). El repositorio ofrece 20 cuantizaciones GGUF más un fichero de calibración `imatrix`, con tamaños desde 1,00 GB (IQ1_M) hasta 8,87 GB (BF16/F16).

El valor principal del repositorio es de despliegue: todas las cuantizaciones incluyen `output.weight` explícito, requisito que el cargador `qwen2moe` de `llama.cpp` necesita para cargar el modelo sin errores, y están calibradas con el fichero `kaze-imatrix.dat` (24,2 MB). Esto lo hace directamente utilizable en entornos de inferencia local y en el borde, donde un MoE de 530M de parámetros activos permite un coste por token acotado frente a un transformer denso equivalente.

El repositorio ocupa 64,7 GB en total para un modelo de 4,7B, un exceso que corresponde a la suma de las 20 cuantizaciones más la copia en BF16 y F16, no al tamaño de una única descarga. No hay datos de evaluación ni de descargas publicados en la ficha del modelo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts basada en `qwen2_moe` |
| Parametros totales | 4,7B (según el nombre del repositorio; recuento no verificado) |
| Parametros activos | 530M (según el nombre del repositorio; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, IQ1_M, IQ2_M, IQ2_XXS, IQ3_M, IQ3_XS, IQ4_NL, IQ4_XS, Q2_K, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q6_K, Q8_0; más fichero imatrix `kaze-imatrix.dat` (24,2 MB) |
| Idiomas soportados | es, en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo se etiqueta con la arquitectura `qwen2_moe`, es decir, un transformer con capas de mezcla de expertos en las que cada token activa una fracción de los parámetros. Según el nombre del modelo, activa 530M de parámetros sobre un total de 4,7B, una ratio de activación de aproximadamente el 11 por ciento. El diario del repositorio solo describe el proceso de exportación a GGUF: generación de 20 cuantizaciones con `output.weight` explícito y calibración mediante un fichero imatrix propio (`kaze-imatrix.dat`).

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, el número de expertos por capa, la penalidad de enrutamiento ni la longitud de contexto nativa. Tampoco se documenta si el "Repaired" del nombre alude a una corrección de pesos, de tokenizer o de plantilla de chat, ni se especifican innovaciones técnicas adicionales.

## Capacidades
- Generación de texto conversacional en español e inglés, con etiquetas `conversational` en el repositorio.
- Razonamiento de tipo multi-paso: no documentado en la model card y no verificable con benchmarks.
- Generación de código y matemáticas: no documentado.
- Tool calling y function calling: no documentado.
- Soporte de agentes: no documentado.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Despliegue en el borde: es la única capacidad respaldada explícitamente, con cuantizaciones de 1,00 a 2,68 GB recomendadas por el autor para edge y móvil.

## Casos de uso
- Asistente conversacional bilingüe en local: con tan solo 530M de parámetros activos, el modelo puede servir un chatbot español-inglés en un portátil o en una Raspberry Pi 5 con `Q4_K_M` (2,68 GB), reduciendo el coste por token respecto a un modelo denso de 5-7B.
- Traducción y reescritura español-inglés en el borde: la pareja de idiomas es exactamente la declarada; para aplicaciones de campo (tabletas sin conectividad) se puede empaquetar con `IQ3_M` (1,94 GB) en `llama.cpp` o LM Studio.
- Generación de borradores para corrección ortográfica y estilística en español: con la cuantización `Q5_K_M` (3,15 GB) se obtiene una calidad cercana a la de `Q8_0` con menos de la mitad de VRAM, y el bucle de reescritura se puede automatizar contra un servicio HTTP de `llama-server`.
- Prototipado de aplicaciones conversacionales integradas en MongoDB/MySQL u otro backend: `Q8_0` (4,71 GB) permite correr el modelo en una RTX 3060 de 12 GB dejando espacio para el contexto, lo que sirve para evaluar prompts antes de pasar a un modelo mayor.
- Clasificación y etiquetado de pares de texto es/en: el modelo es conversacional y puede recibir una instrucción de clasificación; para altas tasas de procesamiento se recomienda `Q4_K_S` (2,52 GB) y batch grande, aunque los benchmarks de esta tarea no están disponibles.
- Aprendizaje y desarrollo de interfaces con `llama.cpp`, Ollama y LM Studio: las cuantizaciones están específicamente construidas para cargar en el cargador `qwen2moe` sin el error por `output.weight` ausente, lo que hace este repositorio útil como caso de prueba o plantilla para quienes exportan MoE a GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Ficheros de pesos: de 1,00 GB (`IQ1_M`) a 8,87 GB (`BF16`/`F16`); los puntos habituales son 1,94 GB (`IQ3_M`), 2,68 GB (`Q4_K_M`), 3,64 GB (`Q6_K`) y 4,71 GB (`Q8_0`).
- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más el cache KV; con 530M de parámetros activos, el KV cache es reducido, pero la longitud de contexto no está publicada.
- GPU recomendadas: no hay datos del autor; por tamaño de fichero, `Q4_K_M` encaja en cualquier GPU de 4 GB o más, y `Q8_0` en una GPU de 8 GB o más con margen para contexto.
- GPU de consumo: sí cabe; 4-8 GB de VRAM son suficientes para cuantizaciones Q4/Q5 en tarjetas como GTX 1650, RTX 3050, RTX 3060 o superiores.
- CPU y dispositivos sin GPU: el modelo es también apto para inferencia en CPU y en móvil con `IQ3_M`, `IQ4_XS` o `Q4_K_M`, según la recomendación del autor.
- Opciones de despliegue: `llama.cpp`, Ollama y LM Studio (el repositorio declara compatibilidad con los tres); el cargador debe ser `qwen2moe`. No se ha verificado compatibilidad con vLLM o TGI, que normalmente requieren pesos safetensors y por tanto el modelo base, no esta carpeta GGUF.
- Latencia y throughput: no disponibles; no se han publicado números y el tamaño del KV cache no se conoce.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Kaze-4.7B-A530M-MIT-Repaired-GGUF | 4,7B totales / 530M activos (no verificado) | no disponible | MIT | GGUF | disponible |
| Modelo base shebxyd/Kaze-4.7B-A530M-MIT-Repaired | los mismos | no disponible | MIT | no disponible (probable safetensors) | disponible |
| Qwen1.5-MoE-A2.7B | 14,3B totales / 2,7B activos | 32k tokens | Apache-2.0 | safetensors, GGUF de terceros | no consultado en esta búsqueda |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32k tokens | Apache-2.0 | safetensors, GGUF de terceros | no consultado en esta búsqueda |

Los datos de Qwen1.5-MoE-A2.7B y Mixtral 8x7B se incluyen solo como referencia de categoría y no proceden de la búsqueda proporcionada; el autor de este repositorio no publica ninguna comparación. Los tres modelos son MoE con licencia permisiva y formatos GGUF disponibles, pero divergen en tamaño: Kaze apunta a dispositivos con 2-5 GB de presupuesto de memoria, mientras que Qwen1.5-MoE-A2.7B y Mixtral exigen bastante más VRAM aun activando fracciones menores de seguridad.

## Limitaciones y advertencias
- El tamaño del repo (64,7 GB) no es el tamaño del modelo: corresponde a las 20 cuantizaciones más BF16/F16; el usuario debe descargar solo el fichero que necesite.
- Los recuentos de 4,7B parámetros totales y 530M activos provienen del nombre del repositorio; la plataforma advierte explícitamente de que no ha verificado el recuento y no se deben inferir tamaños de pesos ni VRAM de él.
- No hay benchmarks, ni evaluación de calidad, ni descripción del proceso de entrenamiento del modelo base; cualquier uso en producción parte de una evaluación ciega.
- Solo están declarados dos idiomas (es, en); el rendimiento fuera de ellos no está respaldado.
- La calibración imatrix es un fichero propio del autor sin documentación; la fiabilidad de las cuantizaciones IQ/Qx_K frente a otras calibraciones no es verificable.
- No se documenta el estado de tool calling, agentes, modo de razonamiento ni contexto largo, por lo que no deben asumirse.
- La licencia MIT permite uso comercial sin restricciones de redistribución, pero no exime al usuario de comprobar el cumplimiento de licencias de las dependencias de `qwen2_moe` en `llama.cpp` si distribuye el binario.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso, lo que aumenta el riesgo de errores latentes en la plantilla de chat o en la exportación.
- Riesgo de alucinación: al no existir datos de evaluación, se corresponde asumir el riesgo habitual de un modelo pequeño conversacional, especialmente en contenido factual.

## Enlaces
- Repositorio GGUF: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired-GGUF
- Modelo base: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
