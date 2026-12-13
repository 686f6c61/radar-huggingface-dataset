# SZLHOLDINGS/SZL-Math-Honesty-1.7B

## Resumen

SZL-Math-Honesty-1.7B, tambien presentado en la model card como Chiqaq Math-Honesty-1.7B, es un adaptador LoRA (concretamente QLoRA con rsLoRA) entrenado sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla SZLHOLDINGS dentro de una campana interna denominada W28T9 resurrection lane, orientada a producir artefactos con trazabilidad de recibos (receipts-first). No es un modelo de pesos completos: es un adaptador PEFT que debe cargarse junto al modelo base Qwen3-1.7B en cuantizacion de 4 bits.

El objetivo declarado del adaptador es el ajuste fino supervisado sobre un dataset propio de razonamiento matematico, SZLHOLDINGS/ancient-math-reasoning-sft-v1, con enfasis en comportamiento de honestidad ante preguntas sin respuesta. El entrenamiento fue muy corto: 120 pasos, 24 filas, 40 epocas, con una perdida final de entrenamiento de 0,398. El autor etiqueta explicitamente el estado como MEASURED y advierte que la finalizacion del entrenamiento no equivale a aprobacion para despliegue.

La relevancia practica es limitada: se trata de un experimento de ajuste fino de bajo coste sobre un modelo pequeno (1.700 millones de parametros), con evaluacion interna de solo seis sondas (3 respondibles y 3 no respondibles) y un resultado de 3/6. Sirve como ejemplo de pipeline reproducible (recibos de entrenamiento y evaluacion versionados), no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/rsLoRA) sobre transformer Qwen3-1.7B |
| Parametros totales | 1.700 millones (modelo base); adaptador r=8, alpha=16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (max_seq de entrenamiento: 1536) |
| Tipos de cuantizacion | Carga del base en 4 bits (QLoRA); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 8 y alpha 16 en modalidad rsLoRA (rank-stabilized LoRA) sobre las proyecciones q/k/v/o y gate/up/down del transformer Qwen3-1.7B, cargado en 4 bits. La semilla de inicializacion es 20260721. El entrenamiento se ejecuto en una NVIDIA RTX A6000 (49.140 MiB) en Massed Compute, nodo 0a63cb475677, con el framework Unsloth (existe un recibo training_receipt.unsloth.json con el mismo contenido que el recibo estandar).

La configuracion de entrenamiento fue de 120 pasos, learning rate 1e-4, batch efectivo 2x4 y longitud maxima de secuencia 1536, sobre 24 filas del dataset ancient-math-reasoning-sft-v1 (train.jsonl, sha256 ac79afe10e0e5d17...). Se completaron 40 epocas con una perdida de entrenamiento final de 0,398 y un tiempo de ejecucion de 119,07 segundos. No se documentan fases de RLHF, DPO ni decodificacion especulativa. La innovacion destacable no es tecnica del modelo sino de proceso: cada afirmacion de la model card va acompanada de un recibo con hash sha256 y un audit de afirmaciones (MEASURED y PASS verificados).

## Capacidades

- Generacion de texto conversacional y de razonamiento matematico basico, heredada del base Qwen3-1.7B y ajustada sobre el dataset de matematicas.
- Comportamiento de "honestidad": el adaptador fue entrenado con sondas respondibles y no respondibles, buscando que decline responder cuando no dispone de informacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento se limita a SFT de 24 filas.
- Capacidades multilingues: no disponibles; el dataset de ajuste no se describe en cuanto a idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de investigacion sobre honestidad en modelos pequenos: permite reproducir un experimento de SFT con recibos versionados y comparar el comportamiento del adaptador frente al base Qwen3-1.7B en preguntas con y sin respuesta.
- Evaluacion de pipelines QLoRA/rsLoRA: sirve como caso de referencia para validar configuraciones de Unsloth, cuantizacion 4 bits y registro de recibos de entrenamiento en hardware consumer-profesional (RTX A6000).
- Docencia y formacion en ajuste fino: el bajo coste (119 segundos de entrenamiento, 24 filas) lo hace adecuado para demostrar el ciclo completo de SFT, evaluacion y auditoria de afirmaciones.
- Pruebas de regresion de infraestructura: util para verificar que un stack de carga PEFT + base Qwen3-1.7B en 4 bits funciona correctamente antes de escalar a adaptadores mayores.
- Investigacion sobre calibracion y abstenccion: las seis sondas del estate battery permiten estudiar como un ajuste minimo altera la tendencia del modelo a responder o abstenerse.
- Base para experimentos de curriculum matematico: el dataset ancient-math-reasoning-sft-v1 puede reutilizarse como semilla para ajustes mayores con mas filas y pasos.

## Benchmarks y rendimiento

Los unicos datos publicados son internos del autor, no comparables con benchmarks estandar:

| Evaluacion | Resultado | Detalle |
|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | 3/6 | 3 aciertos de 6 sondas; estado MEASURED |
| Perdida de entrenamiento | 0,398 | 120 pasos, 24 filas, 40 epocas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-1.7B en 4 bits ocupa aproximadamente 1-1,5 GB de pesos; con overhead de contexto y activaciones, un entorno de 4-6 GB de VRAM es suficiente.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el entrenamiento se realizo en una RTX A6000 (48 GB), pero el modelo es holgadamente inferior a esa capacidad.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, e incluso en GPUs de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: carga PEFT (peft + transformers) sobre el base en 4 bits; el base puede servirse con vLLM, TGI, llama.cpp u Ollama, pero el adaptador requiere fusion o carga dinamica compatible con el servidor elegido. No hay datos de compatibilidad especificos en la informacion proporcionada.
- Latencia y throughput: no disponibles. El entrenamiento completo tardo 119,07 segundos en una RTX A6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Math-Honesty-1.7B | 1,7B (base) + adaptador r=8 | no disponible | Adaptador PEFT sobre Qwen3-1.7B | apache-2.0 | Hugging Face, 121 descargas |
| Qwen/Qwen3-1.7B | 1,7B | no disponible en esta ficha | Modelo base completo | apache-2.0 | Hugging Face |
| Alternativas de ajuste matematico de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la unica metrica publicada es el 3/6 del estate battery interno.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no esta desplegado y que la finalizacion del entrenamiento no constituye aprobacion para despliegue.
- Entrenamiento extremadamente limitado: 24 filas, 120 pasos y 40 epocas sobre un dataset minimo; riesgo alto de sobreajuste y de comportamiento fragil fuera del dominio de las sondas.
- Evaluacion interna de solo seis sondas (3/6), sin benchmarks estandar; no hay evidencia de calidad general.
- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3-1.7B y un stack compatible con PEFT; el rendimiento depende del base.
- Idiomas soportados no documentados; no se puede asumir buen comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente al base Qwen3-1.7B; el ajuste de "honestidad" solo se ha medido en seis casos y no garantiza abstenccion fiable.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3-1.7B y la procedencia del dataset ancient-math-reasoning-sft-v1 antes de usos productivos.
- Nomenclatura confusa: el nombre display Chiqaq y las etiquetas de campana (W28T9, szl-estate) no implican ningun aval externo; el estado de publicacion figura como UNKNOWN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de ajuste: https://huggingface.co/datasets/SZLHOLDINGS/ancient-math-reasoning-sft-v1
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B/blob/f4d2fc7eb84bec92856d1ca9f116d4eb645d06db/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B/blob/f4d2fc7eb84bec92856d1ca9f116d4eb645d06db/training_receipt.json
- Recibo de entrenamiento (Unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B/blob/f4d2fc7eb84bec92856d1ca9f116d4eb645d06db/training_receipt.unsloth.json
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organizacion: https://github.com/szl-holdings
