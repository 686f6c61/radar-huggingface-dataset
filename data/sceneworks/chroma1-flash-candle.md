# SceneWorks/chroma1-flash-candle

## Resumen

chroma1-flash-candle es un repositorio de pesos cuantizados en formato GGML para el modelo de difusion SceneWorks/chroma1-flash-mlx, empaquetado para su uso con la libreria Candle (framework de inferencia en Rust). Lo publica el usuario SceneWorks y no se trata de un modelo entrenado desde cero, sino de una conversion de los pesos MLX del modelo original a tiers GGML consumibles por el runtime de Candle en Windows y Linux. El repositorio ocupa 25,4 GB e incluye el transformer en dos niveles de cuantizacion (q4 y q8), mientras que el text encoder y el VAE se mantienen en precision densa.

La relevancia de este artefacto es operativa: permite ejecutar un modelo de generacion de imagenes (pipeline de difusion, con arquitectura compatible con diffusers) fuera del ecosistema Apple/MLX, usando Candle como motor de inferencia nativo en Rust. El tag `diffusers` y la presencia de un VAE y un text encoder confirman que se trata de un modelo texto-a-imagen, no de un modelo de lenguaje. No hay informacion publicada sobre el numero de parametros, la longitud de contexto del text encoder ni los idiomas soportados.

La model card es extremadamente escueta: se limita a describir el proceso de conversion y cuantizacion, y remite al fichero LICENSE de cada carpeta de tier para los terminos legales. Cualquier evaluacion de capacidades, benchmarks o rendimiento queda fuera de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (texto-a-imagen) con transformer, text encoder y VAE; pesos en formato GGML para Candle |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (Q4_1, conversion sin perdida desde el tier MLX q4) y q8 (Q8_0, cuantizado desde pesos bf16); text encoder y VAE en precision densa |
| Idiomas soportados | no disponible |
| Licencia | other (ver fichero LICENSE dentro de cada carpeta de tier; mismos terminos que el repositorio fuente) |
| Formato de pesos | safetensors, GGUF-blocks (cada linear cuantizado es un tensor U8 `{base}.weight` de forma [out, in/32, block_bytes]); config.json con `quantization: {bits, storage: ggml}` |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: es una conversion de SceneWorks/chroma1-flash-mlx en el commit 6a9cb6178709559461506bf247f708d0d1008d00. El pipeline subyacente es un modelo de difusion texto-a-imagen con tres componentes: un transformer (el denoiser), un text encoder y un VAE. El tier q4 se obtiene por conversion sin perdida desde el tier MLX q4, mientras que el tier q8 se cuantiza a Q8_0 directamente desde los pesos bf16 del transformer. El text encoder y el VAE no se cuantizan y permanecen densos.

La innovacion tecnica del repositorio es el formato de almacenamiento: cada capa linear cuantizada se representa como un unico tensor U8 con forma [out, in/32, block_bytes], es decir, bloques de 32 elementos por fila, y el esquema se declara en config.json mediante los campos `quantization: {bits, storage: ggml}`. Esta construccion la genera la herramienta candle_gen::ggml_tier del repositorio SceneWorks/inference. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo etapas de RLHF o DPO (no aplicables de forma habitual en difusion, pero no confirmado).

## Capacidades

- Generacion de imagenes a partir de texto: el pipeline incluye text encoder, transformer de difusion y VAE, lo que permite sintesis texto-a-imagen.
- Inferencia nativa en Candle: los pesos estan empaquetados para el runtime Rust de Candle, con soporte de cuantizacion GGML por bloques.
- Dos niveles de calidad/rendimiento: tier q4 (menor huella, conversion sin perdida desde MLX q4) y tier q8 (mayor fidelidad, cuantizado desde bf16).
- Compatibilidad multiplataforma: disenado para Windows y Linux; en macOS el autor recomienda usar los tiers MLX del repositorio fuente.
- Integracion con el ecosistema diffusers: el tag `diffusers` sugiere compatibilidad con las convenciones de pipeline de Hugging Face.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking; no disponibles.

## Casos de uso

- Generacion de imagenes en servidores Linux sin GPU Apple: al estar empaquetado para Candle, permite desplegar el pipeline en infraestructura x86 con Windows o Linux, evitando la dependencia de MLX.
- Prototipado en Rust: equipos que ya usan Candle como motor de inferencia pueden integrar el modelo sin cambiar de stack, cargando los tiers GGML directamente.
- Despliegue con restricciones de VRAM: el tier q4 reduce la huella del transformer y hace viable la inferencia en GPUs con menos memoria que las necesarias para bf16.
- Evaluacion comparativa de cuantizaciones: disponer de q4 y q8 del mismo modelo permite medir la degradacion de calidad frente al ahorro de memoria en un mismo pipeline.
- Generacion de assets en pipelines automatizados: el formato GGML por bloques y el config.json con metadatos de cuantizacion facilitan la carga programatica en herramientas de build internas.
- Reproducibilidad de conversiones: sirve como referencia para verificar que la conversion sin perdida q4 desde MLX produce tensores equivalentes, util en auditorias de pesos.
- Inferencia en estaciones de trabajo Windows: el autor indica uso en Windows/Linux, lo que cubre entornos de desarrollo no Apple con GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio pesa 25,4 GB en total, repartido entre tiers q4 y q8 mas text encoder y VAE densos; la VRAM necesaria depende del tier cargado y del componente denso, pero no se aportan cifras.
- GPU recomendadas: no disponible. El autor solo indica plataformas (Windows/Linux) y motor (Candle), sin listar GPUs concretas.
- GPU de consumo: no confirmado. La existencia de un tier q4 sugiere que el objetivo es reducir requisitos, pero no hay datos que permitan afirmar que quepa en una RTX 4090 u otra GPU consumer.
- Opciones de despliegue: Candle (libreria Rust) es el runtime previsto; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y por tratarse de un modelo de difusion estos motores no serian aplicables de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (difusion texto-a-imagen empaquetados para Candle) ni datos de rendimiento que permitan establecer una comparacion fundamentada.

## Limitaciones y advertencias

- Licencia "other": los terminos concretos estan en el fichero LICENSE de cada carpeta de tier y son los mismos que los del repositorio fuente; es obligatorio revisarlos antes de cualquier uso comercial.
- No es un modelo original: es una conversion de pesos; cualquier limitacion del modelo fuente (sesgos, calidad de generacion, alucinacion visual) se hereda sin que se documente aqui.
- Ausencia total de documentacion sobre sesgos, idiomas, resolucion de salida o datos de entrenamiento.
- El tier q4, aunque se describe como conversion sin perdida desde MLX q4, parte de un peso ya cuantizado; el tier q8 es el mas fiel al bf16 original.
- El text encoder y el VAE permanecen densos, por lo que el ahorro de memoria del tier q4 solo aplica al transformer.
- Soporte limitado a Windows y Linux; en macOS el autor remite a los tiers MLX, lo que implica que este repositorio no es la via recomendada en Apple Silicon.
- Sin descargas ni likes en el momento de la consulta y sin pipeline declarado en Hugging Face: la madurez y el soporte comunitario son inexistentes.
- No hay garantias de compatibilidad futura con versiones de Candle distintas de la usada en la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/chroma1-flash-candle
- Modelo fuente (MLX): https://huggingface.co/SceneWorks/chroma1-flash-mlx (commit 6a9cb6178709559461506bf247f708d0d1008d00)
- Repositorio de inferencia del autor: https://huggingface.co/SceneWorks/inference
- Candle (framework Rust): no se proporciona enlace en la informacion disponible
- Paper, blog o demo: no disponibles
