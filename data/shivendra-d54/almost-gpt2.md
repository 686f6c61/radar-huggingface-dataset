# shivendra-d54/almost-gpt2

## Resumen

almost-gpt2 (denominado "almost-gpt (Shakespeare)" en su model card) es un modelo de lenguaje de tipo Transformer decoder-only implementado desde cero en PyTorch por el autor shivendra-d54. Se ha entrenado sobre el corpus de texto de Shakespeare de aproximadamente 5 MB, dividido en un 90 % para entrenamiento y un 10 % para validacion, con tokenizador a nivel de caracter (segun la model card, pendiente de confirmar si se actualizo a BPE).

El proyecto nace como ejercicio formativo para comprender los internals de un Transformer (self-attention causal, bucles de entrenamiento en PyTorch) mas que como un modelo destinado a produccion. El checkpoint pesa aproximadamente 25 MB en formato de `state_dict` de PyTorch, lo que lo situa en la categoria de modelos diminutos, aptos para ejecutarse en CPU y en cualquier GPU consumer.

Su relevancia actual es limitada fuera del ambito didactico: no esta pensado para generacion de texto en produccion, preguntas factuales ni tareas de asistente. Su interes radica en servir como referencia reproducible de un pipeline completo de entrenamiento de un LLM minimo, con curva de perdida documentada (perdida de validacion de 4,3663 en la iteracion 0 a 1,9142 en la iteracion 7500).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-style) en PyTorch |
| Parametros totales | no disponible (checkpoint de ~25 MB en `state_dict`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (`block_size` sin rellenar en la model card) |
| Tipos de cuantizacion | no disponible (solo pesos en `state_dict` de PyTorch, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict de PyTorch, ~25 MB) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only con atencion causal, implementado desde cero en PyTorch. La model card deja sin rellenar los hiperparametros clave (`n_layer`, `n_head`, `n_embd`, `block_size`) y el tokenizador figura como "Character-level *(or update if BPE)*", por lo que no se puede confirmar la configuracion exacta ni si finalmente se empleo tokenizacion por caracteres o BPE.

El entrenamiento uso el optimizador AdamW con `max_lr=3e-4`, decaimiento coseno hasta `3e-5` y warmup, durante un maximo de 7500 iteraciones sobre el corpus de Shakespeare (~5 MB, particion 90/10). La evolucion de la perdida documentada es: iteracion 0 -> train 4,3661 / val 4,3663; iteracion 2500 -> train 1,9996 / val 2,0355; iteracion 5000 -> train 1,9166 / val 1,9459; iteracion 7500 -> train 1,8424 / val 1,9142. No se documenta el uso de RLHF, DPO ni tecnicas avanzadas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de prompts, limitada al dominio del corpus de Shakespeare.
- Modelado de lenguaje a nivel de caracter (o BPE, segun confirmacion pendiente) sobre texto dramatico en ingles.
- Capacidad muy limitada de continuacion de estilo shakesperiano, dada la naturaleza del dataset.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Multilingue: no; solo ingles.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso

- Aprendizaje de los fundamentos de un Transformer: el modelo y su codigo sirven para estudiar atencion causal, embeddings y bucles de entrenamiento en PyTorch con un checkpoint manejable de ~25 MB.
- Docencia y talleres de LLM from scratch: permite reproducir el pipeline completo (dataset, optimizador, curva de perdida) en una sesion practica sin requerir GPU de gama alta.
- Experimentos de tokenizacion: al estar abierto el codigo y ser el checkpoint pequeno, se puede comparar tokenizacion por caracteres frente a BPE sobre el mismo corpus.
- Generacion de texto creativo de estilo shakesperiano con fines ilustrativos: continuacion de fragmentos de obras de Shakespeare en demos o articulos.
- Pruebas de infraestructura de despliegue: sirve como modelo "dummy" para validar pipelines de carga con `hf_hub_download`, `state_dict` y servidores de inferencia en entornos de desarrollo.
- Referencia para analisis de sobreajuste: la brecha entre perdida de entrenamiento (1,8424) y validacion (1,9142) en la iteracion 7500 permite discutir tecnicas de regularizacion en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la curva de perdida de entrenamiento y validacion:

| Iteracion | Train loss | Val loss |
|---|---|---|
| 0 | 4,3661 | 4,3663 |
| 2500 | 1,9996 | 2,0355 |
| 5000 | 1,9166 | 1,9459 |
| 7500 | 1,8424 | 1,9142 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. El checkpoint en `state_dict` ocupa ~25 MB y, al no haberse publicado el numero de parametros, la estimacion se basa en el tamano del archivo; cabe holgadamente en CPU y en cualquier GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente, asi como ejecucion en CPU.
- Cabe en GPU consumer: si, en todas las gamas actuales; tambien en CPU y en entornos sin acelerador.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True` y `model.load_state_dict`), descarga via `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni existe version GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| almost-gpt2 (este modelo) | no disponible (~25 MB en `state_dict`) | no disponible | MIT | Hugging Face + GitHub | Proyecto didactico, tokenizador a nivel de caracter, solo ingles |
| nanoGPT (Karpathy) | ~10M-124M segun configuracion | hasta 1024 segun configuracion | MIT | GitHub | Referencia habitual para LLMs from scratch sobre Shakespeare; datos no verificados aqui |
| GPT-2 small | ~124M | 1024 | MIT (pesos OpenAI) | Hugging Face | Modelo generalista en ingles con benchmarks publicos |

No se dispone de datos comparativos de rendimiento (benchmarks) para este modelo frente a las alternativas; la comparativa es estructural y de licencia.

## Limitaciones y advertencias

- Uso previsto exclusivamente educativo y de portfolio: la model card indica explicitamente que no esta destinado a generacion de texto en produccion, preguntas factuales ni tareas de asistente.
- Riesgo alto de alucinacion y de texto incoherente fuera del dominio del corpus de Shakespeare.
- Solo ingles; no soporta otros idiomas.
- Sesgos: no se documentan, pero al entrenarse sobre un unico corpus literario historico hereda sesgos de estilo y contenido del mismo.
- Hiperparametros clave sin rellenar (`n_layer`, `n_head`, `n_embd`, `block_size`) y tokenizador ambiguo ("Character-level or update if BPE"), lo que dificulta la reproduccion exacta.
- El README de ejemplo usa `repo_id="your-hf-username/almost-gpt"`, no el ID real del repositorio; debe sustituirse por `shivendra-d54/almost-gpt2`.
- No hay versiones cuantizadas ni formato GGUF; no es compatible directamente con herramientas de inferencia optimizadas.
- Licencia MIT: permite uso comercial, pero el propio autor desaconseja su uso en produccion por la baja calidad esperable del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/shivendra-d54/almost-gpt2
- Codigo fuente (GitHub): https://github.com/shivendra-dev54/almost-gpt
