# onemunanoyo/gemma4-E2B-Abliterated-V2-GGUF

## Resumen

`gemma4-E2B-Abliterated-V2-GGUF` es una distribucion en formato GGUF del modelo `google/gemma-4-E2B-it` a la que se ha aplicado una tecnica de "abliteration" (modificacion de pesos para reducir rechazos) y que se publica como version V2, con el objetivo declarado de reducir significativamente las negativas del modelo cuando el modo de razonamiento (etiquetas think) esta activo. Lo mantiene el usuario `onemunanoyo` en Hugging Face y se distribuye bajo licencia Apache-2.0.

El modelo base es de tipo multimodal (etiqueta `image-text-to-text`), con unos 4.628.569.635 parametros segun los metadatos del Hub, y esta orientado a generacion de texto conversacional en ingles y japones. El repositorio ocupa 22,5 GB e incluye cuatro cuantizaciones GGUF (BF16, Q8_0, Q6_K y Q4_K_M) mas un proyector de vision en BF16 (`mmproj`) necesario para la entrada de imagen.

Su relevancia practica es acotada pero concreta: ofrece una alternativa "sin filtros" del modelo Gemma 4 E2B-it en un formato directamente ejecutable con `llama.cpp`, pensada para experimentacion y para casos donde los rechazos del modelo original resultan indeseables. No obstante, el autor no documenta los tensores editados ni los detalles del proceso de abliteration, lo que limita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B-it; tipo multimodal image-text-to-text) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas config.json, generation_config.json, processor_config.json, tokenizer.json y tokenizer_config.json para herramientas no GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (no se indica si es transformer denso, MoE u otra variante), ni el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF/DPO. Lo unico documentado es que el modelo original es `google/gemma-4-E2B-it`, que soporta entrada de imagen y texto, y que esta version es una cuantizacion GGUF de una variante "abliterated" del mismo.

La innovacion tecnica destacable de esta publicacion es el proceso de abliteration aplicado sobre los pesos del modelo base, orientado a reducir rechazos, especialmente con el modo de razonamiento (etiquetas think) activado. El autor indica que esta V2 es una mejora sobre su version anterior (`gemma4-E2B-Abliterated-GGUF`) con "significativamente menos rechazos" cuando el razonamiento esta habilitado. Sin embargo, los detalles de los tensores editados no estan registrados en la model card, y no se documenta el metodo exacto de abliteration empleado.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Entrada multimodal imagen-texto (requiere cargar el proyector de vision `mmproj-gemma4-E2B-it-Abliterated-V2-BF16.gguf`).
- Modo de razonamiento con etiquetas think, que puede desactivarse mediante `chat_template_kwargs.enable_thinking=false` en la API compatible con OpenAI.
- Reduccion de rechazos respecto al modelo base y a la version anterior, segun el autor.
- Compatibilidad con `llama.cpp` (`llama-cli` y `llama-server`), build 11560 o superior con soporte para Gemma 4.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se documenta explicitamente).

## Casos de uso

- Experimentacion con modelos sin filtros: el modelo permite estudiar el comportamiento de Gemma 4 E2B-it cuando se eliminan mecanismos de rechazo, util en investigacion sobre seguridad y alineacion.
- Despliegue local en equipos con recursos limitados: las cuantizaciones Q4_K_M (3,42 GB) y Q6_K (3,83 GB) permiten ejecutar el modelo en GPU de consumo o incluso en CPU mediante `llama.cpp`.
- Procesamiento de imagenes con descripcion textual: gracias al proyector de vision (`mmproj`), puede usarse para tareas de image-text-to-text como descripcion de imagenes o respuesta a preguntas visuales en ingles y japones.
- Asistentes conversacionales en japones: es uno de los pocos modelos abliterated con soporte declarado de japones, adecuado para prototipos de chat en ese idioma.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cuatro variantes con checksums SHA-256, lo que facilita medir el impacto de la cuantizacion en calidad y velocidad.
- Integracion en servidores compatibles con OpenAI: mediante `llama-server` se expone una API compatible con OpenAI, util para conectar el modelo a aplicaciones existentes con la opcion de desactivar el modo think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a un archivo `EVALUATION.md` del repositorio que no se ha incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar overhead de contexto ni KV cache): aproximadamente 9,27 GB en BF16, 4,95 GB en Q8_0, 3,83 GB en Q6_K y 3,42 GB en Q4_K_M. Hay que sumar unos 0,99 GB adicionales si se usa la entrada de imagen (proyector de vision BF16).
- GPU recomendadas: no disponible (no se especifican modelos concretos en la informacion proporcionada).
- GPU de consumo: las cuantizaciones Q4_K_M y Q6_K son compatibles con GPU de consumo con 8 GB o mas de VRAM; la variante BF16 requiere al menos 12-16 GB.
- Opciones de despliegue: `llama.cpp` (`llama-cli` y `llama-server`), build 11560 o superior con soporte para Gemma 4. No se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `onemunanoyo/gemma4-E2B-Abliterated-V2-GGUF` | 4.628.569.635 | no disponible | Apache-2.0 | GGUF | Version abliterated V2 del Gemma 4 E2B-it |
| `onemunanoyo/gemma4-E2B-Abliterated-GGUF` | no disponible | no disponible | no disponible | GGUF | Version anterior, con mas rechazos segun el autor |
| `google/gemma-4-E2B-it` | no disponible | no disponible | no disponible | no disponible | Modelo base original sin abliteration |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration modifica los pesos del modelo para reducir rechazos, lo que puede degradar la calidad general, aumentar la probabilidad de contenido inapropiado y afectar a la coherencia en tareas sensibles.
- El autor no documenta que tensores se editaron ni como, lo que impide auditar o reproducir el proceso.
- Riesgo de alucinacion: no disponible (no se documenta en la informacion proporcionada).
- Idiomas limitados a ingles y japones; no hay soporte declarado de castellano.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Google y conviene verificar las condiciones de la licencia original de Gemma 4 E2B-it antes de usarlo en produccion.
- El autor advierte que los tamanos de archivo en GB no equivalen a requisitos de RAM o VRAM.
- La cuantizacion Q8_0 usada en los ejemplos de `USAGE.md` es una eleccion de ejemplo, no una recomendacion medida.
- La compatibilidad con `llama.cpp` requiere un build con soporte para Gemma 4 (build 11560 o superior).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/gemma4-E2B-Abliterated-V2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Version anterior: https://huggingface.co/onemunanoyo/gemma4-E2B-Abliterated-GGUF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor (Ko-fi): https://ko-fi.com/onemunanoyo
- Archivos del repositorio mencionados en la model card: `USAGE.md`, `EVALUATION.md`, `SHA256SUMS`, `MANIFEST.json` (en la raiz del repositorio de Hugging Face)
