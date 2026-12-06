# UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-Optimus

## Resumen

Qwen2.5-7B-Instruct-V-CORE-L1-Optimus es una cuantizacion del modelo Qwen/Qwen2.5-7B-Instruct realizada por el autor UniversalMetricMismatch mediante una herramienta propia denominada V-CORE (L-1)-Certified v6.0, que el autor describe como un motor de cuantizacion post-entrenamiento verificado formalmente en Lean 4 (27 modulos, sin pasos `sorry`). El objetivo declarado es reducir el peso del modelo original de aproximadamente 14,5 GB a unos 5,6 GB (ratio de compresion 2,60x) manteniendo la fidelidad matematica mediante tecnicas que el autor denomina medianas L-1, compensacion de curvatura entre capas y codigos esfericos hiperbolicos E_8.

El modelo se distribuye en dos formatos: un bundle nativo `.vcore` que requiere la libreria propietaria `vcore-l1-certified` y un fichero `.gguf` compatible con llama.cpp, Ollama y LM Studio. La model card incluye resultados de benchmarks ejecutados sobre una NVIDIA Tesla T4, aunque las cifras publicadas (MMLU 40,0% con 20 muestras, GSM8K 60,0% con 5 muestras, HumanEval 80,0% con 5 muestras) corresponden a muestras muy pequenas y no son directamente comparables con las evaluaciones estandar de estos benchmarks.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo de cuantizacion agresiva a INT4 sobre un modelo base consolidado (Qwen2.5-7B-Instruct), con un aparato de certificacion formal poco habitual en el ecosistema open source. Conviene tratarlo con cautela por la escasa validacion externa, el numero reducido de descargas (3129) y la ausencia de un proceso de evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Qwen2.5-7B-Instruct) |
| Parametros totales | 4.558.020.880 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa n_ctx=2048 |
| Tipos de cuantizacion | INT4 (196 capas), con soporte declarado de 1.58-bit y E_8 esferico (0 capas aplicadas); tags indican 8-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, bundle nativo `.vcore` |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen2.5-7B-Instruct, que a su vez es un transformer decoder-only de la familia Qwen2.5 con atencion por grupos (GQA), RoPE y contexto largo nativo. La model card no detalla la composicion del dataset de entrenamiento original ni el proceso de alineacion (RLHF/DPO) de Qwen2.5, por lo que esos datos deben consultarse en la model card del modelo base.

La innovacion tecnica que reclama el autor se concentra en el motor de cuantizacion V-CORE: permutacion de canales basada en medianas L-1 para aislar valores atipicos, compensacion de curvatura cruzada entre proyecciones (`v_proj -> o_proj`, `up_proj -> down_proj`), una rejilla de decadas "Optimus v6" con resonancia de fase, y un mecanismo de cache KV dinamico (`VCoreDynamicCache`) que el autor describe como "electric-lock" para evitar deriva en contexto largo. El autor afirma que todo el pipeline esta verificado en Lean 4 con una cota de deriva maxima por bloque de 0,0905 y una comprobacion de integridad matricial de Freivalds. No hay validacion independiente de estas afirmaciones ni publicacion revisada por pares.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento de varios pasos y cadena de pensamiento (los benchmarks GSM8K y MMLU del autor se ejecutan con CoT y 0-shot respectivamente).
- Generacion de codigo (HumanEval reportado en la model card).
- Recuperacion en contexto largo: el autor reporta 100% en Needle-in-a-Haystack a 2K con cache KV cuantizada.
- Soporte declarado de API compatible con OpenAI mediante `vcore-serve`, lo que habilita integracion con clientes como Cline, Continue u Open WebUI.
- Compatibilidad con llama.cpp, Ollama y LM Studio a traves del fichero GGUF incluido.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card; el modelo base Qwen2.5 soporta mas idiomas, pero esta cuantizacion no lo declara.
- No se documentan capacidades de vision, audio ni tool calling especificas de esta version.

## Casos de uso

- Despliegue en hardware de gama baja: el bundle de 5,6 GB cabe en GPUs consumer con 8 GB de VRAM (RTX 3060, RTX 4060) y permite ejecutar un modelo de 7B cuantizado en portatiles, algo relevante para prototipado local sin infraestructura cloud.
- Servicio de chat local con API compatible OpenAI: mediante `vcore-serve` se puede exponer un endpoint en el puerto 8000 y conectarlo a asistentes de codigo como Cline o Continue, usando el modelo como backend de autocompletado y explicacion de codigo.
- Experimentacion educativa con cuantizacion: el repo incluye kernels CUDA/AVX2 y pruebas Lean 4, lo que lo hace util como material de estudio para quienes investigan tecnicas de cuantizacion post-entrenamiento y verificacion formal.
- Analisis de documentos cortos en ingles: con contexto efectivo de 2K verificado en el benchmark Needle-in-a-Haystack, sirve para resumir o extraer informacion de fragmentos de texto acotados.
- Generacion de codigo en entornos sin GPU dedicada: el fichero GGUF permite ejecucion en CPU via llama.cpp u Ollama, adecuado para tareas de generacion de scripts y funciones simples en maquinas de desarrollo sin acelerador.
- Evaluacion comparativa de motores de cuantizacion: al incluir metricas de perplejidad en WikiText-2 (7,9537) y errores relativos L1 frente a BitNet, puede usarse como referencia en estudios internos sobre perdida de calidad por cuantizacion, siempre con espiritu critico.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, ejecutados sobre NVIDIA Tesla T4:

| Benchmark | Metrica | Resultado |
|---|---|---|
| Compresion | Reduccion de tamano (14,5 GB -> 5,6 GB) | 2,60x |
| WikiText-2 (raw-v1) | Perplejidad | 7,9537 |
| HumanEval | Pass@1 (5 muestras) | 80,0% (4/5) |
| Needle-in-a-Haystack (2K) | Recuperacion con KV-cache INT4/2-bit | 100% |
| GSM8K (CoT) | Exact Match (5 muestras) | 60,0% (3/5) |
| MMLU (0-shot) | Precision (20 muestras) | 40,0% (8/20) |
| Matriz A/B [4096x4096] | Error L1 relativo vs BitNet (0,5097) | 0,4088 (-19,8%) |

Advertencia: los tamanos de muestra son muy reducidos (5 y 20 ejemplos), por lo que los intervalos de confianza son amplios y las cifras no son comparables con las evaluaciones estandar de estos benchmarks en la literatura. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,6 GB para el bundle `.vcore` en INT4; el fichero GGUF ocupa un tamano similar.
- GPU recomendadas: el autor reporta benchmarks en NVIDIA Tesla T4 (16 GB); el modelo deberia caber en GPUs consumer de 8 GB o mas.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4070 y superiores con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (via GGUF); `vcore-serve` para API compatible OpenAI; `vcore-web` para interfaz web; `vcore-ui` para terminal; `vcore-run` para ejecucion nativa C++17/AVX2 en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-V-CORE-L1-Optimus | 4.558 M (cuantizado) | no disponible (2K en ejemplos) | safetensors, GGUF, .vcore | Apache 2.0 | Cuantizacion INT4 con certificacion Lean 4 declarada |
| Qwen/Qwen2.5-7B-Instruct (base) | 7.616 M | 32.768 tokens (nativo) | safetensors | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| Qwen2.5-7B-Instruct-GGUF (oficial) | 7.616 M | 32.768 tokens | GGUF | Apache 2.0 | Cuantizaciones oficiales Q4_K_M, Q5_K_M, etc. |
| Llama-3.1-8B-Instruct | 8.030 M | 128.000 tokens | safetensors, GGUF | Llama 3.1 Community | Alternativa de tamano similar con contexto mucho mayor |

La comparacion con cuantizaciones oficiales de Qwen2.5 es la mas directa: el modelo aqui descrito aplica una rejilla INT4 propia en lugar de las cuantizaciones GGUF estandar, y anade un formato propietario. No hay datos que permitan afirmar que supere a las cuantizaciones oficiales en calidad.

## Limitaciones y advertencias

- Validacion externa practicamente nula: 1 like y 3129 descargas en el momento de la ficha; no hay evaluaciones independientes publicadas.
- Los benchmarks del autor usan muestras de 5 y 20 ejemplos, insuficientes para extraer conclusiones robustas sobre calidad.
- El modelo solo declara soporte de ingles; el uso en castellano no esta garantizado ni evaluado.
- El contexto efectivo no esta documentado en la model card; los ejemplos usan 2K tokens, muy por debajo de los 32K del modelo base.
- El bundle `.vcore` requiere la libreria propietaria `vcore-l1-certified`, cuyo repositorio es de un unico autor; riesgo de mantenimiento y de seguridad de la cadena de suministro.
- Las afirmaciones de verificacion formal en Lean 4 y de cotas de deriva no han sido auditadas por terceros; deben tratarse como declaraciones del autor, no como hechos verificados.
- La cuantizacion INT4 agresiva puede degradar el razonamiento y el multilingueismo respecto al modelo base; el MMLU reportado (40,0%) es notablemente bajo frente a los valores tipicos de Qwen2.5-7B-Instruct en MMLU.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y la del motor `.vcore` antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos de 7B cuantizados, agravado por la perdida de precision de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-Optimus
- Repositorio del motor V-CORE: https://github.com/fomamarkov-creator/vcore-l1-certified
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
