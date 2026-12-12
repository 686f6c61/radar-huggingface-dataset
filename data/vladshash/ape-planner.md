# VladShash/ape-planner

## Resumen

ape-planner es un modelo de generacion de texto derivado de VladShash/ape-abstractor mediante un ajuste fino supervisado (SFT) completo, realizado con LLaMA-Factory. El autor es VladShash y el modelo se distribuye en Hugging Face bajo la libreria transformers con pesos en safetensors. Con 4.022.468.096 parametros (aproximadamente 4.000 millones), pertenece a la familia Qwen3 segun las etiquetas del repositorio, y esta pensado para tareas conversacionales de generacion de texto.

El modelo se presenta como una pieza de una cadena de ajustes finos ("ape-abstractor" como base, y "ape-planner" como siguiente etapa) orientada a un dataset de instrucciones (SFT) no documentado publicamente. La model card es practicamente un esqueleto autogenerado por el Trainer, sin descripcion de uso previsto, datos de entrenamiento ni evaluacion. Por tanto, la informacion tecnica disponible es muy limitada.

Su relevancia actual es reducida y acotada: se trata de un experimento de ajuste fino sin descargas ni interacciones en el momento de la consulta, sin benchmarks publicados y con licencia "other" sin terminos explicitados. Resulta util como referencia para quienes sigan la cadena de modelos del autor, pero no como modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags; detalles no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados) |
| Formato de pesos | safetensors |
| Modelo base | VladShash/ape-abstractor |
| Tamano del repositorio | 8,8 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura exacta no esta documentada en la model card. Las etiquetas del repositorio indican "qwen3", lo que sugiere una arquitectura transformer decoder-only de la familia Qwen3 con 4.022 millones de parametros, pero no se confirma la configuracion de capas, atencion ni contexto maximo. El modelo deriva de VladShash/ape-abstractor, que a su vez es la base sobre la que se aplico este ajuste fino.

El entrenamiento fue un ajuste fino supervisado completo (tag "full", no LoRA) sobre un dataset SFT no descrito, ejecutado con LLaMA-Factory. Los hiperparametros declarados son: learning rate 1e-5, batch total de 8 (1 por dispositivo en 8 GPUs), 1 epoca, scheduler coseno con warmup del 5 %, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, semilla 42. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Las versiones de framework son Transformers 4.57.6, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.22.2.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y la tarea es conversational, por lo que el modelo esta orientado a mantener dialogos multi-turno.
- Ajuste por instrucciones: entrenado sobre un dataset SFT, lo que en principio le permite seguir instrucciones en formato prompt-respuesta.
- Herencia de la familia Qwen3: si la base mantiene las capacidades de Qwen3, podria incluir razonamiento y codigo, pero no hay confirmacion en la model card.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible (no documentado).

## Casos de uso

- Prototipado de asistentes conversacionales: al ser un modelo de 4.000 millones de parametros con ajuste SFT, puede emplearse para validar rapidamente flujos de dialogo multi-turno en entornos de desarrollo antes de pasar a un modelo mayor.
- Experimentacion academica sobre cadenas de ajuste fino: sirve para estudiar como un ajuste SFT sobre un modelo ya ajustado (ape-abstractor) afecta al comportamiento, comparando ambas etapas.
- Generacion de respuestas en dominios acotados: si el dataset SFT estaba especializado, el modelo podria usarse para tareas de respuesta guiada en ese dominio, siempre que se valide empiricamente.
- Base para nuevos ajustes finos: al publicarse en safetensors y con transformers, es un punto de partida para aplicar LoRA o QLoRA sobre tareas concretas.
- Evaluacion comparativa de la familia ape: util para investigadores que sigan la linea de modelos del autor y quieran medir la progresion entre abstractor y planner.
- Despliegue en entornos con recursos moderados: con 4.000 millones de parametros, es viable en una unica GPU de gama alta o en consumer GPU con cuantizacion, aunque el autor no publica versiones cuantizadas.
- Generacion de texto en pipelines de investigacion: integrable via transformers o text-generation-inference (tag endpoints_compatible) para pruebas de generacion por lotes.

## Benchmarks y rendimiento

El model-index del autor declara una entrada para ape-planner con la lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 16 GB solo para pesos, mas memoria para activaciones y KV cache.
- VRAM estimada en bf16/fp16: alrededor de 8-9 GB para pesos, con overhead adicional segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con contexto largo; RTX 4090 o RTX 3090 para bf16 en contextos moderados.
- Compatibilidad con consumer GPU: si, en GPUs con 12-24 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) usando bf16 o cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye el tag endpoints_compatible) y, previsiblemente, vLLM y llama.cpp si se generan conversiones, aunque el autor no publica GGUF.
- Latencia y throughput: no disponibles (no documentados por el autor).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparacion se limita a caracteristicas estructurales. Los modelos alternativos citados son referencias genericas de tamano similar; sus cifras son las habitualmente publicadas por sus autores y deben verificarse en sus respectivas model cards.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ape-planner | 4.022 M | no disponible | other | Hugging Face, safetensors |
| Qwen3 (variante ~4B) | ~4.000 M | no disponible en esta ficha | Apache 2.0 (segun Qwen) | Hugging Face, amplia difusion |
| Llama 3.2 3B Instruct | 3.210 M | 128k (segun Meta) | Llama 3.2 Community License | Hugging Face, amplia difusion |
| Phi-3.5-mini-instruct | 3.800 M | 128k (segun Microsoft) | MIT | Hugging Face, amplia difusion |

ape-planner carece de benchmarks publicados y de documentacion de contexto, lo que impide una comparacion de rendimiento fiable frente a estas alternativas.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay descripcion de uso previsto, datos de entrenamiento ni evaluacion, lo que impide conocer el dominio real de especializacion.
- Sin benchmarks: no existen resultados publicados que permitan estimar su calidad frente a la base o frente a modelos comparables.
- Riesgo de alucinacion: como todo modelo generativo de 4.000 millones de parametros, puede producir contenido factualmente incorrecto; sin evaluacion no puede acotarse el riesgo.
- Sesgos desconocidos: al no documentarse la composicion del dataset SFT, no es posible identificar sesgos de dominio, idioma o demograficos.
- Idiomas no declarados: se desconoce que lenguas cubre realmente el ajuste fino; no debe asumirse un multilingusmo robusto.
- Licencia "other" sin terminos explicitados: el uso comercial queda en una situacion juridica ambigua; es necesario contactar con el autor o revisar el repositorio antes de usarlo en produccion.
- Cadena de dependencias: al derivar de ape-abstractor, hereda las limitaciones y la licencia de esa base, cuyos terminos tampoco se detallan en la informacion disponible.
- Sin versiones cuantizadas oficiales: el despliegue en hardware limitado requerira conversiones propias (por ejemplo, a GGUF o AWQ), con el riesgo de degradacion no evaluada.
- Madurez baja: cero descargas y cero interacciones en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VladShash/ape-planner
- Modelo base: https://huggingface.co/VladShash/ape-abstractor
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
