# queelius/rpsdg-phi4-14b-calculus

## Resumen

RPSDG Phi-4 (14B) es un adaptador LoRA publicado por el investigador Alexander Richard Towell (usuario `queelius`) sobre el modelo base `microsoft/Phi-4`, un transformer denso de 14.700 millones de parametros desarrollado por Microsoft Research. El adaptador no modifica la arquitectura del modelo base: se aplica mediante PEFT sobre las proyecciones de atencion (`qkv_proj`, `o_proj`) y del MLP (`gate_up_proj`, `down_proj`), con rango `r=32` y `alpha=64`.

El objetivo del adaptador es especializar al modelo en integracion simbolica mediante una tecnica de auto-mejora sin profesor ni refuerzo (RPSDG, *Reverse-Process Structured Derivation Guidance*). El autor entrena exclusivamente sobre 710 trazas autogeneradas por el propio Phi-4 y verificadas con SymPy, usando "testigos estructurales" que no contienen la respuesta final (ni la primitiva F(x) ni factores de la regla del producto). Esto evita el fenomeno de parcheo silencioso de la respuesta en la ultima linea, que el autor cuantifica en un 21,6 % de coincidencia literal cuando el testigo incluye F(x), frente al 0,2 % del adaptador presentado.

La relevancia del modelo es metodologica mas que de producto: demuestra que un adaptador pequeno (0,4 GB en el repositorio) puede mejorar la precision en un benchmark de competicion (MIT Integration Bee) en 10,8 puntos porcentuales sobre el modelo base, sin datos externos ni RL, y con una licencia Apache 2.0 que permite uso comercial. Es un artefacto de investigacion, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-4) con adaptador LoRA (PEFT) |
| Parametros totales | 14.700 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Phi-4 soporta 16K tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), libreria PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `microsoft/Phi-4` en BF16 con gradient checkpointing. La configuracion LoRA usa `r=32`, `alpha=64`, dropout `0,05` y cubre las proyecciones `qkv_proj`, `o_proj`, `gate_up_proj` y `down_proj`. El entrenamiento consta de 2 epocas con tamano de lote efectivo 16 (`batch_size=1`, `grad_accum=16`), optimizador con tasa de aprendizaje coseno de `1,5e-4`, semilla 42 y perdida calculada solo sobre los turnos del asistente, lo que resulta en 90 pasos de optimizador.

El dataset (`queelius/rpsdg-self-calculus`) contiene 710 trazas generadas por el propio Phi-4 y verificadas con SymPy. La innovacion clave es el uso de testigos estructurales estrictamente libres de respuesta: el modelo aprende el proceso de derivacion inversa sin ver nunca la primitiva F(x) ni factores de la regla del producto que la contengan. El autor reporta que esta restriccion reduce la coincidencia literal de la ultima linea del 21,6 % al 0,2 %, lo que indica que el modelo no esta copiando la respuesta final desde el testigo. No se emplea RLHF, DPO ni destilacion desde un profesor externo.

## Capacidades

- Razonamiento simbolico aplicado a integracion: derivacion paso a paso de integrales con verificacion estructural.
- Generacion de trazas de derivacion inversa (proceso reverso) para problemas de calculo.
- Razonamiento multi-paso con estructura de "plan" explicita (variante `plan_only`).
- Capacidades heredadas del modelo base Phi-4: generacion de texto, razonamiento general, codigo y matematicas.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para este adaptador.
- Capacidades de agente: no documentadas para este adaptador.
- Capacidades multilingues: no documentadas; el adaptador se entrena exclusivamente en tareas de integracion simbolica.
- Capacidades especiales: modo de testigo sin respuesta (answer-free witness), pensado para auto-mejora supervisada.

## Casos de uso

- Generacion de soluciones paso a paso de integrales en entornos educativos: el adaptador produce derivaciones estructuradas verificables con SymPy, adecuado para tutoria automatica de calculo.
- Verificacion de ejercicios de integracion en plataformas de evaluacion: el modelo puede generar la traza de derivacion y un verificador simbolico externo comprueba cada paso.
- Investigacion en auto-mejora de modelos: sirve como referencia reproducible para estudiar el efecto de testigos sin respuesta en tecnicas de self-improvement.
- Generacion de datos sinteticos de calculo: las trazas producidas pueden filtrarse con SymPy y reutilizarse para entrenar adaptadores posteriores.
- Experimentos de destilacion ligera: al ser un adaptador de 0,4 GB, se puede cargar y descargar rapidamente en pipelines de investigacion con multiples variantes.
- Evaluacion comparativa de tecnicas de entrenamiento: el autor publica cinco brazos (base, forward, STaR, RPSDG con F, RPSDG plan-only) que permiten reproducir el estudio.
- Integracion en asistentes tecnicos de matematicas: combinado con el modelo base Phi-4, puede ofrecer respuestas de calculo con estructura de derivacion mas fiable en benchmarks de competicion.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (Phi-4 14B, `max_new_tokens=1400`, multi-EOS `[100257, 100265]`):

| Brazo | Contiene F(x) | Train N | Coincidencia literal T4-5 | eval_clean_300 | OOD real (142) | MIT Bee Comp (37) |
|---|---|:-:|---:|---:|---:|---:|
| 14B Base | — | 0 | — | 51,7 % (155) | 81,7 % (116) | 64,9 % (24) |
| self_forward_k1 | No | 715 | 0,4 % | 52,7 % (158) | 81,0 % (115) | 67,6 % (25) |
| star_rationalize_k1 | Si | 998 | 19,4 % | 52,0 % (156) | 73,9 % (105) | 59,5 % (22) |
| self_rpsdg_compact_k1 | Si | 1.060 | 21,6 % | 54,7 % (164) | 74,6 % (106) | 56,8 % (21) |
| self_rpsdg_plan_only_k1 (este adaptador) | No | 710 | 0,2 % | 54,7 % (164, T3 83 %) | 80,3 % (114) | 75,7 % (28) |

El adaptador presentado mejora al modelo base en 10,8 puntos en MIT Integration Bee (64,9 % a 75,7 %) y en 5,6 puntos sobre RPSDG con F(x) en OOD real (74,6 % a 80,3 %). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,4 GB; el modelo base Phi-4 en BF16 requiere aproximadamente 28-30 GB de VRAM, por lo que se necesita al menos una GPU de 40 GB para inferencia completa sin cuantizar.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB. En consumer GPU solo es viable con cuantizacion del modelo base (por ejemplo, 4 bits en una RTX 4090 de 24 GB, con margen limitado).
- Despliegue: compatible con vLLM, TGI y llama.cpp (previa conversion del modelo base a GGUF y fusion del adaptador), y con Ollama mediante conversion. El adaptador PEFT se puede fusionar con el modelo base con `peft` y `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RPSDG Phi-4 14B (este) | 14,7 B (LoRA) | No disponible | Integracion simbolica con testigos sin respuesta | Apache 2.0 | Hugging Face |
| microsoft/Phi-4 | 14,7 B | 16K (dato no confirmado aqui) | Modelo generalista | MIT (segun el autor del base; verificar) | Hugging Face |
| Adaptadores STaR / RPSDG con F | 14,7 B (LoRA) | No disponible | Integracion con testigos que contienen la respuesta | Apache 2.0 | Hugging Face (mismo autor) |
| Modelos de matematicas especializados (p. ej. Qwen2.5-Math) | 7-72 B | Variable | Razonamiento matematico general | Variable | Hugging Face |

La comparativa directa con modelos especializados en matematicas no esta disponible en la informacion proporcionada; los unicos puntos de comparacion publicados son los brazos del propio estudio.

## Limitaciones y advertencias

- Es un adaptador de investigacion, no un modelo de proposito general: fuera de la integracion simbolica su comportamiento es el del modelo base Phi-4.
- El entrenamiento se limita a 710 trazas y 90 pasos de optimizador; el riesgo de sobreajuste a la distribucion del dataset es alto.
- La model card no documenta sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion en derivaciones fuera de distribucion: la verificacion con SymPy es imprescindible en produccion.
- El contexto y la cuantizacion dependen del modelo base; el autor no especifica limites propios del adaptador.
- La licencia Apache 2.0 del adaptador no cubre necesariamente el modelo base; conviene verificar la licencia de `microsoft/Phi-4` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.
- Los benchmarks del autor no incluyen comparaciones con modelos externos, solo con brazos de su propio estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/rpsdg-phi4-14b-calculus
- Dataset de entrenamiento: https://huggingface.co/datasets/queelius/rpsdg-self-calculus
- Modelo base: https://huggingface.co/microsoft/Phi-4
- Paper (DOI de concepto Zenodo): https://doi.org/10.5281/zenodo.24990069
- ORCID del autor: https://orcid.org/0000-0001-6443-9897
