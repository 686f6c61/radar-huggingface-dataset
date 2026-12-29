# SC117/Ornith-1.0-35B-Heretic-MTP

## Resumen

Ornith-1.0-35B-Heretic-MTP es una derivacion experimental del modelo Ornith-1.0-35B de DeepReinforce AI, construido sobre la arquitectura Qwen3.5 MoE y orientado a codigo agentico. La variante ha sido publicada por el usuario SC117 y consiste en la fusion en pesos BF16 de la LoRA seleccionada "Heretic 1.4.0 Trial 63" del proyecto Heretic, un conjunto de herramientas para modificar el comportamiento de rechazo de modelos alineados. Ademas, incorpora una cabeza MTP (multi-token prediction) compatible de Qwen3.5, un proyector de vision en BF16 para capacidades multimodales y cuantizaciones GGUF mixtas denominadas APEX.

El modelo mantiene 35B parametros totales con 3B activos por token gracias a un diseno MoE de 256 expertos (8 activos) repartidos en 40 capas transformer mas una capa MTP adicional. Su ventana de contexto alcanza los 262.144 tokens, lo que le habilita para tareas de codigo sobre repositorios extensos y flujos agenticos de multiples pasos. La licencia MIT facilita el uso comercial, aunque al tratarse de un modelo con el comportamiento de rechazo modificado, el autor advierte explicitamente de que puede diferir del original en situaciones sensibles.

Esta subida tiene una particularidad tecnica relevante: es una "recipe-only release". Es decir, los pesos completos no se almacenan en el repositorio; en su lugar se publica una receta de delta de bajo rango (`recipe/` y `apply_recipe.py`) que permite reconstruir el modelo a partir del padre fijado, con una divergencia inferior a 1 ULP en BF16 respecto a la publicacion original. El tamano del repositorio es de 71,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE multimodal (transformer, 40 capas + 1 capa MTP) |
| Parametros totales | 35B |
| Parametros activos | 3B por token (256 expertos, 8 activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF mixtas APEX; BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors BF16 (17 shards), GGUF, receta de delta de bajo rango para reconstruccion |
| Modelo base | deepreinforce-ai/Ornith-1.0-35B (tags tambien referencian ornith-ai/Ornith-1.0-35B) |
| Proyector de vision | BF16, incluido en el repositorio |
| Cabeza MTP | Qwen3.5 MTP compatible (1 capa) |
| Nº de tensores BF16 | 785 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 MoE del modelo base Ornith-1.0-35B de DeepReinforce AI. Se trata de un transformer de mezcla de expertos con 40 capas, 256 expertos por capa y 8 activos por token, lo que da un ratio de activacion bajo (3B de 35B) y favorece la eficiencia en inferencia frente a modelos densos equivalentes. Sobre la torre de lenguaje se anade una cabeza MTP (multi-token prediction) compatible que permite decodificacion especulativa, y un proyector de vision BF16 que habilita el procesamiento de imagenes junto a texto.

La innovacion principal de esta variante concreta es la fusion en pesos BF16 de una LoRA generada con Heretic 1.4.0 (Trial 63). Heretic es un proyecto de codigo abierto destinado a reducir los mecanismos de rechazo aprendidos durante el ajuste por alineamiento; el resultado es un modelo cuya politica de respuesta se desvia deliberadamente de la del padre en prompts sensibles. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos, la composicion del corpus ni si se emplearon tecnicas de RLHF, DPO o similares. Tampoco se han publicado detalles sobre el metodo de cuantizacion mixta APEX mas alla de que produce GGUFs mixtos.

Adicionalmente, la publicacion es de solo receta: los pesos se obtienen aplicando un delta de bajo rango sobre el modelo padre fijado (`python apply_recipe.py --out ./rebuilt`). El autor indica que el proceso reproduce la version original con una discrepancia inferior a 1 ULP en BF16, aunque los hashes de fichero no coinciden.

## Capacidades

- Generacion de texto conversacional multirrol, con soporte de razonamiento explicito (reasoning) segun los tags del modelo.
- Enfoque declarado en codigo agentico (tag `agentic-coding`): tareas de programacion, gestion de repositorios y flujos multi-paso.
- Capacidades multimodales imagen-texto (pipeline `image-text-to-text` y proyector de vision BF16 incluido).
- Decodificacion especulativa via cabeza MTP compatible de Qwen3.5, orientada a reducir latencia en generacion autoregresiva.
- Ventana de contexto de hasta 262.144 tokens para documentos e historiales extensos.
- Soporte de tool calling y function calling derivado de la familia Qwen3.5 MoE (aunque el modelo card no lo detalla explicitamente).
- Comportamiento de rechazo modificado mediante la LoRA Heretic, pensado para reducir negativas ante prompts legitimos.

## Casos de uso

- Asistencia de refactorizacion sobre repositorios grandes: la ventana de 262.144 tokens permite cargar multiples ficheros y dependencias en un mismo contexto, manteniendo coherencia entre cambios.
- Agentes de codigo autonomos: el modo agentic y la prediccion multi-token reducen la latencia en bucles de planificacion-ejecucion tipicos de pipelines CI/CD.
- Atencion al cliente tecnica sobre documentacion extensa (manuales, runbooks, tickets historicos): el contexto largo permite incluir el corpus completo sin truncamiento agresivo.
- Analisis multimodal de capturas e interfaces: el proyector de vision BF16 permite procesar imagenes de portales administrativos o dashboards junto a texto de consulta.
- Generacion especulativa en produccion: la cabeza MTP es compatible con motores que implementan decoding especulativo (por ejemplo, vLLM con soporte MTP), mejorando el throughput de generacion.
- Evaluacion de seguridad y robustez de alineamiento: al ser una variante con rechazo reducido, sirve como referencia en estudios comparativos de comportamiento entre modelos originales y derivados.
- Prototipado en local de modelos MoE grandes: las cuantizaciones GGUF mixtas APEX permiten ejecutar en GPU de consumo y equipos con memoria limitada frente al BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye cifras de MMLU, HumanEval, GSM8K ni equivalentes, ni comparativas cuantitativas con el modelo base ni con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB mas el overhead de activaciones, KV cache y proyector de vision; en la practica se necesita 80 GB o mas por GPU o reparto multi-GPU.
- Cuantizaciones GGUF APEX mixtas: reducen el requisito tipicamente a rangos entre 20 y 40 GB segun precision efectiva, aunque no se han publicado cifras concretas.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 en una sola tarjeta; configuraciones tensor-parallel en 2x A100 40 GB o 2x RTX 4090 24 GB para cuantizaciones.
- GPU de consumo: el modelo no cabe en una RTX 4090 en BF16; en GGUF cuantizado puede ejecutarse en GPUs de 24 GB o en configuraciones CPU+GPU con llama.cpp, siempre con degradacion de velocidad en capas no residentes.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp / Ollama para GGUF APEX, vLLM y TGI para BF16 en produccion; la cabeza MTP es aprovechable en motores con decoding especulativo.
- Latencia y throughput: no disponibles; el ratio de 3B activos por token sugiere throughput alto frente a un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-35B-Heretic-MTP (esta ficha) | 35B totales / 3B activos | 262.144 tokens | no disponible | MIT | HF, solo receta de reconstruccion |
| Ornith-1.0-35B (base) | 35B totales / 3B activos | 262.144 tokens | no disponible | MIT (via LICENSE del padre) | HF, pesos completos |
| Qwen3.5 MoE (familia original) | segun variante | segun variante | no disponible | no disponible | HF |
| Otros MoE de rango 30-40B con contexto largo | ~30-40B totales | 128k-256k | no disponible | mixtas | HF |

Los datos de Qwen3.5 MoE y de modelos alternativos concretos no estan disponibles en la informacion proporcionada, de modo que no es posible presentar una comparativa numerica de rendimiento.

## Limitaciones y advertencias

- Comportamiento alterado por diseno: la LoRA Heretic modifica la politica de rechazo; el autor advierte de que el modelo puede comportarse de forma distinta al original y requiere evaluacion antes de produccion.
- Riesgo de alucinacion: como cualquier LLM generativo, puede inventar codigo, referencias o hechos; en contextos largos el riesgo no desaparece y conviene validar salidas.
- Reconstruccion obligatoria: los pesos no se distribuyen directamente; hay que ejecutar `apply_recipe.py` contra el padre fijado, con riesgo de divergencia menor (sub-ULP) y hashes distintos al release original.
- Idiomas soportados no documentados: no hay lista oficial de idiomas; la model card aparece solo en ingles y chino (README_zh.md), sin confirmarse cobertura multilingue.
- Ausencia de benchmarks: no existen cifras publicadas de evaluacion que faciliten comparar con alternativas.
- Dependencia del modelo padre: cualquier cambio o retirada del modelo Ornith-1.0-35B afecta a la reproducibilidad de esta variante.
- Licencia MIT declarada, pero con `license_link` apuntando al LICENSE del padre; conviene verificar terminos antes de uso comercial.
- Sin informacion sobre el dataset de entrenamiento ni sobre sesgos; no es posible garantizar cobertura equitativa en dominios sensibles.
- Repositorio de 71,9 GB principalmente por GGUFs mixtos y ficheros auxiliares; las cuantizaciones concretas no estan detalladas en la informacion disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SC117/Ornith-1.0-35B-Heretic-MTP
- Modelo base (referencia en la ficha): https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B
- Modelo base (tag alternativo): https://huggingface.co/ornith-ai/Ornith-1.0-35B
- LICENSE citado por el autor: https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B/blob/main/LICENSE
- Repositorio Heretic: https://github.com/p-e-w/heretic
- README en chino: https://huggingface.co/SC117/Ornith-1.0-35B-Heretic-MTP/blob/main/README_zh.md
