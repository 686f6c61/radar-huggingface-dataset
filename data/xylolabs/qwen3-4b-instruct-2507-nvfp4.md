# Xylolabs/Qwen3-4B-Instruct-2507-NVFP4

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 es una cuantizacion NVFP4 del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs mediante el formato ModelOpt de NVIDIA. Se trata de una version de pesos de 4 bits (formato FP4 E2M1 con escalas por grupo de 16) orientada a inferencia en GPU con vLLM usando la opcion de cuantizacion modelopt_fp4. El modelo base es un transformer de ~4.000 millones de parametros de la familia Qwen3 en su variante Instruct-2507, entrenado para generacion de texto y conversacion, con soporte de contexto de hasta 32.768 tokens segun la configuracion de servicio recomendada.

La relevancia de esta ficha radica en que reduce el peso del checkpoint a 2,82 GB frente a los ~8 GB de BF16, manteniendo una divergencia KL media de 0,04018 y un 92,52 % de acuerdo top-1 con BF16, lo que la hace practica para despliegues de baja VRAM en tarjetas NVIDIA con soporte FP4. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

El checkpoint fue cuantizado con OBS/GPTQ sobre las 36 capas del decodificador, dejando embeddings, normas y lm_head en BF16. Es una pieza estrictamente de despliegue: no modifica las capacidades del modelo base, solo su representacion numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado NVFP4 |
| Parametros totales | ~4B (modelo base Qwen3-4B); recuento de parametros del repo sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (segun el comando de vLLM de la model card) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, W4A16) con escalas por grupo de 16; embeddings, norms y lm_head en BF16 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 2,8 GB), compatible con vLLM via `--quantization modelopt_fp4` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507: un transformer decoder-only denso de aproximadamente 4.000 millones de parametros, con qwen3 como generador de texto y pipeline de text-generation. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplico RLHF o DPO en el modelo base; esa informacion pertenece a la ficha de Qwen/Qwen3-4B-Instruct-2507, no reproducida en el material disponible.

La innovacion tecnica de esta publicacion es el procedimiento de cuantizacion: OBS/GPTQ aplicado a las 36 capas del decodificador con cuantizacion NVFP4 (FP4 E2M1 con escalas compartidas por bloque de 16), dejando las capas sensibles (embeddings, normas y lm_head) en BF16. La version del 22 de diciembre de 2026 reemplazo los pesos para que las capas que vLLM fusiona compartan una unica escala y para eliminar las escalas de activacion de los ficheros; la model card advierte que con activaciones de 4 bits tambien, la perplejidad en DGX Spark empeora a 16,9 y 13,8 frente a 16,1 y 13,3 en modo solo-pesos.

## Capacidades

- Generacion de texto en modo conversacional y de instrucciones, heredadas del Qwen3-4B-Instruct-2507.
- Razonamiento de varios pasos y generacion de codigo, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no declarado explicitamente en la model card de esta cuantizacion; depende del modelo base y no esta verificado.
- Capacidades multilingues: no documentadas en esta ficha ni en la model card, aunque el modelo base es multilingue.
- Modo de razonamiento ("thinking") de Qwen3: no confirmado en esta cuantizacion; la model card no lo menciona.
- Capacidades de vision o audio: no disponibles.
- Servido en vLLM con cuantizacion modelopt_fp4 y compatibilidad con text-generation-inference (etiqueta endpoints_compatible).

## Casos de uso

- Atencion al cliente en produccion: un asistente multi-turno con hasta 32.768 tokens de contexto cabe en una unica GPU NVIDIA con soporte FP4 y 2,82 GB de pesos, lo que reduce el coste por instancia frente a BF16.
- Generacion de codigo asistida en IDE o CLI: el checkpoint de 2,82 GB puede servirse en vLLM y consumirse desde un editor; se beneficia del rendimiento en instrucciones del Qwen3-4B Instruct-2507.
- Extraccion y resumen de documentos largos: la ventana de 32.768 tokens permite procesar contratos, informes o articulos completos en una sola pasada.
- Clasificacion y enrutado de peticiones en pipelines de datos: un modelo de 4B cuantizado como este es adecuado para etiquetado masivo de baja latencia donde no se requiere precision maxima.
- Agentes ligeros con acceso a herramientas: si el modelo base soporta function calling, el checkpoint puede integrarse en orquestadores de agentes con coste reducido por GPU.
- Despliegue en servidores DGX Spark o tarjetas de gama media con FP4: la model card aporta mediciones de perplejidad en DGX Spark, lo que valida escenarios de inferencia en hardware compacto.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de cuantizacion NVFP4 de Qwen3-4B para comparar perplejidad y acuerdo top-1 frente a BF16 o a otras cuantizaciones.

## Benchmarks y rendimiento

Datos publicados en la model card (cuantizacion NVFP4 W4A16 frente a BF16):

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 2,82 GB | No disponible |
| WikiText-2 KL | 0,02818 | No disponible |
| Chat KL | 0,06379 | No disponible |
| Held-out KL | 0,02857 | No disponible |
| Mean KL | 0,04018 | No disponible |
| Acuerdo top-1 | 92,52 % | No disponible |
| Respuestas correctas | 7/7 | 7/7 |

| Servido en vLLM | Redondeo | WikiText-2 perplejidad | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 16,1 | 13,3 |
| BF16, NVIDIA H200 | - | 15,6 | 13,1 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 16,1 | 13,3 |
| BF16, NVIDIA DGX Spark | - | 15,6 | 13,1 |

Las metricas KL y de acuerdo top-1 se calcularon sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, con las escalas que aplica vLLM. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible; la model card remite a BENCHMARKS.md y accuracy-by-size.csv del repositorio para datos adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,82 GB en disco; en vLLM se anaden la cache KV y las capas BF16 de embeddings, normas y lm_head, por lo que el consumo real sera mayor, aunque no se publica una cifra exacta.
- GPU recomendadas: NVIDIA H200 (medicion publicada en la model card) y NVIDIA DGX Spark; se requiere hardware con soporte para FP4 E2M1.
- Cabe en consumer GPU: solo en tarjetas NVIDIA con soporte de FP4 y al menos la memoria necesaria para pesos mas cache KV; la model card no confirma modelos consumer concretos.
- Opciones de despliegue: vLLM con `vllm serve Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`; la model card indica que ese comando inicia en vLLM 0.35.0 sobre una NVIDIA H200. No se documentan soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 | ~4B | Hasta 32.768 tokens (config vLLM) | NVFP4 W4A16, 2,82 GB | Apache 2.0 | Hugging Face, 458 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | ~4B | No especificado en esta ficha | BF16 | Apache 2.0 | Hugging Face |
| Modelos Qwen3 de la familia 4B con otras cuantizaciones | ~4B | Depende de la configuracion | No disponibles en el material | Apache 2.0 (base) | No disponible |

No se dispone de datos comparativos de rendimiento en benchmarks estandar frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; hereda los del Qwen3-4B-Instruct-2507 base.
- Riesgo de alucinacion: no evaluado en la model card; el modelo base es un modelo de 4B, por lo que el riesgo es comparable al de modelos de su tamano.
- Limitaciones de contexto e idioma: la lista de idiomas no esta disponible; el contexto maximo documentado (32.768 tokens) depende de la configuracion de vLLM y no de una declaracion propia del checkpoint.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el archivo NOTICE y la atribucion correspondiente.
- Caveat de produccion: la cuantizacion solo la ha validado el autor en vLLM 0.35.0 sobre NVIDIA H200 y DGX Spark; otros backends no estan certificados.
- Caveat numerico: con activaciones de 4 bits la perplejidad empeora (16,9 y 13,8 en DGX Spark) frente al modo solo-pesos (16,1 y 13,3); la model card indica que los ficheros actuales no incluyen escalas de activacion.
- Caveat de version: el 22 de diciembre de 2026 se reemplazaron los pesos; las evaluaciones anteriores a esa fecha pueden no corresponder a los ficheros actuales.
- El recuento de parametros del repositorio no esta verificado, por lo que el tamano efectivo no debe inferirse a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs con assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/BENCHMARKS.md
- Datos por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/accuracy-by-size.csv
