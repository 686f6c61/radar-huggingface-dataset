# nkkbr/Mini-K3-1H-kda-kernel-8-v2_D

## Resumen

Mini-K3-1H-kda-kernel-8-v2_D es un checkpoint de preentrenamiento de aproximadamente mil millones de parametros logicos publicado por el usuario nkkbr en Hugging Face. Forma parte de una familia de veinte arquitecturas comparadas de forma controlada, disenadas como proxy a pequena escala de la arquitectura Kimi-K3. El modelo conserva los operadores KDA (atención lineal con decaimiento) y Gated MLA, los bloques de Attention Residuals, el enrutador Stable LatentMoE, las activaciones SiTU, las compuertas de salida y el esquema Quantile Balancing.

La relevancia de este checkpoint es fundamentalmente investigadora: no es un modelo de proposito general ni un asistente, sino una ablacion arquitectonica que permite estudiar como varian las curvas de perdida al modificar la proporcion KDA/MLA, la granularidad del decaimiento, la longitud de convolucion o la codificacion posicional. En esta variante concreta, la convolucion causal de KDA tiene kernel 8 y la capa MLA usa NoPE.

El modelo tiene 1.016.946.412 parametros totales y 353.722.092 parametros activados por token, con 13 capas de decoder y una ventana de entrenamiento de 8.192 tokens. Ha consumido exactamente 16.000 millones de tokens objetivo de perdida valida en 24.415 pasos de optimizador y no ha recibido post-entrenamiento alguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido con 9 capas KDA (atencion lineal) y 4 capas Gated MLA; MoE con 64 expertos enrutados y 2 compartidos, top-k 4 |
| Parametros totales | 1.016.946.412 |
| Parametros activos | 353.722.092 por token |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, con estado de decaimiento KDA, convolucion, normalizacion y router en FP32) |

## Arquitectura y entrenamiento

La red consta de 13 capas de decoder: nueve capas KDA en los indices 1, 2, 3, 5, 6, 7, 9, 10 y 11, y cuatro capas Gated MLA en los indices 4, 8, 12 y 13. El ancho oculto es de 1024, con 12 cabezas de atencion y un ancho de cabeza KDA de 128. La convolucion causal depthwise de KDA usa kernel 8 y el decaimiento se agrupa en 128 grupos contiguos por cabeza. La capa MLA opera en modo NoPE y lleva compuerta de salida activada. Hay una capa densa antes del bloque MoE, que cuenta con 64 expertos enrutados y 2 compartidos, top-k 4 y ancho oculto de experto de 512. Los bloques de Attention Residuals tienen tamano 4. El vocabulario es de 163.840 entradas, con BOS 163.584, EOS de generacion 163.586 y PAD 163.839.

El entrenamiento consumio 16.000 millones de tokens objetivo validos en 24.415 pasos, con secuencias de 8.192 tokens. Se uso Muon por cabeza para las matrices Q/K/V expandidas por cabeza, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno con 1 % de warmup lineal y Quantile Balancing en linea con histograma de 1.000 bins. El router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas. Los veinte runs comparten inicializacion determinista con semilla base 20260914, de modo que los parametros con el mismo nombre y forma arrancan byte a byte identicos; tambien comparten el mismo calendario de mezcla de datos inmutable. Los documentos empaquetados estan aislados: MLA usa mascara causal bloqueada por documento y KDA reinicia su estado recurrente y el historial de convolucion corta Q/K/V en cada frontera de segmento. No se aplico post-entrenamiento.

## Capacidades

- Generacion de texto autoregresiva a nivel de siguiente token, en modo preentrenamiento puro.
- Modelado de lenguaje con ventana de 8.192 tokens.
- Enrutamiento MoE disperso con 64 expertos enrutados y 2 compartidos, top-k 4.
- Atencion hibrida: capas KDA de atencion lineal con decaimiento y capas Gated MLA con NoPE.
- Capacidad de servir como banco de pruebas de ablaciones arquitectonicas frente a las otras 19 variantes de la familia Mini-K3-1H v2.
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente.
- Capacidades multilingues: no documentadas; el vocabulario de 163.840 entradas sugiere cobertura amplia, pero no se especifica la composicion linguistica del corpus.

## Casos de uso

- Investigacion de arquitecturas hibridas atencion lineal/atencion completa: el checkpoint permite medir curvas de NLL y perplejidad de una configuracion KDA/MLA concreta y compararlas con las otras 19 variantes del mismo experimento bajo inicializacion y calendario de datos identicos.
- Estudio del efecto del kernel de convolucion en KDA: al fijar kernel 8, este run aisla la contribucion de la longitud de convolucion causal al rendimiento, util para decidir el diseno de modelos lineales a mayor escala.
- Analisis de codificacion posicional: la variante usa NoPE en MLA, por lo que sirve para evaluar el impacto de prescindir de codificacion posicional explicita en capas de atencion completa dentro de un hibrido.
- Reproduccion de recetas de entrenamiento: los manifiestos JSON del repositorio incluyen revisiones de codigo congeladas, cuotas de tokens, hashes de calendario y configuracion del optimizador, lo que permite replicar el run o auditarlo.
- Pruebas de infraestructura de entrenamiento a escala de mil millones de parametros: con 353 millones de parametros activos por token, es un banco de pruebas asequible para validar pipelines de Muon, QK-Clip y Quantile Balancing antes de escalar.
- Base para experimentos de post-entrenamiento controlado: al ser un checkpoint puro sin SFT ni RLHF, sirve como punto de partida neutro para comparar tecnicas de ajuste sin contaminacion previa.
- Docencia y divulgacion sobre MoE y atencion lineal: el paquete standalone (`modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`) permite cargar y ejecutar el modelo sin el checkout original de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento, en W&B y en las metricas JSONL del run.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos (1.016.946.412 parametros x 2 bytes), mas overhead de activaciones, cache KV y estado recurrente de KDA; en la practica, entre 4 y 8 GB con secuencias de 8K.
- VRAM estimada en FP32: aproximadamente 4,1 GB solo para pesos, con estados de decaimiento, convolucion, normalizacion y router ya retenidos en FP32 por diseno.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para inferencia en BF16; A100, H100 o L40S para entrenamiento o evaluacion por lotes a 8K de contexto.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que se use el codigo standalone incluido.
- Opciones de despliegue: al ser un paquete PyTorch standalone con `modeling_mini_k3.py` y `configuration_mini_k3.py`, la via natural es `transformers` con `trust_remote_code` o carga directa con PyTorch. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI, y al no publicarse GGUF no existe ruta de cuantizacion lista para usar.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-kda-kernel-8-v2_D | 1.016.946.412 | 353.722.092 | 8.192 | no disponible | Hugging Face, 26 descargas |
| Otras variantes Mini-K3-1H v2 (misma familia, 19 runs) | ~1.000 millones logicos | no disponible por variante | 8.192 | no disponible | Hugging Face, autor nkkbr |
| Kimi-K3 (modelo de referencia a gran escala) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

La comparacion con modelos de proposito general de tamano similar no resulta informativa: este checkpoint es una ablacion de investigacion sin evaluacion downstream ni post-entrenamiento, por lo que no es equiparable a un modelo instructivo de mil millones de parametros. La referencia valida es el resto de la familia Mini-K3-1H v2, entrenada con la misma inicializacion y el mismo calendario de datos.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento puro: no sigue instrucciones, no es un asistente y no debe desplegarse en produccion orientada a usuario.
- No ha sido evaluado en tareas downstream; no existen datos de MMLU, HumanEval, GSM8K ni similares.
- Riesgo alto de alucinacion, repeticion y salidas inexactas, sesgadas o inseguras, tal como advierte el propio autor.
- La licencia no esta disponible, lo que impide determinar si se permite uso comercial; debe tratarse como no apto para produccion hasta aclararlo.
- Los idiomas soportados no estan documentados y la composicion del corpus no se detalla; las fuentes de datos conservan sus propias licencias y no se redistribuyen en el repositorio.
- El estado del optimizador no se publica deliberadamente, por lo que no es posible reanudar el entrenamiento desde este checkpoint.
- Las conclusiones sobre ranking de arquitecturas a esta escala y con 8K de longitud de entrenamiento requieren confirmacion antes de extrapolarse a Kimi-K3 completo.
- El contexto esta limitado a 8.192 tokens; no se documenta extension por RoPE ni tecnicas de extrapolacion.
- El repositorio pesa 16,7 GB y requiere cargar codigo propio (`trust_remote_code`), lo que implica revisar y confiar en `modeling_mini_k3.py` antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-kda-kernel-8-v2_D
- Repositorio del experimento y diagnosticos planificados: no disponible (la model card menciona un "experiment repository" sin enlace)
- Manifiestos JSON de entrenamiento: incluidos en el repositorio de Hugging Face
- Documentacion del paquete standalone: `ARCHITECTURE_PACKAGE_README.md`, `ARCHITECTURE.md` y `VARIANT.md` (este ultimo cuando este presente) en el repositorio
- Scripts de uso local: `initialize_model.py` y `smoke_test.py` en el repositorio
- Paper, blog o demo: no disponible
