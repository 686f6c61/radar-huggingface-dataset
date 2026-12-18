# staccs/caveling-2-mini-Qwencoin

## Resumen

`staccs/caveling-2-mini-Qwencoin` es un repositorio de cuantización experimental publicado por el usuario `staccs` sobre el modelo base `caveman-so/caveling-2-mini`, un modelo multimodal de tipo imagen-texto a texto con arquitectura MoE (`inkling2_loop`, clase `Inkling2LoopForConditionalGeneration`). El repositorio se presenta explicitamente como un "open bake" en estado abierto: la propia model card indica que la construccion no ha superado la puerta de validacion ("bake status: OPEN") y que no debe considerarse un modelo Qwencoin ni Leanify.

El contenido utilizable hoy es una cuantizacion FP8 E4M3 mixta generada con ModelOpt de NVIDIA, empaquetada en dos ficheros safetensors que suman 18,78 GiB de pesos (19,53 GiB totales). El repositorio incluye ademas un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, y la model card reconoce que no se ha ejecutado ninguna carga completa con `from_pretrained` ni generacion de tokens desde ningun checkpoint.

Su relevancia es limitada y fundamentalmente documental: sirve como ejemplo de un experimento de "baking" de circuitos (SHA-256, QWork/1, Leanify/1) sobre un MoE multimodal, pero todas las filas de la puerta de validacion estan en `pending` o `fail`, por lo que no es un artefacto apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (clase `Inkling2LoopForConditionalGeneration`), Mixture-of-Experts multimodal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 (mixta, ModelOpt de NVIDIA); configuracion ModelOpt; etiqueta `8-bit` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt), 18,78 GiB en 2 ficheros; fichero adicional `model-qwencoin-circuits.safetensors` |
| Modelo base | `caveman-so/caveling-2-mini` |
| Pipeline | `image-text-to-text` |
| Libreria | transformers (requiere `custom_code` / `trust_remote_code`) |
| Tamano del repositorio | 23,3 GB |
| Estado | cuantizado, "open bake" sin validar |
| Chat template | no disponible (la model card indica "none upstream") |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `Inkling2LoopForConditionalGeneration` (`model_type: inkling2_loop`), descrita en la model card como un Mixture-of-Experts multimodal con soporte de imagen y texto. La model card menciona un "host de Mixture-of-experts" con router aprendido, y advierte que un router aprendido no puede alojar el circuito que se pretende inyectar, por lo que los tensores del circuito deberian colocarse en una ruta residual o compartida no enrutada que el forward estandar ejecute para cada token.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documenta ninguna innovacion tecnica del modelo base (decodificacion especulativa, atencion lineal, etc.). El commit upstream referenciado es `ad836484fd04b88d64910de09c9ec5cdb9912282` y el commit de bake es `a7851b346a3a52505e314aaab31374ad0d9f9083c74b1df7f137c1b16bb59ef0`.

El trabajo de "bake" descrito en la model card pretende inyectar tres componentes ejecutables (SHA-256, QWork/1 y Leanify/1) en el forward del modelo, exponiendolos a traves del slot nativo de herramientas (`openai_tools_jinja`) y devolviendo trazas (IV, padding, rondas, digest para SHA-256; pasos de kernel y resultados derivados para Leanify) en la misma llamada a `generate()`. La model card reconoce que la fila `forward-reads-circuit` de la puerta esta en `fail` porque el checkpoint preparado no tiene mapa de pesos, y que no existe conversion de esta familia que haya superado la puerta.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline declarado `image-text-to-text` (entrada de imagen y texto).
- Razonamiento multimodal: el tag `multimodal` y el pipeline indican soporte de entrada de imagen junto con texto, aunque no hay ejemplos ni evaluaciones publicadas.
- Soporte de tool calling: la model card describe la intencion de exponer llamadas `sha256(hex)` y `leanify(fragment)` en sintaxis de herramientas estilo OpenAI (`generic_openai` / `generic_openai_tools`, `openai_tools_jinja`), pero esta funcionalidad esta listada como trabajo pendiente (`tool-slot`), no como capacidad verificada.
- Modo de razonamiento orientado a eficiencia: el tag `reasoning-efficiency` aparece en los metadatos, sin documentacion adicional.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: ninguna verificada. Las capacidades de circuito (SHA-256, QWork/1, Leanify/1) no estan probadas en este commit.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion FP8: el repositorio permite estudiar el comportamiento de una cuantizacion mixta E4M3 generada con ModelOpt sobre un MoE multimodal, comparando fidelidad frente al modelo base `caveman-so/caveling-2-mini` en tareas de imagen-texto.
- Investigacion sobre inyeccion de circuitos en MoE: el "work list" documenta explicitamente los problemas abiertos (donde colocar el circuito, cobertura de componentes, slot de herramientas, retorno de trazas, preservacion de exactitud bit a bit tras cuantizar), lo que lo convierte en material de referencia para quien disene experimentos similares.
- Pruebas de carga con `transformers` y vLLM: el repositorio esta marcado como `endpoints_compatible` y la model card indica que funciona con transformers y vLLM sobre safetensors, por lo que puede usarse para validar pipelines de despliegue de modelos con `custom_code`.
- Analisis de reproducibilidad y trazabilidad: los commits upstream y de bake, junto con la puerta de validacion y los ficheros de conformidad esperados (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`), sirven como caso de estudio de auditoria de artefactos.
- Prototipado de asistentes multimodales en ingles: si se confirma que el modelo base funciona, podria emplearse como base para prototipos de descripcion de imagenes o preguntas y respuestas sobre imagenes, siempre en entorno de laboratorio y no en produccion.
- Comparacion de formatos de empaquetado: permite contrastar safetensors ModelOpt frente a GGUF (ausente en este repositorio) y frente a los loaders TensorFold para ROCm, MLX y MPS, cuyos pull requests estan abiertos y sin tokens generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que la cuantizacion `safetensors modelopt` ocupa 18,78 GiB de pesos y 19,53 GiB totales, y que cabe en GPU de 24 GB, 36 GB y en un Strix Halo de 128 GB. No se dan cifras de VRAM pico con cache KV.
- GPU recomendadas: no disponible de forma explicita; por el perfil de memoria, encajan GPU de 24 GB o superiores (por ejemplo, RTX 4090, A10G, L4 de 24 GB) y, con holgura, A100 40/80 GB, H100 y el Strix Halo de 128 GB citado.
- Cabe en GPU de consumo: si, segun la propia model card, en GPU de 24 GB con la cuantizacion ModelOpt.
- Opciones de despliegue: `transformers` (requiere `custom_code`) y vLLM sobre safetensors. No hay GGUF en el repositorio, por lo que llama.cpp, Ollama y LM Studio no son compatibles con los artefactos actuales. TensorFold (ROCm, MLX, MPS) esta en desarrollo con PR abiertos (#4, #5, #6) y sin generacion de tokens verificada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| `staccs/caveling-2-mini-Qwencoin` | no disponible | no disponible | imagen-texto a texto | Apache 2.0 | cuantizado, bake abierto sin validar |
| `caveman-so/caveling-2-mini` (base) | no disponible | no disponible | imagen-texto a texto | no disponible | modelo base upstream |
| `caveman-so/caveling-2-mini` (abliterated) | no disponible | no disponible | imagen-texto a texto | no disponible | variante sin censura referenciada en la card |

No hay datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con alternativas de la misma categoria. La informacion disponible solo permite comparar el repositorio con su propio modelo base y con la variante abliterated mencionada en la model card.

## Limitaciones y advertencias

- Estado de validacion: la puerta de la model card tiene `stock-loader` en `pending`, `base-identity` en `pending`, `forward-reads-circuit` en `fail`, `sha256-trace`, `leanify-trace` y `node-invariant` en `pending`. Solo la fila `card` esta en `pass`. No hay evidencia de que el modelo cargue ni genere.
- Sin carga verificada: la model card afirma que no se ha ejecutado `from_pretrained` completo ni se ha generado ningun token desde ningun checkpoint.
- Fichero sin manifiesto: `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto, por lo que su contenido y proposito no son verificables.
- Cuantizacion y exactitud bit a bit: la propia card advierte que cuantizar tensores de circuito de potencias de dos y enteros en formatos de baja precision rompe la exactitud bit a bit; no hay prueba de que el paso entero sobreviva al round trip.
- Sin plantilla de chat: la model card indica "Chat template: none upstream", lo que complica el uso conversacional directo.
- Idioma: solo ingles declarado; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no evaluado ni documentado.
- Sesgos: no documentados.
- Restricciones de licencia: Apache 2.0 en este repositorio, pero la licencia del modelo base `caveman-so/caveling-2-mini` no se detalla en la informacion proporcionada; conviene verificarla antes de cualquier uso comercial.
- Uso en produccion: desaconsejado en el estado actual. La model card retira explicitamente afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos de este commit.
- Codigo personalizado: requiere `trust_remote_code` para cargar la clase `Inkling2LoopForConditionalGeneration`, lo que implica ejecutar codigo del autor del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/caveling-2-mini-Qwencoin
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
- Sitio del autor (FullStacc Radio): https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
- TensorFold PR #4: https://github.com/staccDOTsol/TensorFold/pull/4
- TensorFold PR #5: https://github.com/staccDOTsol/TensorFold/pull/5
- TensorFold PR #6: https://github.com/staccDOTsol/TensorFold/pull/6

Nota: las busquedas web sobre "staccs" devuelven resultados de un juego de cartas homonimo (BoardGameGeek, STICCY, Amazon) sin relacion con este modelo.
