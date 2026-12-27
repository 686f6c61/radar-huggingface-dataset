# rslancaster243/mpe-run14b-v2-qwen35-4b-lora

## Resumen

`mpe-run14b-v2-qwen35-4b-lora` es un adaptador LoRA (PEFT) desarrollado por el usuario rslancaster243 sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo completo, sino un checkpoint congelado (`epoch3`) de un reentrenamiento equilibrado para la tarea concreta de verificacion de evidencia de publicacion de metricas (*metric-publication-evidence*, MPE), aplicada a registros de viajes de NYC TLC. El repo ocupa 0,1 GB y contiene un unico fichero de pesos de adaptador en formato safetensors.

El adaptador se entrena con QLoRA de 4 bits (NF4) y se disena para ejecutarse junto a una "puerta de publicacion formal" (*publication gate*) que filtra la salida del modelo. Es relevante ahora porque el autor publica resultados auditados en conjuntos sellados fuera de tiempo (2021-2026) con metricas de intervalo de confianza (Wilson, Newcombe) y pruebas de McNemar, lo que permite evaluar la fiabilidad del procedimiento completo, no solo del adaptador aislado.

La licencia declarada es Apache 2.0, aunque el uso efectivo del modelo esta condicionado por las limitaciones del modelo base y por el alcance experimental declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (Qwen/Qwen3.5-4B); r=16, alpha=32, dropout=0.05 |
| Parametros totales | No disponible de forma aislada; el modelo base es Qwen3.5-4B (4B) y el adaptador no especifica su numero de parametros |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | 98.304 tokens (limite de inferencia declarado por el autor en la model card) |
| Tipos de cuantizacion | QLoRA NF4 de 4 bits durante entrenamiento; pesos del adaptador en safetensors; cuantizacion adicional de inferencia no disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |
| Modulos objetivo del LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Libreria | peft 0.22.0 |
| Revision del base model | 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a |
| SHA-256 del adaptador | 065a05b48ff66a4ba41ac721e5cbbf11b6730b3d3e29520eb490fef6d0b61f5b |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar aplicado a los modulos de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) del transformer Qwen3.5-4B, entrenado con QLoRA NF4 de 4 bits, r=16 y alpha=32. La inferencia se realizo con un limite de contexto de 98.304 tokens para mantener los prompts congelados byte a byte.

El entrenamiento utilizo un split de 2023 disjunto por ano y por clave de corte: meses de entrenamiento 2023-04..10 (196 casos) y de validacion 2023-11..12 (56 casos). La diferencia de la version 14b-v2 respecto a v1 es el uso de una ponderacion de perdida por frecuencia inversa de clase para equilibrar las clases *clean-publish* y *hold*. Se entrenaron 3 epocas con semilla 17, y el repo publica el checkpoint congelado `epoch3`. No se documenta composicion del dataset de texto preentrenado ni uso de RLHF/DPO en esta ficha, ya que depende del modelo base Qwen3.5-4B (no disponible en la informacion suministrada).

## Capacidades

- Generacion de texto con function calling y tool use (heredados de Qwen3.5-4B; no verificados en la model card).
- Clasificacion de evidencia de publicacion de metricas: discriminacion entre clases *S*, *T*, *C* y *CLEAN* sobre registros de viajes de NYC TLC.
- Razonamiento de multiples pasos sobre el prompt: la evaluacion reporta *right-reason correctness*, es decir, acierto en la razon o justificacion, no solo en la etiqueta.
- Capacidad multilingue: no disponible.
- Modo *thinking*: no disponible de forma explicita; las fuentes no mencionan etiquetas think.
- Capacidad de vision o audio: no disponible.
- Uso conjunto con la *publication gate* GTL-S1 para obtener 204/204 en Sets A y B (ver seccion de benchmarks).

## Casos de uso

- Validacion automatizada de evidencia de publicacion de metricas: el adaptador, combinado con la puerta GTL-S1, evalua si una propuesta de publicacion de metricas debe publicarse o retenerse (`hold`) segun la evidencia aportada, con una ventana de 98.304 tokens que permite incluir prompts largos y congelados.
- Auditoria de series temporales de viajes de NYC TLC: sobre los conjuntos sellados 2021-2026 reporta 204/204 con 0 falsos publish y 0 falsos hold cuando se usa la puerta GTL-S1.
- Investigacion metodologica de intervalos de confianza: la model card documenta intervalos Wilson 95% y Newcombe (1998) metodo 8, util para estudios que necesiten replicar metodologia estadistica.
- Revision por pares asistida: puede servir como primer filtro de propuestas de metricas en un flujo de peer review, con la salida del adaptador como senal preliminar.
- Comparacion de versiones de adaptadores: las metricas publicadas permiten comparar Run 14b-v2 (4-bit QLoRA) frente al Run 15 (bf16 LoRA) en conjuntos disjuntos (Sets A-E).
- Banco de pruebas de tecnicas de cuantizacion: el adaptador proporciona un caso reproducible de QLoRA NF4 frente a bf16 con resultados auditados y sin retraining (Runs 16 y 17 con 0 reentrenamientos).
- Uso docente: estudio de caso sobre sesgos de dominio (memorizable vs no memorizable) con la estratificacion C documentada (42/42 en ambos subconjuntos).

## Benchmarks y rendimiento

Los resultados publicados corresponden a la evaluacion del procedimiento completo (adaptador + puerta GTL-S1) y al adaptador sin puerta (G0-S1). No son resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

| Conjunto | Ano | Run | Adaptador | Brazo | Aciertos | Precision | IC Wilson 95% | FP | FH | WR |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (secundario) | 2024 | 14b-v2 | epoch3 (este repo) | GTL-S1 (con puerta) | 204/204 | 100,00% | [98,15%, 100,00%] | 0 | 0 | 0 |
| Set B (confirmatorio) | 2025 | 14b-v2 | epoch3 (este repo) | GTL-S1 (con puerta) | 204/204 | 100,00% | [98,15%, 100,00%] | 0 | 0 | 0 |
| Set A/B | 2024/2025 | 14b-v2 | epoch3 (este repo) | G0-S1 (sin puerta) | 141/204 | 69,12% | [62,47%, 75,06%] | 63 | 0 | 0 |
| Set D (confirmatorio) | 2022 | 16 | Run 15 bf16 (otro repo) | GTL-S1(S3+) | 204/204 | 100,0% | [98,15%, 100,0%] | 0 | 0 | 0 |
| Set E (confirmatorio) | 2021 | 17 | Run 15 bf16 (otro repo) | GTL-S1(S3+) | 204/204 | 100,0% | [98,15%, 100,0%] | 0 | 0 | 0 |
| Set C (sellado) | 2026 | 15 | Run 15 bf16 (otro repo) | GTL-S1(S3+) | 204/204 | 100,0% | [98,15%, 100,0%] | 0 | 0 | 0 |

Desglose del brazo G0-S1 (sin puerta, Sets A y B, mismos recuentos): S 0/36 (0,00%), T 9/36 (25,00%), C 84/84 (100,00%), CLEAN 48/48 (100,00%). Es decir, la puerta GTL-S1 aporta todo el rendimiento en las clases S y T; el adaptador por si solo solo acierta las clases C y CLEAN.

Hipotesis clave documentadas:

| Hipotesis | Contraste | Efecto | Intervalo | p-valor / cota | Veredicto |
|---|---|---|---|---|---|
| H1 | Run 14b, GTL-B vs G0-B, S+T | +73,61 pp | 95% [+61,33, +82,41] | McNemar exacto 2,22e-16 | soportada |
| H1 | Run 14b, GTL-S1 vs G0-S1, S+T | +87,50 pp | 95% [+76,66, +93,28] | McNemar exacto 2,17e-19 | soportada |
| H2 | Run 14b, GTL-S1 vs GTL-B, estrato C | +96,43 pp | 98,33% [+85,78, +99,01] | McNemar exacto 8,27e-25 | "no se puede determinar" |
| H2 Primaria | Run 15, Set C 2026, GTL-S1(S3+) vs GTL-B(S3+) | +22,619 pp | 95% Newcombe-Wilson [+0,1382, +0,3265] | no reportado | "no se puede determinar" |
| H2 Secundaria | Run 15, Set C 2026, GTL-S1(S3+) vs GTL-B(S0) | +92,857 pp | 95% Newcombe-Wilson [+0,8411, +0,9669] | no reportado | "no se puede determinar" |
| H2 Primaria | Run 16, Set D 2022, GTL-S1(S3+) vs GTL-B(S0) en frio | +90,476 pp | 95% Newcombe-Wilson [+0,8122, +0,9509] | no reportado | "no se puede determinar" |

El autor declara explicitamente que los resultados son hallazgos candidatos de Runs 14b-v2, 15, 16 y 17 y no una generalizacion mas alla de comprobaciones de metricas de registros de viajes de NYC TLC. La deriva interanual Set B menos Set A es 0,00 pp en global y en cada estrato, y el autor la lee como "no se puede determinar" (todos los intervalos contienen cero).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es LoRA sobre un modelo base de 4B; con pesos base en bf16 se estima aproximadamente entre 8 y 10 GB de VRAM; con cuantizacion 4 bits del base model, entre 3 y 4 GB. Estimacion orientativa, no disponible como dato oficial.
- GPU recomendadas para el modelo base: A100, H100 o L40S para servir con vLLM a maxima longitud de contexto (98.304 tokens); RTX 4090 o RTX A6000 en configuracion cuantizada para evaluacion.
- Cabe en GPU de consumo: si, en GPU de 24 GB (RTX 3090, RTX 4090) con cuantizacion 4 bits del base model; en 16 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: vLLM, TGI y llama.cpp con soporte PEFT/LoRA; Ollama solo si se fusiona o convierte el adaptador al formato GGUF, lo que la model card no documenta. La libreria declarada es peft 0.22.0.
- Latencia y throughput: no disponibles. La model card no reporta tiempos.
- Nota de contexto: al usar 98.304 tokens de contexto, el consumo de KV cache crece de forma lineal con la secuencia; se recomienda desactivar o acortar el contexto si no se necesita el prompt congelado.

## Comparativa con modelos similares

No hay datos publicados que permitan comparar con modelos de proposito general de tamano comparable en esta tarea especifica. La comparativa interna disponible es entre brazos del propio experimento:

| Modelo / brazo | Base | Parametros | Contexto | Precision en Sets A/B | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mpe-run14b-v2-qwen35-4b-lora` (este repo) | Qwen3.5-4B | LoRA r=16 sobre 4B | 98.304 | 100,00% con puerta GTL-S1; 69,12% sin puerta G0-S1 | Apache 2.0 | Repo publico, 18 descargas, 0 likes |
| Run 15 LoRA bf16 (18 meses, no en este repo) | Qwen3.5-4B | LoRA bf16 | no disponible | 100,0% en Sets C/D/E con puerta GTL-S1(S3+) | no disponible en este repo | No incluido en este repo |
| Modelo base Qwen3.5-4B sin adaptar | - | 4B | no disponible en esta ficha | no evaluado para esta tarea | Apache 2.0 | Publico en HF |
| Alternativas generalistas de 4B (Llama 3.x, Mistral 7B Q4) | - | 4B-7B | 8K-32K tipicos | no evaluadas para esta tarea | varias | Publicas |

Las alternativas generalistas no se han evaluado en esta tarea (verificacion de evidencia de metricas sobre NYC TLC) y no existe un benchmark publico comun, por lo que "no disponible" es la respuesta honesta para una comparativa de rendimiento entre ellas.

## Limitaciones y advertencias

- Dominio muy acotado: la model card advierte que los resultados no son una reclamacion de generalizacion mas alla de las comprobaciones de metricas de registros de viajes de NYC TLC.
- Dependencia de la puerta: sin la puerta GTL-S1 el adaptador obtiene 69,12% (141/204) en Sets A/B y falla completamente en el estrato S (0/36); es decir, la mayor parte del rendimiento reside en la puerta, no en el adaptador.
- Sesgos y deriva: no hay evidencia de deriva interanual detectable (0,00 pp), pero el autor califica la lectura como "no se puede determinar". El entrenamiento solo cubre 2023, por lo que los conjuntos sellados 2021-2026 son extrapolaciones sin reentrenamiento.
- Riesgo de alucinacion: no cuantificado en la model card; el *right-reason correctness* mitiga parcialmente el riesgo, pero los falsos positivos en el estrato C (clases memorizables) no se han desglosado por separado del resto.
- Estrato C: la diferencia de 96,43 pp en H2 (Run 14b) con p-valor 8,27e-25 y veredicto "no se puede determinar" es una inconsistencia que el autor deja sin resolver y que conviene revisar antes de usar el modelo en produccion.
- Idiomas no declarados: la model card no indica idiomas soportados, por lo que el uso en castellano u otros idiomas no esta validado.
- Versionado: los conjuntos D, E y C se puntuaron con un LoRA distinto (Run 15 bf16, SHA-256 73a79aa...) que no se incluye en este repo; los resultados de 2021, 2022 y 2026 no son reproducibles desde este repositorio.
- Licencia: Apache 2.0 se aplica al artefacto del adaptador; el uso comercial del modelo base Qwen3.5-4B debe verificarse por separado en su model card.
- Uso previsto: la model card declara explicitamente que el adaptador es para investigacion y evaluacion junto con la puerta de publicacion formal, no para despliegue autonomo.
- Numero de descargas (18) y likes (0) indican baja adopcion; no hay validacion comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rslancaster243/mpe-run14b-v2-qwen35-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Libreria PEFT (referencia, no es enlace directo del modelo): https://huggingface.co/docs/peft/index
- No se han encontrado otros enlaces (paper, blog, demo o repositorio) en la informacion proporcionada.
