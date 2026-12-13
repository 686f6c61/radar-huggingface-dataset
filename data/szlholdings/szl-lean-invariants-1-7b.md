# SZLHOLDINGS/SZL-Lean-Invariants-1.7B

## Resumen

SZL-Lean-Invariants-1.7B es un adaptador PEFT (QLoRA con rsLoRA) sobre el modelo base Qwen/Qwen3-1.7B, publicado por la organizacion SZLHOLDINGS dentro de su campana interna "W28T9 resurrection lane". No es un modelo entrenado desde cero, sino un ajuste fino supervisado (SFT) sobre el dataset propietario SZLHOLDINGS/lean-invariants-sft-v1, orientado a generacion de texto conversacional. El nombre comercial propuesto en la model card es "Sut'i Lean-Invariants-1.7B", aunque el identificador del repositorio no cambia.

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B, con aproximadamente 1.700 millones de parametros totales, y anade un adaptador LoRA de rango 8 con la variante rsLoRA. El entrenamiento registrado en los receipts del repositorio consistio en 304 filas de datos, 120 pasos y 3,16 epochs, con una perdida de entrenamiento final de 1,6904 y un tiempo de ejecucion de 160,82 segundos sobre una unica GPU NVIDIA RTX A6000.

La relevancia de esta ficha es limitada: se trata de un adaptador de nicho con 125 descargas, un "like" y un unico resultado de evaluacion interna (3 de 6 en una bateria de seis pruebas denominada "estate-battery-6probe"). No hay benchmarks publicos estandar, ni datos de idiomas, ni documentacion de composicion del dataset. Resulta util como ejemplo de publicacion "receipts-first" con trazabilidad criptografica (hashes sha256 y firmas), pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con adaptador PEFT QLoRA r=8 rsLoRA |
| Parametros totales | ~1.700 millones (modelo base Qwen3-1.7B); el adaptador anade un numero no especificado de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B, no declarada en la model card) |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante el entrenamiento; formatos de inferencia no declarados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. La tecnica de ajuste es QLoRA con rango 8 y rsLoRA (rank-stabilized LoRA), lo que permite entrenar con el modelo base cuantizado en 4 bits y aplicar las actualizaciones de bajo rango en precision superior. El dataset de SFT, SZLHOLDINGS/lean-invariants-sft-v1, contiene 304 filas segun el training_receipt.json; no se documenta su composicion tematica, su procedencia ni el proceso de filtrado.

Los receipts del repositorio registran 120 pasos de optimizacion, 3,1579 epochs, una perdida de entrenamiento de 1,6904 y un tiempo total de 160,82 segundos en una RTX A6000 con 49.140 MiB de VRAM. No se menciona uso de RLHF, DPO ni decodificacion especulativa. La unica innovacion destacable es el enfoque de trazabilidad: hashes sha256, firmas criptograficas del manifiesto holo y un fichero de auditoria que verifica las afirmaciones "MEASURED" y "PASS" de la model card. No hay informacion sobre el numero de tokens de entrenamiento ni sobre la mezcla de datos.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-1.7B.
- Ajuste especifico sobre el dataset lean-invariants-sft-v1, cuya tematica concreta no se documenta.
- Soporte de tool calling y function calling: no confirmado en la model card; depende del modelo base y del entrenamiento, no verificado.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo "thinking": no declarado; el modelo base Qwen3 lo soporta, pero el adaptador no lo menciona.
- Vision o audio: no soportado (modelo puramente de texto).

## Casos de uso

- Prototipado de asistentes conversacionales de dominio acotado: el adaptador puede desplegarse sobre Qwen3-1.7B para experimentar con respuestas especializadas en el dominio de lean-invariants, con la ventaja de que el adaptador pesa muy poco y se puede cargar junto al base.
- Investigacion sobre tecnicas QLoRA y rsLoRA: sirve como ejemplo reproducible de un pipeline de ajuste con receipts verificables, util para estudiar trazabilidad de entrenamiento.
- Pruebas de evaluacion de adaptadores pequenos: su bateria interna de seis pruebas permite comparar metodologias de evaluacion en entornos con recursos limitados.
- Despliegue en hardware de consumo: al ser un adaptador sobre un modelo de 1,7B, puede ejecutarse en GPUs consumer (por ejemplo, RTX 3060 de 12 GB) combinando el base cuantizado y el adaptador.
- Fine-tuning incremental: el adaptador puede servir como punto de partida para nuevos ajustes sobre Qwen3-1.7B en tareas relacionadas.
- Auditoria de publicaciones de modelos: el repositorio es un caso de estudio de model cards con receipts criptograficos, util para equipos que disenan procesos de publicacion internos.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Contexto |
|---|---|---|
| estate-battery-6probe | 3/6 (3 pass, n=6) | Bateria interna de seis pruebas registrada en evaluations/estate-battery-6probe.json |
| Perdida de entrenamiento | 1,6904 | 120 pasos, 3,16 epochs, 304 filas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en FP16 ocupa aproximadamente 3,4 GB; en cuantizacion 4 bits, alrededor de 1 GB. El adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en FP16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de gama media.
- Opciones de despliegue: la libreria declarada es peft; el adaptador puede cargarse con transformers + peft, y combinarse con llama.cpp u Ollama si se fusiona con el base y se convierte a GGUF. vLLM y TGI requieren fusion previa del adaptador.
- Latencia y throughput: no disponibles. El entrenamiento se completo en 160,82 segundos en una RTX A6000, lo que da una idea del bajo coste computacional del ajuste, pero no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Lean-Invariants-1.7B | ~1,7B (base) + adaptador | No disponible | Apache 2.0 | Adaptador PEFT sobre Qwen3-1.7B | Hugging Face |
| Qwen/Qwen3-1.7B | ~1,7B | No disponible en esta ficha | Apache 2.0 | Modelo base completo | Hugging Face |
| Adaptadores QLoRA genericos sobre Qwen3-1.7B | ~1,7B (base) + adaptador | Depende del base | Variable | Adaptador PEFT | Hugging Face |

La comparativa con alternativas de la misma categoria es limitada porque el modelo es un adaptador de nicho sin benchmarks publicos. Frente al modelo base Qwen3-1.7B, la unica diferencia medible es el ajuste sobre 304 filas y la perdida de entrenamiento registrada; no hay evidencia de mejora en tareas estandar.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (304 filas) y sin documentacion de composicion, lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- Ausencia total de benchmarks publicos estandar; el unico dato es una bateria interna de seis pruebas con resultado 3/6.
- Idiomas soportados no declarados; no se puede asumir un rendimiento multilingue fiable.
- Riesgo de alucinacion inherente al modelo base Qwen3-1.7B, agravado por el ajuste sobre un dominio acotado.
- Sesgos desconocidos: no se documenta el proceso de filtrado ni la procedencia de los datos.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentacion sobre el dataset de SFT impide verificar la procedencia de los datos de entrenamiento.
- La model card incluye elementos promocionales (banners SVG, nombres en quechua, insignias) que no aportan informacion tecnica verificable; conviene tratarla con cautela.
- El repositorio tiene 0,0 GB de tamano reportado y 125 descargas, lo que sugiere un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Lean-Invariants-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de SFT: https://huggingface.co/datasets/SZLHOLDINGS/lean-invariants-sft-v1
- Organizacion: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organizacion: https://github.com/szl-holdings
- Receipt de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Lean-Invariants-1.7B/blob/16d25e0d2eb6d555272c38dafaef0d2f1fb9e138/evaluations/estate-battery-6probe.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Lean-Invariants-1.7B/blob/16d25e0d2eb6d555272c38dafaef0d2f1fb9e138/training_receipt.json
