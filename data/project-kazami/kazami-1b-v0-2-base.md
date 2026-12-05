# PROJECT-KAZAMI/KAZAMI-1B-v0.2-base

## Resumen

KAZAMI-1B-v0.2-base es un modelo de lenguaje base de aproximadamente 1.000 millones de parametros desarrollado por Project KAZAMI, orientado exclusivamente al idioma japones. Se trata de un modelo entrenado desde cero (from-scratch) que combina dos innovaciones arquitectonicas: un Transformer con bucles tipo sandwich (Sandwich Looped Transformer) con computacion latente recurrente en profundidad, y una tabla de n-gramas de memoria condicional estilo Engram de 800 millones de parametros dispersos. El modelo es la version Stage 1-C de la familia KAZAMI-1B-Preview y se inicializa a partir de KAZAMI-1B-v0.1-base-v4.

El modelo resuelve el problema de construir un LM japones compacto y eficiente en parametros activos, separando el conocimiento lexico (retenido en la tabla Engram) del razonamiento iterativo (en el core recurrente de solo 195 millones de parametros). Esta separacion permite un modo de inferencia con muy baja VRAM (menos de 400 MB) descargando la tabla Engram a RAM de host, lo que lo hace atractivo para despliegues en hardware modesto.

Con un contexto de 2048 tokens, un tokenizador SentencePiece Unigram propio de 32.768 vocabulos y licencia Apache 2.0, el modelo se posiciona como una base de investigacion para experimentacion con arquitecturas recurrentes y memorias condicionales en japones. Acumula 1.160 millones de tokens de entrenamiento y alcanza una perplejidad de validacion de 29,69 (BPC 2,48) en el conjunto public_v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sandwich Looped Transformer con Engram Conditional Memory (N-gram Table) |
| Parametros totales | 994.583.552 (~1,0B) |
| Parametros activos | 194.579.968 (~195M) en el backbone; 800.003.584 (~800M) en la tabla Engram dispersa |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, archivo unico de ~1,99 GB) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres bloques. Un Prelude de 2 capas (GQA, RoPE con theta=10000, QK-Norm y SwiGLU) procesa la entrada; tras la segunda capa se inserta la Engram Conditional Memory, compuesta por tablas de 2-gramas y 3-gramas con 8 cabezas cada una (16 cabezas en total, 25.000.112 filas de 32 dimensiones, 800M de parametros), que incluye un mapa de normalizacion japonesa (NFKC, ancho completo/medio, unificacion de espacios) empaquetado como buffer interno, una puerta de contexto alfa y una Conv1D causal de expansion con kernel=4 y dilation=3 inicializada a cero. A continuacion, un Recurrent Core de 8 capas fisicas se ejecuta R veces con pesos compartidos, inyeccion de entrada con puerta y escalas de normalizacion especificas por bucle; con R=1 el modelo equivale a 12 capas efectivas, con R=2 a 20 y con R=3 a 28. Finalmente, un Coda de 2 capas, RMSNorm y un LM Head con pesos atados cierra el modelo. La dimension oculta es 1024 y la intermedia de la FFN SwiGLU es 3456; la atencion usa 16 cabezas de consulta y 4 de clave/valor con head_dim de 64.

El entrenamiento corresponde a la etapa Stage 1-C: continuacion de preentrenamiento multi-fuente mas entrenamiento Multi-Loop, partiendo de KAZAMI-1B-v0.1-base-v4. Se anadieron 688,1 millones de tokens nuevos (total acumulado de 1,16B) a partir de cinco corpus japoneses de licencia abierta: fineweb-2 jpn_Jpan (391,0M tokens), llm-jp-corpus-v4 SIP PDF (127,5M), llm-jp-corpus-v4 Kaken (85,0M), kokkai_v2 (59,5M) y aozorabunko-clean (25,5M), con 3,173 millones de documentos examinados y 863.000 aceptados tras filtrado de calidad. Se realizaron 10.500 pasos adicionales con seq_len=1024 y 65.536 tokens por paso. El entrenamiento Multi-Loop muestrea R en {1, 2, 3} con probabilidades 0,20/0,55/0,25 por micro-lote, y el optimizador es Hybrid Muon + AdamW con lr=3,5e-4 y engram_lr_mult=4,0. El tokenizador es un SentencePiece Unigram propio de 32.768 vocabulos con byte_fallback y aproximadamente 2,12 caracteres por token.

## Capacidades

- Generacion de texto en japones: modelo base de continuacion de texto, sin ajuste de instrucciones ni dialogo.
- Razonamiento iterativo ajustable: el parametro num_loops permite elegir entre R=1 (rapido), R=2 (recomendado) y R=3 (profundo), con 12, 20 y 28 capas efectivas respectivamente.
- Memoria lexica condicional: la tabla Engram actua como memoria de n-gramas dependiente del contexto para retener conocimiento de superficie.
- Inferencia de muy baja VRAM: con engram_offload_to_cpu=True la tabla se descarga a RAM de host y la GPU necesita menos de 400 MB.
- Capacidad multilingue: limitada al japones; no se documenta soporte de otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.
- Carga autocontenida via trust_remote_code=True, sin repositorios externos.

## Casos de uso

- Investigacion en arquitecturas recurrentes: el modelo permite comparar directamente el efecto de R=1, 2 y 3 sobre la calidad de generacion con los mismos pesos, util para estudiar computacion latente en profundidad.
- Estudio de memorias condicionales tipo Engram: al separar 800M de parametros de tabla de 195M de backbone, sirve para analizar como la memoria de n-gramas afecta a la perplejidad frente a un transformer denso equivalente.
- Despliegue en hardware modesto: con el modo de descarga a CPU, se puede ejecutar generacion en japones en GPUs de gama baja o incluso entornos con menos de 400 MB de VRAM, adecuado para prototipos y demos.
- Generacion y continuacion de texto japones: util como base para tareas de completado, resumen extractivo o generacion de borradores en japones antes de un ajuste fino especifico.
- Punto de partida para ajuste fino: al ser un modelo base con licencia Apache 2.0, sirve como inicializacion para modelos de chat o tareas concretas en japones (la familia incluye una variante chat v0.2).
- Experimentacion con tokenizacion japonesa: su tokenizador Unigram de 32.768 vocabulos con byte_fallback y ~2,12 caracteres por token permite evaluar la eficiencia de tokenizacion en corpus japoneses.
- Benchmarking de corpus japoneses: el checkpoint y su conjunto de validacion public_v5 permiten reproducir mediciones de PPL y BPC sobre los cinco corpus empleados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad de validacion (public_v5, seq=1024) | 29,69 (val_loss 3,3907) |
| BPC (public_v5, seq=1024) | 2,4815 |
| Perplejidad Multi-Loop R=1 (public_v5, seq=1024) | 32,0 (dato truncado en la informacion disponible) |
| Perplejidad Multi-Loop R=2 / R=3 | no disponible (informacion truncada) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, JGLUE u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16 completo: aproximadamente 2,0 GB en GPU.
- Modo de baja VRAM: menos de 400 MB de VRAM mas aproximadamente 1,6 GB de RAM de host con engram_offload_to_cpu=True.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el modo completo; el modo descargado cabe en GPUs de gama de entrada.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores en modo completo, y en GPUs con menos de 1 GB en modo descargado.
- Opciones de despliegue: transformers con trust_remote_code=True (unica via documentada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KAZAMI-1B-v0.2-base | ~1,0B (195M activos + 800M Engram) | 2.048 | Apache 2.0 | Hugging Face | Base japones, arquitectura recurrente + Engram |
| KAZAMI-1B-v0.1-base-v4 | ~1,0B (misma familia) | 2.048 | Apache 2.0 | Hugging Face | Predecesor, R=2 fijo, 472M tokens |
| KAZAMI-1B-v0.2-chat | ~1,0B (misma familia) | 2.048 | Apache 2.0 | Hugging Face | Variante chat de esta generacion |

No se dispone de datos de rendimiento de modelos externos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones ni mantiene dialogos de forma fiable; requiere ajuste fino para tareas conversacionales.
- Version de vista previa: el autor indica explicitamente que es un modelo inicial de la serie KAZAMI-1B-Preview con margen de mejora, y que las versiones mejoradas podrian publicarse bajo otra serie.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo japones: no se documenta capacidad multilingue; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: al ser un modelo base de 1B, es propenso a generar contenido facticamente incorrecto, especialmente en tareas de conocimiento.
- Sesgos: no se documentan evaluaciones de sesgo; los corpus de origen (web, PDF academicos, actas parlamentarias, literatura) pueden introducir sesgos propios.
- Sin datos de benchmarks estandar: no hay evidencia publicada de rendimiento en tareas como MMLU o HumanEval, lo que dificulta comparaciones objetivas.
- Dependencia de trust_remote_code=True: la carga requiere ejecutar codigo del repositorio, lo que implica revisar el codigo personalizado antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la calidad para produccion no esta validada.

## Enlaces

- Hugging Face: https://huggingface.co/PROJECT-KAZAMI/KAZAMI-1B-v0.2-base
- Modelo base: https://huggingface.co/PROJECT-KAZAMI/KAZAMI-1B-v0.1-base-v4
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset llm-jp-corpus-v4 SIP PDF: https://huggingface.co/datasets/Podtech/llm-jp-corpus-v4-ja_sip_comprehensive_pdf
- Dataset llm-jp-corpus-v4 Kaken: https://huggingface.co/datasets/Podtech/llm-jp-corpus-v4-ja_kaken
- Dataset kokkai_v2: https://huggingface.co/datasets/geniacllm/kokkai_v2
- Dataset aozorabunko-clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Paper Engram (arXiv 2502.05171): https://arxiv.org/abs/2502.05171
- Paper referenciado (arXiv 2601.07372): https://arxiv.org/abs/2601.07372
- Paper referenciado (arXiv 2502.16982): https://arxiv.org/abs/2502.16982
- Paper GQA (arXiv 2305.13245): https://arxiv.org/abs/2305.13245
- Paper RoPE (arXiv 2104.09864): https://arxiv.org/abs/2104.09864
- Paper referenciado (arXiv 2010.04245): https://arxiv.org/abs/2010.04245
- Paper SwiGLU (arXiv 2002.05202): https://arxiv.org/abs/2002.05202
- Paper RMSNorm (arXiv 1910.07467): https://arxiv.org/abs/1910.07467
- Paper SentencePiece (arXiv 1808.06226): https://arxiv.org/abs/1808.06226
