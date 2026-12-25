# reaperdoesntknow/TameLM

## Resumen

TameLM es un checkpoint de modelo de lenguaje de arquitectura personalizada denominada TAMELM, publicado por el usuario reaperdoesntknow en Hugging Face. Se presenta explicitamente como un modelo conceptual de investigacion que explora una configuracion arquitectonica concreta: atencion enrutada (routed attention), atencion de profundidad (depth attention) y una mezcla de expertos (MoE) sin descarte de tokens (dropless). El repositorio incluye pesos, configuracion, tokenizer y el codigo de implementacion en `modeling_tamelm.py`.

El modelo cuenta con 1.431.506.840 parametros totales (aproximadamente 1,43 mil millones) distribuidos en 12 capas, con una dimension de embedding de 768, 32 cabezas de query y solo 2 cabezas de key/value, mas 16 expertos con top-k 2. La longitud maxima de secuencia configurada es de 8192 tokens y el vocabulario de 49152 entradas. El repositorio ocupa 11,5 GB y acumula 2506 descargas.

Su relevancia es puramente arquitectonica y de investigacion: el autor no documenta receta de entrenamiento, datos utilizados, duracion o resultados de evaluacion, y advierte de forma explicita que los nombres de la arquitectura no implican capacidades demostradas de razonamiento ni rendimiento en benchmarks. Para desarrolladores e investigadores, el interes esta en inspeccionar una implementacion alternativa de atencion con modulos de profundidad y MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con routed attention, depth attention y MoE dropless |
| Parametros totales | 1.431.506.840 |
| Parametros activos | No disponible (16 expertos, top-k 2; no se publica el recuento activo) |
| Longitud de contexto | 8192 tokens (maximo configurado) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; dtype configurado float32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (no se declara licencia a nivel de repositorio) |
| Formato de pesos | safetensors |
| Capas | 12 |
| Dimension de embedding | 768 |
| Cabezas de query / key-value | 32 / 2 |
| Expertos / top-k | 16 / 2 |
| Dimension oculta de experto | 1536 |
| Modo de profundidad | attention |
| Dimension de profundidad / cabezas / slots | 256 / 8 / 4 |
| Backend de atencion | flex (FlexAttention, con alternativa densa de referencia) |
| Backend de expertos | grouped (Triton grouped-GEMM) |
| Tamano de vocabulario | 49152 |
| Dtype configurado | float32 |
| Version de Transformers registrada | 5.5.0 |
| Uso de cache | false |
| Requiere codigo remoto | Si (`auto_map` con `custom_code`) |

## Arquitectura y entrenamiento

TameLM implementa la arquitectura TAMELM con tipo de modelo `tamelm_two_axis`, definida de forma custom en `modeling_tamelm.py` y registrada via `auto_map` para `AutoConfig` (`TAMEConfig`) y `AutoModelForCausalLM` (`TAMELM`). Combina atencion enrutada, atencion de profundidad y una mezcla de expertos sin descarte de tokens. La configuracion de profundidad usa modo `attention`, con dimension 256, 8 cabezas y 4 slots. La atencion se apoya en FlexAttention y los expertos en grouped-GEMM con Triton, aunque la implementacion incluye alternativas densas de referencia y la compatibilidad de backends depende del runtime, el hardware y los paquetes instalados. El campo `use_cache` esta a `false` y el dtype configurado es `float32`.

La exportacion incluye una implementacion `FoldUnfoldReasoning` con `reasoning_mode="fold_unfold"`, 3 pasos de razonamiento, 2 slots, 4 cabezas, lectura directa, pliegue inicial, revisita completa y sesgo de posicion relativa, ademas de embeddings sinusoidales y 2 bancos de expertos con bank top-k 2. El autor subraya que estas son opciones de configuracion, no resultados medidos de razonamiento. No se documenta receta de entrenamiento: no constan conjuntos de datos ni sus licencias, preprocesado, duracion, numero de tokens, optimizador, hardware ni criterio de seleccion de checkpoint, ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Arquitectura MoE con enrutado de expertos (16 expertos, top-k 2) y bancos de expertos adicionales.
- Modulo de atencion de profundidad configurado y modo `fold_unfold` con 3 pasos de razonamiento y revisita completa de slots.
- Atencion de contexto extendido hasta 8192 tokens, limite configurado no validado empiricamente.
- Soporte nativo de FlexAttention y accelerated grouped-GEMM via Triton en CUDA (opcional y dependiente del entorno).
- Implementacion en PyTorch/Transformers con codigo remoto y configuracion `auto_map`.
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio, multilingue ni modo de pensamiento. Cualquier otra capacidad no esta documentada.

## Casos de uso

- Investigacion de arquitecturas de atencion: estudiar experimentalmente como interactuan la routed attention, la depth attention y el MoE dropless frente a transformadores densos equivalentes en tamano.
- Experimentacion con MoE de enrutado fino: analizar el comportamiento de 16 expertos con top-k 2 en modelos de ~1,4B parametros y comparar con diseños de 8 o 64 expertos.
- Reproduccion y benchmarking interno: el checkpoint tiene pesos y codigo completos, por lo que puede cargarse en entorno propio para medir perplejidad o evaluaciones especificas (no publicadas).
- Prototipos de investigacion sobre `FoldUnfoldReasoning`: validar el efecto de los pasos de razonamiento configurados (3 pasos, 2 slots, 4 cabezas) sobre tareas controladas.
- Evaluacion de backend FlexAttention/Triton grouped-GEMM: medir rendimiento y compatibilidad del codigo custom frente a la ruta densa de referencia en hardware CUDA.
- Validacion de pipelines de persistencia y versionado: comprobar el uso de safetensors, `auto_map` y pinning de revisiones en repositorios con codigo custom.
- Tests de seguridad y alucinacion en modelos no alineados: analizar sesgos y comportamiento fuera de distribucion de un modelo sin cartilla de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no declara puntuaciones de MMLU, HumanEval, GSM8K ni de otro tipo, y advierte de que los nombres y campos de configuracion no documentan capacidad de razonamiento ni rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB con pesos fp16 (1,43B x 2 bytes) y aproximadamente 6 GB con los pesos en float32 tal como estan configurados; la VRAM real depende del numero de slots de profundidad y del estado por capa, que no se cuantifica.
- GPU recomendadas: cualquier GPU moderna con al menos 8 GB sera el minimo practico; A100, H100 y L40S son compatibles, pero el backend FlexAttention/Triton requiere CUDA y paquetes alineados con el entorno de exportacion (Transformers 5.5.0 registrado).
- Consumer GPUs: cabe teoricamente en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB y similares, siempre que se resuelvan las dependencias de Triton y FlexAttention y el codigo custom cargue correctamente.
- Opciones de despliegue: solo se documenta `transformers` con `trust_remote_code=True`; no hay confirmacion de soporte para vLLM, llama.cpp, Ollama o TGI (teniendo en cuenta que `use_cache=false` y el MoE custom complican su integracion).
- Latencia y throughput: no disponibles; el autor no provide recetas de generacion validadas ni medidas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TameLM | ~1,43 B (MoE 16x, top-2) | 8192 configurado | No disponible | No disponible | HF, codigo custom |
| Qwen3 1.7B | ~1,7 B denso | 32 768 nativos | Evaluaciones publicas | Apache 2.0 | HF + ecosistema amplio |
| SmolLM2 1.7B | ~1,7 B denso | 8192 | Evaluaciones publicas | Apache 2.0 | HF + soporte llama.cpp, vLLM |
| DeepSeek-V2 Lite | ~15,7 B totales / 2,4 B activos | 128K | Evaluaciones publicas | MIT | HF + soporte de despliegue |

La comparativa es orientativa: TameLM es un modelo de investigacion sin benchmarks ni licencia declarada, por lo que no es directamente equiparable en disponibilidad ni en calidad medida con las alternativas indicadas.

## Limitaciones y advertencias

- Sin evaluacion reproducible: no hay benchmarks, no hay conjunto de datos documentado ni informacion de alineamiento, por lo que no hay garantias de calidad.
- Riesgo alto de alucinacion: el modelo es un checkpoint de investigacion sin reporte de evaluacion de fidelidad o seguridad.
- Licencia no declarada: el autor indica que no se asigna licencia en la cartilla y que hay que confirmar terminos con el propietario antes de redistribuir o desplegar; no asumir uso comercial.
- Codigo remoto obligatorio: requiere `trust_remote_code=True` y revision previa de `modeling_tamelm.py`; conviene fijar una revision concreta del repositorio.
- Carga y generacion no validadas: la cartilla no ofrece receta end-to-end probada y advierte de que no se garantiza inferencia independiente del hardware.
- Dependencia de version: Transformers 5.5.0 registrado como metadato de exportacion, no como lockfile probado; posibles incompatibilidades con versiones recientes.
- Cache desactivada (`use_cache=false`) y estado de razonamiento con slots de profundidad, lo que puede encarecer la generacion y complicar el despliegue optimizado.
- Idiomas no declarados: no hay garantia de calidad multilingue ni de comportamiento en castellano.
- Contexto configurado no validado: 8192 tokens son un limite de configuracion, no una calidad de contexto largo demostrada.
- No es un modelo alineado: no se informa de filtros, guardrails ni mitigaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/TameLM
- Repositorio de archivos: https://huggingface.co/reaperdoesntknow/TameLM/tree/main
- Configuracion: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/config.json
- Implementacion custom: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/modeling_tamelm.py
- Avisos de terceros: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/THIRD_PARTY_NOTICES.txt
- Paper, blog y demo: no disponibles
