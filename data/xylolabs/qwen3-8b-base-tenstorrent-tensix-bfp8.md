# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 es una cuantización del modelo base Qwen3-8B-Base de Alibaba Qwen, publicada por Xylolabs y optimizada específicamente para NPUs Tensix de Tenstorrent. No se trata de un modelo nuevo: es el mismo checkpoint de Qwen3-8B-Base (transformer denso de 8 mil millones de parámetros, contexto nativo de 32 768 tokens y preentrenado sobre 36 billones de tokens en 119 idiomas) cuyos pesos de atención y MLP han sido convertidos a formato block-floating-point bfloat8_b, almacenados como tiles Tensix y empaquetados para su carga directa en hardware Blackhole mediante la herramienta tensix-runner.

La relevancia de esta ficha es doble. Por un lado, documenta una vía poco habitual de despliegue: inferencia de un LLM de 8B en silicio no-GPU (NPU Tensix) con un consumo medido de 67,3 W durante decodificación, lo que abre la puerta a escenarios de borde o centros de datos con restricciones energéticas. Por otro, cuantifica con rigor la pérdida de calidad introducida por la cuantización: el autor reporta una divergencia KL media de 0,00161 frente a BF16 sobre 8 184 posiciones de texto inglés y coreano, un valor muy bajo que sugiere que el formato bfloat8_b preserva prácticamente el comportamiento del modelo original.

El repositorio incluye dos variantes (BFP8 y BFP4) en carpetas separadas, ambas con licencia Apache 2.0 heredada del modelo base. La variante BFP8 ocupa 9,877 GB empaquetada y la BFP4 6,404 GB. El modelo es de tipo base, es decir, sin ajuste por instrucciones ni modo de razonamiento: está pensado como punto de partida para fine-tuning o para tareas de continuación de texto, no como asistente conversacional listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con qk layernorm y preentrenamiento en tres etapas |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B-Base; recuento no verificado en esta ficha) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (extensión de entrenamiento de la etapa 3 del modelo base) |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4) en atención y MLP; resto en bf16; block-floating-point con tiles Tensix |
| Idiomas soportados | 119 idiomas segun el modelo base; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`); convertible a checkpoint bf16 para Transformers |
| Tamano del repo | 13,8 GB |
| Tamano empaquetado BFP8 | 9,877 GB |
| Tamano empaquetado BFP4 | 6,404 GB |
| Hardware objetivo | NPU Tenstorrent Tensix (Blackhole, TT-QuietBox 2) |
| Software requerido | tensix-runner e4361257 o posterior; TT-NN 0.83.0; KMD 2.12.0; firmware 19.15.0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B-Base: un transformer denso decoder-only con mejoras introducidas en la generación Qwen3, entre ellas qk layernorm en todas las capas y un pipeline de preentrenamiento en tres etapas. La etapa 1 se centra en modelado de lenguaje general y adquisición de conocimiento; la etapa 2 refuerza razonamiento STEM, código y lógica; la etapa 3 extiende la longitud de secuencia hasta 32 000 tokens para mejorar la comprensión de contexto largo. El corpus total asciende a 36 billones de tokens en 119 idiomas, con mezcla de datos de código, STEM, razonamiento, libros, multilingüe y sintético. Los hiperparámetros se ajustaron mediante estudios de scaling law sobre las tres etapas.

Sobre esa base, Xylolabs aplica una cuantización post-entrenamiento de tipo block-floating-point (BFP) con GPTQ, en la que atención y MLP se almacenan en bfloat8_b o bfloat4_b mientras el resto de tensores permanece en bf16. Los pesos resultantes se serializan como bytes de tile Tensix, un formato propietario del stack TT-NN que permite carga directa en la NPU sin conversión en tiempo de ejecución. La equivalencia numérica está verificada: 32 tokens greedy en dispositivo coinciden con transformers sobre los mismos pesos, y las capas 0, 18 y 35 presentan un PCC de al menos 0,99999 frente a la referencia. La carpeta empaquetada reproduce los valores de la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generación de texto y continuación de texto en 119 idiomas, con especial énfasis en inglés, chino y coreano según la composición del corpus del modelo base.
- Razonamiento STEM y matemáticas, reforzado en la etapa 2 del preentrenamiento de Qwen3.
- Generación de código y comprensión de lenguajes de programación, incluido en la mezcla de datos de preentrenamiento.
- Comprensión de contexto largo hasta 32 768 tokens, útil para documentos extensos y conversaciones multi-turno.
- Capacidad de servir como base para fine-tuning supervisado o RLHF/DPO, al ser un checkpoint base sin alineamiento.
- No incluye modo de razonamiento explícito, tool calling nativo ni capacidades de visión o audio: esas funciones pertenecen a las variantes instruct de Qwen3, no a este checkpoint base.
- Inferencia en NPU Tensix con decodificación trazada y sin decodificación especulativa (MTP) en las mediciones publicadas.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: el modelo está empaquetado para cargarse directamente en una NPU Tensix mediante tensix-runner, lo que permite ejecutar un LLM de 8B con 67,3 W de consumo en decodificación, adecuado para entornos con presupuesto energético ajustado.
- Fine-tuning de dominio sobre la versión bf16: descomprimiendo la carpeta con `tensix_bfp.packed` se obtiene un checkpoint compatible con Transformers, que puede ajustarse con SFT o DPO para tareas específicas (legal, médico, atención al cliente) y luego recuantizarse para la NPU.
- Generación de código en pipelines internos: al ser un modelo base, se integra como motor de autocompletado o continuación en editores y sistemas de CI, siempre que se valide la calidad frente a la variante instruct.
- Procesamiento de documentos largos: sus 32 768 tokens de contexto permiten resumir contratos, informes técnicos o artículos científicos en una sola pasada, con la ventaja del bajo consumo en NPU.
- Investigación en cuantización: el repositorio publica métricas KL por formato (0,00161 para BFP8 y 0,04163 para BFP4), lo que lo convierte en un banco de pruebas para estudiar el impacto de block-floating-point en modelos de 8B.
- Evaluación de hardware alternativo: sirve para comparar latencia y throughput de NPUs Tensix frente a GPUs en tareas de prefill y decode, con cifras publicadas de 4 553 tok/s en prefill pp512 y 27,6 tok/s en decode tg128.
- Servicio de traducción o generación multilingüe en el borde: gracias a la cobertura de 119 idiomas del modelo base y al bajo consumo, puede desplegarse en dispositivos o servidores de borde con NPU Tensix.

## Benchmarks y rendimiento

Rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones):

| Metrica | BFP8 |
|---|---|
| Prefill pp512 (tok/s) | 4 553 |
| Primer token con prompt de 512 tokens (ms) | 112,5 |
| Decode tg128 (tok/s) | 27,6 |
| Decode a profundidad 4096 (tok/s) | 26,5 |
| Potencia en decodificación (W) | 67,3 |

Calidad de cuantización (divergencia KL media frente a BF16 sobre 8 184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP8 | 9,877 | 0,00161 |
| BFP4 | 6,404 | 0,04163 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Tenstorrent Tensix (Blackhole), en placa TT-QuietBox 2 o equivalente; el modelo no está pensado para ejecutarse en GPU convencional sin descomprimir a bf16.
- VRAM estimada: no aplica en el formato empaquetado, que reside en memoria de la NPU; el tamaño de la carpeta BFP8 es 9,877 GB y el de BFP4 6,404 GB.
- GPU recomendadas: no disponibles para el formato empaquetado; tras descomprimir a bf16, el checkpoint resultante requiere del orden de 16 GB en precisión bf16, por lo que cabría en una RTX 4090 (24 GB) o A100/H100, aunque esa ruta no está validada por el autor.
- Cabe en GPU de consumo: solo tras descomprimir a bf16 o cuantizar de nuevo a GGUF/AWQ con herramientas ajenas al repositorio; el autor no publica esos formatos.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) sobre TT-NN 0.83.0; para Transformers, descompresión previa con `tensix_bfp.packed` de tensix-bfp-gptq.
- Latencia y throughput: 112,5 ms hasta el primer token con prompt de 512 tokens y 27,6 tok/s en decodificación a batch 1 en Blackhole; el consumo medido es de 67,3 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 (este) | 8B | 32 768 | Apache 2.0 | NPU Tensix Blackhole | Cuantizado BFP8, 9,877 GB, KL 0,00161 |
| Qwen3-8B-Base (original) | 8B | 32 768 | Apache 2.0 | GPU/CPU | Pesos bf16, referencia de calidad |
| Qwen3-8B-Base-Tenstorrent-Tensix-BFP4 (mismo autor) | 8B | 32 768 | Apache 2.0 | NPU Tensix Blackhole | Cuantizado BFP4, 6,404 GB, KL 0,04163 |
| Qwen3-8B (instruct) | 8B | 32 768 | Apache 2.0 | GPU/CPU | Variante alineada con modo de razonamiento y tool calling; no disponible en formato Tensix |

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no está alineado con instrucciones ni dispone de modo de razonamiento, tool calling o formato conversacional; su uso directo en chat produce resultados pobres.
- La cuantización BFP8 introduce una divergencia KL media de 0,00161 frente a BF16; la BFP4 sube a 0,04163, con degradación perceptible en tareas sensibles.
- El formato empaquetado solo es cargable con tensix-runner y TT-NN; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin descompresión previa.
- Requiere hardware Tenstorrent Blackhole; no se ha validado en otras generaciones de NPU Tensix ni en GPU.
- La evaluación de calidad se limita a inglés y coreano sobre WikiText-2 y Wikipedia; no hay validación publicada en otros idiomas ni en tareas de razonamiento o código.
- Riesgo de alucinación inherente a un modelo base de 8B sin alineamiento; no debe usarse en producción sin evaluación y salvaguardas.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del corpus de 36 billones de tokens de Qwen3.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base y de las dependencias de software (TT-NN, tensix-runner) que puedan tener licencias propias.
- El autor advierte de que el recuento de parámetros no está verificado y de que no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
