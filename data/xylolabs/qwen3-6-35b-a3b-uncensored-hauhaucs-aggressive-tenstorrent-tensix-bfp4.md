# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Esta ficha cubre una cuantizacion BFP4 (block floating point de 4 bits) del modelo Qwen3.6-35B-A3B en su variante "Uncensored Aggressive" de HauhauCS, adaptada para aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. El modelo base es un MoE de Qwen con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura A3B del identificador. La cuantizacion la firma hletrd y la publica Xylolabs como checkpoint para transformers.

El problema que resuelve es disponer de pesos de 4 bits en formato block floating point (bfloat4_b) compatibles con el backend de silicio abierto de Tenstorrent, algo que no cubren los formatos habituales de llama.cpp o vLLM. El checkpoint ocupa 69,3 GB en el repositorio, aunque la evaluacion informa de un tamano de 20,991 GB para la variante BFP4, lo que indica que el repo incluye material adicional (posiblemente copias de referencia o intermedios).

Es relevante ahora porque Tenstorrent esta ganando traccion como alternativa abierta a las GPU propietarias y este tipo de publicaciones permite evaluar la calidad de la cuantizacion BFP4 frente a referencias como Q4_K_M. La model card reporta una divergencia KL media de 0,0497 frente a BF16, frente a 0,0421 de Q4_K_M (1,18 veces peor), con un Top-1 del 89,90 % sobre 8.188 posiciones de texto en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated DeltaNet (hibrido lineal/atencion), segun la model card (qwen3_5_moe en tags) |
| Parametros totales | ~35B (segun identificador 35B-A3B; recuento no verificado) |
| Parametros activos | ~3B (segun identificador A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4, GPTQ con busqueda de exponente por bloque) para proyecciones de atencion, Gated DeltaNet y expertos enrutados; bf16 para embeddings, LM head, normas y gate de experto compartido |
| Idiomas soportados | no disponible (la evaluacion de cuantizacion cubre ingles y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con capas hibridas: la model card menciona 10 capas con atencion clasica (q, k, v, o) y 30 capas con Gated DeltaNet (q, k, v, z, a, b, output), lo que sugiere un diseno que combina atencion estandar con mecanismos recurrentes/lineales para reducir coste por token. Los expertos enrutados se distribuyen en 40 capas, y existe un experto compartido con su gate. No hay torre de vision en esta publicacion: el GGUF de origen solo contiene el modelo de lenguaje, por lo que debe cargarse con `AutoModelForCausalLM`. Tampoco incluye capa MTP (multi-token prediction).

El proceso de cuantizacion parte del archivo `Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Q8_K_P.gguf` (revision `f12a584f`), se descomprime a un checkpoint de referencia y se recuantiza con GPTQ y busqueda de exponente por bloque en formato bfloat4_b. No existe una version BF16 publicada de este fine-tune: la referencia para medir la degradacion es el checkpoint descomprimido del Q8_K_P. El fine-tune de HauhauCS elimina los rechazos del modelo base y, segun su propia model card, no aplica entrenamiento de rechazo adicional.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y coreano (los idiomas efectivamente evaluados; el resto no esta documentado).
- Razonamiento y resolucion de problemas de proposito general, heredados del modelo base Qwen3.6-35B-A3B.
- Generacion de codigo y matematicas, aunque no se publican resultados especificos en la informacion disponible.
- Modo sin censura: el fine-tune no aplica rechazo a peticiones, lo que permite respuestas sobre tematicas que el modelo base filtraria.
- Compatibilidad con el pipeline `text-generation` de transformers y con `apply_chat_template`.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma explicita en la model card, aunque se hereda del modelo base.
- Vision: no soportada en esta publicacion (el GGUF de origen no incluye torre de vision).

## Casos de uso

- Evaluacion de cuantizacion en hardware Tenstorrent: usar este checkpoint como referencia BFP4 frente a Q4_K_M y BF16 para medir KL y Top-1 en tareas de lenguaje, dado que la model card publica esas metricas sobre WikiText-2 y Wikipedia en coreano.
- Despliegue en aceleradores Tensix (Blackhole/Wormhole): cargar el modelo con el backend tt-metal/ttnn para ejecutar inferencia de un MoE de 35B en silicio abierto sin depender de GPU propietarias.
- Investigacion sobre formatos block floating point: comparar bfloat4_b con otros esquemas de 4 bits (AWQ, GPTQ clasico, Q4_K_M) en terminos de divergencia KL y acuerdo Top-1.
- Generacion de texto sin filtros editoriales: escenarios de investigacion en seguridad, red teaming o analisis de contenido donde se necesita un modelo que no rechace peticiones, siempre con salvaguardas propias.
- Prototipado de asistentes conversacionales en ingles y coreano: el modelo mantiene un Top-1 del 89,90 % frente a BF16 en esos idiomas, suficiente para tareas de chat no criticas.
- Fine-tuning posterior sobre el checkpoint cuantizado: al estar en formato transformers con safetensors, se puede adaptar con LoRA o QLoRA para dominios especificos, aunque la cuantizacion de 4 bits limita la calidad del ajuste.
- Inferencia en entornos con restricciones de memoria: el checkpoint BFP4 pesa 20,991 GB, lo que permite cargarlo en GPUs de 24 GB o en nodos Tensix con memoria limitada.

## Benchmarks y rendimiento

| Cuantizacion | Tamano (GB) | KL media a referencia | Top-1 (%) |
|---|---:|---:|---:|
| BFP4 (esta publicacion) | 20,991 | 0,04970 | 89,90 |
| Q4_K_M (referencia llama.cpp v0.9.0) | no disponible | 0,0421 | no disponible |
| Q4_K_M de HauhauCS | no disponible | no disponible | no disponible |

La evaluacion cubre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano) en texto plano. La KL media de esta publicacion es 1,18 veces la de Q4_K_M propio y 1,84 veces la del Q4_K_M de HauhauCS. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~21 GB en BFP4 (tamano reportado del checkpoint cuantizado); el repo completo ocupa 69,3 GB, por lo que hay que descargar solo los pesos necesarios.
- GPU recomendadas: no disponible de forma especifica; el checkpoint esta pensado para aceleradores Tenstorrent Tensix (Blackhole, Wormhole) con tt-metal/ttnn.
- Compatibilidad con GPU consumer: por tamano (~21 GB) cabria en RTX 3090/4090 (24 GB) en teoria, pero el formato bfloat4_b no es nativo de CUDA; requeriria de-cuantizacion a bf16, lo que elevaria el requisito a ~70 GB.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (segun el quickstart de la model card), backend tt-metal/ttnn para Tenstorrent. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B Uncensored BFP4 (esta ficha) | ~35B totales / ~3B activos | no disponible | BFP4 (bfloat4_b) | Apache 2.0 | Hugging Face |
| HauhauCS Qwen3.6-35B-A3B Uncensored Aggressive (GGUF) | ~35B / ~3B | no disponible | Q8_K_P, Q4_K_M y otras GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B / ~3B | no disponible | BF16 y cuantizaciones oficiales | Apache 2.0 | Hugging Face |

La diferencia clave frente a las alternativas es el formato: BFP4 para Tensix frente a GGUF (llama.cpp) o BF16 (transformers). La calidad de cuantizacion es ligeramente inferior a Q4_K_M (KL 0,0497 frente a 0,0421) pero el checkpoint es especifico para hardware Tenstorrent. El modelo base no tiene el fine-tune sin censura; HauhauCS ofrece el mismo fine-tune en GGUF y sin cuantizar a 4 bits.

## Limitaciones y advertencias

- Modelo sin censura: no aplica rechazos, por lo que puede generar contenido danino o inapropiado; es responsabilidad del despliegador anadir salvaguardas.
- Riesgo de alucinacion: inherente a modelos de lenguaje de este tamano; no hay evaluaciones de factualidad en la informacion disponible.
- Contexto: la longitud de contexto no se documenta en esta ficha; no asumir valores del modelo base sin verificar.
- Idiomas: solo se documenta evaluacion en ingles y coreano; el rendimiento en castellano no esta medido.
- Sin vision: la publicacion elimina la torre de vision del modelo base; no sirve para tareas imagen-texto pese al tag `image-text-to-text` del repositorio.
- Sin capa MTP: no se puede usar decodificacion especulativa basada en MTP con estos pesos.
- Formato no estandar: bfloat4_b no lo soportan los runtimes CUDA habituales; el uso en GPU requiere de-cuantizacion a bf16 y ~70 GB de memoria.
- Licencia Apache 2.0: permite uso comercial, pero el fine-tune sin censura puede incumplir politicas de proveedores o jurisdicciones; revisar terminos de uso.
- Proyecto comunitario no afiliado a Tenstorrent; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El quickstart de la model card apunta a un repositorio distinto (`hletrd/...`) del publicado bajo `Xylolabs/...`; verificar el identificador antes de cargar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base (fine-tune sin censura): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio referenciado en el quickstart: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio de Hugging Face)
- Tenstorrent (tt-metal): no se proporciona URL en la informacion disponible
