# nexbridgesolutions/Arden-2.0-280M

## Resumen

Arden 2.0 280M es un modelo de lenguaje decoder-only entrenado desde cero por Nex Bridge Solutions LLC, una empresa que ha construido de forma interna la arquitectura, el tokenizador, el pipeline de datos y el bucle de entrenamiento en PyTorch, sin partir de pesos preentrenados ni de forks de modelos existentes. El checkpoint publicado en este repositorio es una vista previa temprana (paso 232.503 de 2.325.034, aproximadamente el 10% del entrenamiento planificado), liberada con el objetivo de desarrollo abierto.

Se trata de un modelo base, es decir, solo ha pasado por preentrenamiento y no por SFT ni alineación. Continúa texto, pero no sigue instrucciones ni mantiene conversaciones. La arquitectura es un transformer estilo GPT-2 con pre-LayerNorm, activación GELU, embeddings posicionales aprendidos y embeddings atados, con 26 capas, 14 cabezas de atención, dimensión oculta de 896 y una FFN de 3.584. El contexto es de solo 512 tokens.

Su relevancia actual es limitada pero interesante desde el punto de vista de la investigación: documenta públicamente el estado intermedio de un entrenamiento desde cero con métricas de validación (loss 3,8308, perplejidad 46,1) y ofrece pesos en GGUF cuantizados para ejecución en CPU. No es un modelo apto para producción ni para evaluación comparativa seria frente a modelos maduros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2, pre-LayerNorm, GELU, embeddings posicionales aprendidos |
| Parametros totales | 308.585.984 (safetensors); la model card declara ~280M (279.913.984) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | q4_0 (183 MB), q8_0 (316 MB); pesos originales en float32 |
| Idiomas soportados | Ingles (primario), espanol, portugues, frances |
| Licencia | arden-community-license-v1.0 (licencia "other", fichero LICENSE en el repo) |
| Formato de pesos | GGUF (q4_0, q8_0); config.json y metadatos; el repo no incluye safetensors pese al recuento de parametros |
| Capas / cabezas / dimension oculta | 26 / 14 / 896 (dimension de cabeza 64) |
| Tamano de FFN | 3.584 |
| Tokenizador | ByteLevel BPE, 32.000 tokens, normalizacion NFKC |
| Embeddings atados | Si |
| Optimizador | AdamW, lr 3e-4, decaimiento coseno, 1.000 pasos de warmup |
| Batch efectivo | 8 secuencias x 512 tokens (4.096 tokens por paso) |
| Precision de entrenamiento | float32 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica, sin mecanismos de atención lineal, sin mezcla de expertos ni componentes de estado (SSM). Emplea pre-LayerNorm, activación GELU, embeddings posicionales aprendidos (lo que impide el desplazamiento de contexto una vez lleno) y atado de embeddings entre entrada y salida. El tokenizador es un ByteLevel BPE de 32.000 tokens con normalizacion NFKC, entrenado tambien de forma interna.

El entrenamiento se realiza desde cero sobre un corpus multilingue de multiples fuentes curado por Nex Bridge Solutions, predominantemente en ingles. En el momento de la publicacion se han procesado aproximadamente 952 millones de tokens (952.332.288), correspondientes al 10% del plan de 2.325.034 pasos. La loss de validacion es 3,8308 (perplejidad 46,1) sobre un conjunto fijo de 25 lotes reservados sin barajado, reutilizados en todas las evaluaciones. No se menciona RLHF, DPO ni ninguna fase de alineacion. La precision de entrenamiento es float32, lo que resulta inusual y costoso para un modelo de este tamano.

## Capacidades

- Generacion de texto por continuacion (completion), no por instrucciones: el modelo no sigue ordenes ni mantiene conversaciones.
- Razonamiento y coherencia limitados: la model card advierte de repeticiones y perdida de coherencia en pasajes largos.
- Codigo y matematicas: sin datos especificos ni evaluaciones publicadas; no disponible.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: ingles primario, con espanol, portugues y frances presentes en el corpus pero con calidad de salida mas debil.
- Capacidades especiales: ninguna (sin modo thinking, sin vision, sin audio).
- Plantilla de chat incluida (tokens `<SYSTEM>`, `<USER>`, `<ASSISTANT>`) pero reservada para la futura version con SFT; en este checkpoint el mejor resultado se obtiene con texto plano.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento desde cero: el checkpoint intermedio con loss y perplejidad documentadas permite estudiar la evolucion de la calidad del texto a lo largo del preentrenamiento.
- Pruebas de pipelines de inferencia GGUF en CPU: con 183 MB en q4_0 y 316 MB en q8_0, sirve para validar integraciones con llama.cpp, GPT4All u Ollama en entornos sin GPU.
- Generacion de texto creativo corto y experimental: continuaciones de frases o parrafos breves en ingles con muestreo (temperatura 0,7-0,8, top-k 40-50, top-p 0,9) y penalizacion de repeticion.
- Docencia y divulgacion: ejemplo real y reproducible de un modelo GPT-2-like entrenado desde cero, util para explicar tokenizacion, embeddings posicionales y curvas de loss.
- Benchmarking de herramientas de cuantizacion: comparar q4_0 frente a q8_0 en un modelo pequeno para medir el impacto en perplejidad y velocidad.
- Pruebas de tolerancia a fallos en despliegues: validar como se comportan frameworks ante un modelo base con plantilla de chat no entrenada y contexto fijo de 512 tokens.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, RAG ni ningun flujo que requiera seguir instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la loss de validacion de 3,8308 (perplejidad 46,1) sobre 25 lotes fijos reservados, correspondiente al paso 232.503.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en q8_0 (316 MB de pesos mas overhead de contexto y KV cache); inferior a 512 MB en q4_0 (183 MB).
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre; el modelo cabe holgadamente en GTX 1050, RTX 3050, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, y tambien en CPU pura.
- Opciones de despliegue: llama.cpp (`llama-completion` con `-no-cnv`, o `llama-cli` con `--jinja`), GPT4All (con q8_0 recomendado), Ollama mediante Modelfile. No se mencionan vLLM ni TGI, y el formato GGUF unicamente complica su uso en esos servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y contexto de 512 tokens se espera una generacion muy rapida en CPU y practicamente instantanea en GPU, pero no hay cifras oficiales.
- Configuracion recomendada en GPT4All: contexto 512, max length 200, prompt batch 128, temperatura 0,8, top-p 0,9, top-k 40, repeat penalty 1,3, 26 capas en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arden 2.0 280M (preview) | ~280M (308,6M en safetensors) | 512 | Base, 10% del entrenamiento | arden-community-license-v1.0 | GGUF q4_0 y q8_0 en Hugging Face |
| GPT-2 small (referencia arquitectonica) | 124M | 1.024 | Base entrenado completo | MIT | Pesos originales y multiples forks |
| GPT-2 medium (referencia arquitectonica) | 355M | 1.024 | Base entrenado completo | MIT | Pesos originales y multiples forks |
| Modelos de ~300M con SFT (categoria general) | ~300M | variable | Base + instrucciones | variable | variable |

La comparacion directa con GPT-2 es la mas pertinente por arquitectura y escala, pero no se dispone de datos de benchmarks de Arden que permitan contrastar calidad. Cualquier modelo de ~300M con instrucciones superaria a este checkpoint en tareas de seguimiento de ordenes por definicion.

## Limitaciones y advertencias

- Checkpoint temprano: solo el 10% del entrenamiento planificado; el texto suele ser repetitivo y pierde coherencia en pasajes largos.
- Modelo base sin SFT, sin ajuste de seguridad y sin alineacion: puede producir contenido inexacto, sesgado o inapropiado.
- Desequilibrio linguistico: el corpus es predominantemente ingles; la calidad en espanol, portugues y frances es notablemente inferior.
- Contexto muy corto (512 tokens) con embeddings posicionales aprendidos, lo que impide el desplazamiento de contexto: prompt y respuesta deben caber en 512 tokens o la generacion se detiene.
- Sin soporte de RAG ni LocalDocs: el contexto no admite documentos recuperados y el modelo no ha sido entrenado para responder a partir de un contexto dado.
- La decodificacion voraz (temperatura 0) tiende a bucles; se recomienda muestreo con penalizacion de repeticion.
- La plantilla de chat esta incluida pero no entrenada; usarla en este checkpoint empeora los resultados frente a texto plano.
- Licencia arden-community-license-v1.0: es una licencia "other" cuyo texto completo esta en el fichero LICENSE del repositorio; deben revisarse las condiciones de uso comercial antes de cualquier despliegue.
- No apto para produccion ni para toma de decisiones.
- Discrepancia entre el recuento de parametros de la model card (~280M) y el dato real de safetensors (308.585.984); conviene verificar la configuracion antes de integrar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nexbridgesolutions/Arden-2.0-280M
- Pagina del proyecto: https://ardenlm.com
- Sitio del desarrollador: https://nexbridgesolution.com
- GPT4All (Nomic AI): https://www.nomic.ai/gpt4all
- Licencia: fichero LICENSE dentro del repositorio de Hugging Face (arden-community-license-v1.0)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
