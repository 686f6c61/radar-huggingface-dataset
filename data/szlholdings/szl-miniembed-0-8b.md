# SZLHOLDINGS/SZL-MiniEmbed-0.8B

## Resumen

SZL-MiniEmbed-0.8B es un adaptador LoRA (QLoRA con rsLoRA, r=8, alpha=16) publicado por SZL Holdings dentro de su campana interna W28T9 "resurrection lane". Se construye sobre el modelo base unsloth/Qwen3.5-0.8B, cargado en 4 bits durante el entrenamiento, y aplica adaptadores sobre las proyecciones q/k/v/o y gate/up/down del transformer. El resultado es un adaptador PEFT, no un modelo completo: los pesos del modelo base no se redistribuyen y deben cargarse por separado.

El objetivo declarado es un caso de uso interno ("estate"), no un asistente de proposito general. El entrenamiento se realizo sobre el dataset SZLHOLDINGS/verticals-sft-v1 (161 filas, 120 pasos, 5,74 epocas, lr 1e-4, batch 2x4, max_seq 1536) en una NVIDIA RTX A6000, con una perdida de entrenamiento medida de 1,2905 y un tiempo de ejecucion de 194,3 s. La model card es inusualmente transparente en cuanto a procedencia: incluye recibos verificables (training_receipt.json, evaluations/estate-battery-6probe.json) y etiquetas de auditoria.

Su relevancia es limitada fuera del ecosistema del autor. Con 155 descargas, 0 likes, un repo de 0,0 GB y una evaluacion propia de 3/6 en una bateria de seis sondas (3 aciertos en preguntas respondibles, 0 en no respondibles), debe tratarse como un experimento trazable de ajuste fino, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptadores LoRA; adaptador rsLoRA r=8, alpha=16 sobre q/k/v/o y gate/up/down |
| Parametros totales | No disponible (adaptador PEFT; el modelo base Qwen3.5-0.8B ronda los 0,8B, dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_seq de entrenamiento: 1536) |
| Tipos de cuantizacion | No disponible para el adaptador; el entrenamiento uso carga 4-bit del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors (libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango sobre unsloth/Qwen3.5-0.8B. La configuracion es QLoRA con rsLoRA (rank-stabilized LoRA), r=8 y alpha=16, aplicada a las proyecciones de atencion q/k/v/o y a las proyecciones feed-forward gate/up/down. El modelo base se cargo en 4 bits para el entrenamiento, y la semilla utilizada fue 20260721. No se especifica la arquitectura interna del base mas alla de ser un transformer decoder-only de la familia Qwen3.5.

El entrenamiento se realizo sobre SZLHOLDINGS/verticals-sft-v1 (archivo train.jsonl, sha256 78212631b3c072b3...), con 161 filas, 120 pasos, 5,74 epocas, tasa de aprendizaje 1e-4, batch efectivo 2x4 y longitud maxima de secuencia 1536. Se ejecuto en una NVIDIA RTX A6000 (49.140 MiB, driver 595.91.07) en Massed Compute, con un tiempo total de 194,3 s y una perdida final de 1,2905391216278077. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa. La model card insiste en que el estado "MEASURED" no equivale a aprobacion de despliegue.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Ajuste especifico para el caso de uso "estate" descrito por el autor; no es un asistente generalista.
- Capacidad de responder preguntas dentro del dominio de entrenamiento: 3 de 3 aciertos en las sondas respondibles de la bateria de evaluacion.
- Rechazo de preguntas no respondibles: 0 de 3 en las sondas no respondibles, lo que indica que no ha aprendido a abstenerse.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de tecnicas QLoRA/rsLoRA en modelos pequenos: el adaptador sirve como referencia reproducible para comparar configuraciones de bajo rango (r=8, alpha=16) sobre un base de 0,8B, con recibos de entrenamiento verificables.
- Pruebas de trazabilidad y auditoria de artefactos: el repo incluye recibos con sha256 y etiquetas de auditoria, util como ejemplo de documentacion reproducible en flujos internos de MLOps.
- Fine-tuning de dominio cerrado en entornos con recursos limitados: el entrenamiento completo cabe en una unica GPU profesional (RTX A6000) en menos de 200 s, lo que permite iterar rapidamente sobre datasets pequenos (161 filas).
- Prototipado de asistentes verticales: para dominios muy acotados donde se disponga de un dataset SFT pequeno y se quiera validar el pipeline antes de escalar a un modelo mayor.
- Investigacion sobre calibracion de abstención: la bateria de seis sondas (3 respondibles, 3 no respondibles) es un patron util para medir si un adaptador aprende a decir "no lo se"; en este caso evidencia que no lo hace.
- Integracion como adaptador PEFT en pipelines de transformers: se carga con AutoPeftModelForCausalLM y AutoTokenizer, lo que facilita su insercion en scripts existentes de evaluacion o generacion.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Bateria estate (6 sondas: 3 respondibles + 3 no respondibles) | 3/6 | a1=PASS, a2=PASS, a3=PASS, u1=FAIL, u2=FAIL, u3=FAIL |
| Perdida de entrenamiento | 1,2905391216278077 | 161 filas, 120 pasos |
| Tiempo de entrenamiento | 194,3 s | RTX A6000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion reportada es la bateria interna de seis sondas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de ~0,8B, la huella depende del base y de su cuantizacion (en 4 bits cabria en GPUs consumer de 8 GB o menos, aunque este dato no se confirma en la informacion proporcionada).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA RTX A6000 (49.140 MiB). Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del base (0,8B), pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: carga via PEFT con AutoPeftModelForCausalLM y AutoTokenizer (transformers). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-MiniEmbed-0.8B | Adaptador sobre Qwen3.5-0.8B | No disponible (max_seq entrenamiento 1536) | 3/6 en bateria interna de 6 sondas | Apache-2.0 | Hugging Face (155 descargas) |
| unsloth/Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- Alcance restringido: la propia model card indica que es un adaptador para el caso de uso "estate" y no un asistente de proposito general.
- Tamano reducido por diseno: el autor advierte que se esperen limitaciones propias de un modelo pequeno.
- Fallo sistematico en abstención: 0/3 en las sondas no respondibles; el modelo no reconoce cuando no sabe.
- Riesgo de alucinacion: elevado en dominios fuera del dataset de entrenamiento (161 filas), dado el ajuste tan acotado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base (unsloth/Qwen3.5-0.8B) tiene su propia licencia que debe verificarse por separado.
- Estado "MEASURED" no equivale a aprobacion de despliegue; el autor lo indica explicitamente.
- Sin informacion sobre sesgos, idiomas soportados ni contexto maximo efectivo.
- Repo de 0,0 GB y solo 155 descargas: ecosistema minimo, sin soporte comunitario documentado.
- Los pesos del adaptador requieren el modelo base para funcionar; no es un artefacto autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-MiniEmbed-0.8B
- Organizacion: https://huggingface.co/SZLHOLDINGS
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Recibos de campana (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Evaluacion (estate-battery-6probe.json): https://huggingface.co/SZLHOLDINGS/SZL-MiniEmbed-0.8B/blob/79d42d982dec6803272ee6a3cfd0a9c271fb9511/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento (training_receipt.json): https://huggingface.co/SZLHOLDINGS/SZL-MiniEmbed-0.8B/blob/79d42d982dec6803272ee6a3cfd0a9c271fb9511/training_receipt.json
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- GitHub del autor: https://github.com/szl-holdings
