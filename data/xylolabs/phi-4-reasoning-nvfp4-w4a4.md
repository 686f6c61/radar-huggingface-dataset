# Xylolabs/Phi-4-reasoning-NVFP4-W4A4

## Resumen

Phi-4-reasoning-NVFP4-W4A4 es una version cuantizada en NVFP4 (4 bits en pesos y 4 bits en activaciones, W4A4) del modelo de razonamiento Phi-4-reasoning de Microsoft Research, publicada por Xylolabs. El modelo base es un transformer denso decoder-only de 14.000 millones de parametros con 32.768 tokens de contexto, afinado mediante supervised fine-tuning sobre trazas de cadena de pensamiento y aprendizaje por refuerzo, orientado a matematicas, ciencia y programacion.

La cuantizacion W4A4 reduce el peso de los ficheros a 9,72 GB (frente a los aproximadamente 28 GB en BF16) y acelera la lectura de prompts largos en GPUs Blackwell: 7.215 tokens/s para un prompt de 2.048 tokens en una DGX Spark, frente a 3.074 tokens/s de la variante solo de pesos. El coste es un aumento de la divergencia KL media respecto a BF16, de 0,013 a 0,033, con un 91,60 % de acuerdo top-1.

Es relevante porque demuestra que un modelo de razonamiento de 14B puede ejecutarse en una GPU de 24 GB con contexto completo de 32k, y porque documenta de forma cuantitativa el compromiso entre velocidad, tamano y fidelidad numerica de la cuantizacion NVFP4, un formato emergente en el ecosistema vLLM y NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (familia Phi-4, arquitectura phi3) |
| Parametros totales | 14B (modelo base); numero de parametros del checkpoint cuantizado no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 (4 bits pesos y 4 bits activaciones en las 160 capas de atencion y MLP); embeddings, capa de salida y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 9,7 GB) |

## Arquitectura y entrenamiento

El modelo base Phi-4-reasoning es un transformer denso decoder-only de 14B parametros, identico en arquitectura al Phi-4 original. Se entreno en Microsoft Research sobre 32 GPUs H100-80G durante 2,5 dias, con un dataset de 16.000 millones de tokens (aproximadamente 8.300 millones unicos) que combina prompts sinteticos y datos filtrados de alta calidad de dominios publicos, centrados en matematicas, ciencia y codigo, mas datos de alineacion para seguridad y Responsible AI. El ajuste incluye SFT sobre trazas de cadena de pensamiento y aprendizaje por refuerzo. Las salidas del modelo tienen dos secciones: un bloque de razonamiento y un bloque de resumen.

La version de Xylolabs aplica cuantizacion NVFP4 con ModelOpt sobre las 160 capas de atencion y MLP, manteniendo embeddings, capa de salida y normas en BF16. En vLLM, las activaciones se redondean a 4 bits solo en GPUs Blackwell (por ejemplo, DGX Spark); en GPUs anteriores debe usarse la variante solo de pesos. La evaluacion reportada mide divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens: KL media 0,03257 y top-1 del 91,60 %. La perplejidad en WikiText-2 es 10,10 frente a 9,66 en BF16.

## Capacidades

- Generacion de texto con modo de razonamiento explicito: produce una cadena de pensamiento seguida de un resumen, con parser `deepseek_r1` en vLLM.
- Razonamiento matematico y cientifico, con entrenamiento especifico en trazas de cadena de pensamiento.
- Generacion y analisis de codigo, incluyendo tareas de programacion de varios pasos.
- Razonamiento multi-paso y descomposicion de problemas complejos.
- Conversacion en formato chat; el modelo esta optimizado para prompts en formato chat.
- Compatibilidad con endpoints de text-generation-inference y vLLM.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, function calling, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo genera cadenas de pensamiento paso a paso utiles para resolver problemas de algebra, calculo o estadistica, y el bloque de resumen final facilita presentar la respuesta al usuario sin exponer el razonamiento completo.
- Generacion de codigo con explicacion: al estar entrenado en programacion y producir razonamiento previo, es adecuado para tareas donde se necesita justificar decisiones de diseno o depurar errores complejos.
- Despliegue en estaciones de trabajo con GPU de 24 GB: con 9,7 GB de pesos y 6,7 GB de KV cache para 32.768 tokens, cabe en una RTX 4090 o similar, lo que permite razonamiento de contexto largo en hardware consumer de gama alta.
- Servicio de inferencia de baja latencia en DGX Spark: la variante W4A4 lee prompts de 2.048 tokens a 7.215 tokens/s, adecuada para aplicaciones con prompts largos y muchos usuarios concurrentes en Blackwell.
- Evaluacion de cuantizacion en pipelines de investigacion: los datos de KL y top-1 frente a BF16 permiten usar este checkpoint como referencia para estudiar el impacto de NVFP4 en tareas de razonamiento.
- Analisis de documentos tecnicos largos: la ventana de 32k tokens permite procesar articulos cientificos o informes completos y extraer conclusiones razonadas.
- Educacion y tutoria: el formato de razonamiento mas resumen encaja con explicaciones pedagogicas donde se muestra el proceso y luego la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de fidelidad de la cuantizacion frente a BF16 son:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 9,72 GB |
| KL WikiText-2 | 0,03859 |
| KL chat | 0,02860 |
| KL held-out | 0,03053 |
| KL media | 0,03257 |
| Acuerdo top-1 | 91,60 % |
| Perplejidad WikiText-2 | 10,10 (BF16: 9,66) |
| Velocidad prompt 2.048 tokens (DGX Spark) | 7.215 tokens/s |
| Velocidad un usuario | 25,7 tokens/s |

Comparacion con la variante solo de pesos del mismo autor:

| Version | Prompt 2.048 tokens | Un usuario | KL media | Perplejidad |
|---|---:|---:|---:|---:|
| Solo pesos (NVFP4) | 3.074 tokens/s | 26,4 tokens/s | 0,013 | 9,80 |
| W4A4 (este fichero) | 7.215 tokens/s | 25,7 tokens/s | 0,033 | 10,10 |

## Requisitos de hardware

- VRAM estimada: 9,7 GB de pesos mas 6,7 GB de KV cache para 32.768 tokens; planificar una GPU de 24 GB.
- GPU recomendadas: NVIDIA Blackwell (DGX Spark) para la ruta W4A4 completa; en GPUs anteriores (Ampere, Hopper) usar la variante solo de pesos.
- Cabe en GPU consumer de 24 GB como la RTX 4090, siempre que se use la variante adecuada segun la generacion de GPU.
- Despliegue: vLLM (`vllm serve Xylolabs/Phi-4-reasoning-NVFP4-W4A4 --reasoning-parser deepseek_r1`), con `--gpu-memory-utilization 0.6` en DGX Spark; compatible con text-generation-inference y endpoints.
- Throughput estimado en DGX Spark con vLLM 0.34.0: 7.215 tokens/s de prefill para 2.048 tokens y 25,7 tokens/s de generacion por usuario.
- La variante solo de pesos requiere `--linear-backend humming` para las cifras reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Phi-4-reasoning-NVFP4-W4A4 (este) | 14B | 32k | NVFP4 W4A4 | MIT | 9,72 GB, 7.215 tokens/s de prefill en DGX Spark |
| Phi-4-reasoning-NVFP4 (solo pesos) | 14B | 32k | NVFP4 pesos | MIT | 3.074 tokens/s, KL 0,013, recomendado fuera de Blackwell |
| microsoft/Phi-4-reasoning (BF16) | 14B | 32k | BF16 | MIT | Referencia de calidad, perplejidad 9,66 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A4 degrada la fidelidad respecto a BF16: KL media 0,033 frente a 0,013 de la variante solo de pesos; el autor recomienda esta ultima para usos distintos de prompts largos en Blackwell.
- En GPUs no Blackwell, vLLM no redondea las activaciones a 4 bits; debe usarse la variante solo de pesos.
- A temperatura 0 el modelo entra en bucles de repeticion, igual que el original en BF16; usar temperatura 0,8, top_p 0,95 y top_k 50, y fijar siempre `max_tokens`.
- Riesgo de alucinacion inherente a modelos de razonamiento entrenados con datos sinteticos; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no disponibles; el modelo esta optimizado para prompts en formato chat.
- Licencia MIT, permisiva para uso comercial, con avisos de cambios en el fichero NOTICE del repositorio.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; su madurez en produccion no esta contrastada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-NVFP4-W4A4
- Variante solo de pesos: https://huggingface.co/Xylolabs/Phi-4-reasoning-NVFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Informe tecnico de Phi-4-reasoning: https://huggingface.co/papers/2504.21318
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-nvfp4-w4a4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos de benchmarks del autor: BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo
