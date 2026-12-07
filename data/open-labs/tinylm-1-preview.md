# Open-Labs/TinyLM-1-Preview

## Resumen

TinyLM-1-Preview es un modelo de lenguaje decoder-only de 122,6 millones de parametros desarrollado por Open-Labs (el identificador interno de los pesos apunta a Bc-AI). Se trata de un lanzamiento de vista previa: los pesos se exportaron de una ejecucion de entrenamiento en curso, concretamente del paso 46.226, equivalente a unos 24,24 mil millones de tokens procesados de un presupuesto total de 25 mil millones. No es, por tanto, un modelo final ni un modelo alineado para instrucciones, sino una instantanea de un entrenamiento base.

Su interes tecnico esta en la arquitectura hibrida: combina 12 capas de GatedDeltaNet (un mezclador de secuencias lineal, del ecosistema flash-linear-attention) con 4 capas de Native Sparse Attention (NSA) en un patron `GGGNGGGNGGGNGGGN`, sobre un modelo de 768 dimensiones y 16 capas. Esta mezcla busca atencion de coste subcuadratico manteniendo calidad de recuperacion, con una ventana de contexto de 32.768 tokens.

Es relevante ahora porque documenta un experimento reproducible de arquitectura hibrida a escala pequena (122 M de parametros, 0,2 GB de repositorio), con kernel Triton propio para la seleccion de bloques NSA y con el codigo de modelado publicado como remote code en Transformers. Sirve como banco de pruebas para investigadores que quieran evaluar GDN + NSA sin el coste de un modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only hibrido: 12 capas GatedDeltaNet + 4 capas Native Sparse Attention (patron `GGGNGGGNGGGNGGGN`) |
| Parametros totales | 122.573.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (245 MB, 278 tensores) + remote code de Transformers (`configuration_TinyLM.py`, `modeling_TinyLM.py`) |

Especificaciones adicionales de la model card: d_model 768, FFN 1408 (SwiGLU-half con RMSNorm con puerta), 6 cabezas GDN de 128 dimensiones con convolucion corta de 4, 16 cabezas Q / 2 KV de 64 dimensiones en NSA, vocabulario BPE de 32.768 tokens con 32 tokens especiales, precision bf16 con `A_log` y `dt_bias` en fp32.

## Arquitectura y entrenamiento

El modelo alterna dos tipos de capa. Las capas GatedDeltaNet son mezcladores de secuencia de tiempo lineal implementados en flash-linear-attention en modo chunk, con convolucion corta de 4 y estado recurrente; su coste crece linealmente con la longitud de secuencia. Las capas NSA implementan atencion dispersa nativa con tres ramas con puerta: una rama comprimida (bloques de 32, paso 16), una rama seleccionada (bloques de 64, top-16 por token) y una ventana deslizante de 512 tokens. Cada capa NSA puntua los bloques comprimidos, fuerza la inclusion del bloque inicial y de dos bloques locales, y selecciona 16 bloques por token mediante un kernel Triton propio, con una referencia en PyTorch fp32 como respaldo.

El entrenamiento (etapa 1, en curso) usa un presupuesto de 25 mil millones de tokens con 524.288 tokens por paso, warmup de 1.000 pasos y learning rate plano de 1,5e-3 con schedule WSD sin decaimiento aplicado todavia. El optimizador es Muon para matrices de 64x64 o mayores (Newton-Schulz de 5 pasos) combinado con AdamW para embeddings y escalares, con copias maestras en fp32. La mezcla de datos es 50% web (IFM/TxT360-v2), 25% codigo (openbmb/UltraData-Code) y 25% matematicas (openbmb/UltraData-Math). La funcion de perdida es entropia cruzada por chunks con z-loss de 1e-4.

## Capacidades

- Generacion de texto autoregresiva como modelo base, sin alineacion ni ajuste por instrucciones.
- Continuacion de texto web, codigo y matematicas, dado el sesgo de la mezcla de entrenamiento (50/25/25).
- Manejo de contextos largos de hasta 32.768 tokens gracias a la combinacion de mezcladores lineales y atencion dispersa.
- Capacidad de recuperacion local y global mediante las tres ramas NSA (ventana deslizante, bloques seleccionados y bloques comprimidos).
- No dispone de tool calling ni function calling: no hay formato de herramientas ni ajuste para ello.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Sin capacidades multimodales (vision, audio) ni de agente multi-paso.
- Capacidades multilingues: no documentadas; el tokenizador es BPE propio de 32.768 entradas y la model card no especifica idiomas.

## Casos de uso

- Investigacion en arquitecturas hibridas: servir de base reproducible para comparar GDN + NSA frente a atencion densa a la misma escala, midiendo perplejidad y coste por token en secuencias de hasta 32K.
- Pruebas de kernels Triton: el repositorio incluye el kernel de seleccion de bloques NSA y la referencia PyTorch, lo que permite validar implementaciones de atencion dispersa en GPU y CPU.
- Experimentos de escalado de contexto: evaluar como se degrada la recuperacion de informacion a 8K, 16K y 32K tokens en un modelo de 122 M de parametros.
- Generacion de codigo como tarea de continuacion: dado el 25% de datos de codigo, se puede usar para autocompletar fragmentos y medir la calidad de un modelo pequeno en ese dominio, siempre como base sin instrucciones.
- Continuacion matematica y generacion de pasos intermedios: util para estudiar el comportamiento de modelos pequenos en razonamiento aritmetico antes de cualquier alineacion.
- Banco de pruebas de decodificacion sin cache: al operar con `use_cache=False` por diseno, sirve para medir el coste real de reprocesar la secuencia completa y para comparar estrategias de cache en arquitecturas hibridas.
- Docencia y prototipado en hardware modesto: con 245 MB de pesos en bf16, cabe en cualquier GPU consumer y permite experimentar con remote code de Transformers sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB para los pesos en bf16, mas el estado de activaciones; con contexto de 32K y sin cache KV, el consumo crece con la longitud de secuencia reprocesada en cada paso.
- GPU recomendadas: cualquier GPU con soporte bf16; para la ruta rapida de flash-linear-attention y el kernel Triton se requiere CUDA. Una RTX 4090, A100 o H100 son sobredimensionadas para 122 M de parametros; una RTX 3060 de 12 GB o incluso una GPU integrada con suficiente memoria son suficientes.
- Cabe en GPU consumer: si, con amplio margen, en cualquier GPU con al menos 2-4 GB de VRAM efectiva para contextos moderados.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (ruta oficial); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, entre otras cosas porque el modelo requiere remote code y no publica GGUF.
- Latencia y throughput: no disponibles. La model card advierte que la generacion reprocesa la secuencia completa en cada paso al no usar cache KV, lo que penaliza fuertemente el throughput en contextos largos; es una vista previa, no una build de serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLM-1-Preview | 122,6 M | 32.768 | Hibrida GDN + NSA | no disponible | Hugging Face (remote code) |
| Modelos tipo GPT-2 small | ~124 M | 1.024 | Transformer denso | MIT (segun variante) | Amplia, con soporte en todos los runtimes |
| Modelos tipo Pythia-160M | ~160 M | 2.048 | Transformer denso | Apache 2.0 | Hugging Face, con checkpoints intermedios |
| Modelos tipo SmolLM-135M | ~135 M | 2.048 | Transformer denso | Apache 2.0 | Hugging Face, ampliamente soportado |

La comparacion con alternativas de la misma escala es cualitativa: no hay benchmarks publicados para TinyLM-1-Preview, por lo que no se puede afirmar superioridad en ninguna tarea. Su ventaja declarada es arquitectonica (contexto de 32K y coste lineal en las capas GDN), no de rendimiento medido.

## Limitaciones y advertencias

- Es una vista previa de un entrenamiento en curso (paso 46.226 de un presupuesto de 25B tokens); la calidad esperada es inferior a la de un modelo terminado.
- No esta alineado ni ajustado por instrucciones: las salidas son continuaciones crudas de texto web, codigo y matematicas, sin formato conversacional.
- No hay cache KV (`use_cache=False` por diseno), lo que hace la inferencia muy ineficiente en contextos largos y desaconseja su uso en produccion.
- Licencia no especificada: no se puede asumir permiso para uso comercial; hay que contactar con el autor antes de cualquier despliegue.
- Idiomas no documentados y tokenizador propio de 32.768 entradas: el comportamiento fuera del ingles (idioma dominante en los datasets web citados) es incierto.
- Riesgo de alucinacion y de reproducir sesgos del corpus web de entrenamiento (IFM/TxT360-v2), sin filtros de seguridad documentados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_TinyLM.py` antes de usarlo.
- Dependencias concretas: `torch>=2.5` y `transformers>=4.46` (probado con 5.25); flash-linear-attention y Triton son opcionales pero necesarios para la ruta rapida.
- El identificador de Hugging Face del ejemplo de la model card (`Bc-AI/TinyLM-1-Preview`) no coincide con el ID del repositorio (`Open-Labs/TinyLM-1-Preview`), lo que puede provocar errores al cargar el modelo.
- Los checkpoints de entrenamiento completos (maestros y optimizador) solo estan en ModelScope, no en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Open-Labs/TinyLM-1-Preview
- Checkpoints de entrenamiento en ModelScope: https://modelscope.cn/models/Bc_AI_official/tinylm-1-checkpoints
- flash-linear-attention (repositorio de GatedDeltaNet): https://github.com/fla-org/flash-linear-attention
- Dataset web IFM/TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset de codigo openbmb/UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset de matematicas openbmb/UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
