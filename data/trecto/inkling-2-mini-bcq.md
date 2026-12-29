# Trecto/Inkling-2-Mini-BCQ

## Resumen

Inkling-2-Mini-BCQ es una cuantizacion en formato propietario BCQ v1.0 (Q4-Q6) del modelo MoE thinkingmachines/Inkling-2-Mini, publicada por el desarrollador Trecto. No es un modelo entrenado desde cero, sino un empaquetado especializado pensado para ejecutarse exclusivamente en PreonStar (p36), el motor de inferencia Vulkan del mismo autor, optimizado para la GPU AMD BC-250 (16 GB). Incluye el sidecar Adaptive-Harmonic de rapid-mlx que permite escalado adaptativo de profundidad de T=3 a T=6 capas efectivas.

El modelo resuelve un problema muy concreto: desplegar Inkling-2-Mini (arquitectura inkling2_loop con 48 capas efectivas en modo stock y 128 expertos por capa) en hardware de consumo con 16 GB de VRAM, manteniendo una fidelidad Q4-Q6. El repositorio ocupa 13,6 GB y el residente en GPU es de 11,63 GiB, con contexto seguro de 64K+ usando KV en Q4_1. La cuantizacion se genero con 3 pasadas de GPTQ con reconocimiento de enrutamiento y asignacion de presupuesto por capas (eff_bpw = 3,82), priorizando el nucleo enlazado L06-L17.

Es relevante para desarrolladores que trabajan con hardware AMD no convencional (BC-250, Vulkan) o que quieran evaluar cuantizaciones de baja precision sobre arquitecturas MoE con looped layers. No es compatible con llama.cpp, vLLM, Ollama ni TGI: solo corre en PreonStar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2-Loop (transformer MoE con capas enlazadas y looped core L06-L17; 48 capas efectivas en T=3, 84 en T=6) |
| Parametros totales | no disponible (128 expertos por capa, 24 capas; repo 13,6 GB en Q4-Q6) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K+ segun author (safe context en BC-250 con KV Q4_1); 32.768 en ejemplo de lanzamiento |
| Tipos de cuantizacion | BCQ v1.0 Q4-Q6 (codecs q6r, nf4b, pv3, q8r; eff_bpw 3,82; WHT-32 rotation) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ v1.0 con layout xcoal (safetensors por capa en experts/, trunk.safetensors, head.safetensors) |

## Arquitectura y entrenamiento

La arquitectura base es Inkling2-Loop de thinkingmachines, un transformer MoE con enrutamiento por expertos (128 expertos por capa en 24 capas) y un mecanismo de looped layers que permite ejecutar el nucleo L06-L17 varias veces, aumentando las capas efectivas de 48 (T=3) a 84 (T=6). Sobre esa base, rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini anade un sidecar Period-3 Orbit-2 que controla el escalado adaptativo de profundidad.

La cuantizacion de Trecto se construye con bcq-quant (script bcq_inkling2.py): se usan logits top-64 del profesor y estadisticas de activacion/enrutamiento para asignar presupuesto de bits por capa, priorizando el nucleo enlazado; despues se aplica GPTQ en 3 pasadas sobre L00-L23 y se empaqueta con XCOAL (atencion densa q6r, lm_head con buckets de frecuencia, sidecar Orbit-2 bundleado). El modelo base original usa un trunk mixto NVFP4 L0-L19 + MXFP8 L20-L23 + BF16/F32, segun la model card.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia (chat_template.jinja).
- Razonamiento multi-paso mediante looped layers y modo Adaptive-Harmonic (off, phase_latch, adaptive_bal, fixed_t6).
- Capacidad multilingue (tags: multilingual; idioma principal en).
- Soporte de contexto largo (64K+ con KV Q4_1 en BC-250).
- Capacidad de vision opcional: requiere pasar un sidecar mmproj-*.gguf con --vision (no incluido en el repo).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de gran tamano en una AMD BC-250: el formato BCQ esta disenado para Vulkan y 16 GB, con 11,63 GiB residentes, lo que permite cargar el modelo y mantener contexto de 64K sin swap a host.
- Servidor de chat local con contexto largo: el ejemplo de arranque usa -c 32768 sobre 127.0.0.1:8080, adecuado para conversaciones multi-turno con historial extenso en entornos domotica o laboratorio.
- Evaluacion de cuantizaciones Q4-Q6 sobre arquitecturas MoE: util para investigadores que quieran medir KLD, acuerdo top-1 o RMSE frente a un profesor BF16/FP8 sin infraestructura H100.
- Experimentacion con escalado adaptativo de profundidad: el sidecar Adaptive-Harmonic permite conmutar T=3 a T=6, ofreciendo un modo rapido (863 t/s prefill) y un modo mas profundo y lento (398 t/s) para comparar calidad.
- Inferencia en pipelines de investigacion offline: el modelo se puede usar como generador de texto base con apego a la distribucion del profesor (95,92 % de acuerdo top-1) en tareas de destilacion o datos sinteticos.
- Prototipos sobre hardware AMD no soportado por llama.cpp: al no depender de GGUF, permite explorar MoE con capas enlazadas en tarjetas BC-250, Radeon o soluciones Vulkan no estandar.
- Vision aumentada: si se incorpora un mmproj externo, el servidor PreonStar admite entrada de imagenes, lo que habilita tareas de VQA o descripcion en el mismo entorno.

## Benchmarks y rendimiento

Evaluacion held-out del autor sobre 24.576 tokens frente al profesor oficial thinkingmachines/Inkling-2-Mini:

| Metrica | Resultado |
|---|---:|
| Held-out KLD (top-64, 24.576 tokens, trunk q8r) | 0,02832 |
| Top-1 token agreement | 95,92 % |
| Dense attention q6r relative RMSE (144 matrices vs BF16) | 0,0299 media (0,0447 max) |

Rendimiento en AMD BC-250 (p36-bench, ctx=2048, 128 tokens generados):

| Modo | Prefill (t/s) | Decode (t/s) | Capas efectivas |
|---|---:|---:|---:|
| Default (stock_t3, T=3) | 863,8 | 77,3 (81,1 en ctx corto) | 48 |
| Harmonic fixed_t6 (T=6) | 398,7 | 43,8 | 84 |
| Referencia GGUF NanoPlus (Q3/IQ3/Q4, 9,8 GiB) | 806,2 | 82,6 | 48 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,63 GiB residentes en BC-250 con KV Q4_1; repo de 13,6 GB en disco.
- GPU soportadas: AMD BC-250 (objetivo principal, 16 GB); Vulkan es el backend requerido por PreonStar.
- GPU de referencia para comparar: no hay datos para A100, H100 ni RTX 4090, ya que el formato BCQ solo funciona en PreonStar con Vulkan.
- Cabe en GPU de consumo: si, en BC-250; otras GPU con Vulkan y >=12 GB podrian ejecutarlo pero no estan validadas en la informacion disponible.
- Opciones de despliegue: exclusivamente PreonStar p36-server (commit 022569d+), con modos --vulkan y --harmonic-mode {off, phase_latch, adaptive_bal, fixed_t6}. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 77,3 t/s decode en T=3 y 43,8 t/s en T=6 sobre BC-250; prefill de 863,8 t/s en T=3, un 7,1 % por encima de la referencia GGUF NanoPlus.

## Comparativa con modelos similares

| Modelo | Formato | Tamano/VRAM | Contexto | Rendimiento | Licencia | Motor |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-BCQ (Trecto) | BCQ v1.0 | 13,6 GB repo / 11,63 GiB residente | 64K+ | KLD 0,02832; 95,92 % top-1; 77,3 t/s decode | Apache-2.0 | PreonStar (Vulkan) |
| GGUF NanoPlus Q3/IQ3/Q4 (referencia) | GGUF | 9,8 GiB | no disponible | 806,2 t/s prefill; 82,6 t/s decode | no disponible | PreonStar (Vulkan) |
| thinkingmachines/Inkling-2-Mini (profesor) | BF16/F32/NVFP4/MXFP8 | no disponible | no disponible | referencia de calidad | Apache-2.0 | ecosistema original |
| rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- Dependencia total de PreonStar: el formato BCQ v1.0 no es compatible con herramientas estandar (llama.cpp, vLLM, Ollama, TGI), lo que ata el despliegue a un motor de codigo abierto de un unico autor.
- Requiere commit minimo 022569d de PreonStar; versiones anteriores no cargan el modelo.
- Vision no incluida: hay que aportar un mmproj-*.gguf compatible de Inkling-2-Mini.
- Los benchmarks estandar (MMLU, HumanEval, GSM8K) no estan publicados en la informacion disponible; no se puede validar calidad fuera de la distribucion del profesor.
- La metrica de calidad es KLD/top-1 frente al profesor, no frente a una tarea concreta; no es indicativa de rendimiento agente o de codigo.
- Sesgos: no documentados en la model card; al derivar del profesor Inkling-2-Mini, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero la practica esta condicionada por la dependencia del motor y de sus propios terminos.
- El modo T=6 reduce a la mitad el throughput (43,8 t/s decode) y multiplica las capas efectivas a 84; debe activarse solo cuando la latencia no sea critica.
- 95 descargas y 0 likes a fecha de la ficha: ecosistema pequeno, poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Inkling-2-Mini-BCQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base Adaptive-Harmonic: https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini
- Motor PreonStar (p36): https://github.com/Trecto34/PreonStar
- Tooling de cuantizacion bcq-quant: https://github.com/Trecto34/bcq-quant
- Issues de bcq-quant: https://github.com/Trecto34/bcq-quant/issues
- Coleccion BCQ: https://huggingface.co/collections/Trecto/preonstar-bcq-quants-6b29915bd1307a000a8d34fe
