# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix es una distribucion cuantizada del modelo base Qwen/Qwen3.5-9B-Base, preparada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). No es un modelo nuevo ni un ajuste fino: es el mismo modelo base de 9.000 millones de parametros, con los pesos de atencion, MLP y DeltaNet convertidos a formatos de bloque en coma flotante (block floating point) BFP4 y BFP8, propios del hardware Tensix. El repositorio empaqueta cuatro variantes en carpetas separadas (bfp4, bfp4-packed, bfp8 y bfp8-packed) con el objetivo de reducir la huella de memoria y adaptar los tensores al formato de tile que consumen las NPU de Tenstorrent.

El modelo subyacente, Qwen3.5-9B-Base, es un transformer de 9B de parametros desarrollado por el equipo Qwen de Alibaba, publicado como modelo preentrenado (no instruction-tuned) bajo licencia Apache 2.0. La model card lo declara compatible con Transformers, vLLM y SGLang, y orienta su uso a ajuste fino, experimentos de aprendizaje en contexto y evaluacion. La cuantizacion de Xylolabs anade una capa de portabilidad hacia hardware alternativo a GPU, un nicho relevante para quienes buscan inferencia en NPU con menor consumo energetico o para investigacion sobre cuantizacion en formatos no estandar.

La relevancia de esta ficha radica en que documenta una ruta de despliegue poco comun: llevar un modelo de 9B a NPU Tensix con perdida de calidad medida (KL medio frente a BF16 de 0.02453 en BFP4 y 0.00064 en BFP8). El repositorio ocupa 46,4 GB en total y acumula 178 descargas, lo que indica un uso incipiente pero real dentro de la comunidad de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet (hibrida), segun nomenclatura del modelo base Qwen3.5; detalles completos no disponibles |
| Parametros totales | 9B (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en bloques Tensix; atencion/MLP/DeltaNet en BFP4 o BFP8, parametros a/b de DeltaNet en BFP8 para la variante BFP4, resto en bf16/float32 |
| Idiomas soportados | no disponibles (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4 y bfp8) y tiles Tensix empaquetados (bfp4-packed y bfp8-packed) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un transformer preentrenado de 9B de parametros. La model card del repositorio cuantizado menciona explicitamente capas de atencion, capas MLP y capas DeltaNet, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos DeltaNet (una familia de capas recurrentes lineales). No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, lo habitual es que no incluya ajuste por preferencias, y la propia model card indica que "no esta ajustado a instrucciones".

La innovacion tecnica de esta distribucion no reside en el entrenamiento sino en la cuantizacion. Xylolabs aplica cuantizacion de bloque en coma flotante (block floating point) compatible con el formato de tile de Tensix, con dos niveles: BFP4, que comprime atencion, MLP y DeltaNet a bfloat4_b dejando los parametros a/b de DeltaNet en bfloat8_b y el resto en bf16/float32, y BFP8, que lleva atencion, DeltaNet y MLP a bfloat8_b. La perdida de calidad se mide como divergencia KL media sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de 1,5 veces la referencia Q4_K_M. Las variantes packed almacenan los mismos valores como bytes de tile Tensix y se cargan con tensix-runner (commit 1cd8d64 o posterior); la verificacion tensor a tensor confirma identidad con las carpetas no empaquetadas salvo el signo del cero.

## Capacidades

- Generacion de texto autoregresiva: al ser un modelo base, continua texto y completa secuencias; no sigue instrucciones de forma nativa.
- Razonamiento y conocimiento general: hereda las capacidades del preentrenamiento de Qwen3.5-9B-Base, sin datos de benchmark publicados en esta ficha.
- Procesamiento de imagen y texto: la pipeline declarada es image-text-to-text, lo que indica soporte multimodal en el modelo base.
- Capas DeltaNet: mecanismo recurrente lineal que puede aportar eficiencia en secuencias largas, aunque no se detalla su comportamiento practico.
- Ajuste fino e investigacion: la model card del modelo base orienta su uso a fine-tuning y experimentos de aprendizaje en contexto.
- Tool calling y agentes: no disponible; al no estar ajustado a instrucciones, no se documenta soporte nativo de function calling ni razonamiento multi-paso.
- Multilingue: no disponible; la evaluacion KL cubre ingles y coreano, pero no se declara la lista de idiomas soportados.
- Modo thinking: no disponible; no se menciona en la informacion proporcionada.

## Casos de uso

- Ajuste fino supervisado sobre NPU Tensix: el modelo sirve como punto de partida para fine-tuning en hardware Tenstorrent, aprovechando la licencia Apache 2.0 y los formatos BFP4/BFP8 para reducir el consumo de memoria durante el entrenamiento o la evaluacion.
- Investigacion en cuantizacion de bloque: las cuatro variantes permiten comparar la degradacion de calidad entre BFP4 y BFP8 frente a BF16 mediante la metrica KL publicada, util para estudiar formatos no estandar en aceleradores.
- Despliegue de inferencia en Wormhole o Blackhole: con las carpetas packed y tensix-runner, el modelo se carga directamente en la NPU, lo que encaja en entornos donde no hay GPU disponible o se prioriza la eficiencia energetica.
- Generacion de texto y completado en pipelines de investigacion: al ser un modelo base, se puede usar para experimentos de continuacion de texto, evaluacion de perplejidad o generacion de datos sinteticos en ingles y coreano.
- Prototipado multimodal: la pipeline image-text-to-text sugiere uso en tareas que combinan imagen y texto, aunque la informacion disponible no detalla el formato de entrada ni la calidad en estas tareas.
- Validacion de portabilidad de modelos: util para equipos que quieren verificar que un modelo de 9B puede ejecutarse en NPU Tensix con una perdida de calidad medida y acotada, antes de comprometerse con un despliegue mayor.
- Educacion y experimentacion con hardware alternativo: el repositorio incluye scripts (pack_tensix.py, verify_grid.py) que permiten reproducir el empaquetado y la verificacion tensor a tensor, lo que facilita su uso en docencia o laboratorios.

## Benchmarks y rendimiento

La informacion disponible incluye unicamente metricas de divergencia KL frente a BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano empaquetado (GB) | KL medio a BF16 | Cobertura de evaluacion |
|---|---|---|---|
| Xylolabs BFP4 (bfp4) | 7,965 | 0,02453 | 8.188 posiciones, ingles y coreano |
| Xylolabs BFP4 packed (bfp4-packed) | 9,377 | 0,02453 | identico a bfp4 |
| Xylolabs BFP8 (bfp8) | 11,422 | 0,00064 | 8.188 posiciones, ingles y coreano |
| Xylolabs BFP8 packed (bfp8-packed) | 12,833 | 0,00064 | identico a bfp8 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el destino es NPU Tensix; como referencia, el repositorio completo ocupa 46,4 GB y cada variante empaquetada va de 7,965 GB (BFP4) a 12,833 GB (BFP8 packed).
- GPU recomendadas: no disponible; el modelo esta pensado para Tenstorrent Wormhole y Blackhole. La model card muestra un ejemplo de carga con Transformers y dtype bfloat16, lo que implicaria del orden de 18 GB en memoria para los pesos en BF16, pero no se documentan requisitos de GPU.
- Compatibilidad con GPU de consumo: no confirmada; la carga en Transformers con bfloat16 podria caber en GPUs de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: tensix-runner (commit 1cd8d64 o posterior) para las carpetas packed; Transformers para las carpetas no empaquetadas; el modelo base declara compatibilidad con vLLM y SGLang.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix | 9B | no disponible | BFP4 / BFP8 | Apache 2.0 | NPU Tensix |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | BF16 (original) | Apache 2.0 | GPU / CPU |
| Alternativas de 9B en BFP4/BFP8 para Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste a instrucciones: no responde a ordenes ni sigue formatos conversacionales de forma fiable; requiere fine-tuning o prompting de continuacion.
- Perdida de calidad medible: la variante BFP4 presenta un KL medio de 0,02453 frente a BF16, muy superior al 0,00064 de BFP8; para tareas sensibles conviene BFP8 o el modelo original.
- Dependencia de hardware especifico: las carpetas packed solo se cargan con tensix-runner y NPU Tensix; fuera de ese ecosistema hay que usar las carpetas no empaquetadas o el modelo base.
- Idiomas no declarados: solo se evalua en ingles y coreano; el comportamiento en castellano no esta documentado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje preentrenados; no se han publicado evaluaciones de factualidad.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el archivo NOTICE y conviene revisar los terminos del modelo base y de los scripts incluidos.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar despliegues con ventanas largas sin consultar la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model card upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix/blob/main/LICENSE
