# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Facet

## Resumen

Selenite-Qwen4-35B-A3B-Facet es una compresión multimodal y multimodal-to-text del checkpoint Qwen/Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4, publicado por Tsotchke Corporation el 15 de diciembre de 2026 y actualizado el 30 de diciembre del mismo año. El modelo mantiene pipeline image-text-to-text y está orientado a generación de texto, conversación, código, razonamiento y uso agéntico, con soporte multimodal de visión.

Su propuesta principal es una cuantización "certificada sin pérdida" mediante GeoRefine BW16-Pack6, FWHT-64, GSR-64 y escapes CSR sin pérdida, complementada con un almacén PLE de n-gramas en 8 bits que se mantiene fuera de la GPU mediante mmap. El autor declara una reducción de VRAM en GPU de 32,09 GiB frente a los 104,34 GiB de BF16 completo, con una divergencia KL de 0,0163 nats y un 95,73 % de coincidencia top-1. Es relevante porque permite ejecutar un modelo MoE de 35B parámetros totales y multimodal en una única GPU de 48 GB o en un Mac de 64 GB, sin bifurcar el motor de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (image-text-to-text) |
| Parametros totales | 35B, segun la nomenclatura del modelo base; recuento no verificado por el autor de la ficha |
| Parametros activos | 3B, segun la nomenclatura "A3B"; no verificado |
| Longitud de contexto | No disponible en la informacion proporcionada; el autor menciona hasta 1M con GLC-KV en una GPU de 48 GB |
| Tipos de cuantizacion | BW16-Pack6 certificada como sin perdida; PLE en 8 bits fuera de GPU mediante mmap; opciones LM_HEAD_QUANT=q8 o q4 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors/transformers y `.glcu`; tamano del repositorio 107,1 GB |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint base Qwen/Qwen4-35B-A3B y conserva su arquitectura MoE multimodal. La cuantizacion aplicada por Tsotchke Corporation no modifica el entrenamiento del modelo base, sino que transforma sus pesos mediante BW16-Pack6, una representacion empaquetada de 6 bits con transformadas FWHT-64 y GSR-64 y mecanismos de escape sin pérdida. El autor declara que los kernels nativos de CUDA y Metal decodifican los pesos durante la multiplicación matriz-vector sin materializar matrices BF16 densas en memoria de GPU, lo que reduce la VRAM activa sin una pérdida de comportamiento medible segun su certificacion (KL de 0,0163 nats y 95,73 % de coincidencia top-1).

Además, el modelo incorpora un almacén PLE de n-gramas de 20,80 GB que permanece fuera de la GPU mediante mmap del sistema operativo, con un requisito aproximado de 21 GB de RAM del host. El autor menciona soporte de MTP (multi-token prediction) y GLC-KV. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y conocimiento del mundo, con resultados declarados en ARC-Challenge y MMLU.
- Resolución de problemas matemáticos, con GSM8K declarado al 98,44 %.
- Generación de código y ejecución de pruebas unitarias, con HumanEval declarado al 90 %.
- Comprensión de imagen y texto, ya que el pipeline declarado es image-text-to-text.
- Uso agéntico y razonamiento multi-paso, indicado mediante las etiquetas agentic y reasoning.
- Soporte multilingüe con ingles, chino y otras lenguas.
- Compatibilidad con tool calling y function calling como capacidad habitual de la familia Qwen4, aunque no se detalla de forma explícita en la información proporcionada.
- Modo de razonamiento extendido: no disponible; no se menciona etiquetas think en la información proporcionada.
- Decodificación acelerada mediante MTP, segun las etiquetas del modelo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio y, segun el autor, hasta 1M de contexto con GLC-KV sobre una GPU de 48 GB, lo que permite arrastrar historiales largos de cliente.
- Generación de código en producción: con HumanEval declarado al 90 % pass@1 y soporte de tool calling, se puede integrar en pipelines de revisión y generación de parches, o en asistentes de IDE con ejecución de herramientas.
- Razonamiento matemático y financiero: el resultado declarado de 98,44 % en GSM8K lo hace adecuado para cálculo guiado, verificación de cuentas y problemas de varios pasos en entornos con temperatura baja.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto para extraer información estructurada en flujos de digitalización.
- Agentes autónomos de múltiples pasos: las etiquetas agentic y reasoning, junto con MTP y tool calling, permiten construir agentes que planifiquen, llamen a herramientas y verifiquen resultados dentro de un mismo contexto.
- Despliegue en estaciones de trabajo con una sola GPU de 48 GB: el modelo cabe en hardware de gama profesional como RTX PRO 6000 Blackwell, lo que facilita prototipos locales de IA multimodal sin clúster.
- Ejecución en Apple Silicon: el autor declara compatibilidad con MLX y Apple Silicon, con un Mac de 64 GB o superior, útil para desarrollo local y pruebas sin GPU dedicada.
- Servicio multiusuario con vLLM o SGLang: la cuantización se integra en vLLM estándar mediante georefine-runtime, lo que permite desplegar el modelo como endpoint compatible con la API de OpenAI.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index. No están verificados de forma independiente y las muestras son pequeñas en varios casos.

| Benchmark | Metrica | Resultado | Tamano de muestra | Verificado |
|---|---|---|---|---|
| AI2 ARC-Challenge (test) | Accuracy | 95,5 | N=200 | No |
| MMLU (test, estratificado) | Accuracy | 75,5 | N=200 | No |
| GSM8K (test, greedy 1024 tokens) | Exact Match | 98,44 | N=64 | No |
| HumanEval (test, ejecución en vivo) | pass@1 | 90,0 | N=40 | No |

No se han publicado en la información disponible resultados de benchmarks comparativos con modelos similares más allá de estos cuatro.

## Requisitos de hardware

- VRAM en GPU para pesos: 32,09 GiB medidos en vivo (34,46 GB asignados; 32,878 GiB en nvidia-smi incluyendo el contexto CUDA) en NVIDIA RTX PRO 6000 Blackwell.
- VRAM para PLE: 0,0 GiB en GPU; el almacén PLE de 20,80 GB se carga mediante mmap desde la RAM del host, que requiere aproximadamente 21 GB.
- GPU recomendada: una única GPU de 48 GB, que deja unos 15,9 GiB para KV y permite hasta 1M de contexto con GLC-KV según el autor.
- Apple Silicon: Mac con 64 GB de memoria o superior, con kernels Metal declarados entre 1,82 y 2,21 veces más rápidos que la referencia.
- CPU: soporte incluido mediante kernels C17, sin cifras de rendimiento disponibles.
- AMD ROCm/HIP: kernels incluidos en glc-uni-runtime, pero no verificados en hardware según el autor.
- No cabe en GPUs de consumo de 24 GB o 16 GB sin mecanismos adicionales no documentados.
- Opciones de despliegue: vLLM con georefine-runtime >= 3.9.0 y la bandera `--quantization georefine_facet_bw16`; también se mencionan SGLang y MLX.
- Latencia y throughput: no disponibles como cifras absolutas; el autor declara que los kernels BW16-Pack6 son 1,30-1,40 veces más rápidos que cuBLAS en CUDA y 1,82-2,21 veces en Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Facet | 35B totales, 3B activos (nominal) | Hasta 1M con GLC-KV segun autor | Apache 2.0 | Hugging Face, transformers, vLLM | Cuantizacion sin perdida certificada, VRAM 32,09 GiB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos (nominal) | No disponible | Apache 2.0 | Hugging Face | Requiere 104,34 GiB en BF16 completo segun el autor |
| Qwen3-30B-A3B | 30B totales, 3B activos | No disponible | Apache 2.0 | Hugging Face | Alternativa MoE de la generacion anterior |
| Mixtral 8x7B | 46,7B totales, 12,9B activos | 32k | Apache 2.0 | Hugging Face | No multimodal; mayor VRAM sin cuantizacion agresiva |

La comparativa con Qwen3-30B-A3B y Mixtral 8x7B es orientativa: no se han publicado en la información disponible resultados de benchmark directos entre estos modelos y Selenite Facet. El modelo base Qwen4-35B-A3B es el único punto de comparación directo del que se conocen datos de VRAM.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de Qwen4, hereda los sesgos del modelo base.
- Alucinación: el modelo tiene un MMLU declarado de 75,5 en una muestra de solo 200 preguntas, lo que indica que el conocimiento del mundo puede ser limitado en dominios especializados.
- Tamaños de muestra pequeños: ARC-Challenge (N=200), MMLU (N=200), GSM8K (N=64) y HumanEval (N=40) no permiten conclusiones robustas; los resultados están marcados como no verificados.
- Contexto largo: la afirmación de 1M de contexto con GLC-KV depende de una GPU de 48 GB y no está verificada en la información proporcionada.
- Dependencia de runtime: el modelo requiere georefine-runtime >= 3.9.0 para los kernels BW16-Pack6; sin ese runtime no es utilizable en vLLM estándar.
- Requisito de RAM del host: el PLE fuera de GPU exige unos 21 GB de RAM del host; máquinas con menos RAM no podrán cargar el modelo completo.
- Compatibilidad AMD: los kernels ROCm/HIP no están verificados en hardware por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4 debe cumplir su propia licencia Apache 2.0, que es compatible.
- Estado del repositorio: 146 descargas y 0 likes en el momento de la consulta; es un modelo reciente y con poca validación comunitaria.
- Certificación de "sin pérdida": la afirmación de KL de 0,0163 nats y 95,73 % de coincidencia top-1 procede del autor y no ha sido reproducida de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Facet
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de Tsotchke Corporation: https://tsotchke.org
- Repositorio de georefine-runtime: no disponible
- Paper o blog técnico: no disponible
- Demo: no disponible
