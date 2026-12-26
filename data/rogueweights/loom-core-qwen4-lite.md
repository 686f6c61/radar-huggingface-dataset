# RogueWeights/loom-core-qwen4-lite

## Resumen

LoomCore v1.1 Lite (`RogueWeights/loom-core-qwen4-lite`) es un "sistema operativo de inteligencia estructural" de 4 buses extraido del modelo MoE de pesos abiertos `Qwen4-35B-A3B` (Qwen Team, Alibaba Cloud). El repositorio ocupa 2,8 GB en disco (2,84 GB segun el autor) y se distribuye como libreria MLX para Apple Silicon, con licencia Apache 2.0. No es un modelo generativo autonomo al uso: es un backbone estructural puro en MLX que debe emparejarse con un modelo host denso pequeno (`OLMo-2-1B`, `Gemma-3-1B` o `SmolLM3-3B`) y adaptadores `.loomkey` de 54-96 MB.

La propuesta central es la modularidad: en lugar de cargar el modelo donante completo (con su tabla `L01 PLE` de 17,9 GB y sus expertos enrutados densos de 26,2 GB), el autor extrae 40 capas conectadas y las combina con "cartuchos de habilidades" (`.loomcart`) Q4 de 906 MB que inyectan idiomas y capacidades nuevas en aproximadamente 145 ms, manteniendo un consumo total de RAM vivo de 4,5-7,3 GB y una velocidad de 44-68 tokens por segundo.

Es relevante porque plantea una alternativa al despliegue monolitico de modelosMoE en hardware de consumo: separa razonamiento estructural, conocimiento y habilidades en ficheros intercambiables que caben en memoria unificada de Apple Silicon. El modelo se publico el 26 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta, por lo que su madurez y ecosistema estan por verificar de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con 4-stream hyper-connections y DeltaNet/QSA; 40 capas conectadas |
| Parametros totales | No disponible (los ficheros suman 2,84 GB: 2,39 GB de `loomcore.safetensors` y 0,45 GB de `l00_forge_experts.safetensors`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6 (DeltaNet/QSA/embed/lm_head/shared_expert), Q8 (4-stream hyper-connections), BF16 (routers/norms), Q4 (expertos de la capa 0 y cartuchos `.loomcart`) |
| Idiomas soportados | No disponibles (el autor indica que se pueden inyectar idiomas mediante cartuchos `.loomcart`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (MLX) y ficheros propios `.loomkey` y `.loomcart` |

## Arquitectura y entrenamiento

La arquitectura esta descrita por el autor como un "OS estructural" de 40 capas extraido del modelo donante `Qwen4-35B-A3B`, sin destilacion. El nucleo (`loomcore.safetensors`, 2,39 GB) combina DeltaNet, QSA, embeddings y `lm_head` en Q6; conexiones hiper-conectadas de 4 flujos en Q8; y routers y capas de normalizacion en BF16. El fichero `l00_forge_experts.safetensors` (0,45 GB) aloja expertos de la capa 0 cuantizados a Q4 que el autor identifica como criticos para la precision numerica y de digitos ("forge de cinta verbatim", `s3`). El repositorio incluye `config.json`, `manifest.json` con verificacion SHA-256 y los ficheros del tokenizer de Qwen4.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El autor tampoco detalla el mecanismo de extraccion mas alla de descartar la tabla parcial de embeddings `L01 PLE` y los expertos densos enrutados. La caracteristica tecnica diferencial declarada es la composicion en tiempo de carga: backbone MLX puro (sin requerir `omlx` ni `mlx-vlm`) mas adaptador `.loomkey` mas uno o mas cartuchos `.loomcart`, con un tiempo de inyeccion estimado de 145 ms.

## Capacidades

- Generacion de texto delegada al modelo host denso emparejado (`OLMo-2-1B`, `Gemma-3-1B` o `SmolLM3-3B`); el backbone aporta la estructura de razonamiento.
- Precision numerica y de digitos reforzada por los expertos Q4 de la capa 0 (segun el autor).
- Inyeccion dinamica de habilidades y idiomas mediante cartuchos `.loomcart` Q4.
- Intercambio de adaptadores de host mediante ficheros `.loomkey` de 54-96 MB.
- Ejecucion nativa en Apple Silicon sobre MLX, sin dependencias de frameworks VLM adicionales.
- Soporte de tool calling, function calling, agentes y vision: no disponible.

## Casos de uso

- Asistente local de escritorio en Mac: el backbone (2,84 GB) mas un host de ~1-3 B mas un cartucho Q4 cabe en 4,5-7,3 GB de memoria unificada, lo que permite ejecutar un asistente conversacional en un MacBook sin GPU dedicada.
- Razonamiento matematico con precision de digitos: la carga de `l00_forge_experts.safetensors` a Q4 esta disenada especificamente para calculos numericos, por lo que resulta adecuado en herramientas de contabilidad o analisis de tablas donde los errores de digitos son criticos.
- Cambio de idioma sin reentrenamiento: cargar un cartucho `.loomcart` adecuado en lugar de descargar un modelo completo; el cambio de idioma se consigue con 906 MB adicionales y ~145 ms de inyeccion.
- Experimentacion con arquitecturas modulares: util para investigadores que quieran comparar el comportamiento del backbone con distintos modelos host y aislar el efecto del adaptador `.loomkey`.
- Prototipado de agentes en entornos de memoria limitada: la separacion entre estructura, adaptador y habilidades permite iterar sobre el comportamiento del agente sin recargar el modelo completo.
- Evaluacion de MLX como runtime de produccion: el paquete `rogueweights-loom` se instala con `pip` y ofrece CLI (`loom pull`, `loom console --demo`), lo que facilita integrarlo en scripts de prueba y benchmarking en macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica cifras operativas declaradas: 145 ms de inyeccion de cartuchos, 4,5-7,3 GB de RAM viva y 44-68 tokens por segundo en Apple Silicon.

## Requisitos de hardware

- RAM viva declarada por el autor: 4,5-7,3 GB en total (backbone + host denso + adaptador + cartucho).
- GPU: orientado a Apple Silicon con soporte MLX; no se mencionan GPU NVIDIA ni AMD.
- Cabe en un Mac con 8 GB de memoria unificada como minimo practico; 16 GB o mas ofrece margen para contextos largos y varios cartuchos simultaneos.
- Despliegue: `pip install "rogueweights-loom[mlx] @ git+https://github.com/rogueweights/loom.git"`, con los comandos `loom pull --bundle chimera` y `loom console --demo`.
- No hay informacion sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput declarados: 44-68 tok/s; tiempo de carga/injecion de cartuchos ~145 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| RogueWeights/loom-core-qwen4-lite | Backbone estructural MLX + host + cartuchos | 2,84 GB | Apache 2.0 | No disponible | HF + GitHub |
| Qwen4-35B-A3B (donante) | MoE pesos abiertos | ~44 GB segun el autor (17,9 + 26,2 GB citados) | Apache 2.0 | No disponible | HF |
| OLMo-2-1B (host sugerido) | Transformer denso | No disponible | Apache 2.0 (segun proyecto OLMo) | No disponible | HF |
| Gemma-3-1B (host sugerido) | Transformer denso | No disponible | Terminos de Gemma | No disponible | HF |
| SmolLM3-3B (host sugerido) | Transformer denso | No disponible | No disponible | No disponible | HF |

La comparativa directa de rendimiento no es posible porque el modelo no publica resultados de benchmarks y depende del modelo host elegido para cada ejecucion.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere emparejarse con un modelo host denso y un adaptador `.loomkey` para funcionar; su comportamiento depende del host y de los cartuchos cargados.
- No hay datos publicados de benchmarks, ni de parametros totales o activos, ni de longitud de contexto, lo que impide valorar de forma independiente su calidad.
- Sin descargas ni likes en Hugging Face en la fecha de consulta; el proyecto no tiene validacion externa conocida.
- El autor lo describe como extraido de `Qwen4-35B-A3B` sin destilacion; no hay evidencia publicada de que la extraccion conserve las capacidades del donante.
- El runtime es especifico de MLX y de Apple Silicon: no es portable a instalaciones con CUDA sin reimplementacion.
- Riesgo de alucinacion y sesgos no evaluados: no hay informacion sobre datos de entrenamiento, filtrado ni evaluaciones de sesgo.
- Licencia Apache 2.0 en el repositorio; conviene verificar la licencia del modelo donante y de los hosts sugeridos antes de uso comercial en produccion.
- El ecosistema CLI (`rogueweights-loom`) se instala desde un repositorio Git, no desde PyPI, lo que anade riesgo en pipelines de produccion.

## Enlaces

- [Hugging Face: RogueWeights/loom-core-qwen4-lite](https://huggingface.co/RogueWeights/loom-core-qwen4-lite)
- [Codigo y CLI](https://github.com/rogueweights/loom)
- [Host Adapters (.loomkey)](https://huggingface.co/RogueWeights/loom-keys-qwen4)
- [Skill Cartridges (.loomcart)](https://huggingface.co/RogueWeights/loom-cartridges-qwen4-q4)
- [Showcase](https://rogueweights.com)
