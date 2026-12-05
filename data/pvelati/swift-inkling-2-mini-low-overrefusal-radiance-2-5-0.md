# pvelati/Swift-Inkling-2-Mini-Low-Overrefusal-Radiance-2.5.0

## Resumen

Swift-Inkling-2-Mini-Low-Overrefusal-Radiance-2.5.0 es un contenedor de cuantizacion publicado por el usuario pvelati para el motor de inferencia Radiance 2.5.0. No se trata de un modelo entrenado desde cero, sino de un empaquetado en formato `.rad` del modelo ukisai/Swift-Inkling-2-Mini, a su vez un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini. El contenedor publicado corresponde al perfil IQ4R-V4, ocupa aproximadamente 14 GiB y esta pensado para ejecutarse en una unica tarjeta de 32 GB con `tp: 1`.

El modelo subyacente es un transformer con mezcla de expertos (MoE) en bucle: 24 capas, de las cuales las 12 centrales se ejecutan tres veces por token, dando lugar a 48 visitas de capa por token. Cuenta con 128 expertos enrutados con top-8, 24 cabezas de atencion y 8 cabezas KV, dimension oculta de 2304 y un vocabulario de 201024 tokens. La longitud maxima de contexto declarada es de 1048576 tokens, aunque la configuracion de servicio sugerida limita `max-model-len` a 262144.

La relevancia de esta ficha radica en que documenta un artefacto de cuantizacion de bajo nivel (int4 rotado, sin calibracion) para un modelo de razonamiento que presume de reducir un 58,6% los tokens de pensamiento con una perdida inferior al 1%. Es un contenedor de nicho, sin descargas ni interacciones en el momento de la consulta, y con varias advertencias tecnicas relevantes (cuantizacion RTN sin Hessianos, ausencia del tower de vision, ausencia de validacion en el stack de servicio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE en bucle (arquitectura `inkling2`), con cabeza MTP |
| Parametros totales | no disponible (el contenedor empaquetado ocupa ~14 GiB en IQ4R-V4; el contenedor bf16 local ocupa 48,57 GiB) |
| Parametros activos | no disponible (128 expertos enrutados, top-8) |
| Longitud de contexto | 1048576 tokens (maximo del modelo); 262144 en la configuracion de servicio sugerida |
| Tipos de cuantizacion | IQ4R-V4 (int4 rotado) para expertos enrutados y lineales del tronco; normas, router, embeddings y cabeza MTP conservan sus codificaciones originales |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (contenedor Radiance 2.5.0, RAD2 little-endian); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El tronco de texto es Inkling 2 Mini, un modelo de mezcla de expertos con 24 capas en el que las 12 capas centrales se ejecutan tres veces por token, resultando en 48 visitas de capa por token. La configuracion incluye dimension oculta de 2304, 24 cabezas de atencion y 8 cabezas KV con `head_dim` de 128, 128 expertos enrutados con activacion top-8, dimension intermedia de 1152 y vocabulario de 201024 tokens. Se anade una cabeza MTP (multi-token prediction) de 3 capas con `block_size` 8, `markov_rank` 256 y una cabeza markov con estado RNN. El checkpoint no fija ningun drafter para decodificacion especulativa.

El ajuste fino que da lugar a Swift-Inkling-2-Mini es un derivado orientado a eficiencia de razonamiento: reduce un 58,6% los tokens de pensamiento con una perdida declarada inferior al 1% en benchmarks. El autor lo describe como de "baja sobrerrenuencia" (low over-refusal), es decir, orientado a rechazar menos peticiones benignas y legitimas, no a eliminar salvaguardas. La cuantizacion IQ4R-V4 se realizo sin datos de calibracion (directorio `CALIB` vacio), por lo que el cuantizador cayo en round-to-nearest (RTN) al no haber Hessianos registrados. La conversion se ejecuto con `--cpu`, `--max-spec 3`, `--kernels libr4d:libavx:libref`, `--max-ctx 4096`, `--max-tok 128` y `--no-error`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) segun la model card del modelo base.
- Razonamiento matematico y cientifico de nivel competitivo (resultados en AIME, HMMT, GPQA-Diamond y MMLU-Pro).
- Seguimiento de instrucciones (IFBench) y evaluacion en chino (C-Eval), aunque el contenedor declara solo ingles como idioma soportado.
- Capacidad de prediccion multi-token mediante la cabeza MTP incluida en el contenedor.
- Modelo exclusivamente de texto: el tower de vision del modelo base (23 capas, oculto 1024) no esta incluido en este contenedor.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes: no documentado en la informacion disponible.

## Casos de uso

- Razonamiento con presupuesto de tokens ajustado: el ajuste reduce un 58,6% los tokens de pensamiento, lo que abarata el coste por consulta en tareas de razonamiento encadenado frente al modelo base.
- Despliegue en una unica GPU de 32 GB: el contenedor IQ4R-V4 de ~14 GiB con `tp: 1` permite servir el modelo en una sola tarjeta profesional de 32 GB (por ejemplo, Radeon Pro R9700 o A100 de 40 GB) sin necesidad de sharding.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad de una cuantizacion int4 RTN sin calibracion frente a los pesos bf16.
- Procesamiento de documentos largos en ingles: con `max-model-len` configurado a 262144 tokens, admite entradas de cientos de miles de tokens en un solo contexto.
- Investigacion sobre sobrerrenuencia: el ajuste low-overrefusal permite estudiar el comportamiento de rechazo ante peticiones benignas en entornos controlados.
- Prototipado local de asistentes de razonamiento en ingles: gracias a la licencia Apache-2.0 y al tamano reducido del contenedor, es viable en equipos de desarrollo con una sola GPU.

## Benchmarks y rendimiento

Resultados declarados en la model card para Swift Inkling 2 Mini (modelo base del contenedor) frente a Inkling 2 Mini:

| Benchmark | Inkling 2 Mini | Swift Inkling 2 Mini |
|---|---|---|
| GPQA-Diamond | 86,67% | 85,45% |
| MMLU-Pro | 83,19% | 82,41% |
| C-Eval | 82,15% | 84,40% |
| IFBench | 76,07% | 73,73% |
| AIME 2024-2026 | 99,33% | 97,11% |
| HMMT Nov2025 | 66,67% | 64,67% |

No se han publicado resultados de benchmarks especificos del contenedor cuantizado IQ4R-V4 en la informacion disponible. La model card advierte que la cuantizacion int4 round-to-nearest puede costar calidad frente a los pesos bf16, pero no cuantifica esa perdida.

## Requisitos de hardware

- VRAM estimada: ~14 GiB para el contenedor IQ4R-V4; 48,57 GiB para el contenedor bf16 (requiere dos tarjetas de 32 GB).
- Perfil de despliegue declarado: una tarjeta de 32 GB con `tp: 1`.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona una R9700 (Radeon Pro R9700) como referencia de build, aunque no se ejecuto el servicio en ella.
- Cabe en GPU de consumo: no confirmado; 14 GiB podrian caber en tarjetas de 16 GB o superiores, pero no hay validacion publicada.
- Opciones de despliegue: exclusivamente el motor Radiance 2.5.0 (imagen `docker.io/stilldeadcode/radiance:2.5.0`); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de servicio sugerida: `tp: 1`, `max-model-len: 262144`, `max-num-seqs: 6`, `kv-cache-dtype: i8`.
- Latencia y throughput: no disponibles; el servicio no se ejecuto en esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-Low-Overrefusal-Radiance-2.5.0 | no disponible (MoE, 128 expertos top-8) | 1048576 (262144 en servicio) | `.rad` IQ4R-V4 | Apache-2.0 | Contenedor de ~14 GiB, solo texto, sin calibracion |
| ukisai/Swift-Inkling-2-Mini | no disponible (mismo tronco) | 1048576 | safetensors (bf16) | Apache-2.0 | Modelo fuente del contenedor; incluye tower de vision |
| thinkingmachines/Inkling-2-Mini | no disponible (mismo tronco) | 1048576 | safetensors | Apache-2.0 | Modelo base original; mas tokens de pensamiento |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo texto: el tower de vision (23 capas, oculto 1024) no esta incluido; puede anadirse con `rad-convert --add-vision`, pero ese paso no se ejecuto.
- Cuantizacion sin calibracion: el directorio de calibracion estaba vacio y el cuantizador uso round-to-nearest (RTN), lo que puede degradar la calidad frente a los pesos bf16.
- Sin validacion de servicio: el autor no ejecuto el stack de servicio en la R9700; la afirmacion de "una sola tarjeta" se basa en el tamano del contenedor y el perfil de la receta, no en una medicion real de VRAM.
- Idioma: declarado solo en ingles; los resultados en C-Eval no implican soporte oficial de chino.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados; el ajuste low-overrefusal puede alterar el comportamiento de rechazo de forma no medida.
- Licencia Apache-2.0: permite uso comercial, pero el contenedor es un derivado de Inkling 2 Mini (tambien Apache-2.0); consultar `NOTICE` para la atribucion.
- Ecosistema limitado: depende exclusivamente del motor Radiance 2.5.0 y del formato `.rad`, sin soporte en las herramientas de inferencia habituales.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pvelati/Swift-Inkling-2-Mini-Low-Overrefusal-Radiance-2.5.0
- Modelo fuente (ajuste fino): https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo fuente: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/blob/main/LICENSE
- Imagen de build Radiance 2.5.0: docker.io/stilldeadcode/radiance:2.5.0 (digest `sha256:25cdef937223b303d6c8657c902da018179a4af2bc97e3ad2c20450027cb82d1`)
