# ThatGuyDayth/ConcordianGPT-tiny-novel

## Resumen

ConcordianGPT-tiny-novel es un modelo de lenguaje decoder-only de ~4,05 millones de parametros entrenado desde cero por ThatGuyDayth sobre una unica novela de fantasia de unas 150.000 palabras titulada "Concordian of the Two Ends", escrita por el propio autor. El proyecto nace como ejercicio educativo para recorrer el pipeline completo de entrenamiento de un LLM: tokenizacion BPE a nivel de bytes, preentrenamiento, ajuste supervisado (SFT) y RLHF.

La arquitectura es un Transformer TinyGPT de 6 capas con dimension de embedding 192, 6 cabezas de atencion y una longitud de contexto de 128 tokens. Se distribuye con pesos safetensors y un bundle de codigo PyTorch propio que incluye una funcion `load_bundle` para cargar modelo, tokenizador y configuracion.

Su relevancia es puramente didactica y experimental: sirve para estudiar de forma reproducible las etapas de entrenamiento (incluido un reward model con loss Bradley-Terry y optimizacion REINFORCE con penalizacion KL frente al ancla SFT), no como asistente de proposito general. El autor lo advierte explicitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyGPT), 6 capas, `n_embd=192`, `n_head=6` |
| Parametros totales | 4.052.052 (~4,05 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (`block_size=128`) |
| Tipos de cuantizacion | no disponible (existe version ONNX en el Space del autor; no se detallan cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (con codigo PyTorch adjunto; variante ONNX en el Space) |
| Tokenizador | BPE a nivel de bytes, vocabulario de 2.000 tokens + 4 tokens de chat |
| Tokens especiales de chat | `<\|pad\|>`, `<\|user\|>`, `<\|assistant\|>`, `<\|end\|>` |

## Arquitectura y entrenamiento

El modelo sigue la familia GPT/decoder-only clasica: 6 capas Transformer con atencion multi-cabeza (6 cabezas), dimension de modelo 192 y ventana de contexto de 128 tokens. El tokenizador es un Byte-Level BPE personalizado con vocabulario de 2.000 tokens, al que se anadieron cuatro tokens especiales de chat para las fases posteriores.

El entrenamiento se estructuro en tres etapas: preentrenamiento sobre la novela de fantasia, SFT anadiendo los tokens de chat con enmascarado de la perdida del prompt (`-100`) y, por ultimo, RLHF con un reward model escalar entrenado con loss Bradley-Terry de ranking por pares y optimizacion mediante REINFORCE con baseline de grupo y una restriccion KL exacta por token frente al modelo SFT congelado. No se dispone de datos sobre numero total de tokens de entrenamiento ni sobre la composicion del dataset mas alla de la novela mencionada.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a prosa de fantasia y dialogos en estilo novela.
- Formato conversacional basico mediante tokens de chat especializados (`<|user|>`, `<|assistant|>`, `<|end|>`).
- Reproduccion de convenciones narrativas: dialogos, descripciones y continuaciones de escenas.
- Complemento de sistema de RLHF (reward model, REINFORCE con KL) como material de estudio reproducible.
- Ejecucion local en navegador mediante el Space ONNX del autor gracias al tamano reducido.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Aprendizaje del pipeline completo de LLM: el proyecto documenta pretraining, SFT y RLHF sobre un mismo modelo, lo que permite estudiar cada etapa de forma aislada con ~4 M de parametros.
- Practicas de tokenizacion BPE: al incluir el tokenizador byte-level personalizado de 2.000 tokens, es util para experimentar con construccion de vocabulario y manejo de tokens especiales.
- Experimentos de RLHF a pequena escala: el reward model Bradley-Terry y la optimizacion REINFORCE con KL se pueden reproducir y depurar en hardware minimo.
- Demos interactivas en navegador: la variante ONNX del Space permite desplegar la generacion en el cliente sin infraestructura de servidor.
- Generacion creativa de prosa de fantasia en ingles: dado su entrenamiento sobre un unico libro, puede producir continuaciones con estilo consistente con esa obra, aunque con coherencia limitada a 128 tokens.
- Investigacion sobre sesgo de dominio y sobreajuste: sirve como caso de estudio de los efectos de entrenar un modelo con solo 150.000 palabras de un unico corpus.
- Docencia de inferencia con bundles PyTorch: el codigo adjunto (`tinygpt_model.py`, `load_bundle`, `generate_reply`) muestra el flujo minimo de carga y generacion via `huggingface_hub.snapshot_download`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos pocos MB con pesos en float32 (4,05 M parametros ≈ 16 MB de pesos), no disponible la cifra exacta con acumulaciones y cache.
- GPU recomendadas: innecesaria; funciona en CPU y en cualquier GPU consumer (integradas incluidas).
- Cabe sobradamente en GPU consumer (RTX 4090, RTX 30xx, portatiles, moviles via navegador).
- Opciones de despliegue: PyTorch con el bundle propio del repositorio; ONNX en navegador mediante el Space del autor. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se espera baja latencia dado el tamano, sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ConcordianGPT-tiny-novel | 4,05 M | 128 tokens | en | MIT | safetensors + PyTorch/ONNX | Hugging Face (147 descargas, 0 likes) |
| TinyStories / modelos didacticos equivalentes | no disponible | no disponible | en | no disponible | no disponible | no disponible |
| GPT-2 small | 124 M | 1.024 tokens | en | MIT | safetensors/PyTorch | Hugging Face |
| DistilGPT-2 | 82 M | 1.024 tokens | en | MIT | safetensors/PyTorch | Hugging Face |

Los modelos didacticos de la misma categoria (sub-10 M parametros, decoder-only) no estan catalogados de forma uniforme, por lo que la comparativa se limita a las alternativas conocidas de la informacion disponible.

## Limitaciones y advertencias

- Modelo educativo: el propio autor lo describe como un juguete de entrenamiento sobre un unico libro, no un asistente general.
- Sesgos y dominio: fuertemente sesgado hacia el genero fantasia y el estilo de la novela; no es fiable fuera de ese dominio.
- Alucinaciones y calidad: genera prosa caotica, empalmes de subpalabras y un marcado sesgo hacia el dialogo; coherencia limitada por el contexto de 128 tokens.
- Idioma: solo ingles.
- Ventana de contexto de 128 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Licencia MIT: permite uso comercial, pero las salidas del modelo pueden contener fragmentos de la novela original; valorar implicaciones antes de su reutilizacion.
- No apto para produccion: no hay pipelines, ni soporte de tool calling, ni evaluaciones de robustez o seguridad.
- Los metadatos del Hub indican "Tamano del repo: 0.0 GB", lo que puede reflejar un calculo redondeado por el peso reducido; verificar disponibilidad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/ThatGuyDayth/ConcordianGPT-tiny-novel
- Space ONNX: https://huggingface.co/spaces/ThatGuyDayth/ConcordianGPT-tiny-novel-onnx
- Paper: no disponible
- Blog o documentacion adicional: no disponible
- Repositorio adicional: no disponible
