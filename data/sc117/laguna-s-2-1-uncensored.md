# SC117/Laguna-S-2.1-Uncensored

## Resumen

Laguna-S-2.1-Uncensored es un ajuste fino del modelo Laguna S 2.1 de poolside, un Mixture-of-Experts de aproximadamente 118.000 millones de parametros totales y unos 8.000 millones activos por token, orientado originalmente a programacion agentica y tareas de horizonte largo. El autor del ajuste es SC117, que aplica una edicion de comportamiento para reducir negativas ("uncensored") mediante la herramienta abliterix (Trial 16), un LoRA fusionado de vuelta a BF16 junto con un horneado de enrutadores de expertos de seguridad del MoE.

La relevancia actual de esta ficha esta en dos puntos: primero, es un ejemplo de redistribucion mediante receta de delta de bajo rango, ya que el repositorio no contiene los pesos completos sino un script `apply_recipe.py` que reconstruye el modelo desde su padre fijado (`poolside/Laguna-S-2.1`) con una tolerancia de +-1 ULP en BF16; segundo, permite evaluar el efecto de la abliteracion sobre un MoE de gran escala con modo de razonamiento intercalado con uso de herramientas, algo poco documentado en modelos de este tamano.

El modelo hereda la arquitectura del base: 48 capas con atencion GQA y atencion global/ventana deslizante en proporcion 1:3 (12 capas globales y 36 locales con ventana de 512), 256 expertos enrutados mas 1 compartido con top-10, y una ventana de contexto declarada de hasta aproximadamente 1 millon de tokens. Se distribuye bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion GQA y atencion global/ventana deslizante 1:3 |
| Parametros totales | ~118B |
| Parametros activos | ~8B por token |
| Longitud de contexto | Hasta ~1M tokens (declarado en la model card del base) |
| Tipos de cuantizacion | BF16 en este repo (via receta delta); GGUFs APEX I-tier con imatrix en el repo hermano |
| Idiomas soportados | No disponible (la model card indica "English" en la cabecera visual) |
| Licencia | OpenMDW-1.1 (etiqueta `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors BF16 (46 shards, ~219 GB) reconstruidos mediante `recipe/` + `apply_recipe.py`; GGUF en repo hermano |

## Arquitectura y entrenamiento

El modelo base es un MoE de ~118B totales con ~8B activos por token. Usa enrutamiento token-choice con puertas softplus, 256 expertos enrutados mas 1 experto compartido y top-10 por token. La pila tiene 48 capas: 12 de atencion global y 36 de atencion local con ventana deslizante de 512 tokens, en proporcion 1:3, con GQA. El contexto maximo declarado alcanza aproximadamente 1M tokens. El modelo base soporta un modo de razonamiento nativo (etiquetas think) que puede intercalarse con llamadas a herramientas.

El ajuste de SC117 no reentrena desde cero: parte de los pesos oficiales de `poolside/Laguna-S-2.1` y aplica una edicion de comportamiento con abliterix (Trial 16), ejecutada sobre una ruta de busqueda en 4 bits con ROCm + bitsandbytes, seleccionando un LoRA que despues se fusiona en streaming de vuelta a BF16, junto con un horneado de enrutadores de expertos de seguridad del MoE. Ademas, se restauro el modo de razonamiento eliminando la anulacion forzada a `false` que se habia introducido en la plantilla de chat durante la abliteracion. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion de su dataset, ni sobre si se uso RLHF o DPO.

La distribucion es una "recipe-only release": para ahorrar almacenamiento, los archivos de pesos del repositorio se sustituyeron por una receta de delta de bajo rango (`recipe/` + `apply_recipe.py`). La reconstruccion desde el padre fijado coincide con la publicacion original dentro de +-1 ULP en BF16, aunque los hashes de archivo difieren (ver `recipe/verify-report.json`).

## Capacidades

- Generacion de texto conversacional en ingles (idioma declarado en la cabecera de la model card).
- Programacion agentica y tareas de horizonte largo, que es el proposito declarado del modelo base.
- Razonamiento nativo con etiquetas think, restaurado tras la abliteracion y opcionalmente intercalado con uso de herramientas.
- Uso de herramientas y function calling (capacidad heredada del base; no se detalla el protocolo en la informacion disponible).
- Razonamiento multi-paso y flujos de agente gracias a la ventana de contexto de hasta ~1M tokens.
- Comportamiento con tasa de negativa reducida ("uncensored") tras la fusion de abliterix Trial 16, con los riesgos asociados que se detallan mas abajo.
- Capacidades multilingues: no disponible (la etiqueta de idiomas del repo figura como no disponible; la model card solo menciona ingles).

## Casos de uso

- Programacion asistida en IDE: el modelo puede mantener conversaciones largas sobre un repositorio completo aprovechando la ventana de hasta ~1M tokens y el modo de razonamiento intercalado con llamadas a herramientas para leer y editar archivos.
- Agentes de codigo en pipelines de CI/CD: el soporte de uso de herramientas y el razonamiento multi-paso permiten encadenar inspeccion de errores, propuesta de parche y verificacion dentro de un bucle automatizado.
- Refactorizacion de bases de codigo extensas: la combinacion de atencion global cada tres capas y ventana deslizante de 512 reduce el coste frente a atencion completa, lo que hace viable procesar contextos muy largos en tareas de analisis estatico o migracion.
- Evaluacion de robustez y seguridad de modelos: al ser un ajuste abliterado, es util como referencia para medir cuanto cambia la tasa de negativa y la calidad del razonamiento tras la edicion, comparandolo con el base `poolside/Laguna-S-2.1`.
- Investigacion sobre MoE a gran escala: el modelo permite estudiar el efecto de fusionar LoRA en un MoE de 256 expertos y de hornear enrutadores de seguridad, con un protocolo de reconstruccion verificable (receta delta con tolerancia de +-1 ULP).
- Despliegue en entornos con GPU de gran memoria: para inferencia BF16 se requiere hardware de clase H100/A100 multi-GPU; para entornos mas modestos existe la alternativa GGUF APEX en el repo hermano.
- Generacion de contenido sin filtros de rechazo: escenarios creativos o de analisis donde las negativas del modelo base son un obstaculo, siempre que se asuma la responsabilidad legal y etica del uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 219 GB solo en pesos (46 shards), mas memoria para KV cache; con contexto de 1M tokens el coste de KV cache es muy elevado y no se ha publicado una cifra concreta.
- GPU recomendadas: para BF16 completo, configuraciones multi-GPU de clase H100 o A100 (por ejemplo, 4x H100 80 GB o 8x A100 80 GB); no cabe en una unica GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB en BF16; para consumer hay que recurrir a los GGUFs cuantizados del repo hermano `SC117/Laguna-S-2.1-Uncensored-APEX-GGUF`, cuyos requisitos exactos no se detallan en la informacion disponible.
- Opciones de despliegue: transformers con `trust_remote_code` (el repo usa `custom_code`); llama.cpp/Ollama mediante los GGUFs APEX del repo hermano; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SC117/Laguna-S-2.1-Uncensored | ~118B totales / ~8B activos | ~1M | OpenMDW-1.1 | Hugging Face, receta delta + GGUF hermano | Ajuste abliterado Trial 16 sobre Laguna S 2.1 |
| poolside/Laguna-S-2.1 | ~118B totales / ~8B activos | ~1M | OpenMDW-1.1 | Hugging Face (modelo base oficial) | Modelo original sin edicion de comportamiento; requiere parent fijado para reconstruir el ajuste |
| SC117/Laguna-S-2.1-Uncensored-APEX-GGUF | ~118B totales / ~8B activos (cuantizado) | ~1M | OpenMDW-1.1 | Hugging Face | Version GGUF APEX I-tier con imatrix del mismo merge |

Otros modelos comparables de la misma categoria (MoE de ~100B-120B activos orientados a agentes y codigo): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce la tasa de negativa pero no elimina la posibilidad de generar contenido danino, sesgado o ilegal; el autor advierte que el modelo puede producir contenido sensible.
- Al ser un ajuste sin evaluacion publicada en este repo, se desconoce el impacto de la edicion sobre el rendimiento en tareas de programacion, razonamiento y uso de herramientas respecto al base.
- Riesgo de alucinacion: no hay datos especificos para este ajuste; se hereda el comportamiento del modelo base, que tampoco esta documentado en la informacion disponible.
- Idiomas: la model card solo declara ingles; el soporte multilingue no esta confirmado.
- Contexto: la ventana de ~1M tokens es una declaracion del base; no hay mediciones publicadas de degradacion a larga distancia para este ajuste.
- Licencia: OpenMDW-1.1 con etiqueta `other`; hay que revisar los terminos en openmdw.ai y las condiciones de poolside antes de uso comercial.
- La distribucion es una receta delta: los pesos no estan en el repo y hay que ejecutar `apply_recipe.py` con el modelo padre fijado; los hashes difieren del lanzamiento original (coincidencia de +-1 ULP en BF16).
- El repositorio usa `custom_code` y requiere `trust_remote_code` en transformers, lo que implica ejecutar codigo del autor.
- El bloque de la model card original con la plantilla de chat no esta completo en la informacion disponible; conviene revisar la plantilla final antes de desplegar el modo de razonamiento.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/SC117/Laguna-S-2.1-Uncensored
- Modelo base: https://huggingface.co/poolside/Laguna-S-2.1
- Repo hermano GGUF: https://huggingface.co/SC117/Laguna-S-2.1-Uncensored-APEX-GGUF
- Herramienta abliterix: https://github.com/wuwangzhang1216/abliterix
- Herramienta APEX: https://github.com/mudler/apex-quant
- Licencia OpenMDW-1.1: https://openmdw.ai/
- Documentacion en chino (referenciada en la model card): https://huggingface.co/SC117/Laguna-S-2.1-Uncensored/blob/main/README_zh.md
