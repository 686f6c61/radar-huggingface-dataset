# rasyosef/K2-Horizon-32B-DSpark

## Resumen

K2-Horizon-32B-DSpark es un modelo borrador (draft model) para decodificacion especulativa sin perdida, desarrollado por el usuario rasyosef y disenado especificamente para acelerar la inferencia de IFM/K2-Horizon-32B-NVFP4. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo verificador (de 32B parametros) valida en paralelo, reduciendo la latencia sin alterar la distribucion de salida del modelo base.

El modelo sigue un diseno estilo Qwen3 de 4 capas con aproximadamente 1.120 millones de parametros en bfloat16, lo que lo hace lo suficientemente ligero para anadirse como componente auxiliar en despliegues con vLLM. Fue entrenado con la libreria speculators sobre 100.000 prompts de Open PerfectBlend y respuestas generadas por el verificador, con una longitud de secuencia de 8192 tokens.

Su relevancia practica reside en las ganancias de rendimiento reportadas: hasta 5,09x de aceleracion en razonamiento matematico, 4,33x en RAG y 3,75x en generacion de codigo (HumanEval) a temperatura 0, con una longitud media de aceptacion de 4,12 tokens por paso de verificacion con tamano de bloque 8. La licencia Apache 2.0 facilita su integracion en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Qwen3, 4 capas (3 con sliding-window de 512 y 1 con atencion completa), modelo borrador para decodificacion especulativa |
| Parametros totales | 1.122.578.689 (~1,12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con secuencias de 8192 tokens; no evaluado mas alla de 8K |
| Tipos de cuantizacion | Pesos en bfloat16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

Especificaciones adicionales de la arquitectura: hidden size 5120, MLP 8192, 40 cabezas de query y 8 de KV (head dim 128), vocabulario del borrador de 32.000 tokens (reducido desde 250.624), estados ocultos auxiliares tomados de las capas 2, 16, 32, 48 y 62 del verificador, y tamano de bloque 8.

## Arquitectura y entrenamiento

El modelo es un transformer de 4 capas que actua como borrador en un esquema de decodificacion especulativa. Las tres primeras capas emplean atencion de ventana deslizante de 512 tokens y la ultima usa atencion completa, un patron habitual en modelos borrador para mantener bajo el coste computacional por paso de propuesta. El vocabulario se reduce de 250.624 a 32.000 tokens para acelerar la proyeccion de salida, y el modelo consume estados ocultos auxiliares extraidos de cinco capas intermedias del verificador (2, 16, 32, 48 y 62), lo que le permite alinear sus predicciones con la representacion interna del modelo de 32B.

El entrenamiento se realizo con la libreria speculators (proyecto de vLLM) sobre 100.000 prompts del dataset mlabonne/open-perfectblend junto con respuestas generadas por el verificador, con longitud de secuencia 8192. Se ejecutaron 3 epocas con tasa de aprendizaje 3e-4, scheduler coseno con 4% de warmup, y una funcion de perdida combinada con pesos `{"ce": 0.1, "tv": 0.9}` (entropia cruzada y distancia de variacion total). Todo el entrenamiento se llevo a cabo en una unica GPU NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo borrador cuyo objetivo es replicar la distribucion del verificador.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sin perdida junto a IFM/K2-Horizon-32B-NVFP4.
- Aceleracion de inferencia en tareas de razonamiento matematico, RAG, generacion de codigo, escritura, QA, tool calling, traduccion y resumen (todas evaluadas en el benchmark speculator_benchmarks).
- Integracion con vLLM mediante `--speculative-config`, con soporte para tool calling y reasoning parser (`k2_horizon`) heredados del verificador.
- No es un modelo autonomo: no genera respuestas por si mismo fuera del esquema de verificacion.
- Capacidades multilingues: no disponibles de forma independiente; dependen del verificador.

## Casos de uso

- Servicio de inferencia de alto rendimiento con vLLM: desplegar K2-Horizon-32B-NVFP4 junto con este borrador para multiplicar el throughput en produccion, especialmente en cargas de razonamiento matematico (5,09x) y RAG (4,33x).
- Asistentes de codigo en IDE o pipelines CI/CD: la aceleracion de 3,75x en HumanEval reduce la latencia percibida en autocompletado y generacion de parches, manteniendo la calidad del modelo verificador.
- Sistemas RAG con contexto largo: la mejora de 4,33x en el subconjunto rag permite servir consultas sobre documentos extensos con menor coste por token generado.
- Atencion al cliente automatizada: el soporte de tool calling (aunque con menor aceptacion, 3,589) permite integrar el modelo en flujos con llamadas a funciones y parser de razonamiento del verificador.
- Traduccion y resumen por lotes: aunque la aceptacion es menor (3,014 y 2,716 respectivamente), sigue ofreciendo aceleracion frente a la inferencia sin borrador en tareas de alto volumen.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: el modelo sirve como referencia reproducible para comparar estrategias de borrador con el dataset speculator_benchmarks.

## Benchmarks y rendimiento

Evaluacion sobre RedHatAI/speculator_benchmarks, temperatura 0, una NVIDIA RTX PRO 6000 Blackwell, concurrencia 1. Baseline: K2-Horizon-32B-NVFP4 sin decodificacion especulativa.

Throughput (tokens/s, salida media):

| Subconjunto | Baseline | DSpark | Aceleracion |
|---|---|---|---|
| math_reasoning | 55,8 | 284,2 | 5,09x |
| rag | 54,4 | 235,3 | 4,33x |
| HumanEval | 55,3 | 207,1 | 3,75x |

Longitud de aceptacion (tokens confirmados por paso de verificacion, maximo 9,0 con bloque 8):

| Subconjunto | acceptance_length | pos_0 | pos_3 | pos_7 |
|---|---|---|---|---|
| math_reasoning | 5,911 | 89,8% | 62,0% | 40,1% |
| rag | 4,926 | 82,4% | 48,2% | 25,5% |
| writing | 4,258 | 76,2% | 38,5% | 20,0% |
| HumanEval | 4,215 | 80,8% | 37,9% | 16,7% |
| question | 4,143 | 75,1% | 37,2% | 18,7% |
| qa | 4,112 | 75,9% | 37,8% | 17,4% |
| tool_call | 3,589 | 72,3% | 30,1% | 9,9% |
| translation | 3,014 | 67,2% | 21,2% | 4,5% |
| summarization | 2,716 | 66,9% | 16,5% | 1,4% |

Media ponderada global: 4,117 sobre 309.840 pasos de verificacion.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 2,2 GB en bfloat16 (1,12B parametros), mas el espacio de estados KV y overhead de vLLM.
- El requisito dominante es el del verificador K2-Horizon-32B-NVFP4, no el del borrador; el borrador es un anadido ligero.
- GPU de referencia en la evaluacion: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB). No se han publicado mediciones en A100, H100 ni RTX 4090.
- Despliegue soportado: vLLM con `--speculative-config` y `--trust-remote-code`; no se documenta soporte para llama.cpp, Ollama ni TGI.
- Throughput medido con el verificador: hasta 284,2 tokens/s en math_reasoning con concurrencia 1.
- No cabe en GPU consumer como modelo autonomo relevante; como borrador, su huella es pequena, pero el verificador de 32B en NVFP4 condiciona el hardware total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| K2-Horizon-32B-DSpark | ~1,12B | 8K (entrenamiento) | Borrador especulativo para K2-Horizon-32B | Apache 2.0 |
| EAGLE / EAGLE-2 (referencia generica) | Variable, tipicamente <2B | Depende del verificador | Borradores especulativos | Varía |
| Medusa (cabezas adicionales) | Cabezas sobre el verificador | Depende del verificador | Decodificacion especulativa | Varía |

No se dispone de datos comparativos directos publicados en la informacion proporcionada frente a otros borradores concretos; la comparativa se limita a la categoria tecnica. El modelo solo es compatible con K2-Horizon-32B, lo que restringe su comparabilidad con borradores genericos.

## Limitaciones y advertencias

- Solo funciona con K2-Horizon-32B; no es transferible a otros verificadores.
- Entrenado y evaluado contra el checkpoint NVFP4; el checkpoint BF16 del verificador no fue probado.
- No se evaluo el muestreo estocastico (solo temperatura 0), la carga concurrente ni contextos superiores a 8K tokens.
- La aceptacion cae notablemente en tareas de resumen (2,716) y traduccion (3,014), por lo que la aceleracion practica sera menor en esos dominios.
- Riesgo de alucinacion: no aplica de forma directa, ya que la salida final la determina el verificador; el borrador solo afecta a la velocidad.
- Sesgos: no documentados; dependen del dataset Open PerfectBlend y de las respuestas del verificador.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del modelo base IFM/K2-Horizon-32B implica revisar tambien la licencia de este.
- El modelo requiere `trust_remote_code` y codigo personalizado en transformers, lo que anade superficie de auditoria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/K2-Horizon-32B-DSpark
- Modelo verificador: https://huggingface.co/IFM/K2-Horizon-32B-NVFP4
- Libreria speculators: https://github.com/vllm-project/speculators
- Codigo de entrenamiento: https://github.com/rasyosef/train-dspark-draft-models
- Dataset de evaluacion: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
- Dataset de entrenamiento: mlabonne/open-perfectblend (referenciado en la model card)
