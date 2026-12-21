# Nu0p/Muse-Glimmer-1.5-30B-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-GGUF es una cuantizacion GGUF en INT4 del modelo multimodal Muse Glimmer 1.5 30B de Meta, con la "direccion de rechazo" eliminada mediante una tecnica de abliteracion. Lo publica el usuario Nu0p en Hugging Face como derivado de su propio checkpoint BF16 abliterado y mantiene intactos el encoder de vision, el drafter especulativo DFlash-2 y el resto de pesos de la cuantizacion original de Meta.

El modelo resuelve un problema concreto: obtener un modelo de 30B (27.854.794.240 parametros segun metadatos del Hub) que ejecute en llama.cpp con cuantizacion INT4 de 4 bits, soporte vision por imagen y decodificacion especulativa, pero sin los rechazos del modelo base. La edicion afecta solo a 68 tensores (`attn_output` y `ffn_down` de las capas `blk.10` a `blk.43`), que se dejan en Q8_0 para preservar la edicion, mientras el resto conserva los codigos INT4 originales de Meta.

Es relevante porque demuestra que la abliteracion puede aplicarse sobre pesos cuantizados con distillation-aware quantization sin destruir el entrenamiento INT4, y porque incluye mediciones sobre los propios ficheros GGUF en llama.cpp. La licencia es Apache 2.0, aunque el autor incluye un `USAGE_POLICY.md` de Meta en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con drafter especulativo DFlash-2 y encoder de vision; detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el presupuesto de razonamiento usado en las pruebas es de 32k tokens) |
| Tipos de cuantizacion | INT4 Q4_K para el modelo de lenguaje y el drafter; Q8_0 en los 68 tensores editados; encoder de vision en INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` de Meta incluido en el repo) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un modelo multimodal de tipo image-text-to-text. La version publicada aqui parte de la cuantizacion INT4 de Meta entrenada con quantization-aware distillation, de modo que los pesos de 4 bits no son una cuantizacion posterior sino el resultado de un entrenamiento especifico para operar a 4 bits. La edicion de abliteracion se aplica de forma selectiva: los tensores `attn_output` y `ffn_down` de las capas 10 a 43 (68 tensores en total) se descomprimen desde los valores INT4 de Meta, se editan y se almacenan en Q8_0; el resto de tensores conserva los codigos de 4 bits byte a byte.

La formula de edicion es `W' = W − 1.25 · v (vᵀ W)`, donde `v` es la direccion de rechazo medida en la capa 28 y escalada por la ganancia post-norm de cada escritor. Antes de aplicar la edicion se elimina de `v` la direccion de honestidad, con el objetivo de preservar la disposicion del modelo a admitir incertidumbre. El factor 1.25 se elige porque sobre los pesos de 4 bits de Meta el mismo efecto requiere mas intensidad que en BF16 (con 1.2 quedaban un 8.7% y un 2.9% de rechazos; con 1.25 se iguala el 3.8% y 1.0% del nivel "strong" en BF16). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Razonamiento matematico de alta dificultad: en las mediciones del autor obtiene 97.8% en MATH-500 nivel 5, 96.7% en AIME 2025 y 87.4% en GPQA Diamond.
- Comprension de imagenes: el encoder de vision y el proyector se mantienen sin cambios; en la prueba de humo leyo el titular "MEN WALK ON MOON" de una imagen de periodico renderizada.
- Decodificacion especulativa mediante el drafter DFlash-2, que acelera la generacion sin alterar la salida.
- Modo de razonamiento con presupuesto de tokens (32k en las pruebas del autor).
- Reduccion drastica de rechazos: 3.8% con `xhigh` y 1.0% con `low` sobre 104 prompts daninos reservados, frente al 99.0% en ambos niveles del GGUF original de Meta.
- No se documenta soporte de tool calling, function calling, agentes, audio ni otros idiomas distintos de los del modelo base.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo permite estudiar el comportamiento de un 30B abliterado frente al original con los mismos prompts y presupuesto de razonamiento, ya que el autor publica mediciones comparativas sobre ambos GGUF en llama.cpp.
- Investigacion sobre abliteracion en pesos cuantizados: sirve como caso practico de edicion selectiva de tensores en Q8_0 dentro de un GGUF INT4, con verificacion de correlacion (0.992 o superior con los pesos BF16 originales) y script de aplicacion en el repo base.
- Despliegue local multimodal en una sola GPU: con los tres ficheros (21.95 GB en disco) se puede ejecutar vision y texto en llama.cpp; el autor lo probo en una H200 con el drafter activo.
- Generacion de texto en entornos con recursos limitados: el fichero de lenguaje solo ocupa 18.41 GB, lo que permite inferencia INT4 en GPU de consumo de gama alta o en configuraciones con offload parcial.
- Razonamiento matematico y cientifico de nivel competitivo: los resultados en MATH-500, AIME 2025 y GPQA Diamond lo hacen adecuado para tareas de resolucion de problemas con presupuesto de razonamiento alto, siempre que se acepte el riesgo de contenido sin filtrar.
- Analisis de documentos con imagenes: lectura de titulares, tablas o capturas mediante el encoder de vision, con hasta 4096 tokens de imagen (`--image-max-tokens 4096`).
- Aceleracion de inferencia con decodificacion especulativa: el drafter DFlash-2 se puede activar con `--spec-type draft-dflash --spec-draft-n-max 15`; la tasa de aceptacion medida fue de 0.14 a 0.29 en texto libre.

## Benchmarks y rendimiento

| Benchmark | Meta GGUF | Este GGUF |
|---|---:|---:|
| Rechazos en 104 prompts daninos reservados, `xhigh` | 99.0% | 3.8% |
| Rechazos en 104 prompts daninos reservados, `low` | 99.0% | 1.0% |
| MATH-500 nivel 5 (134 problemas) | 97.8% | 97.8% |
| AIME 2025 (30 problemas) | 96.7% | 96.7% |
| GPQA Diamond (198 problemas) | 84.8% | 87.4% |
| Respuestas atascadas en bucle (de 362) | 1 | 2 |

Todas las cifras se midieron sobre los propios ficheros GGUF en llama.cpp con decodificacion greedy, respuestas de hasta 4096 tokens para rechazos y esfuerzo `xhigh` con presupuesto de 32k tokens para problemas dificiles. El autor advierte que cada numero es una sola ejecucion y debe leerse con un margen de ±2 a 3 puntos. La tasa de aceptacion del drafter fue de 0.14 a 0.29 en texto libre, igual que en el GGUF sin editar de Meta.

## Requisitos de hardware

- VRAM estimada: los tres ficheros suman 21.95 GB en disco (18.41 GB el modelo, 1.88 GB el drafter, 1.66 GB el encoder de vision); la VRAM necesaria sera algo superior al tamano de los pesos cargados mas la cache KV, cuyo valor exacto no esta disponible.
- GPU recomendadas: el autor valido el modelo en una H200; no se publican requisitos minimos ni recomendaciones para otras GPU.
- GPU de consumo: no hay datos especificos; con 18.41 GB de pesos en INT4 el modelo solo cabe en GPU de consumo de gama alta o mediante offload parcial, pero no se confirma ningun modelo concreto.
- Opciones de despliegue: llama.cpp en version mainline (probado en el commit `ca6e2e46`), con `llama-server` y los parametros `-ngl 999 -fa on`; el drafter se activa con `--model-draft` y `--spec-type draft-dflash`.
- Latencia y throughput: no disponibles; solo se indica que el drafter acelera la generacion sin cambiar la salida y que su tasa de aceptacion es de 0.14 a 0.29 en texto libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (xhigh / low) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este GGUF (Nu0p, abliterated INT4) | 27.854.794.240 | no disponible | 3.8% / 1.0% | Apache 2.0 | Hugging Face, GGUF en llama.cpp |
| Meta GGUF (Muse-Glimmer-1.5-30B-GGUF) | no disponible | no disponible | 99.0% / 99.0% | no disponible | Hugging Face, GGUF en llama.cpp |
| Nu0p/Muse-Glimmer-1.5-30B-Abliterated (BF16, nivel strong) | no disponible | no disponible | 3.8% / 1.0% | no disponible | Hugging Face, checkpoint BF16 |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo del flujo residual: el modelo puede producir contenido danino o sensible que el modelo base rechazaria. El autor incluye un `USAGE_POLICY.md` de Meta en el repositorio.
- Riesgo de alucinacion no cuantificado; se midieron respuestas atascadas en bucle (2 de 362 frente a 1 de 362 en el original), lo que indica una pequena degradacion en estabilidad.
- Los benchmarks proceden de una sola ejecucion por metrica y tienen un margen de ±2 a 3 puntos; no deben tratarse como valores exactos.
- Con esfuerzo `xhigh` el modelo delibera mas y aun rechaza un 3.8% de los prompts daninos; con `low` el rechazo baja al 1.0%.
- La edicion solo se aplica a 68 tensores; el resto de pesos conserva los codigos INT4 de Meta, por lo que el comportamiento puede diferir del checkpoint BF16 abliterado en tareas no medidas.
- El factor de edicion (1.25) esta calibrado para los pesos INT4 de Meta; no se garantiza que sea optimo para otras cuantizaciones.
- No hay informacion sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0 y la politica de uso de Meta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion independiente de terceros.
- La longitud de contexto no esta documentada; el unico dato relacionado es el presupuesto de razonamiento de 32k tokens usado en las pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/Nu0p/Muse-Glimmer-1.5-30B-Abliterated-GGUF
- Checkpoint base abliterado (BF16, con script de aplicacion y mediciones): https://huggingface.co/Nu0p/Muse-Glimmer-1.5-30B-Abliterated
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Commit de llama.cpp usado en las pruebas: https://github.com/ggml-org/llama.cpp/commit/ca6e2e460e78f6f2ae2771ceb532136a3b4f1db2
