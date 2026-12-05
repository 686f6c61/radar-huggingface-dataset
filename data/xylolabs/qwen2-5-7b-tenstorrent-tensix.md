# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen2.5-7B de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent. El modelo original es un transformer decoder-only denso de 7.000 millones de parametros, preentrenado para generacion de texto, y esta version conserva el tokenizador y la plantilla de chat del modelo base pero no ha sido afinada para instrucciones: es un modelo de continuacion de texto.

La relevancia de esta ficha radica en el formato de cuantizacion: en lugar de los habituales INT4/INT8 o GGUF, Xylolabs emplea block floating point (bfloat4_b y bfloat8_b) empaquetado para el hardware Tensix, con pesos almacenados en safetensors y un mapeo explicito por capa (MLP en bfloat4_b, atencion en bfloat8_b en la variante BFP4). El repositorio incluye dos carpetas, bfp4 y bfp8, con tamanos empaquetados de 6,262 GB y 9,114 GB respectivamente.

El modelo esta pensado para desarrolladores que despliegan inferencia sobre aceleradores Tenstorrent (tt-metal, ttnn, tt-forge, tt-transformers) y necesitan un checkpoint listo para empaquetar en la NPU, no para GPU convencional. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5 es multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con empaquetado Tensix (bfloat4_b / bfloat8_b) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm, activacion SwiGLU y RoPE para codificacion posicional. Xylolabs no reentrena el modelo; aplica cuantizacion post-entrenamiento con block floating point sobre las matrices de atencion y MLP, dejando el resto de tensores en bf16. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar la rejilla de cuantizacion en el dispositivo.

Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada; la model card solo cita el informe tecnico de Qwen2 (arXiv:2407.10671) y el blog de Qwen2.5. La innovacion tecnica de esta version es el uso de block floating point (bfloat4_b / bfloat8_b) compatible con tt-metal, con una metrica de fidelidad publicada: divergencia KL media respecto a BF16 de 0,05152 para BFP4 y 0,00133 para BFP8, medida sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generacion de texto por continuacion (modelo preentrenado, no instruction-tuned).
- Razonamiento y conocimiento general heredados del modelo base Qwen2.5-7B.
- Generacion de codigo y matematicas como capacidades del modelo base, sin garantia de formato de instrucciones.
- Soporte de tool calling / function calling: no disponible como capacidad entrenada en esta version (el modelo base Qwen2.5-7B-Instruct es el que la incorpora).
- Soporte de agentes y razonamiento multi-paso: no disponible en esta version preentrenada.
- Capacidades multilingues: la model card declara solo en; el modelo base Qwen2.5 soporta multiples idiomas, pero la evaluacion KL incluye coreano.
- Capacidad especial: ejecucion nativa sobre NPU Tensix mediante ttnn y tt-transformers (tt-metal v0.81.1, flag --use_hf_rope).

## Casos de uso

- Inferencia sobre aceleradores Tenstorrent: el checkpoint esta empaquetado para Tensix y se carga con ttnn, por lo que es adecuado para desplegar generacion de texto en hardware Tenstorrent sin conversion adicional.
- Continuacion de texto y autocompletado en ingles: al ser un modelo preentrenado, encaja en tareas de completado de parrafos, documentacion o codigo donde no se requiere seguir instrucciones.
- Evaluacion de cuantizacion BFP4/BFP8: los scripts pack_tensix.py y verify_grid.py permiten validar la fidelidad de la cuantizacion por capa, util para investigacion en compresion de modelos.
- Prototipado en entornos con restricciones de memoria: la variante BFP4 ocupa 6,262 GB empaquetados, lo que facilita pruebas en dispositivos con DRAM limitada.
- Generacion de texto en pipelines de investigacion: sirve como checkpoint de referencia para comparar calidad frente a BF16 usando la metrica KL publicada.
- Fine-tuning posterior sobre la version cuantizada: aunque no es el uso principal, el formato safetensors permite cargar los pesos con transformers y adaptarlos a tareas concretas.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,262 | 0,05152 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 9,114 | 0,00133 |

La metrica KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido convencional; el modelo esta pensado para DRAM de NPU Tensix. Los tamanos empaquetados son 6,262 GB (BFP4) y 9,114 GB (BFP8), mas los tensores en bf16 que no se cuantizan.
- GPU recomendadas: no disponible; el checkpoint esta orientado a Tenstorrent Tensix, no a GPU CUDA.
- Compatibilidad con GPU de consumo: la carga con transformers es posible en GPU con suficiente memoria (el modelo base de 7B en bf16 requiere aproximadamente 14-15 GB), pero el empaquetado Tensix no aporta ventaja en GPU.
- Opciones de despliegue: ttnn / tt-metal v0.81.1, tt-transformers con --use_hf_rope, tt-forge; carga alternativa con transformers (AutoModelForCausalLM) para inspeccion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix | 7B | no disponible | BFP4 / BFP8 | apache-2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-7B | 7B | no disponible | bf16 | apache-2.0 | GPU / CPU |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible | bf16 | apache-2.0 | GPU / CPU |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de benchmarks para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo preentrenado: no sigue instrucciones ni plantillas de chat de forma fiable, aunque el tokenizador conserve la plantilla del modelo base.
- La model card declara solo ingles; el rendimiento en otros idiomas no esta garantizado pese a que la evaluacion KL incluya coreano.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-7B, no evaluados en esta version cuantizada.
- La cuantizacion BFP4 introduce una divergencia KL de 0,05152 frente a BF16, superior a la de BFP8 (0,00133); conviene validar la calidad en la tarea concreta antes de produccion.
- Dependencia estricta de tt-metal v0.81.1 y del flag --use_hf_rope para ejecucion en Tensix; versiones distintas pueden no ser compatibles.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en NOTICE.
- No hay datos publicados de latencia ni throughput en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
