# ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled es una version destilada y cuantizada en GGUF (`Q4_K_M`) del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por el usuario ZedHez. Se trata de un modelo de lenguaje de arquitectura hibrida Mamba-2/MoE con 31,58 mil millones de parametros totales y unos 3.000 millones activos por token, disenado para generacion de texto, razonamiento matematico y programacion agentica. La version DoryDistilled ajusta el modelo base mediante destilacion supervisada a partir del profesor `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` en modo de 4 bucles (`k=4`), usando 164 soluciones olimpicas verificadas y 841.856 tokens.

El objetivo concreto de esta variante es reducir el "sobrepensamiento" (overthinking) en problemas matematicos de nivel olimpiada, un comportamiento en el que el Cascade-3 original tiende a superar los 10.000 tokens antes de emitir la respuesta. Segun la model card, la destilacion solo actualiza los pesos densos de las capas 14-37 (699,4 millones de parametros) y no introduce ninguna sobrecarga computacional adicional en tiempo de ejecucion respecto al grafo estandar de `NemotronH`.

Es relevante ahora por su empaquetado practico: un unico archivo GGUF de 22,83 GiB ejecutable en `llama.cpp`, compatible con tarjetas de 32 GB para inferencia completa y con tarjetas de 24 GB mediante offload parcial o reparto en dos GPU. El repositorio acumula 418 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida `NemotronH` (`nemotron_h_moe`): 52 capas compuestas por 23 Mamba-2, 6 NoPE GQA y 23 MoE |
| Parametros totales | 31.577.940.288 (~31,58B) |
| Parametros activos | ~3B por token (MoE con 128 expertos enrutados, top-6, mas 1 compartido) |
| Longitud de contexto | Hasta 131.072 tokens (configuracion documentada en `llama-server`) |
| Tipos de cuantizacion | `Q4_K_M` (6,21 BPW, mezcla por tensor: `Q4_K`, `Q5_0`, `Q8_0`, normas y sesgos de router en `F32`) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (heredada de NVIDIA Nemotron-Labs-Cascade-3 y Dory2.0) |
| Formato de pesos | GGUF (tambien existe una variante en formato Basalt de ~18 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo hibrido de estado espacial y atencion: `NemotronHForCausalLM` con 52 capas distribuidas en 23 bloques Mamba-2, 6 capas de atencion GQA sin codificacion posicional (NoPE) y 23 bloques MoE. Cada capa MoE contiene 128 expertos enrutados con seleccion top-6 y un experto compartido. Solo existen 6 capas de atencion con 2 cabezas KV, lo que explica que la cache KV cuantizada a `q8_0` ocupe apenas ~0,4 GB en 131K tokens; el modelo no fue entrenado por el autor de este repositorio, sino que parte del checkpoint de NVIDIA y la destilacion solo toca los pesos densos de las capas 14-37.

El proceso de destilacion descrito consiste en ajuste supervisado sobre 164 soluciones de problemas olimpicos verificadas (respuesta correcta exacta y sin truncar) generadas por el profesor Dory2.0-4B en modo `k=4`, extraidas de los shards de entrenamiento de `nvidia/OpenMathReasoning`. Se usan 841.856 tokens, 2 epocas, tasa de aprendizaje `1,5e-5` con decaimiento coseno y un anclaje KL de 0,05 contra Cascade-3 base. El entrenamiento requirio 25,4 minutos sobre 2x RTX 5090 + 2x RTX 3090. La model card indica que no hay overhead adicional en runtime por usar exactamente el mismo grafo `NemotronH`, y que los expertos enrutados, embeddings, el bloque de entrada 0-13, el bloque de salida 38-51 y `lm_head` permanecen intactos.

## Capacidades

- Razonamiento matematico y resolucion de problemas de nivel olimpiada y universitario, con mejora declarada de exactitud en matematica dura.
- Modo de razonamiento ("thinking") con etiquetas think, configurable mediante `--reasoning-format deepseek` en `llama.cpp` y desactivable con `--reasoning-budget 0` o `enable_thinking: false`.
- Programacion agentica y generacion de codigo, orientada a flujos con tool calling segun los tags de la model card (`agentic-coding`, `reasoning`).
- Destilado especificamente para reducir el sobrepensamiento: el modelo base tiende a pasar de 10K tokens en problemas olimpicos, mientras que esta variante finaliza de forma limpia segun su autor.
- Generacion de texto conversacional para interfaces de chat (`conversational`).
- Compatibilidad con endpoints: el repositorio esta marcado como `endpoints_compatible`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia en problemas de olimpiada matematica: el modelo puede resolver enunciados que requieren razonamiento paso a paso extenso, y la destilacion sobre soluciones verificadas de `OpenMathReasoning` lo hace especialmente adecuado para este dominio.
- Generacion de codigo en pipelines de CI/CD: al soportar formato de razonamiento y desactivarse el modo think con presupuesto cero, se puede usar como generador rapido de parches y tests en integracion continua.
- Agentes de programacion multi-paso: los tags `agentic-coding` y la ventana de 131K tokens permiten mantener el estado de una tarea larga con varios archivos y llamadas a herramientas en el contexto.
- Despliegue en estacion de trabajo local: el archivo GGUF de 22,83 GiB cabe completo en una RTX 5090 o V100 de 32 GB, lo que permite ejecutar el modelo sin conexion en entornos aislados o con datos sensibles.
- Servicio de chat autohospedado: con `llama-server` y contexto de 131K tokens a cache KV de ~0,4 GB, se puede atender conversaciones multi-turno de documentacion o soporte tecnico en una sola GPU.
- Tutorizacion academica de matematicas: el ajuste sobre soluciones exactas olimpicas lo hace apropiado para explicar derivaciones largas con correccion verificable del resultado final.
- Evaluacion comparativa de cuantizaciones: al mantener la misma politica de tipos por tensor que el GGUF oficial de NVIDIA, sirve como referencia para medir el impacto de la cuantizacion `Q4_K_M` frente a BF16 en modelos hibridos Mamba/MoE.

## Benchmarks y rendimiento

La model card menciona resultados de benchmarks medidos en 2x RTX 5090, pero la seccion correspondiente aparece truncada en la informacion proporcionada, sin cifras completas de MMLU, HumanEval, GSM8K u otros tests. No se han publicado resultados de benchmarks completos en la informacion disponible.

Ademas, la model card cita una mejora cualitativa en "exactitud en matematica dura" y "0% de cortes por sobrepensamiento" sobre el Cascade-3 original, sin percentiles ni metricas numericas verificables en el texto disponible.

## Requisitos de hardware

- VRAM estimada: 22,83 GiB de pesos en `Q4_K_M`; cache KV `q8_0` de ~0,4 GB a 131K tokens gracias a las 6 capas de atencion con 2 cabezas KV.
- GPU de 32 GB (RTX 5090, RTX 5090 Laptop, V100 32 GB): inferencia completa en una sola tarjeta, con `-c 131072` o `--fit off`.
- GPU de 24 GB (RTX 3090, RTX 4090): es necesario `--fit on --fit-target 1024` para descargar capas o cache a RAM del sistema, o repartir en dos GPU de 24 GB con `-ngl 99 --split-mode layer`.
- Opciones de despliegue: `llama.cpp` (builds que soporten `nemotron_h_moe`), `llama-server`, `llama-cli`, `llama-quantize`, `convert_hf_to_gguf.py` y Ollama mediante `Modelfile`.
- Throughput declarado: el pack Basalt equivalente (DFlash 2 con decodificacion especulativa sin perdida) alcanza ~700-1.300 tok/s de decodificacion en RTX 5090; para este GGUF `Q4_K_M` no se proporcionan cifras propias.
- Latencia: no disponible.
- Configuracion de muestreo recomendada: `temperature=1.0`, `top_p=0.95`, con `top_k=40` y `min_p=0.05` como alternativas; `temperature=0.0` para evaluacion determinista.
- Para problemas olimpicos se recomienda `max_tokens` >= 10.240 o ilimitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cascade-3-30B-A3B-DoryDistilled (Q4_K_M) | 31,58B totales / ~3B activos | Hasta 131K | GGUF Q4_K_M (22,83 GiB) | OpenMDW-1.1 | Destilado para reducir sobrepensamiento matematico |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | 31,58B totales / ~3B activos | No disponible | Pesos originales y GGUF oficial | OpenMDW-1.1 | Modelo base; segun la card, tiende a sobrepensar >10K tokens en olimpiadas |
| `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` | 4B | No disponible | BF16 | OpenMDW-1.1 | Profesor usado en la destilacion a `k=4`; mucho menor tamano |
| Cascade-3-30B-A3B-DoryDistilled-Basalt | 31,58B totales / ~3B activos | No disponible | Basalt (~18 GiB) | OpenMDW-1.1 | Variante con DFlash 2 y decodificacion especulativa (~700-1.300 tok/s en RTX 5090) |

## Limitaciones y advertencias

- La destilacion se apoya en solo 164 soluciones olimpicas verificadas y 841.856 tokens, un conjunto muy pequeno; el riesgo de sobreajuste a ese dominio y de degradacion en otras tareas no se documenta.
- El modelo base `Cascade-3` segun el autor tiene una tendencia documentada al sobrepensamiento en matematica dura; la correccion no se ha verificado con benchmarks publicados en la informacion disponible.
- Sesgos: al no estar disponibles los idiomas soportados ni datos de composicion del corpus base, no se pueden evaluar sesgos linguisticos o culturales.
- Riesgo de alucinacion: no hay datos de evaluacion de veracidad o calibracion en la informacion proporcionada.
- Licencia OpenMDW-1.1: es una licencia de tipo "other" heredada; es necesario revisar sus terminos antes de uso comercial en produccion.
- La cuantizacion `Q4_K_M` mezcla tipos por tensor (`Q4_K`, `Q5_0`, `Q8_0`), lo que el autor justifica como de mejor precision en Mamba-2 y MoE, pero implica un archivo mas grande que el Q4 denso tipico (~22,8 GiB frente a ~17 GB).
- Requiere builds de `llama.cpp` con soporte para `nemotron_h_moe`, `--jinja` y formato de razonamiento `deepseek`; versiones antiguas pueden no cargar el modelo correctamente.
- En tarjetas de 24 GB es necesario usar offload o repartir en dos GPU; un despliegue en una sola GPU de 24 GB sin `--fit` fallara por falta de memoria.
- No hay informacion de contexto efectivo real ni de rendimiento en idiomas distintos del ingles.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Profesor Dory2.0: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Variante Basalt con decodificacion especulativa: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-Basalt
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset de entrenamiento citado: `nvidia/OpenMathReasoning` (sin URL directa en la informacion proporcionada)
- Imagen de comparativa de benchmarks: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-GGUF/resolve/main/charts/01_overview_hero.png
