# YerikQ/Hy4.1-flash-Uncensored-B-Line-IQ2XXS

## Resumen

Hy4.1-flash-Uncensored-B-Line-IQ2XXS es un paquete de pesos derivado, no oficial, de Tencent Hy4.1-flash, preparado por el usuario YerikQ para su ejecución en el motor de inferencia B-Line sobre GPUs Intel Arc Pro. El paquete combina la estructura y cuantización del pack comunitario `nxtlvltech/Tencent-Hy4.1-Flash-B-Line` (subdirectorio `2xB60-48GB-IQ2XXS-Mix`, con expertos enrutados en IQ2_XXS/IQ2_S y tronco en FP8 block-128 más BF16) con una superposición de descensuración procedente de `Blackfrost-Research/Hy4.1-flash-DERISKED`, aplicada mediante la modificación Curvature-Weighted Domain Weight Modification (DWM) sin fine-tuning supervisado.

Se trata de un modelo de arquitectura MoE de tipo Hy4.1 (familia Hunyuan) multimodal image-text-to-text, pensado para ejecutarse en 2 GPUs Intel Arc Pro (probado en 2 × Arc Pro B65 y diseñado para objetivos de 2 × 48 GB clase B60) con ventana de contexto de 262 144 tokens según la configuración de lanzamiento recomendada. El repositorio pesa 49,4 GB en disco y requiere tablas externas Engram-FP8 de aproximadamente 66 GB, mapeadas en memoria y sin VRAM adicional.

Su relevancia práctica es acotada pero concreta: permite ejecutar una variante de Hy4.1-flash con razonamiento y visión en hardware Intel Arc Pro de doble tarjeta mediante decodificación especulativa DBlaze-V3 y gráficos SYCL, sin necesidad de los ~410 GB de pesos BF16. Al ser una edición comunitaria no oficial, no cuenta con aval de Tencent ni de B-Line y presenta cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de la familia Hy4.1 (Hunyuan), con enrutamiento de expertos y visión BF16 integrada; el tronco se distribuye en tensores BF16 y FP8 block-128, y los expertos enrutados en IQ2_XXS/IQ2_S |
| Parametros totales | No disponible (el recuento de parametros del modelo esta sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 262 144 tokens (valor usado en la configuracion medida con KV int4) |
| Tipos de cuantizacion | IQ2_XXS e IQ2_S (expertos enrutados), FP8 E4M3 block 128x128 con escalas BF16 (self_attn.o_proj), BF16 (shared_experts.down_proj, routed_expert_up_proj), KV int4; etiquetado como 8-bit y compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 (nombre de licencia `tencent-hy-license`) |
| Formato de pesos | safetensors (`model-trunk.safetensors`, `model-layer_*.safetensors`), mas `pack_meta.json` y `SHA256SUMS`; formato de pack `bline-hy41-wave2-iq-v1` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Hy4.1 de Tencent (familia Hunyuan), con un tronco transformer de tipo MoE y componentes de visión nativos que el motor B-Line ejecuta en BF16 sobre GPU. El tronco procede de `tencent/Hy4.1-flash` o `tencent/Hy4.1-flash-INT4`, con proyecciones `self_attn.o_proj` en FP8 block-128 y 128×128, y expertos compartidos/enrutados en BF16 e IQ2 respectivamente. En este paquete, exactamente 50 tensores escritores de residuales de las capas 25 a 41 se sustituyen por la versión de Blackfrost-Research: `o_proj`, `shared_experts.down_proj` y `routed_expert_up_proj`, con la capa 36 conteniendo dos tensores distintos. Los objetivos BF16 se copiaron literalmente, y los objetivos FP8 E4M3 se recuantizaron desde los pesos BF16 mediante min-max simétrico (`scale = bfloat16(absmax/448)`, `q = e4m3(round(w/scale))`), con escalas BF16 actualizadas; la coseno de desquantización frente a la fuente BF16 supera 0,9995.

El resto del paquete queda sin tocar respecto al pack B-Line original: todos los tensores de expertos MoE enrutados en IQ2_XXS/IQ2_S, routers, proyecciones q/kv, `lm_head`, embeddings, tokenizer y configuraciones. La edición de descensuración de Blackfrost Research no emplea SFT (zero SFT) y aplica modificación de pesos consciente de curvatura (DWM); el autor del paquete no ha publicado datos sobre el número de tokens de entrenamiento ni la composición del dataset original de Hy4.1-flash. En el plano de inferencia, el pack está preparado para decodificación especulativa DBlaze-V3 (modo exacto, `drafter-cut 0.05`), tablas Engram-FP8 mapeadas en RAM y gráficos SYCL L0. Además, el README conserva en la model card referencias a las etiquetas think para activar o desactivar el modo razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat, con plantilla de chat compatible con el motor B-Line.
- Modalidad image-text-to-text: procesamiento de visión nativa en BF16 sobre GPU cuando se carga el paquete `Vision-Hy41`.
- Modo razonamiento con etiquetas think, desactivable por petición o por defecto mediante `--default-thinking off` o `chat_template_kwargs: {"enable_thinking": true}`.
- Generación de código y salida estructurada en JSON, evaluada en la suite `xenithium-bench` con casos chat/code/json.
- Sucesión/decodificación especulativa con DBlaze-V3 en modo exacto para reducir latencia sin degradar la distribución de salida.
- Ventana de contexto larga de 262 144 tokens con KV en int4.
- Comportamiento descensurado en los tensores modificados (capas 25-41), orientado a reducir rechazos explícitos según la prueba de humo del autor.
- Soporte de despliegue servidor HTTP compatible con OpenAI (`xenithium-server`, puerto local 8003 en el ejemplo).
- No se ha verificado en la información disponible soporte de tool calling/function calling, ni de audio, ni de agentes multi-paso.

## Casos de uso

- Atención al cliente con contexto largo: el modelo admite 262 144 tokens de ventana con KV int4, suficiente para mantener historiales extensos y documentación de producto en el prompt; encaja en despliegues on-premise con GPUs Intel Arc Pro donde no se quiere salir a la nube.
- Análisis de documentos e imágenes en flujo conjunto: al cargar el paquete de visión BF16, el modelo acepta entradas image-text y puede resumir capturas, diagramas o PDF renderizados dentro de la misma sesión conversacional.
- Generación de código en pipelines internos: la plantilla de chat y el rendimiento observado en la prueba de código (73,2 tok/s en el mix del benchmark, 1 pase, T=1,0, top_p 0,95) permiten integrarlo como servidor compatible con OpenAI en herramientas de asistencia a desarrollo.
- Salida estructurada JSON: el caso JSON alcanza 73,5 tok/s en el mismo test, y la suite de calidad Tier A con modo razonamiento desactivado obtiene 10/10 estricto y 10/10 semántico, adecuado para extracción de campos desde formularios o tickets.
- Despliegues experimentales en hardware Intel Arc Pro de doble tarjeta: con el pack Engram-FP8 (66 GB) mapeado en RAM y 22,10 GiB de pesos en la tarjeta 0, se puede servir el modelo con `--tp 2` y gráficos SYCL, sin los 410 GB de BF16.
- Investigación en alineación y seguridad: la modificación DWM sobre 50 tensores de capas tardías (25-41) sirve como caso de estudio reproducible de edición de pesos sin SFT, con manifiesto de tensores y comparación SHA-256 frente a los pesos originales.
- Evaluación comparativa de cuantizaciones IQ2: el pack permite medir el impacto de mezclar expertos IQ2_XXS e IQ2_S con tronco FP8 sobre calidad y latencia frente al pack B-Line sin modificar (69,5 tok/s frente a 73,3 tok/s en el mix medido).

## Benchmarks y rendimiento

Las únicas medidas publicadas son del autor del paquete, sobre 2 × Intel Arc Pro B65 con B-Line v1.5.6:

| Metrica | Resultado |
|---|---|
| Memoria de pesos (card 0) | 22,10 GiB |
| Memoria KV con `--context 262144` y KV int4 | 4,68 GiB |
| Memoria de visión BF16 (card 1) | 0,83 GiB |
| RAM en frío | 0 |
| Modo de gráficos | `L0-42L-single` |
| Decodificación corta `xenithium-bench` (mix chat/code/json, 1 pase, T=1,0, top_p=0,95, thinking por defecto) - pack DERISKED | 73,3 tok/s (chat 55,7 / code 73,2 / json 73,5), 0 fallos |
| Decodificación corta - pack B-Line sin modificar | 69,5 tok/s |
| Suite de calidad Tier A, greedy T=0, `--default-thinking off` | calidad estricta 10/10, semántica 10/10, sanity 12/12 |
| Suite de calidad Tier A, greedy T=0, thinking por defecto | calidad 9/10, sanity 9/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y no se ofrecen cifras comparativas frente a modelos de la misma categoría.

## Requisitos de hardware

- VRAM: pesos aproximados de 22,10 GiB en una de las tarjetas con el pack IQ2XXS-Mix; KV estimado en 4,68 GiB para 262 144 tokens con KV int4; visión añade ~0,83 GiB en la otra tarjeta. Cifras no verificadas por el hecho de que el recuento de parámetros del modelo figura como no verificado.
- GPU recomendadas: 2 × Intel Arc Pro B65 (configuración probada) o 2 × Arc Pro B60 de 48 GB (objetivo de diseño del pack). Para el modelo base Hy4.1-flash no hay detalles disponibles en la información suministrada.
- Encaje en GPU de consumo: no disponible; el pack está compilado para el motor B-Line sobre Intel Arc Pro con Level Zero y SYCL, no para CUDA.
- RAM: ~66 GB mapeados para las tablas Engram-FP8, sin VRAM adicional; opcionalmente 1,28 GB de DBlaze-V3 y 0,93 GB de Vision-Hy41.
- Despliegue: B-Line v1.5.6 o superior (`xenithium-server`), con `--tp 2`, `--kv int4`, `--context 262144`, `--graphs 1`, `SYCL_UR_USE_LEVEL_ZERO_V2=1` y `ZE_AFFINITY_MASK=0,1` para activar los gráficos SYCL con visión GPU. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 73,3 tok/s en el mix de decodificación corta con decodificación especulativa en modo exacto y `drafter-cut 0.05`; el desglose por dominio es chat 55,7 tok/s, código 73,2 tok/s y JSON 73,5 tok/s. No se han publicado métricas de time-to-first-token ni de contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| YerikQ/Hy4.1-flash-Uncensored-B-Line-IQ2XXS (este pack) | No disponible | 262 144 tokens (config. medida) | Tencent Hy License 1.0 | Repo de 49,4 GB + Engram-FP8 66 GB; 0 descargas, 0 likes |
| nxtlvltech/Tencent-Hy4.1-Flash-B-Line (`2xB60-48GB-IQ2XXS-Mix`) | No disponible | No disponible para el pack; contexto configurable en B-Line | Tencent Hy License 1.0 | Referencia de 69,5 tok/s en el mismo test corto |
| Blackfrost-Research/Hy4.1-flash-DERISKED | No disponible | No disponible | No disponible en la informacion suministrada | Base de la superposicion de pesos aplicada |
| tencent/Hy4.1-flash y tencent/Hy4.1-flash-INT4 | No disponible | No disponible | Tencent Hy License 1.0 | Modelo oficial de referencia; el pack requiere ~410 GB en BF16 |

No se dispone de comparativa frente a modelos alternativos de cuantización (por ejemplo, GGUF o Awq/GPTQ) ni a modelos de la misma categoría multimodal de otros proveedores.

## Limitaciones y advertencias

- Edición comunitaria no oficial: no cuenta con afiliación ni aval de Tencent ni de B-Line, y el autor rechaza cualquier relación con ellos.
- La descensuración aplicada mediante DWM sobre 50 tensores de las capas 25-41 puede degradar la coherencia o la seguridad de las respuestas en dominios sensibles; no hay evaluación de seguridad publicada.
- Riesgo de alucinación no medido: no hay suites de factualidad ni benchmarks estándar (MMLU, HumanEval, GSM8K) en la información suministrada.
- Con modo razonamiento activado por defecto y T=0, el modelo gasta presupuesto de tokens en la etiqueta think en prompts de formato estricto: la suite sanity baja a 9/12 y la calidad a 9/10. Se recomienda `--default-thinking off`.
- La licencia Tencent Hy License 1.0 incluye términos comerciales MaaS (sección 10) aplicables a los receptores de derivados; es necesario revisar `LICENSE` antes de cualquier uso comercial.
- Dependencia dura de las tablas Engram-FP8 (~66 GB) para el motor B-Line; sin ellas el pack no arranca.
- Idiomas soportados no disponibles en la información proporcionada.
- No hay compatibilidad documentada con CUDA, llama.cpp, vLLM, Ollama o TGI; el formato de pack `bline-hy41-wave2-iq-v1` es específico del motor B-Line y requiere versión 1.5.6 o subsequent.
- Métricas de rendimiento muy limitadas (un solo pase, una sola configuración, 2 × Arc Pro B65); sin datos de latencia para contexto largo ni de estabilidad en cargas sostenidas.
- La cuantización IQ2_XXS en expertos enrutados es agresiva; se ha medido un rendimiento superior al pack sin modificar (73,3 frente a 69,5 tok/s), pero no se ha medido calidad subjetiva frente a FP8 o BF16 integral.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/YerikQ/Hy4.1-flash-Uncensored-B-Line-IQ2XXS
- Modelo base (DERISKED): https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Pack B-Line original: https://huggingface.co/nxtlvltech/Tencent-Hy4.1-Flash-B-Line
- Modelo oficial upstream: https://huggingface.co/tencent/Hy4.1-flash
- Variante oficial cuantizada INT4: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Licencia (referenciada como `LICENSE` en el repositorio del modelo)
- No se han encontrado papers, blogs ni demos adicionales en la información suministrada.
