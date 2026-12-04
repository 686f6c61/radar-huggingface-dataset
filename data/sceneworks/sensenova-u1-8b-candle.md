# SceneWorks/sensenova-u1-8b-candle

## Resumen

sensenova-u1-8b-candle es una conversión de pesos del modelo SenseNova U1 8B al formato nativo de la librería Candle, publicada por el usuario SceneWorks. El repositorio no contiene pesos originales ni documentación sobre el entrenamiento: es un artefacto de distribución que reempaqueta el modelo base (originalmente en formato MLX, publicado como SceneWorks/sensenova-u1-8b-mlx) en dos niveles de cuantización GGML, q4 (Q4_1) y q8 (Q8_0), orientados a inferencia en Windows y Linux mediante Candle.

La relevancia de esta ficha es acotada: se trata de un modelo de 8.000 millones de parámetros del que solo se conoce el nombre, el tamaño del repositorio (32,7 GB) y el esquema de cuantización. No hay model card técnica del modelo original, ni información sobre arquitectura, datos de entrenamiento, contexto o idiomas. Cualquier evaluación de capacidades o rendimiento queda fuera del alcance de la información disponible.

El uso previsto, según el propio autor, es la inferencia con Candle en Windows y Linux, reservando las versiones MLX para macOS. La licencia es "other" y se remite a un fichero LICENSE dentro de cada carpeta de cuantización, con los mismos términos que el repositorio de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer presumible por el nombre y el esquema de pesos, sin confirmar) |
| Parametros totales | 8B (deducido del nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_1 (q4, convertido sin perdida desde el tier MLX q4) y Q8_0 (q8, cuantizado desde pesos bf16); normas y embeddings en precision densa |
| Idiomas soportados | no disponible |
| Licencia | other (ver fichero LICENSE dentro de cada carpeta de tier; mismos terminos que el repositorio de origen) |
| Formato de pesos | safetensors y GGUF por bloques (gguf-blocks); cada lineal cuantizado es un tensor U8 `{base}.weight` de forma [out, in/32, block_bytes] |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base: la model card del repositorio de conversión no describe capas, atención, tipo de transformer ni mecanismo alguno. El nombre "u1" y el tamaño de 8B sugieren un modelo de lenguaje de escala media, pero no hay confirmación documental.

Respecto al entrenamiento, no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La única información técnica disponible corresponde al proceso de conversión: q4 se obtiene de forma sin pérdida desde el tier MLX q4, y q8 se cuantiza a Q8_0 desde los pesos bf16 del repositorio MLX de origen (commit b6206ea2e888198418b92f3bed31f5506c6183f9). La herramienta empleada es candle_gen::ggml_tier del proyecto SceneWorks/inference. La configuración de cuantización se declara en config.json mediante `quantization: {bits, storage: ggml}`.

## Capacidades

- Generación de texto: presumible por tratarse de un modelo de lenguaje de 8B, aunque no está documentado en la información disponible.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Inferencia nativa en Candle sobre Windows y Linux, con tiers separados para macOS vía MLX.

## Casos de uso

- Inferencia local en Windows y Linux con Candle: el repositorio está diseñado específicamente para cargar los tiers GGML con la librería Candle, de modo que un equipo con toolchain Rust puede ejecutar el modelo sin depender de Python ni de CUDA en el camino de carga.
- Despliegue en entornos con requisitos de empaquetado estricto: al distribuirse como safetensors más bloques GGUF con configuración declarada en config.json, encaja en pipelines que verifican artefactos por hash y formato antes de servir el modelo.
- Evaluación comparativa de cuantizaciones: al ofrecer q4 (Q4_1) y q8 (Q8_0) del mismo modelo base, permite medir la degradación de calidad y el ahorro de memoria entre ambos niveles en una misma infraestructura.
- Prototipado multiplataforma: el autor separa los tiers Candle (Windows/Linux) de los MLX (macOS), lo que facilita mantener una misma lógica de aplicación con backend distinto según el sistema operativo del equipo de desarrollo.
- Integración en aplicaciones Rust: el formato y la librería permiten incrustar el modelo en binarios o servicios escritos en Rust sin capa de Python intermedia.
- Archivo y reproducibilidad de pesos: al fijar el commit de origen del repositorio MLX, el repositorio sirve como referencia reproducible para reconstruir las cuantizaciones a partir de los pesos bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio (32,7 GB, que incluye ambos tiers), q8 de un modelo de 8B requiere del orden de 8-9 GB de memoria para pesos, y q4 del orden de 4-5 GB, sin contar caché KV ni overhead del runtime; estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponibles. El repositorio no especifica backend de cómputo (CUDA, Metal, CPU) ni GPU validadas.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos, q4 sería compatible con GPUs de 8 GB o más y q8 con 12 GB o más, siempre que el backend Candle soporte el dispositivo, extremo no verificado.
- Opciones de despliegue: Candle (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato gguf-blocks con tensores U8 por bloques no es directamente compatible con llama.cpp al no ser un GGUF estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de 8B. Como referencia estructural, el propio repositorio se relaciona con su origen MLX (SceneWorks/sensenova-u1-8b-mlx), pero no se aportan métricas comparables.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| sensenova-u1-8b-candle | 8B (deducido) | no disponible | other | safetensors + gguf-blocks |
| sensenova-u1-8b-mlx (origen) | 8B (deducido) | no disponible | other | MLX |
| Alternativas de 8B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay información sobre arquitectura, contexto, idiomas ni alineamiento, lo que impide evaluar idoneidad para producción.
- Licencia "other" sin texto visible: los términos se remiten a un fichero LICENSE dentro de cada carpeta de tier; es imprescindible leerlo antes de cualquier uso comercial, y no se garantiza que permita uso comercial.
- Riesgo de alucinación y sesgos: no evaluables sin model card ni benchmarks del modelo base.
- Formato no estándar: los tensores cuantizados se almacenan como U8 con forma [out, in/32, block_bytes], lo que limita la portabilidad fuera de Candle y de la herramienta candle_gen::ggml_tier.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria de la conversión.
- Fecha de creación futura (2026-11-28): el registro presenta una marca temporal anómala que conviene verificar antes de confiar en la integridad del artefacto.
- Sin garantías de que la conversión q4 sea equivalente funcional al original más allá de la afirmación de conversión sin pérdida desde el tier MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/sensenova-u1-8b-candle
- Repositorio de origen citado: SceneWorks/sensenova-u1-8b-mlx (commit b6206ea2e888198418b92f3bed31f5506c6183f9)
- Herramienta de conversión citada: SceneWorks/inference (módulo candle_gen::ggml_tier)
- Paper, blog, demo o repositorio adicional: no disponible
