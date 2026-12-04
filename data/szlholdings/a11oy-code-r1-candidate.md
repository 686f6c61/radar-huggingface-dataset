# SZLHOLDINGS/a11oy-code-r1-candidate

## Resumen

Siq'iq code-r1-candidate (identificador de repositorio `SZLHOLDINGS/a11oy-code-r1-candidate`) es un adaptador PEFT publicado por SZL Holdings sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. No se trata de un modelo entrenado desde cero, sino de un ajuste fino mediante LoRA u otra tecnica PEFT que se distribuye como artefacto de 0,3 GB, coherente con el tamano de un adaptador y no con el de un modelo completo de 3.000 millones de parametros. El modelo se presenta como candidato de la linea de producto "a11oy-code" y forma parte de un ecosistema interno de evaluacion y trazabilidad del que el autor publica recibos (receipts) de entrenamiento y evaluacion.

El modelo hereda del base Qwen2.5-Coder-3B-Instruct su arquitectura transformer densa, su ventana de contexto y sus capacidades de generacion de codigo, pero el adaptador anade un ajuste orientado a tareas de codigo y a un "curriculum" propio denominado `SZLHOLDINGS/a11oy-code-sft-v1`, compuesto segun el autor por 2.658 pares de datos. La model card es fundamentalmente un artefacto de gobernanza: incluye tablas de recibos, graficos holograficos y metadatos de linaje, pero apenas documenta hiperparametros de entrenamiento, composicion del dataset o metodologia de evaluacion.

Su relevancia actual es limitada y fundamentalmente experimental: se trata de un adaptador de investigacion con licencia `qwen-research` (no apta para uso comercial directo sin revision), con muy poca traccion en el Hub (382 descargas y 0 likes en el momento de la consulta) y sin resultados de benchmarks estandar publicados. Resulta util como ejemplo de publicacion con trazabilidad de recibos, pero no como modelo de produccion sin una evaluacion independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (heredada del base Qwen2.5-Coder-3B-Instruct); artefacto publicado como adaptador PEFT (LoRA) |
| Parametros totales | No disponible para el adaptador; el base Qwen2.5-Coder-3B-Instruct tiene 3.000 millones (3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; se hereda la del base Qwen2.5-Coder-3B-Instruct (32.768 tokens segun la documentacion publica de Qwen, no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible; al ser un adaptador PEFT, la cuantizacion aplica al modelo base al que se fusiona o carga |
| Idiomas soportados | No disponible |
| Licencia | `qwen-research` (etiquetada como `other` en el Hub, con enlace a la licencia del base) |
| Formato de pesos | `safetensors` (adaptador PEFT); el base en formato original de Qwen |
| Tamano del repositorio | 0,3 GB |
| Libreria | `peft` |
| Pipeline | `text-generation` |
| Fecha de creacion | 2026-11-10 |
| Ultima actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

El adaptador se apoya en Qwen2.5-Coder-3B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, especializado en codigo y ajustado con instrucciones. Sobre esa base, SZL Holdings aplica un ajuste PEFT cuyo resultado se publica como artefacto independiente de 0,3 GB, lo que confirma que no se redistribuyen los pesos completos sino unicamente las matrices del adaptador. La model card no especifica el rango de LoRA, el alpha, la tasa de aprendizaje, el numero de pasos ni la estrategia de enmascaramiento, por lo que estos datos deben considerarse no disponibles.

El entrenamiento se realizo, segun el recibo `training_receipt.json`, sobre un curriculum denominado `SZLHOLDINGS/a11oy-code-sft-v1` con 2.658 pares de datos descritos como "estate source + doctrine". No se detalla la composicion linguistica, la proporcion de codigo frente a texto, ni si hubo etapas de RLHF, DPO o preferencias. Tampoco se documenta ninguna innovacion arquitectonica propia: el valor anadido del adaptador reside en el ajuste, no en cambios estructurales. La model card incluye un "eval battery" con resultado 3/6 en dos baterias distintas (`eval_battery.json` y `mass-battery-a11oy_code_r1_trained.json`), pero no se especifica que tareas componen esas seis pruebas ni como se puntuan, lo que limita severamente la interpretabilidad del resultado.

## Capacidades

- Generacion de texto y codigo: hereda del base Qwen2.5-Coder-3B-Instruct la capacidad de completar, explicar y transformar codigo en multiples lenguajes de programacion.
- Razonamiento sobre codigo: el ajuste se orienta a tareas de la linea "a11oy-code", presumiblemente generacion y revision de codigo, aunque la model card no detalla tareas concretas.
- Conversacion multi-turno: el pipeline declarado es `text-generation` con tag `conversational`, por lo que soporta dialogos con historial.
- Tool calling / function calling: no documentado en la informacion proporcionada; el base Qwen2.5-Coder-Instruct lo soporta, pero no se confirma que el adaptador lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo "thinking" o etiquetas think: no documentado.
- Vision o audio: no soportado (modelo de texto).

## Casos de uso

- Evaluacion de adaptadores PEFT en investigacion: el modelo sirve como caso de estudio para medir como un ajuste LoRA sobre Qwen2.5-Coder-3B-Instruct afecta al rendimiento en tareas de codigo, comparando el adaptador contra el base sin ajuste.
- Prototipado de asistentes de codigo en entornos controlados: al ser un adaptador de 0,3 GB, puede cargarse sobre el base en una GPU de consumo para experimentar con generacion de codigo sin desplegar un modelo completo.
- Reproduccion de pipelines de trazabilidad: la publicacion de recibos (`training_receipt.json`, `eval_battery.json`) permite estudiar practicas de gobernanza de modelos y auditoria de artefactos.
- Generacion de codigo en tareas internas no comerciales: bajo licencia `qwen-research`, puede usarse en entornos de investigacion para autocompletar funciones o generar tests, siempre que se respete la licencia.
- Fine-tuning incremental sobre el adaptador: al ser PEFT, permite apilar o continuar el ajuste con nuevos datos sin reentrenar el base, util para experimentos de dominio especifico.
- Docencia y formacion: sirve para explicar el flujo completo de publicacion de un adaptador en Hugging Face, desde el entrenamiento hasta la evaluacion y la documentacion con recibos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Modelo | Fuente |
|---|---|---|---|
| eval_battery.json | 3/6 | a11oy-code-r1-candidate | Recibo del autor |
| mass-battery-a11oy_code_r1_trained.json | 3/6 | a11oy-code-r1-candidate | Recibo del autor |
| estate-battery-a11oy-code-r1-candidate.json | 3/6 | a11oy-code-r1-candidate | Recibo del autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MBPP) en la informacion disponible. Las tres puntuaciones 3/6 corresponden a baterias internas del autor cuya composicion no se detalla, por lo que no son comparables con metricas publicas de la industria.

## Requisitos de hardware

- VRAM para el adaptador: inferior a 1 GB en `safetensors` (0,3 GB de repositorio).
- VRAM para el modelo base: aproximadamente 6-7 GB en FP16 para los 3B parametros, mas overhead de activaciones y KV cache.
- Cuantizacion del base: en 4 bits (GGUF/AWQ/GPTQ) el base ocupa unos 2 GB, permitiendo ejecucion en GPUs de consumo de 8 GB o incluso 6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100/H100 para servir a multiples usuarios.
- Cabe en GPU de consumo: si, con el base cuantizado en 4 bits o en FP16 en GPUs de 12 GB o mas.
- Opciones de despliegue: `peft` + `transformers` para cargar el adaptador sobre el base; `vLLM` y `TGI` admiten adaptadores LoRA; `llama.cpp`/`Ollama` requeririan fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Para referencia, un 3B en FP16 en una RTX 4090 suele generar decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| a11oy-code-r1-candidate | Adaptador sobre 3B | No disponible | `qwen-research` | Hugging Face (382 descargas) | Adaptador PEFT, sin benchmarks estandar |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 tokens (segun Qwen) | Apache 2.0 (segun Qwen) | Hugging Face, muy extendido | Base del anterior; benchmarks publicos disponibles |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16.384 tokens (segun DeepSeek) | DeepSeek License | Hugging Face | Alternativa mas pequena para codigo |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens (segun Meta) | Llama 2 Community | Hugging Face | Alternativa de mayor tamano con licencia permisiva para investigacion |

La comparacion directa es dificil porque el modelo evaluado es un adaptador y no un modelo completo, y carece de benchmarks publicos comparables. Frente a su base, la unica diferencia documentada es el ajuste PEFT y el resultado 3/6 en baterias internas, sin evidencia de mejora sobre el base en tareas estandar.

## Limitaciones y advertencias

- Ausencia de benchmarks estandar: no hay resultados de MMLU, HumanEval ni similares, por lo que no puede validarse su calidad frente a alternativas.
- Baterias internas opacas: el 3/6 en las baterias del autor no es interpretable sin conocer las tareas y el criterio de puntuacion.
- Licencia restrictiva: `qwen-research` no permite uso comercial directo sin revision legal; ademas, el adaptador hereda las restricciones del base Qwen.
- Idiomas no declarados: se desconoce que idiomas cubre el ajuste; el base soporta varios, pero el adaptador podria haber degradado alguno.
- Riesgo de alucinacion: inherente a los modelos de 3B y no mitigado de forma documentada; en generacion de codigo puede producir APIs inexistentes o errores sutiles.
- Sesgos: no documentados; al entrenarse sobre 2.658 pares de origen "estate source + doctrine", puede reflejar sesgos del corpus interno del autor.
- Dependencia del base: requiere descargar Qwen2.5-Coder-3B-Instruct por separado y cargar el adaptador correctamente; errores de version de `peft` o `transformers` pueden impedir la carga.
- Escasa traccion y soporte: 0 likes y 382 descargas indican poca validacion por parte de la comunidad; no hay issues ni discusion documentada.
- Model card centrada en gobernanza: gran parte del contenido son graficos y recibos, no documentacion tecnica util para reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub del autor: https://github.com/szl-holdings
- Dataset de evaluacion: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/receipts/eval_battery.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/receipts/training_receipt.json
