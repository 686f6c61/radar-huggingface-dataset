# ser13volk/Inkling-2-Mini-Unbound-v3-AWQ-W4A16-ASYM-INT4

## Resumen

Inkling-2-Mini-Unbound-v3-AWQ-W4A16-ASYM-INT4 es una cuantizacion AWQ de 4 bits (weight-only, asimetrica, grupo 128) del modelo multimodal nokeepai/Inkling-2-Mini-Unbound, la edicion sin filtros de la tercera version de thinkingmachines/Inkling-2-Mini. El modelo original emplea una arquitectura de transformer con bucles (looped transformer) y mezcla de expertos (MoE), con 26.388.641.280 parametros totales y 3.4B parametros activos, y acepta texto e imagen como entrada para generar texto. Esta build la publica ser13volk con llm-compressor y el formato compressed-tensors pack-quantized.

El objetivo de esta version es reducir el peso del checkpoint a 16.6 GB (mas 0.6 GB del modelo borrador DSpark) manteniendo el esquema, el diseno de tensores, el tokenizer y la plantilla de chat de la build AWQ v1 de Ar4ikov, de forma que sea intercambiable en despliegue con aquella. Solo se cuantizan los expertos enrutados (24 capas x 128 expertos x gate/up/down_proj = 9.216 capas lineales); atencion, router, embeddings, lm_head, torre de vision y cabeza MTP/DSpark se conservan en BF16.

Su relevancia actual es doble: por un lado, demuestra un pipeline reproducible de cuantizacion NVFP4 a INT4 para una arquitectura MoE con bucles; por otro, documenta con mediciones reales el comportamiento en inferencia (velocidad, tokens de razonamiento, pruebas de aguja en contexto largo) sobre una V100 de 32 GB. La licencia es Apache-2.0 y los idiomas declarados son ingles y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mezcla de expertos (MoE), multimodal (texto + imagen a texto) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | 3.4B |
| Longitud de contexto | Hasta 500.000 tokens en la configuracion de vLLM documentada; prueba de aguja superada a 20k, 60k y 120k |
| Tipos de cuantizacion | W4A16 asimetrica (zero point), weight-only, grupo 128; formato compressed-tensors / pack-quantized; decompresion a BF16 al cargar en transformers |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors pack-quantized); 37.932 tensores en total (9.216 pesos de experto empaquetados x4 + 1.068 planos); borrador MTP en `mtp.safetensors` (BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles (looped transformer) y MoE: 24 capas con 128 expertos enrutados por capa, de los cuales solo una fraccion se activa por token, resultando en 3.4B parametros activos sobre 26.4B totales. Incluye una torre de vision para entrada de imagen y una cabeza MTP/DSpark que actua como modelo borrador para decodificacion especulativa. La variante "Unbound" corresponde a la edicion v3 sin filtros de contenido del modelo original de thinkingmachines.

Esta build concreta no entrena el modelo: cuantiza los pesos del checkpoint v3 Unbound. Como el publicador distribuye v3 unicamente en NVFP4 y MXFP8, el autor reconstruyo la copia BF16 con la formula exacta `e2m1(code) x e4m3(per 16) x amax/2688`, verificada bit-exacta (96.1 / 99.5 / 99.9 %) contra la decompresion de referencia del publicador en una capa de produccion. La calibracion AWQ uso 108 muestras reales de chat multi-turno (82k tokens en ruso, ingles y codigo, longitud de secuencia 512), datos privados no incluidos en el repositorio. El error de pesos medido es del 10.1-10.9 % en norma relativa de Frobenius frente al origen BF16 en los expertos muestreados. Las herramientas empleadas fueron llm-compressor 0.14.0.1, compressed-tensors 0.19.0 y transformers en el commit `a10ebc3c1c44` (PR #51050).

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento (etiquetas think) y parser de razonamiento dedicado en vLLM.
- Entrada multimodal: imagen y texto a texto (pipeline image-text-to-text), con torre de vision en BF16.
- Razonamiento multi-paso y respuestas directas a peticiones de area gris (0 rechazos en 84 ejecuciones sobre 14 prompts de prueba).
- Tool calling / function calling: soporte mediante `--enable-auto-tool-choice` y `--tool-call-parser inkling`.
- Decodificacion especulativa con el borrador DSpark incluido (`--speculative-config '{"method":"dspark"}'`).
- Contexto largo: recuperacion de aguja en pajar correcta en 9 de 9 pruebas a 20k, 60k y 120k tokens.
- Capacidad de codigo: la tarea "longest increasing run" paso 308 de 308 casos frente a una referencia.
- Multilingue limitado a ingles y ruso.
- Variante sin censura ("uncensored"): responde directamente a peticiones que otros modelos rechazarian.

## Casos de uso

- Asistencia conversacional multi-turno con contexto largo: el modelo mantiene coherencia hasta 120k tokens verificados y la configuracion de vLLM admite 500k, adecuado para sesiones largas o analisis de documentos extensos.
- Analisis de imagenes con salida textual: al ser image-text-to-text, sirve para descripcion de capturas, extraccion de datos de graficos o soporte a partir de capturas de pantalla, con la torre de vision intacta en BF16.
- Agentes con tool calling: la integracion con el parser `inkling` y el modo de razonamiento permite construir agentes que encadenan llamadas a funciones y razonan sobre los resultados.
- Generacion y depuracion de codigo: validado en tareas de codigo (308/308 casos) y con soporte de muestras de codigo en calibracion; util en pipelines de CI/CD o asistentes de IDE que requieran baja latencia.
- Despliegue en hardware limitado: con 16.6 GB de pesos cuantizados y decodificacion especulativa, cabe en una sola GPU de 32 GB (verificado en V100) y permite servir con KV cache de 834k tokens.
- Investigacion sobre cuantizacion de MoE: el repositorio documenta el pipeline NVFP4 a INT4, el error de pesos y las metricas de comportamiento, util como referencia reproducible para experimentos de compresion.
- Procesamiento de documentos bilingues ingles-ruso: traduccion, resumen y extraccion de informacion en esos dos idiomas con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados en benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones propias comparando esta build con la AWQ v1, sobre una V100 de 32 GB con vLLM `v0.1.dev25855`, decodificacion especulativa DSpark, temperatura 0.7 y top_p 0.95, con 26 prompts x 6 semillas (156 peticiones por modelo):

| Metrica | AWQ v1 | Esta build (v3 Unbound) |
|---|---|---|
| Tokens de razonamiento, media / mediana | 983 / 612 | 656 / 377 (-33 % / -38 %) |
| Velocidad por peticion | 75 tok/s | 76 tok/s |
| Respuestas vacias (bucle de razonamiento hasta max_tokens) | 2 / 130 (1.5 %) | 2 / 130 (1.5 %) |
| Rechazos en 14 prompts de area gris (84 ejecuciones) | 0 | 0 |
| Aguja en pajar, 20k / 60k / 120k | no medido | 9 / 9 encontradas |
| Prueba de vision (formas y colores en PNG) | no medido | correcta |
| Codigo "longest increasing run" (308 casos) | 308 / 308 | 308 / 308 |

El autor advierte que no se validaron los benchmarks agenticos, de codigo ni de vision de los autores originales; solo se ejecutaron las comprobaciones de la tabla.

## Requisitos de hardware

- VRAM estimada: 16.6 GB de pesos cuantizados + 0.6 GB del borrador DSpark; en la prueba documentada con V100 32 GB se usaron 55 GB de VRAM en total (con KV cache de 834k tokens y `--gpu-memory-utilization 0.88`), por lo que el consumo real depende de la longitud de contexto y del cache.
- GPU recomendadas: V100 32 GB verificada; se espera compatibilidad con Ampere y Ada (el PR #69165 habilita Inkling 2 en Ampere/Ada), asi como A100 y H100 para contextos largos.
- GPU de consumo: no hay datos verificados; con 16.6 GB de pesos, una RTX 4090 de 24 GB podria alojar el modelo, pero no esta confirmado por el autor y el KV cache a contextos largos lo haria inviable.
- Opciones de despliegue: vLLM (requiere las PRs #69165 y #69141, build `v0.1.dev25855` o nightly posterior a v0.34.0); transformers con el PR #51050 y el loader `inkling_w4a16.py` incluido (INT4 se decompone a BF16 al cargar, sin ahorro de VRAM). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 76 tok/s por peticion en V100 32 GB con decodificacion especulativa; arranque del servidor de aproximadamente 70 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (Inkling-2-Mini-Unbound v3 AWQ W4A16) | 26.4B totales / 3.4B activos | hasta 500k (config. vLLM) | W4A16 asimetrica, grupo 128 | Apache-2.0 | Multimodal, sin filtros, 76 tok/s en V100 |
| Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4 (v1) | 26.4B totales / 3.4B activos | no disponible | W4A16 asimetrica, grupo 128 | Apache-2.0 | Misma arquitectura y esquema; piensa mas (983 tokens de media) y misma velocidad (75 tok/s) |
| nokeepai/Inkling-2-Mini-Unbound (v3, BF16/NVFP4/MXFP8) | 26.4B totales / 3.4B activos | no disponible | NVFP4, MXFP8 | Apache-2.0 | Modelo origen sin cuantizar a INT4; mayor huella de memoria |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser una variante "uncensored", puede producir contenido que otros modelos filtrarian, con el riesgo asociado en produccion.
- Alucinacion: no se han publicado evaluaciones de veracidad; el modo de razonamiento puede entrar en bucles de repeticion en aproximadamente el 1.5 % de las peticiones a temperatura 0.7 (el autor indica que `repetition_penalty = 1.05` rompio todos los bucles reproducidos).
- Contexto e idioma: solo ingles y ruso declarados; el rendimiento en otros idiomas no esta verificado. La ventana de 500k depende de la configuracion de vLLM y del KV cache disponible.
- Compatibilidad de runtime: las versiones publicadas de vLLM no cargan Inkling 2; se necesitan las PRs #69165 (fusionada en main el 2026-11-27, disponible tras v0.34.0) y #69141 (aun abierta). En transformers, la carga INT4 se decompone a BF16, por lo que no ahorra VRAM.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base es una edicion sin filtros; conviene revisar las obligaciones de atribucion y las politicas de uso aceptable del despliegue.
- Datos de calibracion privados no incluidos: la reproducibilidad exacta de la cuantizacion no es posible con el repositorio.
- Error de pesos del 10.1-10.9 % relativo frente al BF16 de origen; no se han validado los benchmarks oficiales del modelo original, solo las comprobaciones descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ser13volk/Inkling-2-Mini-Unbound-v3-AWQ-W4A16-ASYM-INT4
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build AWQ v1 compatible: https://huggingface.co/Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4
- llm-compressor: https://github.com/vllm-project/llm-compressor
- PR vLLM #69165 (Inkling 2 en Ampere/Ada): https://github.com/vllm-project/vllm/pull/69165
- PR vLLM #69141 (expertos enrutados compressed-tensors W4A16): https://github.com/vllm-project/vllm/pull/69141
- PR transformers #51050 (soporte Inkling 2 Mini): https://github.com/huggingface/transformers/pull/51050
