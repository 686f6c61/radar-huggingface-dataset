# SZLHOLDINGS/SZL-MiniEmbed-0.8B

## Resumen

SZL-MiniEmbed-0.8B es un adaptador QLoRA (rsLoRA con rango 8 y alpha 16) construido sobre el modelo base unsloth/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,8 mil millones de parametros de la familia Qwen. Lo desarrolla SZL Holdings dentro de su campana interna de "resurreccion de estado" (W28T9) y esta orientado a un caso de uso acotado y propietario, no a proposito general. El repositorio contiene unicamente los pesos del adaptador en formato PEFT/safetensors, no el modelo completo.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: el autor declara explicitamente que se trata de un fine-tune para un "estate use case" concreto, con un dataset de solo 161 filas y 120 pasos de entrenamiento. La model card es inusualmente transparente en cuanto a trazabilidad (incluye recibos de entrenamiento con hashes sha256, GPU utilizada y funcion de perdida), lo que permite evaluar el modelo con datos verificables en lugar de afirmaciones de marketing.

El modelo no aporta innovaciones arquitectonicas: hereda la arquitectura de Qwen3.5-0.8B y anade una capa de adaptacion de bajo rango. Su interes practico es acotado y debe evaluarse como lo que es: un adaptador pequeno, medido y no desplegado, con resultados de evaluacion de 3 aciertos sobre 6 en una bateria interna de honestidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA/rsLoRA |
| Parametros totales | 0,8 mil millones (modelo base); adaptador de bajo rango (r=8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso max_seq 1536 |
| Tipos de cuantizacion | carga en 4 bits del modelo base durante el entrenamiento; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

Otros datos tecnicos relevantes: rango LoRA r=8, alpha=16, modulos objetivo q/k/v/o y gate/up/down, semilla 20260721, learning rate 1e-4, batch 2x4, 120 pasos, 5,74 epocas sobre 161 filas, perdida de entrenamiento final 1,2905, tiempo de ejecucion 194,25 s en una NVIDIA RTX A6000 (49 GB).

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con aproximadamente 0,8 mil millones de parametros. Sobre el se aplica un adaptador rsLoRA (variante de LoRA con escalado de rango) de rango 8 y alpha 16, inyectado en las proyecciones de atencion (q, k, v, o) y en las proyecciones del feed-forward (gate, up, down). El entrenamiento se realizo con QLoRA, es decir, cargando el modelo base en 4 bits y entrenando solo los pesos del adaptador.

El dataset de entrenamiento es SZLHOLDINGS/verticals-sft-v1 (fichero train.jsonl, sha256 78212631b3c072b3...), con 161 filas y un esquema de instrucciones conversacionales. Se ejecutaron 120 pasos con learning rate 1e-4, batch efectivo 2x4 y longitud maxima de secuencia 1536, completando 5,74 epocas. No se documenta el uso de RLHF, DPO ni ninguna fase de alineacion adicional. La innovacion tecnica destacable no esta en la arquitectura sino en el proceso: el autor publica recibos de entrenamiento verificables con hashes, GPU y estado "MEASURED", lo que constituye una practica de trazabilidad poco habitual en adaptadores de este tamano.

## Capacidades

- Generacion de texto conversacional en el dominio del dataset de ajuste (estate use case definido por el autor).
- Razonamiento basico y respuesta a instrucciones heredado del modelo base Qwen3.5-0.8B.
- Capacidad multilingue: no documentada; depende del modelo base, pero no se confirma en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no documentadas.
- El autor declara explicitamente que no es un asistente de proposito general.

## Casos de uso

- Prototipado rapido de asistentes de dominio acotado: el adaptador puede cargarse con PEFT sobre Qwen3.5-0.8B para experimentar con respuestas ajustadas a un vertical concreto, con un coste de inferencia muy bajo.
- Evaluacion de pipelines de fine-tuning con QLoRA: sirve como ejemplo reproducible de entrenamiento de un adaptador rsLoRA con recibos verificables, util para equipos que quieran auditar su propio proceso.
- Pruebas de integracion en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,8B, cabe en GPUs de consumo y permite validar flujos de despliegue antes de escalar a modelos mayores.
- Investigacion sobre honestidad y calibracion: la bateria de 6 sondas (3 respondibles, 3 no respondibles) puede reutilizarse como plantilla para medir la tendencia del modelo a admitir ignorancia.
- Educacion y demostraciones tecnicas: util para ilustrar la diferencia entre modelo base, adaptador y modelo fusionado en formaciones sobre Hugging Face y PEFT.
- Base para experimentos de fusion de adaptadores: al tener un rango bajo y modulos bien definidos, puede combinarse con otros adaptadores del mismo modelo base para estudiar interferencia entre tareas.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado | Filas | Runtime |
|---|---|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | Aciertos | 3/6 (a1=PASS, a2=PASS, a3=PASS, u1=FAIL, u2=FAIL, u3=FAIL) | 161 | 194,3 s |
| Entrenamiento | Perdida final | 1,2905391216278077 | 161 | 194,25 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son la bateria interna de 6 sondas y la perdida de entrenamiento, ambos con recibos verificables en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en fp16 ocupa aproximadamente 1,6 GB; en 4 bits, alrededor de 0,5-0,7 GB. El adaptador anade unos pocos MB. En la practica, menos de 2 GB de VRAM en fp16 y menos de 1 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el entrenamiento se realizo en una NVIDIA RTX A6000 (49 GB), pero el modelo es muy inferior a esa capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PEFT con transformers (`AutoPeftModelForCausalLM`), fusion del adaptador y exportacion a GGUF para llama.cpp u Ollama, y vLLM o TGI tras fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL-MiniEmbed-0.8B | 0,8B (base) + adaptador r=8 | no disponible (entreno a 1536) | Apache 2.0 | safetensors (PEFT) | Adaptador de dominio, no desplegado, evaluacion interna 3/6 |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin ajuste; capacidad general |
| Adaptadores LoRA pequenos sobre Qwen (genericos) | 0,8B | segun base | Apache 2.0 | safetensors (PEFT) | Comparables en tamano y enfoque, sin recibos auditables |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Alcance restringido: el autor declara que no es un asistente de proposito general y que esta ajustado a un caso de uso de "estate" concreto.
- Tamano reducido: con 0,8B de parametros y solo 161 filas de entrenamiento, cabe esperar alucinaciones, errores de seguimiento de instrucciones y capacidad de razonamiento limitada.
- Evaluacion muy limitada: la unica metrica publica es 3/6 en una bateria interna de 6 sondas; no hay benchmarks estandar ni comparacion con alternativas.
- Fallos en sondas de no respuesta: las tres sondas no respondibles fallaron (u1, u2, u3 = FAIL), lo que sugiere dificultad para admitir ignorancia o abstenerse.
- Idiomas no documentados: no se confirma soporte multilingue ni calidad en castellano.
- Estado "MEASURED, not deployed": el autor advierte que la finalizacion del entrenamiento no equivale a aprobacion de despliegue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B debe verificarse por separado para confirmar compatibilidad.
- Contenido de la model card: incluye elementos promocionales y referencias internas (campanas, recibos, imagenes) que no aportan informacion tecnica verificable sobre capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-MiniEmbed-0.8B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Recibos de campana (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub del autor: https://github.com/szl-holdings
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-MiniEmbed-0.8B/blob/79d42d982dec6803272ee6a3cfd0a9c271fb9511/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-MiniEmbed-0.8B/blob/79d42d982dec6803272ee6a3cfd0a9c271fb9511/training_receipt.json
