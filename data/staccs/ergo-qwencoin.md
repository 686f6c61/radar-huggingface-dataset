# staccs/Ergo-Qwencoin

## Resumen

Ergo-Qwencoin es un checkpoint cuantizado en MXFP4 del modelo base Amazon-FMR/Ergo, publicado por el usuario staccs en Hugging Face. Se trata de un modelo de generación de texto con arquitectura de mezcla de expertos (MoE) y un total de 1.105.550.933.760 parámetros (aproximadamente 1,1 billones), lo que lo sitúa en la categoría de modelos masivos. El repositorio ocupa 631,7 GB y los pesos se distribuyen en 65 shards de safetensors en formato MXFP4 (583,1 GiB de pesos).

La model card es explícitamente un "open bake": un artefacto de trabajo en el que el autor reconoce que el circuito que da nombre al modelo (Qwencoin) no está demostrado en los pesos de este commit. El modelo se presenta como un derivado del Ergo de Amazon-FMR, con soporte declarado para tool calling, razonamiento multi-paso y un contrato de plantilla de chat que inyecta 60 herramientas. La relevancia actual es limitada: no hay benchmarks publicados, el estado de la compuerta de validación es mayoritariamente "pendiente" o "fallido", y el propio autor retira afirmaciones anteriores sobre circuitos embebidos.

A efectos prácticos, es un modelo de investigación con un estado de validación incompleto, orientado a un público muy específico (desarrolladores que siguen el proyecto Ergo y su ecosistema de herramientas aichat.fyi), no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia ErgoForCausalLM (model_type: ergo) |
| Parámetros totales | 1.105.550.933.760 (1,1 billones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (8-bit según tags); no hay GGUF en el repositorio |
| Idiomas soportados | inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (mxfp4), 65 shards, 583,1 GiB |
| Modelo base | Amazon-FMR/Ergo |
| Repositorio | 631,7 GB |
| Descargas | 948 |
| Librería | transformers |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de la familia ErgoForCausalLM, con un enrutador aprendido que selecciona expertos por token. El checkpoint es una cuantización MXFP4 del modelo base Amazon-FMR/Ergo, no un reentrenamiento: la model card indica "stock base" y "abliterated: no", y el índice `model.safetensors.index.json` se mantiene idéntico al del modelo base (1275 tensores en 65 shards). Existe además un índice `model.merged.safetensors.index.json` con una vista unificada de 66 shards y 1527 tensores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona decodificación especulativa mediante un método denominado DSPARK, con un modelo borrador separado (`staccs/Ergo-dspark-Qwencoin`) y 8 tokens especulativos, pero no aporta métricas de aceleración ni de calidad. La innovación declarada (circuitos SHA-256, QWork/1 y Leanify/1 embebidos en los pesos) está explícitamente retirada para este commit: la fila `forward-reads-circuit` de la compuerta figura como "fail" y el autor afirma que "una tarjeta no hace un bake; la pasada forward sí".

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso y codificación (tags `coding`, `moe`, `conversational`).
- Tool calling / function calling: la plantilla de chat inyecta 60 herramientas que cubren, según el autor, 261 acciones atómicas (178 de solo lectura y 83 de escritura), incluidas funciones criptográficas (`double_sha256`, `verify_pow`), de lectura de mercado y de transporte.
- Framing de pensamiento y ejecución multi-salto mediante etiquetas de control (`<ctrl0>` a `<ctrl4>`, `<ctrl100>`), que corresponden a las etiquetas think del modelo base.
- Capacidades multilingües: solo inglés declarado.
- Modo de uso activo "mid-thought" con directivas inyectadas por la plantilla de chat cuando no se pasan herramientas.
- Compatibilidad con endpoints y con vLLM y SGLang (incluida decodificación especulativa DSPARK).

## Casos de uso

- Investigación sobre cuantización MXFP4 a gran escala: sirve para estudiar cómo se comporta un MoE de 1,1 billones de parámetros cuantizado a 4 bits en precisión mixta, comparando la salida con el modelo base sin cuantizar.
- Evaluación de plantillas de chat con inyección de herramientas: el contrato de `chat_template.jinja` permite probar cómo un modelo masivo maneja 60 definiciones de herramientas y el framing multi-salto en un único turno.
- Pruebas de decodificación especulativa: el par modelo-objetivo y modelo-borrador DSPARK permite medir la tasa de aceptación y el throughput en vLLM o SGLang en entornos de laboratorio.
- Estudio de integridad de pesos: los índices de safetensors (base y merged) permiten auditar la correspondencia entre shards y verificar que un cargador estándar no produce errores de claves inesperadas.
- Reproducción de la compuerta de validación: desarrolladores que quieran cerrar las filas pendientes (`stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`) pueden usar el repositorio como banco de pruebas.
- Docencia sobre riesgos de model cards: es un caso real de artefacto cuyo nombre y afirmaciones no están respaldados por los pesos, útil para enseñar a distinguir un checkpoint validado de un "open bake".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el propio autor indica que el checkpoint MXFP4 (585,1 GiB en total) no cabe en 24 GB, ni en 36 GB, ni en 128 GB (Strix Halo). Requiere un entorno multi-GPU de gama alta.
- GPU recomendadas: no especificadas; por el tamaño, se necesitan clústeres con GPUs de数据中心 (A100, H100) repartidas en varios nodos. No cabe en ninguna GPU de consumo.
- Despliegue: transformers y vLLM con safetensors; SGLang con decodificación especulativa DSPARK. No hay GGUF en el repositorio, por lo que llama.cpp y Ollama no son opciones directas.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con loaders en PRs abiertos y sin ningún token generado todavía desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Ergo-Qwencoin | 1,1 B (MoE, MXFP4) | no disponible | other | Hugging Face, safetensors | Compuerta de validación incompleta |
| Amazon-FMR/Ergo (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo original sin cuantizar |
| Alternativas de ~1 B parámetros | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría; los modelos de un billón de parámetros son escasos y no se han proporcionado datos de terceros.

## Limitaciones y advertencias

- El circuito Qwencoin, SHA-256, QWork/1 y Leanify/1 no está demostrado en los pesos de este commit; el autor retira las afirmaciones anteriores.
- La compuerta de validación tiene filas en estado "pending" y una en "fail" (`forward-reads-circuit`); no hay evidencia de que el modelo cargue correctamente con `from_pretrained` (no existe STOCK-LOAD.json).
- No hay benchmarks ni métricas de calidad, latencia o throughput publicadas.
- Solo soporta inglés; no hay datos sobre sesgos, pero al ser un derivado de un modelo base no documentado, el riesgo de sesgo y alucinación es desconocido.
- Licencia "other": no se detallan los términos, por lo que el uso comercial requiere revisión legal explícita.
- El tamaño (585 GiB) impide el despliegue en hardware de consumo y en nodos de 128 GB.
- La plantilla de chat inyecta directivas y 60 herramientas por defecto; un uso sin herramientas (`tools=[]`) cambia el comportamiento respecto al modelo base.
- No hay GGUF ni soporte para llama.cpp/Ollama en el repositorio.
- El estado "open bake" implica que el artefacto puede cambiar sin aviso y que las afirmaciones de la tarjeta no constituyen garantía de funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Ergo-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Modelo borrador DSPARK: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Paper, blog o demo: no disponible
