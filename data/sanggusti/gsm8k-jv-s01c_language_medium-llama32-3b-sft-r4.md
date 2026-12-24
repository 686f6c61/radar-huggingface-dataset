# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, orientado a razonamiento aritmetico en javanes (`jv`), una lengua de bajos recursos. El autor, `sanggusti`, lo publica como artefacto de investigacion dentro de un estudio de ajuste por preferencias nativo (configuracion `s01c_language_medium`, semilla 44), empleando el metodo RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-jv-rft`.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parametros con ventana de contexto de 128.000 tokens (heredada del modelo base), y aplica adaptadores LoRA de rango 16 sobre todos los modulos lineales de atencion y MLP. Su relevancia radica en que documenta de forma reproducible el efecto del ajuste supervisado con datos de preferencia en una lengua de bajos recursos, con evaluacion en `gsm8k-jv` y una precision reportada de 0,3404 (intervalo de Wilson al 95 %: [0,315; 0,366]) sobre 1.319 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA |
| Parametros totales | No disponible (modelo base Llama-3.2-3B-Instruct; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | javanes (`jv`) como idioma de entrenamiento; el modelo base soporta multilingue (8 idiomas oficiales de Llama 3.2) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion agrupada (GQA), RoPE y normalizacion RMSNorm, entrenado originalmente con datos multilingues y ajustado por instrucciones. Sobre esa base se aplica un adaptador LoRA con rango `r=16`, `alpha=32`, `dropout=0.05` y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

El entrenamiento emplea el dataset `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y cobertura 0,395. Los hiperparametros documentados son: `batch_size=4`, `learning_rate=2e-4`, `n_epochs=3`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. El metodo se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de SFT), una variante de ajuste por preferencias que filtra respuestas generadas por el propio modelo antes de supervisar.

## Capacidades

- Generacion de texto conversacional en javanes y, por herencia del base, en los idiomas soportados por Llama 3.2.
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K, objetivo principal del ajuste.
- Generacion de codigo y matematicas generales (capacidades heredadas del modelo base).
- Soporte de tool calling / function calling (heredado de Llama-3.2-3B-Instruct).
- Capacidades de agente y razonamiento multi-paso (heredadas del base).
- Capacidades multilingues limitadas al conjunto de idiomas del modelo base; el ajuste especifico se centra en javanes.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 44, configuracion `s01c_language_medium`) frente a otros metodos de SFT/RLHF en javanes.
- Evaluacion de razonamiento aritmetico en javanes: permite medir la precision en `gsm8k-jv` con el scorer `numeric_match_locale` a temperatura 0,0, util para estudios comparativos de idiomas de bajos recursos.
- Tutoria matematica en javanes: el modelo puede resolver problemas de aritmetica paso a paso en javanes, aprovechando la ventana de contexto del base para incluir enunciados largos.
- Generacion de datos sinteticos en javanes: puede producir pares pregunta-respuesta matematicos para ampliar corpus de entrenamiento en esa lengua.
- Prototipado de asistentes conversacionales en javanes: su tamano de 3B permite desplegarlo en GPU de consumo para pruebas de concepto de atencion en javanes.
- Integracion en pipelines de evaluacion de modelos: al estar en formato safetensors y ser compatible con `text-generation-inference` y `endpoints_compatible`, se puede cargar en infraestructura de evaluacion automatizada.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Llama-3.2-3B-Instruct, puede fusionarse o combinarse con otros adaptadores para experimentos de transferencia entre lenguas.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| jv | nativo, contraste con base | 0,3404 [0,315; 0,366] | 1319 | no disponible | no disponible |

El scorer empleado es `numeric_match_locale` (primario), con temperatura de decodificacion 0,0 y `max_tokens=2048`. Los intervalos son de Wilson al 95 %. No se dispone de referencia del modelo base en la matriz de evaluacion ("dev evals outside the matrix").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia del modelo base Llama-3.2-3B-Instruct, en fp16 requiere aproximadamente 6-7 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2-3 GB; estos valores son estimaciones del base, no datos del checkpoint.
- GPU recomendadas: no especificadas por el autor. El tamano de 3B permite ejecucion en GPU de consumo como RTX 3090, RTX 4090 o RTX 4070 en fp16, y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, por el tamano del modelo base (3B), aunque el autor no publica requisitos concretos.
- Opciones de despliegue: compatible con `transformers`, `text-generation-inference` (tag `text-generation-inference`) y `endpoints_compatible`. No se documentan integraciones con llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en javanes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4` | 3B (base) | No disponible (base: 128k) | 0,3404 en `gsm8k-jv` (n=1319) | MIT | Hugging Face, 126 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128.000 tokens | No disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints del mismo estudio (`s01c_language_medium`) | 3B (base) | No disponible | No disponible en la informacion proporcionada | MIT | Hugging Face (no listados) |

No se dispone de datos de benchmarks de modelos alternativos en `gsm8k-jv` en la informacion proporcionada, por lo que la comparativa de rendimiento queda limitada al propio checkpoint.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope", por lo que no esta pensado para uso en produccion sin validacion adicional.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre 395 filas de `gsm8k-jv-rft`, el ajuste puede estar sesgado hacia la distribucion de ese subconjunto.
- Riesgo de alucinacion: no evaluado en la model card; el modelo base Llama-3.2-3B-Instruct presenta riesgo de alucinacion en tareas abiertas.
- Limitaciones de contexto o idioma: el ajuste se centra en javanes (`jv`); el rendimiento en otros idiomas depende del base y no esta medido. La longitud de contexto del checkpoint no se documenta de forma explicita.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` esta sujeto a la Llama 3.2 Community License, cuyos terminos pueden aplicar al uso derivado; conviene revisarlos antes de uso comercial.
- Caveats para produccion: no se han publicado requisitos de hardware, latencias ni evaluaciones de robustez; la precision reportada (0,3404) es moderada y con intervalo de confianza amplio, lo que limita su uso directo en tareas de matematicas en produccion.
- El recuento de parametros del repo no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
