# thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T1

## Resumen

ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T1 es una cuantizacion calibrada del modelo multimodal bottlecapai/ThinkingCap-Qwen4-35B-A3B, una variante de "razonamiento corto" de la familia Qwen4-35B-A3B. La publica el usuario thelogicalgate y esta pensada especificamente para ejecutarse en Macs con Apple Silicon mediante MLX-Serve, la libreria de inferencia nativa de MLX. No es un modelo nuevo: es un empaquetado de pesos comprimidos que busca reducir el espacio en disco y la RAM activa manteniendo la fidelidad respecto al modelo base en BF16/8-bit.

El modelo base es un transformer de tipo MoE (mixture of experts) con vision integrada, pensado para tareas image-text-to-text y con cabecera MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion WSQ-Cal-T1 comprime los 120 bancos de expertos enrutados a 2,65 bits mientras mantiene en 8-bit g64 el tronco denso (atencion, GDN, expertos compartidos, lm_head y cabecera MTP), y en BF16 el encoder de vision, embeddings, routers y normas. El resultado es un tronco efectivo de 3,59 bpw.

La relevancia actual es doble: por un lado, demuestra que es posible llevar un MoE multimodal de ~35B parametros totales (con ~3B activos) a un Mac de gama alta con un coste de RAM activa de aproximadamente 17,4-18,7 GiB a 64K de contexto; por otro, introduce un plugin nativo cerrado (`wsq.dylib`) que anade un vector de riesgo de cadena de suministro que conviene evaluar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (Qwen4-MoE), cabecera MTP nativa |
| Parametros totales | ~35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 64K (referencia de RAM activa); maximo nativo no disponible |
| Tipos de cuantizacion | WSQ-Cal-T1: MoE enrutado a 2,65 bits; tronco denso 8-bit g64; vision BF16; tabla n-gram 4-bit g32; tronco efectivo 3,59 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), requiere plugin `wsq.dylib` para decodificar los bancos MoE |
| Tamano del repo | 29,5 GB (15,8 GB tronco LM + 0,89 GB vision BF16 + 12,8 GB tabla n-gram 4-bit) |
| Libreria | mlx / mlx-serve |
| Pipeline | image-text-to-text |
| Hardware objetivo | Apple Silicon (M1-M5) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con atencion densa, capas GDN (gated delta network, segun la nomenclatura de la model card) y expertos compartidos. Incluye un encoder de vision Qwen3-VL ViT en BF16 completo y una cabecera MTP nativa para decodificacion especulativa exacta dentro de MLX-Serve. La variante ThinkingCap del autor bottlecapai se describe como "shorter-thinking", es decir, una version con razonamiento mas conciso que la variante estandar.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card: no se detalla el numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en la cuantizacion: WSQ-Cal aplica calibracion de activaciones especifica del modelo (no generica) sobre los bancos de expertos, manteniendo capas sensibles en alta precision. El autor reporta una KL media de 0,11756 en 9.216 tokens retenidos (Prose, Code, STEM) frente a la referencia 8-bit, con PPL de 9,171 en prosa, 2,172 en codigo y 3,358 en STEM.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) en su variante "shorter-thinking".
- Generacion de codigo: verificado end-to-end con generacion de codigo Python a 163,2 tok/s en MLX-Serve.
- Matematicas y tareas STEM: la model card reporta evaluacion especifica en STEM con PPL de 3,358.
- Vision multimodal: OCR de imagenes y tareas image-text-to-text con el encoder Qwen3-VL ViT en BF16.
- Recuperacion en contexto largo: verificacion de "needle retrieval" a contexto largo.
- Salida JSON estricta: verificado con cero errores en la prueba del autor.
- Decodificacion especulativa nativa via cabecera MTP incluida.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo genera codigo Python a 163,2 tok/s verificado en MLX-Serve, lo que permite usarlo como copiloto en el propio portatil sin enviar codigo a la nube. Adecuado para equipos con requisitos de privacidad.
- Procesamiento de documentos con OCR: gracias al encoder de vision BF16, puede extraer texto de imagenes y digitalizar facturas, formularios o capturas. Util en flujos de digitalizacion donde no se quiere depender de APIs externas.
- Extraccion estructurada de datos: la verificacion con salida JSON estricta lo hace apto para pipelines que necesitan respuestas parseables (por ejemplo, convertir correos en registros JSON para un CRM).
- RAG sobre documentacion larga: con 64K de contexto y recuperacion de aguja verificada, puede responder preguntas sobre manuales extensos o bases de conocimiento internas cargadas en contexto.
- Prototipado de agentes multimodales: al combinar vision, razonamiento y salida estructurada, sirve para construir prototipos de agentes que interpretan capturas de pantalla y devuelven acciones en JSON.
- Analisis de codigo y revision en local: con PPL de 2,172 en codigo, es adecuado para tareas de resumen de repositorios, generacion de tests o explicacion de fragmentos sin salir del equipo.
- Experimentacion en investigacion sobre cuantizacion extrema: el empaquetado en tres niveles (T0, T1, T2) con KL medido lo convierte en un banco de pruebas para estudiar el impacto de la compresion de MoE en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas internas de fidelidad de cuantizacion y una medida de throughput:

| Metrica | Valor |
|---|---|
| KL media (40 capas retenidas, vs 8-bit) | 0,11756 |
| Perplejidad en prosa | 9,171 (KL 0,2160) |
| Perplejidad en codigo | 2,172 (KL 0,0255) |
| Perplejidad en STEM | 3,358 (KL 0,1113) |
| Throughput generacion de codigo Python | 163,2 tok/s (MLX-Serve v26.12.4 + wsq.dylib v1.0.3) |
| Tokens de evaluacion | 9.216 (Prose / Code / STEM) |

## Requisitos de hardware

- RAM activa estimada: ~17,4-18,7 GiB para el tronco LM a 64K de contexto, mas 0,83 GiB adicionales si se activa el encoder de vision.
- La tabla n-gram de 12,8 GB (11,9 GiB) se mapea en CPU por defecto y no consume VRAM de GPU salvo que se active `--ple-gpu`.
- Espacio en disco: 29,5 GB para el repo completo.
- Hardware objetivo: Apple Silicon M1-M5. No esta pensado para GPUs NVIDIA ni CUDA.
- No cabe en Macs con 16 GB de RAM unificada de forma comoda con contexto largo; se recomienda 32 GB o mas para uso con vision y contexto extendido.
- Opciones de despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin `wsq.dylib` v1.0.3 instalado. Sin el plugin, MLX-Serve no puede decodificar los bancos MoE.
- El plugin es un binario nativo cerrado precompilado; el autor publica hashes SHA-256 para verificacion.
- Throughput medido: 163,2 tok/s en generacion de codigo Python. Latencia de prefill no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T1 (este) | ~35B totales / ~3B activos | 64K (referencia) | 2,65-bit MoE + 8-bit denso (3,59 bpw) | Apache-2.0 | Hugging Face, requiere plugin MLX-Serve |
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T2 | ~35B totales / ~3B activos | 64K (referencia) | 3,15-bit MoE (4,05 bpw) | Apache-2.0 | Hugging Face, requiere plugin MLX-Serve |
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T0 | ~35B totales / ~3B activos | 64K (referencia) | 2,15-bit MoE (3,13 bpw) | Apache-2.0 | Hugging Face, requiere plugin MLX-Serve |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | no disponible | BF16 + 8-bit MTP | Apache-2.0 | Hugging Face |

Las tres variantes WSQ-Cal del mismo autor permiten elegir el compromiso entre RAM y fidelidad: T2 ofrece KL 0,076 con ~19,5 GiB, T1 ofrece KL 0,118 con ~17,4-18,7 GiB, y T0 ofrece KL 0,199 con ~15,4-15,5 GiB. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El plugin `wsq.dylib` es un binario nativo cerrado precompilado, no construido desde fuente. El propio autor advierte "install at your own risk". Antes de usarlo conviene verificar el SHA-256 publicado y revisar enlaces dinamicos y simbolos importados.
- Dependencia de version: el plugin debe coincidir con la version de MLX-Serve (v26.12.4 o v26.12.2). Una version incorrecta impide decodificar los bancos MoE.
- Solo funciona en Apple Silicon. No hay soporte para CUDA, ROCm ni GPUs de escritorio convencionales.
- La cuantizacion a 2,65 bits en los expertos enrutados degrada la calidad respecto al modelo base; la KL de 0,118 es aceptable pero no nula, y la perplejidad en prosa (9,171) es notablemente peor que en codigo (2,172).
- El modelo base es una variante "shorter-thinking", lo que puede limitar el rendimiento en tareas que requieren cadenas de razonamiento largas.
- No se han publicado evaluaciones estandar de benchmarks ni datos sobre sesgos, alucinacion o rendimiento multilingue. No hay informacion sobre idiomas soportados.
- El recuento de parametros (~35B totales, ~3B activos) procede del nombre del modelo y no esta verificado por el autor.
- La licencia Apache-2.0 del modelo no cubre necesariamente el plugin binario, que es de codigo cerrado y tiene sus propias condiciones.
- Uso en produccion: la combinacion de binario cerrado, versiones acopladas y ausencia de benchmarks estandar desaconseja su adopcion en entornos regulados sin auditoria previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T1
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante T2: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T2
- Variante T0: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T0
- Variante sin calibracion (WSQ-T1): https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T1
- Repositorio del plugin MLX-Serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v1.0.3 para MLX-Serve 26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v1.0.3 para MLX-Serve 26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guia de instalacion para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve (proyecto original): https://github.com/ddalcu/mlx-serve
- Analisis VirusTotal de la version previa v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
