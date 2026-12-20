# tahamajs/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2` es un checkpoint experimental derivado de Qwen/Qwen2.5-0.5B en el que se han sustituido quirurgicamente 18 de las 24 capas de atencion del decoder por un modulo de atencion lineal con proyecciones SVD de bajo rango acelerado con Triton (`triton_svd_linear_attention`), dentro del registro de atencion del proyecto NeuralOps. El autor es Mohammad Taha Majlesi (tahamajs), publicado bajo el sello de Hoosha AI, un colectivo de investigacion de ML open source.

El objetivo del modelo no es ofrecer un asistente generalista, sino servir como banco de pruebas reproducible de atencion subcuadratica: demuestra que es posible reemplazar bloques de atencion cuadratica completa por atencion lineal con SVD y recuperar calidad de lenguaje mediante destilacion de conocimiento en dos etapas. El checkpoint final alcanza una perplejidad de 86,79 en la particion de validacion de WikiText-2, partiendo de una perplejidad post-cirugia de 174.088,24 sin entrenamiento.

Es relevante ahora porque la atencion lineal y los hibridos de atencion son una de las lineas activas para reducir el coste cuadratico de los transformers, y este repositorio publica tanto los pesos de atencion (57,16 MB) como la telemetria completa del proceso de destilacion (452 pasos, 180,3 s, 11.680 MB de VRAM pico). El modelo base tiene 0,5 mil millones de parametros y una ventana de contexto de 32.768 tokens segun la familia Qwen2.5, aunque el entrenamiento de destilacion se realizo con `seq_len=512`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con atencion hibrida 3:1: 18/24 capas con `triton_svd_linear_attention` y 6/24 capas de atencion cuadratica completa en los indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5 mil millones (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-0.5B; la destilacion se realizo con `seq_len=512` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 57,16 MB) mas `config.json` y `tokenizer.json`; no se distribuyen los pesos completos del modelo, solo los de atencion |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B: un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (GQA 14:2) y `head_dim=64`. Sobre esa base se aplica un patron de cirugia `hybrid_3_1`, que intercala tres capas de atencion lineal por cada capa de atencion cuadratica completa. El modulo `TritonSVDLinearAttention` implementa atencion lineal con proyecciones SVD de bajo rango reales, aceleracion en Triton, soporte causal, bidireccional y de atencion cruzada, y no soporta GQA nativo ni RoPE de forma nativa (`supports_gqa: No`, `supports_rope: N/A`). El adaptador `QwenAttentionAdapter` gestiona el mapeo de las proyecciones de Qwen2Attention, con expansion automatica de cabezas KV de 7x donde es necesario y un contrato de bypass de una sola `o_proj`.

El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). La etapa 1 (alineamiento con backbone congelado) ejecuto 108 pasos en 54,4 s con `lm_head` desactivado, usando MSE y coseno a nivel de capa con peso 0,25. La etapa 2 (destilacion de representacion multicapa) ejecuto 344 pasos en 125,7 s con peso 0,50. En total, 452 pasos de optimizacion en 180,3 s, con `seq_len=512`, `grad_accum=4` y `topk=64`. Se uso autocast FP16 con parametros maestros del estudiante en FP32 y un pico de VRAM de 11.680 MB. La perplejidad causal paso de 174.088,24 en el estado post-cirugia sin entrenamiento a 86,79 tras la destilacion, una reduccion de 174.001,45 puntos.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte causal nativo del modulo de atencion lineal.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la sustitucion de atencion y el ajuste exclusivo sobre WikiText-2.
- Soporte de atencion bidireccional y de atencion cruzada a nivel de modulo, util para experimentos de encoder-decoder.
- Capacidad de servir como referencia reproducible para investigacion en atencion subcuadratica y cirugia de modulos de atencion.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Investigacion en atencion lineal: el checkpoint permite medir el impacto real de sustituir atencion cuadratica por atencion lineal SVD en un modelo de 0,5B, comparando perplejidad y coste computacional frente al Qwen2.5-0.5B original. Es adecuado porque publica tanto los pesos de atencion como la telemetria completa de las dos etapas de destilacion.
- Reproduccion de experimentos de destilacion: los hiperparametros (452 pasos, `seq_len=512`, `grad_accum=4`, `topk=64`, pesos de MSE y coseno) estan documentados de forma explicita, lo que permite replicar el protocolo en otros datasets o tamanos de modelo.
- Banco de pruebas de kernels Triton: al usar un operador de atencion personalizado acelerado en Triton, sirve para validar rendimiento y correccion de kernels en GPU antes de integrarlos en modelos mayores.
- Prototipado de arquitecturas hibridas: el patron `hybrid_3_1` con anclas cuadraticas en indices fijos permite estudiar el compromiso entre coste de atencion y calidad de representacion en modelos pequenos.
- Evaluacion de adaptadores de atencion: el `QwenAttentionAdapter` con expansion 7x de cabezas KV y contrato de `o_proj` unica puede probarse como componente reutilizable en otros checkpoints de la familia Qwen2.5.
- Generacion de texto en ingles de bajo coste en entornos con recursos limitados: con 0,5B de parametros y pesos de atencion de 57,16 MB, es viable en GPU de consumo para tareas de generacion simple, siempre que se acepte la perdida de calidad frente al modelo base.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WikiText-2 Validation Perplexity | 86,79 | Resultado declarado por el autor, no verificado (`verified: false`) |
| Pre-KD Causal PPL (Stage 0) | 174.088,24 | Baseline zero-shot post-cirugia sobre `wikitext-2-raw-v1` |
| Delta de perplejidad | -174.001,45 | Recuperacion tras la destilacion |
| Pasos de optimizacion totales | 452 | 108 en etapa 1 + 344 en etapa 2 |
| Tiempo total de entrenamiento | 180,3 s | 54,4 s + 125,7 s |
| VRAM pico en entrenamiento | 11.680 MB | Autocast FP16 con parametros maestros FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica declarada es la perplejidad en WikiText-2.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos; con el checkpoint de atencion adicional (57,16 MB) y overhead de activaciones, el consumo se situa en torno a 2-3 GB en funcion de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Para entrenamiento o destilacion, el autor reporta 11.680 MB de pico, lo que apunta a GPU de 16 GB o superiores (RTX 4080/4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que se disponga del entorno Triton y del paquete `neuralops`.
- Opciones de despliegue: la carga se documenta mediante el paquete `neuralops` (`load_surgeried_model`) y mediante `transformers` con `apply_qwen_attention_surgery` mas la carga de `attention_weights.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, y la dependencia de un operador Triton personalizado complica el uso fuera de ese ecosistema.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Notas |
|---|---|---|---|---|---|
| tahamajs/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2 | 0,5B | 32.768 (base) | 86,79 (validacion) | MIT | Atencion hibrida 3:1 con atencion lineal SVD en Triton |
| Qwen/Qwen2.5-0.5B | 0,5B | 32.768 | No disponible en la informacion proporcionada | Apache 2.0 (modelo base) | Modelo original con atencion cuadratica completa |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 | No disponible en la informacion proporcionada | Apache 2.0 | Siguiente escalon de la misma familia, mayor capacidad |
| Modelos con atencion lineal de 0,5B (p. ej. variantes Mamba o RWKV) | ~0,5B | Variable | No disponible en la informacion proporcionada | Variable | Alternativas de atencion subcuadratica no evaluadas en este repositorio |

La comparativa directa con el modelo base no es posible con los datos publicados: el repositorio solo reporta la perplejidad del checkpoint destilado y la del estado post-cirugia sin entrenar, sin incluir la perplejidad del Qwen2.5-0.5B original en WikiText-2 para medir la brecha de calidad.

## Limitaciones y advertencias

- El modelo solo distribuye pesos de atencion (`attention_weights.safetensors`); es necesario descargar el modelo base Qwen/Qwen2.5-0.5B y aplicar la cirugia con `apply_qwen_attention_surgery` antes de cargar el checkpoint. No es un modelo autocontenido.
- Requiere el paquete `neuralops` y un entorno con Triton; no hay soporte documentado para runtimes de inferencia estandar como llama.cpp, vLLM u Ollama.
- La destilacion se realizo exclusivamente sobre WikiText-2 en ingles, por lo que el modelo puede degradarse en dominios distintos al texto enciclopedico y no ofrece capacidades multilingues.
- La perplejidad de 86,79 en WikiText-2 es alta para un modelo de 0,5B y sugiere una calidad de generacion limitada; el resultado esta marcado como no verificado por el autor.
- El modulo `TritonSVDLinearAttention` no soporta GQA nativo ni RoPE nativo, lo que puede introducir perdida de calidad frente a la atencion original de Qwen2.
- Riesgo de alucinacion relevante en tareas factuales, agravado por el ajuste limitado al dataset de destilacion.
- No hay evaluaciones de seguridad, sesgos ni alineacion publicadas; el uso en produccion de cara al usuario final no esta respaldado por datos.
- La licencia MIT cubre el repositorio, pero el uso del modelo base Qwen2.5-0.5B puede estar sujeto a la licencia Apache 2.0 del modelo original; conviene verificar la compatibilidad en despliegues comerciales.
- El uso de un operador Triton personalizado implica que la inferencia depende de la version de Triton y de la GPU, con riesgo de incompatibilidades en entornos no probados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2
- Modelo base Qwen/Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Proyecto NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Politica de uso de IA del autor (TM-AIP v1.1): https://tahamajlesi.me/ai-policy/
- Dataset Salesforce/wikitext: https://huggingface.co/datasets/Salesforce/wikitext
