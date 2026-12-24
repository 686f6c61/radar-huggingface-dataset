# wallawalla47/Muse-Glimmer-1.5-30B-INT8-Infernix

## Resumen

Muse-Glimmer-1.5-30B-INT8-Infernix es una cuantizacion de 8 bits en formato propietario del modelo multimodal Muse Glimmer 1.5 30B de Meta, realizada por un desarrollador independiente (wallawalla47) y pensada para ejecutarse en la engine Infernix, un motor C++/CUDA orientado a tarjetas NVIDIA RTX 5090 (32 GB de VRAM). El modelo base es `meta-models/Muse-Glimmer-1.5-30B` y esta cuantizacion combina en un solo fichero de 33,2 GB el modelo de texto, el encoder de vision para imagenes y video y el drafter DFlash2 de Meta para decodificacion especulativa.

La motivacion principal es ofrecer una alternativa de mayor fidelidad que la version NVFP4 de 4 bits del mismo autor: segun sus mediciones, la perplexity pasa de 5,177 (4 bits) a 5,003 (8 bits), frente a 5,000 de los pesos BF16 originales, y la distancia media KL respecto a BF16 se reduce de 0,0475 a 0,0008. El precio es velocidad: 257 tokens/s con drafter frente a 447 tokens/s en la version de 4 bits.

El proyecto es trabajo hobby, hecho en gran parte con asistencia de IA (Claude Opus 5.6, segun el propio autor), lo que el mismo advierte explicitamente. Es relevante porque muestra el estado de la cuantizacion domestica para modelos MoE multimodales de 30B en GPU de consumo, incluyendo KV cache INT8, decodificacion especulativa y soporte de ventanas de contexto de hasta 743.808 tokens en una sola RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + encoder de vision); el modelo base usa drafter DFlash2 para decodificacion especulativa. Arquitectura interna detallada no disponible |
| Parametros totales | 30.000 millones (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 743.808 tokens sin drafter, 354.497 con drafter, 255.937 con drafter y vision, 281.537 con drafter y 4 peticiones concurrentes (INT8 KV, RTX 5090) |
| Tipos de cuantizacion | Pesos de atencion, MLP y cabeza de salida en enteros con signo de 8 bits con escala por grupo de 128; embeddings y norms en BF16; encoder de vision en MXFP8 y NVFP4 (por matriz); drafter en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con aviso adicional de la Muse Glimmer Usage Policy de Meta) |
| Formato de pesos | Fichero propietario `.infernix` (33.244.800.768 bytes) |
| Libreria | Infernix (C++/CUDA) |
| Modalidad | image-text-to-text |
| Concurrencia | 1 a 8 peticiones simultaneas via `--max-concurrency` |
| Version minima de engine | Infernix `main` en commit `e73d415c9` o posterior, o release de Windows posterior a `windows-2026.12.15` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta con 30.000 millones de parametros, disenado para conversacion, razonamiento y comprension de imagen y video. El autor de la cuantizacion no describe la arquitectura interna del transformer (capas, dimensiones, mecanismo de atencion ni si es denso o MoE), por lo que esos datos quedan como no disponibles. Lo que si detalla es como se ha recomprimido cada parte: atencion, MLP y cabeza de salida se almacenan como enteros con signo de 8 bits generados a partir de los pesos BF16 de Meta, con una escala por cada grupo de 128 pesos en una fila (el mayor valor del grupo dividido entre 127); embeddings y normalizaciones se mantienen en BF16; el encoder de vision conserva la cuantizacion original de la release NVFP4 de Meta (MXFP8 y NVFP4 en la primera matriz de cada MLP); y el drafter DFlash2 tambien se mantiene en NVFP4 sin cambios, reutilizando los embeddings y la cabeza de salida del modelo principal.

La innovacion tecnica mas destacable es la combinacion de cuantizacion INT8 por grupos con decodificacion especulativa DFlash2 y KV cache INT8 dentro de una engine C++/CUDA que cabe en una RTX 5090. El autor justifica el formato elegido mediante mediciones: sobre 64 ventanas de ocho tipos de texto, la KL respecto a BF16 fue de 0,0046 frente a 0,0184 de MXFP8, un formato 8-bit comun. Las activaciones se calculan en 16 bits por defecto y existe un modo `--a8-activations` que las baja a 8 bits (prompts largos aproximadamente un 30 % mas rapidos, con KL media de 0,0022 frente a 0,0008). El modelo siempre razona, con cuatro niveles de esfuerzo (low, medium, high, xhigh); el autor no detalla los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con niveles de esfuerzo configurables: `low`, `medium`, `high` y `xhigh`. El modelo usa etiquetas think internamente.
- Comprension de imagenes y video mediante encoder de vision, activable con `--vision`.
- Decodificacion especulativa con drafter DFlash2, validada token a token por el modelo completo (el output no cambia).
- Servido de APIs OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Concurrencia de hasta 8 peticiones simultaneas.
- Muestreo configurable; por defecto aplica los ajustes de Meta: temperatura 1,0, top-p 0,95, top-k 64.
- Modo de activaciones de 8 bits (`--a8-activations`) para acelerar prompts largos.
- Soporte de adaptadores LoRA segun la guia del engine.
- Soporte de salida reproducible (segun documentacion del engine).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Analisis de documentos largos y libros completos: los 743.808 tokens de contexto sin drafter (o 354.497 con drafter) permiten introducir corpus muy extensos en una sola peticion, util para resumen de contratos, investigacion legal o revision de codigo en repositorios grandes.
- Asistentes multimodales sobre imagen y video: con `--vision` el modelo procesa imagenes y video para descripcion, extraccion de informacion o dialogo visual, adecuado en prototipos de analisis de contenido en una unica RTX 5090.
- Chat de alta fidelidad respecto al modelo de 16 bits: al conservar 99,0 % de coincidencia de token mas probable con BF16, sirve para tareas donde las cuantizaciones de 4 bits introducen deriva, como generacion tecnica o razonamiento matematico en produccion.
- Servidor local multi-cliente: la engine expone APIs compatibles con OpenAI y Anthropic con hasta 8 peticiones concurrentes, util como backend privado para un equipo de desarrollo en una estacion con RTX 5090.
- Evaluacion comparativa de cuantizaciones: permite reproducir el calculo de KL y perplexity del autor para validar umbrales de calidad antes de desplegar una cuantizacion en produccion.
- Asistente de programacion con decodificacion especulativa: 257 tokens/s con drafter acelera tareas interactivas de generacion de codigo y explicaciones, manteniendo la validacion exacta de cada token por el modelo completo.
- Investigacion sobre cuantizacion y motores CUDA: como artefacto de referencia para medir el impacto de INT8 por grupos, KV en 8 bits y activaciones en 8 bits sobre un modelo multimodal de 30B.

## Benchmarks y rendimiento

Datos publicados por el autor para RTX 5090 con KV INT8, comparando la version 8-bit con su version NVFP4 de 4 bits y los pesos BF16 de Meta:

| Metrica | INT8 (esta version) | NVFP4 (4 bits) | BF16 (Meta) |
|---|---|---|---|
| Perplexity | 5,003 | 5,177 | 5,000 |
| Distancia media KL a BF16 | 0,0008 | 0,0475 | referencia |
| Mismo token mas probable que BF16 | 99,0 % | 91,9 % | referencia |
| Decode con drafter (una peticion) | 257 tok/s | 447 tok/s | no disponible |
| Decode sin drafter | 57 tok/s | 98 tok/s | no disponible |
| Primer token tras 32.768 tokens | 5,8 s (4,1 s con `--a8-activations`) | 2,4 s | no disponible |
| Contexto maximo con drafter | 354.497 tokens | 1.048.576 tokens | no disponible |

Otras metricas: con `--a8-activations` la KL media frente a BF16 es 0,0022 (frente a 0,0008 con activaciones de 16 bits). En la eleccion de formato, la KL sobre 64 ventanas de ocho tipos de texto fue 0,0046 para este INT8 frente a 0,0184 para MXFP8.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: los pesos ocupan aproximadamente 27 GiB con el drafter; el autor recomienda cerrar otros programas graficos antes de lanzar el modelo.
- RAM: unos 2,5 GiB para el embedding de tokens (que permanece en RAM) y 1,4 GiB adicionales para el encoder de vision con `--vision`.
- Disco: 33,2 GB para el fichero `.infernix`.
- GPU construida y ajustada: NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB). Otras tarjetas no han sido probadas.
- Opciones de despliegue: solo Infernix, en Windows. No hay soporte de llama.cpp, Ollama, vLLM ni TGI documentado por el autor. La interfaz incluye servidor con APIs OpenAI y Anthropic, y un launcher web.
- Contexto maximo segun configuracion en RTX 5090: 743.808 tokens sin drafter; 354.497 con drafter; 255.937 con drafter y `--vision`; 281.537 con drafter y 4 peticiones concurrentes compartidas. Con `--vision-offload off` (encoder en VRAM) quedan 34.241 tokens.
- Latencia y throughput: ver tabla de benchmarks (257 tok/s con drafter, 57 tok/s sin drafter; 5,8 s al primer token tras 32.768 tokens, 4,1 s con `--a8-activations`).
- Compatibilidad con GPU de consumo: si, disenado para una unica RTX 5090 de 32 GB. No cabe en GPUs de 24 GB sin recortar contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Perplexity | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT8-Infernix (este) | 30B | INT8 + drafter NVFP4 | 354.497 tokens con drafter | 5,003 | Apache 2.0 | HF, requiere Infernix en RTX 5090 |
| Muse-Glimmer-1.5-30B-NVFP4-Infernix | 30B | NVFP4 (4 bits) | 1.048.576 tokens con drafter | 5,177 | Apache 2.0 | HF, mismo engine |
| Muse-Glimmer-1.5-30B (base de Meta) | 30B | BF16 | no disponible | 5,000 | Apache 2.0 | HF |
| Muse-Glimmer-1.5-30B-NVFP4-assistant (drafter de Meta) | no disponible | NVFP4 | no disponible | no disponible | no disponible | HF |

La tabla compara las variantes del mismo modelo familia; no se dispone de datos de modelos de terceros de tamano y tarea comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto es trabajo hobby asistido por IA (Claude Opus 5.6, segun el autor): puede estar incompleto o contener imprecisiones.
- Es una conversion no oficial de wallawalla47; Meta no la ha revisado.
- Solo funciona con Infernix en versiones recientes (`e73d415c9` o posterior): versiones antiguas no leen el formato de 8 bits.
- Probado unicamente en Windows y en una RTX 5090; no se ha ejecutado en Linux ni en otras GPU.
- La vision no es 8-bit en todo su recorrido, y el autor solo ha medido la calidad del modelo de texto.
- La ventana de contexto efectiva se reduce drasticamente al activar drafter y vision: de 743.808 a 255.937 tokens.
- Se requiere estar atento a la Muse Glimmer Usage Policy de Meta, incluida en el repositorio, ademas de la licencia Apache 2.0.
- Sesgos conocidos del modelo, riesgo de alucinacion e idiomas soportados no estan documentados en la informacion disponible.
- El modelo siempre razona activamente, lo que implica consumo de tokens adicionales y latencia asociada; `--no-thinking` solo reduce el esfuerzo a `low`.
- En produccion, la dependencia de una engine propietaria y de un unico entorno de hardware restringe la portabilidad frente a backends como llama.cpp o vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Muse-Glimmer-1.5-30B-INT8-Infernix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4 del mismo autor: https://huggingface.co/wallawalla47/Muse-Glimmer-1.5-30B-NVFP4-Infernix
- Drafter DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Repositorio de la engine: https://github.com/Wallawalla47/Infernix
- Guia de Muse Glimmer 1.5 en Infernix: https://github.com/Wallawalla47/Infernix/blob/main/docs/muse-glimmer.md#8-bit-weights
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
