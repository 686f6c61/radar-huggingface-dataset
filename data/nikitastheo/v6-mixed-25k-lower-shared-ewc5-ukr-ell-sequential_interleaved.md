# nikitastheo/v6-mixed-25k-lower-shared-ewc5-ukr-ell-sequential_interleaved

## Resumen

v6-mixed-25k-lower-shared-ewc5-ukr-ell-sequential_interleaved es un modelo de lenguaje causal de pequeno tamano (123,9 millones de parametros) publicado por el usuario nikitastheo en Hugging Face. Se trata de un GPT-2 de configuracion base entrenado desde cero con un script propio de causal-LM basado en Hugging Face Accelerate, sin usar la clase Trainer. El nombre del repositorio sugiere un experimento de entrenamiento secuencial multilingue con dos idiomas (ucraniano, codigo ukr, y griego, codigo ell), con conmutacion de idioma en la epoca 10, y con una tecnica de regularizacion tipo EWC (Elastic Weight Consolidation) para mitigar el olvido catastrofico.

El modelo resulta relevante como pieza de investigacion sobre entrenamiento secuencial de idiomas en modelos pequenos y sobre estrategias de retencion de conocimiento entre tareas. No es un modelo de proposito general ni compite con los LLM actuales: es un artefacto experimental de bajo perfil (19 descargas, 0 likes) cuya documentacion publica es minima y no incluye resultados de evaluacion, idiomas declarados formalmente ni licencia.

La ficha se basa exclusivamente en los metadatos del repositorio y en la model card disponible. Cualquier dato no presente en esa informacion se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (configuracion `gpt_base_config.json`) |
| Parametros totales | 123.886.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponibles oficialmente; el nombre del modelo sugiere ucraniano (ukr) y griego (ell) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal decoder-only con la configuracion base de GPT-2 (`configurations/gpt_base_config.json`), lo que en la practica implica atencion multi-cabeza clasica, embeddings posicionales aprendidos y una pila de bloques estandar. Con 123,9 millones de parametros, el tamano coincide con el de GPT-2 small, aunque no se especifica el numero de capas, dimension oculta ni cabezas de atencion en la informacion disponible.

El entrenamiento se realizo con `train_clm.py`, un script de causal-LM basado en Hugging Face Accelerate (sin `Trainer`), con 23.410 pasos maximos, learning rate de 1e-4, scheduler lineal, 2.341 pasos de warmup y batch size efectivo de 32 (32 por dispositivo, sin acumulacion de gradientes). El tokenizador es `nikitastheo/goldfish-25k-ukr-lower-tokenizer`, un vocabulario de 25.000 tokens orientado a texto en minusculas. El nombre del repositorio indica un regimen de entrenamiento secuencial con cambio de idioma en la epoca 10 y una penalizacion EWC con coeficiente 5 (ewc5), disenada para preservar los pesos aprendidos en la primera fase al entrenar la segunda. No se documentan el volumen total de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto causal autoregresiva en el dominio de los datos de entrenamiento.
- Entrenamiento multilingue secuencial, presumiblemente ucraniano y griego segun el nombre del modelo (no confirmado en la model card).
- Tokenizacion en minusculas mediante un vocabulario de 25.000 tokens.
- Compatible con el pipeline `text-generation` de transformers y con text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades especiales de codigo o matematicas.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como banco de pruebas para estudiar si la regularizacion EWC con coeficiente 5 preserva el rendimiento en el primer idioma tras el cambio de idioma en la epoca 10.
- Experimentos de entrenamiento secuencial multilingue: util para reproducir y comparar estrategias de curriculum por idioma en modelos de ~124M de parametros con presupuesto de computo reducido.
- Generacion de texto en ucraniano o griego en entornos de bajo recursos: al caber en cualquier GPU consumer, puede desplegarse para prototipos de generacion de texto en esos idiomas, siempre que la calidad se valide empiricamente.
- Baseline academico: punto de comparacion para trabajos sobre tokenizadores de 25k con normalizacion a minusculas frente a vocabularios mayores.
- Pruebas de integracion de pipelines: por su tamano reducido y compatibilidad con text-generation-inference, resulta adecuado para validar infraestructura de serving antes de pasar a modelos mayores.
- Experimentos de cuantizacion y eficiencia: con 124M de parametros permite medir latencia y throughput en CPU y GPU consumer con distintas precisiones sin coste significativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo para pesos (124M x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y en CPU.
- GPU recomendadas: ninguna en particular; el modelo es demasiado pequeno para requerir A100 o H100. Cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: transformers (pipeline `text-generation`), text-generation-inference (segun etiquetas del repo), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| v6-mixed-25k-lower-shared-ewc5-ukr-ell-sequential_interleaved | 123,9M | no disponible | no disponible | Hugging Face (19 descargas) | GPT-2 base, entrenamiento secuencial ukr/ell con EWC |
| GPT-2 small (OpenAI) | 124M | 1.024 tokens | MIT | Amplia | Referencia de la misma configuracion; solo ingles |
| DistilGPT-2 | 82M | 1.024 tokens | Apache 2.0 | Amplia | Version destilada, menor coste, solo ingles |
| Modelos GPT-2 pequenos multilingues de la comunidad | ~100-130M | variable | variable | Hugging Face | Calidad y licencia dependen del autor |

No se dispone de datos de rendimiento comparativo del modelo evaluado frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, perplexity ni rendimiento en tareas.
- Licencia no disponible: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados formalmente en la model card: la suposicion de ucraniano y griego se basa solo en el nombre del repositorio.
- Tokenizador en minusculas: se pierde informacion de capitalizacion, lo que afecta a nombres propios, siglas y generacion con formato.
- Modelo de 124M de parametros: capacidad limitada de razonamiento, conocimiento factual escaso y alta propension a alucinaciones en consultas abiertas.
- Entrenamiento secuencial con cambio de idioma en la epoca 10: riesgo de olvido catastrofico del primer idioma pese a la regularizacion EWC, no cuantificado.
- Documentacion minima: sin detalles de dataset, numero de tokens ni proceso de limpieza, lo que impide evaluar sesgos y procedencia de los datos.
- Contexto maximo no documentado: no debe asumirse la ventana de 1.024 tokens de GPT-2 sin verificacion en el `config.json`.
- Perfil de adopcion muy bajo (19 descargas): sin validacion comunitaria ni issues resueltos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikitastheo/v6-mixed-25k-lower-shared-ewc5-ukr-ell-sequential_interleaved
- Tokenizador referenciado: https://huggingface.co/nikitastheo/goldfish-25k-ukr-lower-tokenizer
- Perfil del autor: https://huggingface.co/nikitastheo
