# RXieT/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-Basalt es un empaquetado en un unico fichero `.basalt` en formato NVFP4 publicado por el usuario RXieT. Combina dos piezas: el modelo base `nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink` (una variante orientada a codigo con modo de razonamiento eficiente, en cuantizacion NVFP4) y el adaptador LoRA no censurado `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, que se fusiona sobre las proyecciones de autoatencion. El resultado es un checkpoint de unos 30.000 millones de parametros en un fichero de 17,98 GiB que conserva intactos el resto de tensores del modelo original.

La relevancia de esta publicacion es acotada: se trata de un merge comunitario de un modelo derivado, sin descargas ni valoraciones en el momento de la consulta, y su interes tecnico reside en el metodo de fusion sobre pesos ya cuantizados en NVFP4 (codec `NVFP4_PLANES`), no en una mejora demostrada de capacidades. Es util para quienes trabajan con el ecosistema Basalt y quieren un checkpoint de codigo con razonamiento y filtros de seguridad reducidos, pero no constituye una referencia de rendimiento contrastada.

El modelo incluye, segun la model card, torre de vision y un drafter DFlash-2 (decodificacion especulativa), lo que apunta a una arquitectura multimodal con aceleracion de inferencia integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con autoatencion en 52 capas (208 proyecciones q/k/v/o), MLP SwiGLU, torre de vision y drafter DFlash-2 para decodificacion especulativa; contenedor Basalt |
| Parametros totales | ~30.000 millones (segun el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pack `.basalt`, 4 bits de punto flotante con escalas por tiles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (NVFP4); adaptador origen en `safetensors` |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion in-place de un adaptador LoRA sobre un checkpoint NVFP4. El adaptador (`spellbreak`, rango r=32, alpha=32) se aplica unicamente a las 208 proyecciones de autoatencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) repartidas en 52 capas, mediante el codec `NVFP4_PLANES` de Basalt-Ada, que opera sobre `fp4q_rows` y `scale_tiles`. Todos los demas tensores —proyecciones `gate_proj`, MLP SwiGLU, normalizaciones, embeddings, `lm_head`, torre de vision y drafter DFlash-2— permanecen bit a bit identicos al modelo upstream.

Segun la model card, el adaptador se entreno con una tecnica descrita como Zero-SFT Bounded-IPO junto con proyeccion en subespacio nulo de casos benignos, orientada a reducir filtros de rechazo. La fusion se valida con un delta relativo medio de 0,015027 y maximo de 0,030255, con 67 escalas ajustadas (`bumped_scales`). El contenedor `.basalt` incluye digests SHA-256 por seccion verificados con `ModelFile.verify()`. No se proporcionan datos sobre el corpus de entrenamiento del modelo base, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y codigo, por el linaje Coder393 del modelo base.
- Modo de razonamiento eficiente (etiquetas think), segun el sufijo EfficientThink del checkpoint originario.
- Capacidades multimodales: la presencia de torre de vision en el checkpoint implica entrada de imagenes, aunque no se detallan tareas concretas.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido en el contenedor.
- Comportamiento "uncensored": el adaptador reduce la tendencia del modelo a rechazar peticiones, sin garantia de que desaparezcan los filtros en todos los casos.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia a la programacion en local: el checkpoint esta orientado a codigo (linaje Coder393) y cabe en 18 GiB, por lo que puede servir para autocompletado, explicacion y refactorizacion de codigo en estaciones de trabajo con una GPU de 24 GB, siempre que se disponga del runtime Basalt compatible con `.basalt` NVFP4.
- Razonamiento paso a paso en tareas tecnicas: el modo EfficientThink con etiquetas think permite obtener trazas de razonamiento para depuracion de algoritmos o analisis de errores, consumiendo menos tokens que un modo de pensamiento extendido.
- Investigacion sobre seguridad y alineacion: al combinar un adaptador no censurado con una cuantizacion concreta, es un caso de estudio para medir como afecta la fusion LoRA en NVFP4 al comportamiento de rechazo y a la fidelidad del modelo original.
- Evaluacion de pipeline de vision: si se valida la torre de vision del checkpoint, puede emplearse para descripcion de imagenes o comprension de capturas de pantalla en entornos de desarrollo, aunque no hay documentacion de rendimiento que lo respalde.
- Benchmarking de decodificacion especulativa: el drafter DFlash-2 integrado permite medir la ganancia de throughput frente a decodificacion autoregresiva estandar en el runtime Basalt.
- Pruebas de reproducibilidad de merges cuantizados: el fichero incluye sumas SHA-256 y metricas de delta de fusion, lo que lo hace adecuado como ejemplo verificable de aplicacion de LoRA sobre pesos NVFP4 dentro de un pipeline interno de integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 19.307.681.501 bytes (17,98 GiB); se necesita al menos esa cantidad de memoria mas overhead de activaciones y KV cache, por lo que el minimo practico ronda los 20-22 GiB.
- GPU recomendadas: A100 40/80 GB, H100 o similares de centro de datos; en consumo, una RTX 4090 (24 GB) es el perfil minimo razonable para cargar el modelo completo.
- Cabida en GPU de consumo: si, en GPUs de 24 GB o mas con soporte de FP4/NVFP4 en el runtime Basalt; no cabe en tarjetas de 16 GB o menos sin tecnicas adicionales de offload.
- Opciones de despliegue: el modelo usa la libreria `basalt` y el formato `.basalt`, por lo que requiere el runtime Basalt; vLLM, llama.cpp, Ollama y TGI no estan documentados como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles; la model card menciona un drafter DFlash-2 sin cifras de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RXieT/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-Basalt | ~30B | no disponible | NVFP4 (`.basalt`) | apache-2.0 | Repo publico, 0 descargas |
| nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink | ~30B | no disponible | NVFP4 (`.basalt`) | no disponible en la informacion | Modelo base upstream |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | ~30B | no disponible | LoRA en safetensors | no disponible en la informacion | Adaptador upstream |

Los tres modelos comparten linaje y parametros; las diferencias conocidas se limitan al adaptador aplicado y al formato de empaquetado. No hay datos de rendimiento comparado disponibles.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que la fusion mantenga la calidad del modelo base, mas alla del delta relativo de pesos reportado (media 0,015027).
- El adaptador "uncensored" reduce los rechazos, lo que incrementa el riesgo de generar contenido danino o inapropiado; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 30B y agravado por la falta de evaluacion publicada.
- Idiomas soportados y longitud de contexto no documentados, lo que impide planificar despliegues multilingues o de contexto largo con garantias.
- Dependencia de un formato propietario (`.basalt`) y de la libreria `basalt`, con ecosistema reducido frente a GGUF o safetensors; la portabilidad a vLLM o llama.cpp no esta confirmada.
- La licencia apache-2.0 del repositorio no cubre necesariamente las condiciones de los modelos base y del adaptador Upstream, cuyas licencias no aparecen en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RXieT/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-Basalt
- Modelo base: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Adaptador no censurado: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
