# SZLHOLDINGS/SZL-Puzzle-Reasoner-1.7B

## Resumen

SZL-Puzzle-Reasoner-1.7B (nombre de visualizacion: Watuchi Puzzle-Reasoner-1.7B) es un adaptador LoRA, concretamente QLoRA con rsLoRA, desarrollado por SZL Holdings sobre el modelo base Qwen/Qwen3-1.7B. No es un modelo completo, sino un adaptador PEFT que se carga sobre Qwen3-1.7B y que ha sido entrenado para tareas de razonamiento tipo rompecabezas (puzzles) mediante ajuste supervisado (SFT) sobre el dataset SZLHOLDINGS/reasoning-puzzles-sft-v1.

El adaptador se entrena con rango r=16, alpha=32, sobre las proyecciones q/k/v/o y gate/up/down del transformer, durante 300 pasos con learning rate 1e-4, batch 2x4 y longitud maxima de secuencia de 1536 tokens. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo base completo. Su relevancia actual es limitada: se trata de un experimento interno de una campana de "resurreccion" de SZL Holdings, con 182 descargas y sin validacion externa publicada, pero resulta interesante como ejemplo de adaptador especializado en razonamiento de bajo coste sobre un modelo de 1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador PEFT sobre Qwen/Qwen3-1.7B; QLoRA con rsLoRA) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-1.7B tiene 1.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max_seq 1536 |
| Tipos de cuantizacion | No disponible (el entrenamiento cargo el base en 4-bit; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso de 1.7B parametros. El metodo de ajuste es QLoRA: el modelo base se carga cuantizado en 4-bit y se entrenan adaptadores de bajo rango con rsLoRA (rank-stabilized LoRA). La configuracion concreta es r=16, alpha=32, aplicada a las proyecciones de atencion q/k/v/o y a las proyecciones del MLP gate/up/down, con semilla 20260721.

El entrenamiento se realizo sobre el dataset SZLHOLDINGS/reasoning-puzzles-sft-v1 (archivo train.jsonl, sha256 a36c52576e0f02cf...), con 242 filas, 300 pasos, learning rate 1e-4, batch 2x4 y max_seq 1536. La perdida de entrenamiento final registrada es 0.1823, con una duracion de 458,64 segundos y 9,69 epocas sobre una NVIDIA RTX A6000. No se documenta uso de RLHF, DPO ni datos adicionales fuera de ese corpus de 242 ejemplos.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento orientado a rompecabezas y problemas logicos, segun el dataset de entrenamiento.
- Ajuste de estilo y comportamiento sobre el modelo base Qwen3-1.7B mediante adaptador PEFT.
- Capacidades heredadas del modelo base Qwen3-1.7B (no documentadas de forma especifica en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Prototipado de razonamiento logico en bajo coste: el adaptador se carga sobre Qwen3-1.7B en una GPU de consumo y permite experimentar con resolucion de rompecabezas sin desplegar un modelo grande.
- Investigacion academica sobre QLoRA y rsLoRA: sirve como caso reproducible de ajuste de bajo rango con recibos de entrenamiento verificables (training_receipt.json).
- Evaluacion de adaptadores PEFT en pipelines de investigacion: al ser un adaptador de 0,1 GB, se puede intercambiar y comparar con otros adaptadores sobre el mismo base.
- Generacion de datos sinteticos de puzzles: el modelo puede usarse para producir variantes de problemas logicos que luego se filtren manualmente.
- Educacion y demostraciones: util para mostrar en talleres como un adaptador pequeno modifica el comportamiento de un modelo base de 1.7B.
- Base para fine-tuning adicional: el adaptador puede servir de punto de partida para experimentos de SFT sobre tareas de razonamiento especificas.

## Benchmarks y rendimiento

La model card incluye un archivo de evaluacion (evaluations/estate-battery-6probe.json) con el resultado de una bateria de 6 sondas:

| Conjunto de sondas | Resultado | Detalle |
|---|---|---|
| estate-battery-6probe | 4/6 | score=4, pass=4, n=6; GPU NVIDIA RTX A6000; base Qwen/Qwen3-1.7B |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el base Qwen3-1.7B en 4-bit y el adaptador de 0,1 GB, el consumo es reducido y cabe en GPU de consumo.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA RTX A6000 (49140 MiB). Para inferencia, cualquier GPU con suficiente VRAM para Qwen3-1.7B (por ejemplo, RTX 3060 12 GB, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, siempre que se cargue el base en cuantizacion 4-bit o 8-bit.
- Opciones de despliegue: PEFT con transformers; el modelo base Qwen3-1.7B es compatible con vLLM, llama.cpp, Ollama y TGI, aunque el adaptador requiere cargarse via PEFT o fusionarse con el base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Puzzle-Reasoner-1.7B (adaptador) | Base 1.7B + adaptador r=16 | No disponible (entrenado con 1536) | 4/6 en bateria interna de 6 sondas | apache-2.0 | Hugging Face (182 descargas) |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen3-1.7B | Base 1.7B + adaptador | Depende del adaptador | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador se entrena con solo 242 filas y 300 pasos, por lo que su generalizacion fuera del dominio de puzzles es muy limitada.
- La model card indica explicitamente "Not deployed; training completion is not deployment approval": no hay aprobacion de despliegue.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; el comportamiento multilingue no esta verificado.
- La licencia apache-2.0 del adaptador no exime de revisar la licencia del modelo base Qwen3-1.7B antes de uso comercial.
- El resultado 4/6 proviene de una bateria interna de 6 sondas, no de benchmarks estandar, y no es comparable con metricas publicas.
- El repositorio contiene etiquetas y recibos de una campana interna (W28T9, szl-estate) sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Puzzle-Reasoner-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/reasoning-puzzles-sft-v1
- Organizacion: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Puzzle-Reasoner-1.7B/blob/1f93cc1c06a002b0e7e48d4cd4f64852cc220531/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Puzzle-Reasoner-1.7B/blob/1f93cc1c06a002b0e7e48d4cd4f64852cc220531/training_receipt.json
