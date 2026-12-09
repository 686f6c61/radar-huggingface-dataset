# SergiioB/Qwen3.8-27B-DFlash2-XeBit4

## Resumen

SergiioB/Qwen3.8-27B-DFlash2-XeBit4 es un modelo borrador (draft model) de decodificación especulativa, no un modelo generativo autónomo. Se trata de un componente DFlash-2 de 5 capas y bloques paralelos (K=7) que acelera la inferencia del modelo objetivo Qwen/Qwen3.8-27B cuando este se sirve cuantizado en formato XeBit sobre GPUs Intel Arc Xe2 (Battlemage). Lo publica el desarrollador SergiioB junto con su motor de inferencia nativo xe-serve, escrito en C++20 sobre Level-Zero y sin dependencias de Python ni Docker.

El repositorio contiene únicamente el cuerpo del borrador cuantizado (845 MB en XeBit4 con grupo de 16 y Hadamard de 128 sin permutación), los pesos auxiliares en BF16 (496 MB: normas, embeddings, selector y capas FC) y una cabeza lm_head opcional de vocabulario reducido a 32.768 tokens en C-INT4 (86 MB). En total, el repo ocupa 1,5 GB y declara 494.145.280 parámetros reales en safetensors, muy lejos de los 27B del modelo base: es un accesorio de aceleración, no un sustituto del modelo.

Su relevancia es de nicho pero concreta: permite multiplicar por 4-5 el throughput de Qwen3.8-27B cuantizado en una única Intel Arc Pro B70, pasando de unos 30 tok/s en serie a 145-152 tok/s en generación de código con decodificación especulativa y verificación exacta (ndiff = 0 en modo greedy). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2: borrador de decodificacion especulativa con bloques paralelos (K=7) y 5 capas |
| Parametros totales | 494.145.280 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica al borrador; el objetivo admite --max-seq configurable (8192, 16384, 32768, 65536, 131072) |
| Tipos de cuantizacion | XeBit4 (hf_int4_g16, xe2_dpas_native_v1, Had128NoPerm, had_seed=101); pesos auxiliares en BF16; lm_head opcional en C-INT4 de 32K |
| Idiomas soportados | no disponible (heredados del modelo objetivo Qwen3.8-27B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-hfg16-int4.safetensors, model-bf16-rest.safetensors, lm_head_hfg16_int4_k32768.safetensors) |

## Arquitectura y entrenamiento

El borrador DFlash-2 se compone de 5 capas transformer que predicen bloques de K=7 tokens en paralelo, técnica de decodificación especulativa por bloques. La verificación la realiza siempre el modelo objetivo sin modificar (en cualquiera de sus tiers XeBit4, XeBit3.6m o XeBit3) mediante muestreo de rechazo exacto de Leviathan/Chen, de modo que la distribución de salida es idéntica a la del objetivo. El cuerpo del borrador está cuantizado en XeBit4 con grupo de 16, kernel DPAS nativo de Xe2 y rotación Hadamard de 128 sin permutación (semilla 101); las normas, embeddings, selector y capas FC se conservan en BF16. La cabeza lm_head opcional reduce el vocabulario a 32.768 tokens en C-INT4 para aligerar el borrador, mientras la verificación final usa el vocabulario completo del objetivo.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo fases de RLHF o DPO para este borrador. Tampoco se documenta el proceso de destilación o alineación con el modelo objetivo. La innovación técnica destacable es el empaquetado del borrador en un formato nativo de GPU Intel Xe2 con kernels sin spill (bmg_g21, bmg_g31, .spv) y verificación exacta en modo greedy.

## Capacidades

- Generación de texto acelerada: actúa como borrador especulativo para Qwen3.8-27B, no genera respuestas por sí solo.
- Predicción de bloques de 7 tokens en paralelo para alimentar la verificación del objetivo.
- Compatibilidad con modo thinking del modelo objetivo (etiquetas think) y con modo directo (--no-think).
- Verificación exacta con muestreo de rechazo de Leviathan/Chen: salida idéntica al objetivo en greedy (ndiff = 0).
- Soporte de API HTTP/SSE compatible con OpenAI en xe-serve (endpoint /v1/chat/completions).
- Modo chat CLI de un solo turno en xe-serve.
- Ajuste de longitud de contexto mediante --max-seq según VRAM disponible.
- No soporta tool calling, agentes, visión ni audio por sí mismo; estas capacidades dependen del modelo objetivo Qwen3.8-27B.

## Casos de uso

- Servicio de generación de código en producción sobre Intel Arc: desplegar Qwen3.8-27B-XeBit3.6m con este borrador en xe-serve permite alcanzar 152,2 tok/s en tareas de código, suficiente para asistentes de autocompletado interactivos en una sola GPU Arc Pro B70.
- Razonamiento matemático con modo thinking: con 107,1 tok/s en tareas de matemáticas (Think ON), el borrador hace viable el uso interactivo de Qwen3.8-27B para resolución de problemas paso a paso sin esperas largas.
- Explicaciones y documentación técnica: 56,7-64,4 tok/s en tareas de explicación (Think ON) permiten generar documentación extensa o resúmenes en tiempos aceptables para pipelines batch.
- Sustitución de infraestructura GPU NVIDIA por Intel en entornos con restricciones de suministro: el stack xe-serve + XeBit + DFlash-2 ofrece una alternativa nativa en C++20 sobre Level-Zero sin Python ni Docker, reduciendo la huella operativa.
- Evaluación comparativa de tiers de cuantización: al soportar los tres objetivos XeBit4, XeBit3.6m y XeBit3 con el mismo borrador, facilita medir el compromiso calidad/velocidad antes de fijar un tier en producción.
- Investigación en decodificación especulativa: la paridad exacta en greedy (ndiff = 0) y el código abierto de xe-serve permiten reproducir y extender experimentos de borradores por bloques sobre hardware Intel.
- Despliegue de API compatible con OpenAI en local: el endpoint /v1/chat/completions con streaming SSE permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

Medido en 1× Intel Arc Pro B70 (32 GB, 230 W) con xe-serve v0.2.0, tests/bench_suite.py (T=1.0, top_p=0.95, top_k=20, 512 tokens, seed=42, sin penalización de presencia):

| Tier objetivo | Serie (tok/s) | + DFlash-2 Código (--no-think) | + DFlash-2 Matemáticas (Think ON) | + DFlash-2 Explicación (Think ON) |
|---|---:|---:|---:|---:|
| XeBit4 | 30,5 | 145,2 | 109,6 | 63,4 |
| XeBit3.6m | 31,1 | 152,2 | 107,1 | 56,7 |
| XeBit3 | 30,5 | 145,6 | 109,2 | 64,4 |

- Paridad exacta en greedy (128 tokens): serie --dpas-m1 --greedy frente a --dflash2 --greedy, idénticos carácter a carácter (ndiff = 0) en XeBit4 y XeBit3.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este borrador en la información disponible; los datos anteriores son de throughput.

## Requisitos de hardware

- Hardware verificado: 1× Intel Arc Pro B70 (32 GB, bmg_g31). El autor menciona compatibilidad con Arc Pro B60, B65 y B70.
- VRAM: el borrador ocupa 1,5 GB en disco (845 MB cuerpo XeBit4 + 496 MB BF16 + 86 MB lm_head opcional); la VRAM total depende del objetivo (27B cuantizado a 3,26-4,26 bpw) más el contexto configurado.
- Contexto: --max-seq por defecto 32768; ajustable a 8192, 16384, 32768, 65536 o 131072 según VRAM; xe-serve comprueba el presupuesto de memoria antes de asignar.
- No cabe en GPUs de consumo convencionales por el tamaño del objetivo de 27B; el stack está orientado a GPUs Intel Arc Xe2 (Battlemage).
- Despliegue: xe-serve v0.2.0+ (motor nativo C++20 sobre Level-Zero, sin Python ni Docker). Existe soporte parcial en el plugin vLLM XPU (SergiioB/vllm-hf-int4-g16-xpu, v0.8.0+), pero el servicio especulativo completo DFlash-2 + C-INT4 solo está nativo en xe-serve.
- Requisitos de software: Linux con intel-level-zero-gpu / libze-dev, cmake >= 3.20, g++ con C++20, huggingface_hub.
- Throughput estimado: 145-152 tok/s en código, 107-110 tok/s en matemáticas y 57-64 tok/s en explicación, frente a ~30 tok/s en serie.
- Permisos: si install.sh avisa sobre /dev/dri/renderD128, ejecutar sudo usermod -aG render,video $USER && newgrp render.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SergiioB/Qwen3.8-27B-DFlash2-XeBit4 | Borrador especulativo DFlash-2 | 494 M | no aplica (objetivo configurable hasta 131072) | 145-152 tok/s con objetivo XeBit en Arc Pro B70 | Apache 2.0 | Hugging Face, 44 descargas |
| Qwen/Qwen3.8-27B (objetivo) | LLM denso | 27B | no disponible | ~30 tok/s en serie en Arc Pro B70 | no disponible | Hugging Face |
| SergiioB/Qwen3.8-27B-XeBit3.6m | Objetivo cuantizado | 27B | hasta 131072 (--max-seq) | 31,1 tok/s en serie; 152,2 tok/s con este borrador | Apache 2.0 | Hugging Face |
| Borradores especulativos de otros ecosistemas (p. ej. EAGLE, Medusa) | Borrador especulativo | variable | no aplica | no disponible | variable | no disponible |

No se dispone de datos de benchmarks comparables de otros borradores en hardware Intel Arc en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere siempre un modelo objetivo Qwen3.8-27B en tier XeBit y el motor xe-serve; no puede usarse con llama.cpp, Ollama, TGI ni vLLM estándar.
- Dependencia de hardware Intel Arc Xe2 (Battlemage): no hay soporte verificado en GPUs NVIDIA, AMD ni en iGPU.
- El formato XeBit4 (hf_int4_g16, xe2_dpas_native_v1, Had128NoPerm) es propietario del ecosistema xe-serve; su portabilidad a otros motores es limitada.
- La cabeza lm_head de 32K reduce el vocabulario del borrador; la verificación final siempre usa el vocabulario completo del objetivo, por lo que no afecta a la calidad de salida pero sí al rendimiento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas propias; estos dependen del modelo objetivo Qwen3.8-27B.
- El rendimiento medido (145-152 tok/s) corresponde a una única Arc Pro B70 con 230 W y a prompts de 512 tokens; en contextos muy largos o con --max-seq elevado el throughput puede degradarse por presión de VRAM.
- El repositorio tiene 0 likes y 44 descargas en el momento de la consulta; es un artefacto reciente (creado el 2026-12-04) sin validación comunitaria amplia.
- La licencia Apache 2.0 cubre el borrador, pero el uso comercial del modelo objetivo Qwen3.8-27B depende de su propia licencia, no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen3.8-27B-DFlash2-XeBit4
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- Plugin vLLM XPU: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Objetivo XeBit4: https://huggingface.co/SergiioB/Qwen3.8-27B-HF-INT4-G16-GPTQ
- Objetivo XeBit3.6m: https://huggingface.co/SergiioB/Qwen3.8-27B-XeBit3.6m
- Objetivo XeBit3: https://huggingface.co/SergiioB/Qwen3.8-27B-XeBit3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
