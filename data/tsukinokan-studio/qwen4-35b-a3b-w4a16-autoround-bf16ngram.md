# TSUKINOKAN-STUDIO/Qwen4-35B-A3B-W4A16-AutoRound-BF16NGram

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound-BF16NGram es una cuantizacion de 4 bits del modelo base Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta version la publica el usuario TSUKINOKAN-STUDIO con el objetivo explicito de reducir el consumo de VRAM hasta el punto de poder servir una ventana de contexto de 1.048.576 tokens (1M) sobre tres GPU de 16 GB (por ejemplo, 3x V100) mas 96 GB de RAM del sistema. La tecnica empleada es AutoRound con esquema W4A16: pesos en 4 bits, activaciones en 16 bits, con grupos de cuantizacion finos y algunas capas preservadas en mayor precision.

El modelo base es un MoE de 35B parametros nominales con 3B activos por token, aunque el checkpoint safetensors de esta version reporta 22.264.911.728 parametros totales (el recuento difiere del nombre comercial, probablemente por el pruning de las torres visual y MTP). La relevancia de esta ficha esta en que documenta un caso de optimizacion extrema de memoria: cuantizacion de expertos, alineacion de atencion con grupos ultra-finos, preservacion de la tabla de embeddings N-gram en BF16 con offload a CPU y eliminacion de componentes multimodales para ahorrar VRAM.

Conviene subrayar que el autor advierte de que se trata de una version "Lite" sin evaluacion completa de precision ni de throughput, por lo que los datos de rendimiento y calidad deben tratarse como no verificados. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion Gated DeltaNet e hibridacion de atencion completa |
| Parametros totales | 22.264.911.728 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M), segun configuracion de SGLang del autor |
| Tipos de cuantizacion | W4A16 (AutoRound, formato auto_round:auto_gptq); expertos MoE group_size=128 sim=True; shared expert y proyecciones PLE group_size=64 sim=False; k_proj/v_proj de atencion completa group_size=32 sim=False; tabla de embeddings N-gram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (auto_round:auto_gptq) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 3B parametros activos por token. La model card de esta cuantizacion menciona componentes propios de la familia Qwen4: atencion Gated DeltaNet (con proyecciones `in_proj_a`/`in_proj_b`), capas de atencion completa con `k_proj`/`v_proj`, un shared expert, proyecciones PLE y una tabla de embeddings N-gram que se mantiene en BF16 (aproximadamente 40,9 GB) y puede descargarse a CPU. Tambien existian originalmente modulos visuales (`visual.*`) y de prediccion multi-token (`mtp.*`), que en esta version han sido eliminados (pruned) para ahorrar VRAM, dejando un modelo puramente de texto.

El proceso de cuantizacion es AutoRound con W4A16, `iters=50`, `seqlen=4096` y `nsamples=128`, calibrado con UltraChat y OpenCodeInstruct. Los expertos MoE usan grupo de 128 y simetria; el shared expert y las proyecciones PLE usan grupo de 64 asimetrico; las proyecciones de clave y valor de la atencion completa se cuantizan con grupo ultra-fino de 32 y calibracion de 4096 tokens ("KV-Aware Attention Alignment"). Se preservan en FP16/BF16 el `lm_head`, las proyecciones `in_proj_a`/`in_proj_b` de Gated DeltaNet y la compuerta `mlp.gate`. No se documentan en la informacion disponible los detalles de preentrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en modo texto puro (los modulos visuales han sido eliminados en esta cuantizacion).
- Procesamiento de contexto ultra-largo: hasta 1.048.576 tokens, lo que habilita tareas sobre corpus completos o conversaciones de muy larga duracion.
- Razonamiento multi-paso y agentes: el modelo base es de tipo MoE con 3B activos, adecuado para cadenas de razonamiento, aunque no hay evaluacion publicada de esta version cuantizada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta version.
- Modo thinking (etiquetas think): no confirmado en la informacion proporcionada.
- Vision y audio: no soportados en esta version (componentes visuales eliminados).
- Inferencia eficiente en memoria: pensado para desplegarse en 3x16 GB de VRAM mas 96 GB de RAM con SGLang.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto se puede cargar un arbol de codigo extenso y hacer preguntas transversales sobre arquitectura, dependencias o deuda tecnica, aprovechando la ventana completa sin trocear el codigo.
- Revision de documentacion legal o contractual: ingestión de contratos, normativas o expedientes de cientos de miles de tokens para extraer clausulas, comparar versiones y responder preguntas con referencia al texto completo.
- Asistentes conversacionales de larga duracion: mantener el historial de un usuario durante dias o semanas sin resumir, gracias a la ventana de 1M tokens y al offload de la tabla N-gram a CPU.
- Analisis de logs y trazas de produccion: cargar volcados masivos de logs de un incidente y pedir al modelo que correlacione eventos, detecte patrones y proponga causas raiz.
- Investigacion sobre corpus cientifico: procesar decenas de papers o articulos en una sola pasada para sintetizar hallazgos, comparar metodologias y generar revisiones bibliograficas.
- Despliegue en infraestructura legacy: servir un modelo de 35B nominales en 3x V100 de 16 GB (sin tensor parallelism nativo de nueva generacion, usando pipeline parallelism) permite reutilizar hardware antiguo en lugar de adquirir A100/H100.
- Generacion de codigo en pipelines internos: el modelo base esta orientado a codigo (calibrado con OpenCodeInstruct) y puede integrarse en herramientas de autocompletado o refactorizacion, siempre que se valide la calidad de la version cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la version "Lite" no ha completado la evaluacion completa de precision ni de throughput, y recomienda realizar pruebas propias antes de usarla.

## Requisitos de hardware

- VRAM estimada para inferencia: el caso de referencia del autor es 3 GPU de 16 GB (48 GB totales) mas 96 GB de RAM del sistema para servir 1M de contexto. La tabla de embeddings N-gram en BF16 (~40,9 GB) puede descargarse a CPU, por lo que la VRAM efectiva se reduce.
- GPU recomendadas: V100 de 16 GB (objetivo declarado), y por extension cualquier GPU con al menos 16 GB por dispositivo. No se documenta compatibilidad con A100/H100, aunque deberia funcionar con mayor holgura.
- Cabe en GPU de consumo: previsiblemente si, repartiendo el modelo entre varias GPU de 16 GB o superiores (por ejemplo, 2x RTX 4090 de 24 GB o 3x RTX 4080 de 16 GB), aunque no hay confirmacion del autor.
- Opciones de despliegue: SGLang es el runtime documentado (`--quantization auto_round`, `--pp-size 3`, `--context-length 1048576`, `--engram-config '{"placement":"cpu"}'`). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este formato `auto_round:auto_gptq`.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-AutoRound-BF16NGram (esta ficha) | 22,3B (safetensors) | 3B | 1M | Apache 2.0 | Cuantizacion W4A16, texto puro, optimizada para 3x16 GB |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B nominales | 3B | no disponible | Apache 2.0 | Pesos completos en BF16, incluye vision y MTP |
| Otras cuantizaciones del mismo base (no listadas) | no disponible | 3B | no disponible | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Precision no verificada: el autor advierte que no se ha completado la evaluacion de precision; la cuantizacion W4A16 puede degradar el razonamiento y la generacion de codigo respecto al modelo base.
- Sin benchmarks publicados: no hay numeros de MMLU, HumanEval, GSM8K ni throughput, lo que impide validar su calidad frente a alternativas.
- Capacidades multimodales eliminadas: los modulos `visual.*` y `mtp.*` han sido pruned, por lo que no procesa imagenes ni soporta prediccion multi-token.
- Idioma: no se declaran idiomas soportados; no hay garantia de calidad en castellano.
- Riesgo de alucinacion: inherente a los modelos generativos y potencialmente amplificado por la cuantizacion agresiva en algunas capas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, ya que esta version hereda sus terminos.
- Dependencia de SGLang y de configuracion especifica: el despliegue documentado requiere flags concretos (`--engram-config`, `--pp-size 3`, `NCCL_P2P_DISABLE=1`); no se garantiza funcionamiento en otros runtimes.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Hardware legacy: el objetivo son V100, que no soportan BF16 de forma nativa; el autor fuerza `--dtype float16`, lo que puede introducir diferencias numericas.

## Enlaces

- Hugging Face: https://huggingface.co/TSUKINOKAN-STUDIO/Qwen4-35B-A3B-W4A16-AutoRound-BF16NGram
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- AutoRound (metodo de cuantizacion): no disponible en la informacion proporcionada
- SGLang (runtime de despliegue): no disponible en la informacion proporcionada
