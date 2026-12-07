# robtacconelli/Qwen3.5-9B-Defiant-Fable-NVFP4-Basalt

## Resumen

Qwen3.5-9B-Defiant-Fable-NVFP4-Basalt es una cuantizacion en NVFP4 del modelo DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, empaquetada como un unico fichero `.basalt` para el motor de inferencia Basalt. El autor del empaquetado es robtacconelli, mientras que el modelo original (un fine-tune "uncensored" de la familia Qwen3.5) lo desarrolla DavidAU. El modelo base hereda la arquitectura Qwen3.5 de 9B parametros, con atencion lineal GDN (gated delta network) combinada con capas de atencion con compuerta, y un drafter MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta publicacion es eminentemente practica: demuestra que un modelo de 9B con torre de vision y contexto de 100.000 tokens puede ejecutarse en una GPU consumer Blackwell de 8 GB (RTX 5060) a velocidades de 150-162 tok/s en generacion y con lectura de prompts de 98k tokens en unos 18 segundos. El fichero ocupa 7,2 GiB, de los cuales 4,41 GiB residen en la GPU y 1,89 GiB del embedding de tokens quedan en RAM paginada.

No obstante, el modelo requiere aplicar un parche al motor Basalt (el kernel de decodificacion GDN solo soporta anchos de 2048, 2560 y 5120, y este modelo es de 4096), por lo que no funciona con Basalt "de serie". La calidad de la cuantizacion no se ha medido con perplejidad ni KL-divergence; solo hay verificaciones manuales y una prueba de recuperacion de contexto de 98k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: atencion lineal GDN (gated delta network) + capas de atencion con compuerta; 32 capas; ancho de modelo 4096; incluye drafter MTP y torre de vision |
| Parametros totales | 9B (heredado del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 100.000 tokens en la configuracion de ejemplo; el pool de KV permite unas 136k posiciones con los overrides de 8 GB |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala UE4M3 por cada 16 valores y escala FP32 por matriz) en 200 matrices; cabeza de salida NVFP4; embedding en BF16; drafter MTP en Q8_0; proyecciones a/b de GDN en BF16; normas y torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero unico para el motor Basalt); el modelo base esta disponible en BF16 y en GGUF i1 (imatrix) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5 de 9B con arquitectura hibrida: 32 capas que combinan atencion lineal GDN (gated delta network) con capas de atencion con compuerta. El ancho de modelo es 4096, dato relevante porque el kernel GDN de Basalt solo estaba implementado para anchos de 2048, 2560 y 5120. El modelo incluye un drafter MTP (multi-token prediction) para decodificacion especulativa y una torre de vision, ambos preservados en el empaquetado.

La cuantizacion NVFP4 cubre las 200 matrices de proyeccion de las 32 capas (MLP, GDN y atencion con compuerta). El redondeo usa `fp4q_rows` de Basalt, que elige la escala de minimo error cuadratico para cada grupo de 16 valores; en 176 de las 200 matrices ese error se pondera con la importance matrix de mradermacher del mismo modelo, mientras que las proyecciones de salida GDN quedan sin ponderar porque llama.cpp almacena sus columnas de entrada en otro orden. El metodo es round-to-nearest con busqueda de escala, sin GPTQ ni entrenamiento consciente de cuantizacion. No se detallan los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento, heredados del fine-tune Qwen3.5 de 9B.
- Descripcion de imagenes: la torre de vision se conserva en BF16 y el autor verifico manualmente descripciones de imagen correctas y coherentes.
- Procesamiento de contexto largo: prueba de recuperacion de un codigo oculto cerca del inicio de un contexto de 98k tokens superada.
- Decodificacion especulativa mediante el drafter MTP incluido en el fichero.
- Servidor compatible con las APIs de OpenAI y Anthropic, lo que permite integrarlo con Open WebUI o Claude Code.
- El modelo base esta etiquetado como "uncensored" (sin censura), lo que implica un filtrado de seguridad reducido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local en GPU consumer de 8 GB: el modelo cabe en una RTX 5060 con 98k tokens de contexto ocupando 6,9 GB de VRAM, lo que permite desplegar un modelo de 9B con vision y contexto largo en hardware de gama media.
- Asistentes de codigo con contexto de repositorio: con 100k tokens de ventana y lectura de prompts a unos 5.500 tok/s, se puede cargar un fragmento amplio de codigo y mantener conversaciones multi-turno sobre el.
- Procesamiento de documentos largos con imagenes: la torre de vision en BF16 permite describir imagenes (unos 5 s por imagen 640x480 en CPU con `--vision cpu`) mientras el texto se procesa en GPU.
- Backend compatible con OpenAI para herramientas existentes: al hablar la API de OpenAI, se puede conectar a Open WebUI u otros clientes sin adaptadores.
- Endpoint compatible con Anthropic para Claude Code: permite usar el modelo como backend local en flujos de trabajo de Claude Code.
- Recuperacion de informacion en contextos muy largos: la prueba de retrieval a 98k tokens sugiere utilidad para tareas de "buscar la aguja en el pajar" sobre documentos extensos.
- Experimentacion con cuantizacion NVFP4 en Blackwell: el script `quantize_nvfp4.py` incluido permite reproducir o adaptar el proceso a otros modelos, con unos 20 minutos de cuantizacion en 14 nucleos de CPU y 4 minutos de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que la calidad "no se ha medido todavia" y que no hay numeros de perplejidad ni KL-divergence frente al modelo BF16.

Los unicos datos de rendimiento son de velocidad, medidos en una RTX 5060 de 8 GB (PCIe), contexto de 100.000 tokens en VRAM, KV cache NVFP4 y MTP activado, comparados con llama.cpp Q4_K_M (fork TurboQuant) en la misma tarjeta:

| Metrica | llama.cpp Q4_K_M | Basalt (este fichero) |
|---|---|---|
| Generacion, contexto vacio | 88-90 tok/s | 150-162 tok/s |
| Generacion, 44k tokens de contexto | 60 tok/s | 119 tok/s |
| Generacion, 78k tokens de contexto | 48 tok/s | 107 tok/s |
| Generacion, 98k tokens de contexto | 41 tok/s | 96 tok/s |
| Lectura de prompt de 98k tokens | ~82 s | 18 s |
| VRAM con 98k tokens de contexto | 7,2 GB | 6,9 GB |

## Requisitos de hardware

- GPU Blackwell obligatoria (sm_120): el motor Basalt y el formato NVFP4 estan ligados a esta generacion.
- VRAM: 4,41 GiB del modelo en GPU mas 1,89 GiB del embedding en RAM paginada; con 98k tokens de contexto el consumo total es de 6,9 GB.
- Tarjetas de 12 GB o mas: basta con `bin/basalt serve ... --max-context 100000 --kv nvfp4`.
- Tarjetas de 8 GB: requieren los overrides `BASALT_CHUNK_ROWS=1024`, `BASALT_POOL_SPARE_MIB=256`, `BASALT_LOAD_MARGIN_MIB=0` y `--vram-reserve-mib 320`; con ellos caben 100k de contexto y hay espacio en el pool de KV para unas 136k posiciones.
- GPU recomendadas: RTX 5060 8 GB (medida por el autor); cualquier Blackwell de 12 GB o mas funciona sin overrides. A100, H100 y RTX 4090 no son Blackwell y no pueden ejecutar este fichero con Basalt.
- Despliegue: exclusivamente mediante el motor Basalt (no vLLM ni TensorRT-LLM; el autor lo indica expresamente para la carpeta intermedia NVFP4). Requiere CUDA 13, CMake y Ninja, y aplicar `basalt-9b-support.patch` contra el commit `94498041`.
- Latencia y throughput: 150-162 tok/s en generacion con contexto vacio, 96 tok/s con 98k tokens de contexto, lectura de prompt de 98k en 18 s (5.500 tok/s con chunks de 1024).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Defiant-Fable-NVFP4-Basalt (este) | 9B | 100k | `.basalt` / Basalt | Apache 2.0 | Hugging Face, requiere parche y GPU Blackwell |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP (base) | 9B | no disponible | BF16 / safetensors | Apache 2.0 | Hugging Face |
| mradermacher/Qwen3.5-9B-...-i1-GGUF | 9B | no disponible | GGUF (i1 imatrix) | Apache 2.0 | Hugging Face, ejecutable en llama.cpp |
| llama.cpp Q4_K_M (fork TurboQuant) | 9B | 100k (medido) | GGUF | Apache 2.0 | Ejecutable en GPU consumer no necesariamente Blackwell |

El modelo base y la version GGUF de mradermacher ofrecen mayor portabilidad de hardware (no exigen Blackwell) a costa de menor velocidad segun las mediciones del autor. No se dispone de datos de benchmarks de calidad para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Calidad de cuantizacion no medida: no hay perplejidad ni KL-divergence frente al BF16; solo verificaciones manuales y una prueba de retrieval a 98k tokens. El riesgo de degradacion en tareas sensibles no esta cuantificado.
- Requiere parche del motor: Basalt de serie no carga el fichero porque el kernel GDN no soporta ancho 4096. El parche se aplica contra un commit concreto (`94498041`) y puede romperse con actualizaciones del repositorio.
- Dependencia de hardware: solo funciona en GPU NVIDIA Blackwell (sm_120) con CUDA 13. No es ejecutable en A100, H100, RTX 4090 ni en CPU.
- Modelo "uncensored": el fine-tune base reduce el filtrado de seguridad, lo que aumenta el riesgo de generar contenido inapropiado o danino en produccion.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de fidelidad factual.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue mas alla del ingles sin pruebas.
- Contexto: aunque se anuncian 100k tokens, la ventana efectiva con overrides de 8 GB queda limitada por el pool de KV (unas 136k posiciones), y el rendimiento decae con la longitud (de 162 a 96 tok/s entre contexto vacio y 98k).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento no estan documentados en la informacion disponible, lo que limita la evaluacion de riesgos legales.
- Cero descargas y un solo "like" en el momento de la ficha: no hay validacion de la comunidad ni reportes independientes de calidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/robtacconelli/Qwen3.5-9B-Defiant-Fable-NVFP4-Basalt
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- GGUF i1 con importance matrix: https://huggingface.co/mradermacher/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-i1-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
