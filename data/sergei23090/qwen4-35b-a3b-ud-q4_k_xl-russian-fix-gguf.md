# sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Russian-Fix-GGUF

## Resumen

`sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Russian-Fix-GGUF` es una cuantizacion GGUF de 4 bits derivada del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario sergei23090. No es un modelo entrenado desde cero: parte de la cuantizacion oficial UD-Q4_K_XL de Unsloth y aplica exactamente dos modificaciones, un LoRA de rango 1 fusionado en la cabeza de salida (`output.weight`) para corregir fugas de ingles, caracteres chinos y empalmes entre alfabetos cirilico y latino en las respuestas en ruso, y la sustitucion de la tabla n-gram cuantizada a IQ4_NL por su version en BF16.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B base, con aproximadamente 56,4 mil millones de parametros totales segun los metadatos del Hub, de los cuales solo una fraccion se activa por token (el nombre del modelo indica 3B activos, aunque el dato exacto de parametros activos no esta disponible en la informacion proporcionada). La tabla n-gram en BF16 ocupa por si sola 40,96 GB del repositorio, lo que explica que el repo completo pese 65,7 GB pese a ser una cuantizacion de 4 bits.

Es relevante para desarrolladores que despliegan Qwen4-35B-A3B en llama.cpp o motores compatibles y necesitan calidad estable en ruso sin sacrificar el rendimiento del resto de idiomas, codigo o LaTeX. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, segun tags del repo; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible (el nombre del modelo indica A3B, ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 8192` y PolyStrata cita 32768 |
| Tipos de cuantizacion | Q4_K_XL (cuerpo principal), Q6_K (tensor `output.weight`), BF16 (tabla n-gram), IQ4_NL en la version oficial de referencia |
| Idiomas soportados | Multilingue (tag `multilingual`); correccion especifica para ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en dos shards (`-00001-of-00002` y `-00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con aproximadamente 56,4B de parametros totales. Segun la model card, el checkpoint incorpora una tabla n-gram (`per_layer_token_embd.weight`) de 128 x 160.003.584 entradas, es decir, unos 20,5B de parametros, que actua como tabla de busqueda (lookup table) y no como operando de matmul. Esta tabla es la que se sustituye por su version BF16 en este paquete.

Sobre el checkpoint oficial de Unsloth se aplican dos cambios documentados: (1) fusion del LoRA de rango 1 `0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA` en `output.weight` (Q6_K, 248.320 x 2.048), con dequantizacion de filas, aplicacion de `W += B*A` a escala 1 y una unica recuantizacion en lotes de 8192 filas; (2) copia byte a byte de la tabla n-gram BF16 publicada por ISTA-DASLab. No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en multiples idiomas, con correccion especifica para salida en ruso (elimina palabras en ingles sueltas, empalmes entre alfabetos como `existeют` y caracteres chinos).
- Preservacion de codigo, LaTeX y acronimos tecnicos durante la correccion en ruso, segun la model card.
- Soporte de entrada de imagen mediante el proyector `mmproj-BF16.gguf` de Unsloth (no incluido en este repo, pero compatible sin cambios).
- Ejecucion en llama.cpp v1.1.1 o superior y en el motor `strata-poly` de PolyStrata.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades adicionales del modelo base (razonamiento, tool calling, agentes, contexto largo) no estan documentadas en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en ruso: el ajuste del LoRA elimina fugas de ingles y caracteres chinos que degradan la calidad percibida, lo que permite desplegar respuestas consistentes en cirilico sin postprocesado.
- Generacion de documentacion tecnica bilingue: al preservar codigo, LaTeX y acronimos, el modelo sirve para redactar manuales o articulos en ruso con bloques de codigo y formulas sin corrupcion.
- Despliegue en estaciones de trabajo con GPU de consumo: con 61,2 GiB totales y la tabla n-gram como lookup table, el modelo puede repartir expertos entre VRAM y RAM; la model card cita ~59 tok/s en una RTX 4070 Ti Super de 16 GB con contexto de 32K y MTP activado.
- Integracion en pipelines de llama.cpp o llama-server: el paquete es GGUF puro y se carga con `-ngl 99 -c 8192` sin flags adicionales, lo que facilita su inclusion en servicios existentes.
- Evaluacion de calidad multilingue: util como checkpoint de referencia para medir fugas de idioma con herramientas como langleak-bench v0.4.0, citada en la model card.
- Despliegue en Windows con PolyStrata: existe un binario precompilado `strata-poly.exe` v0.1.66 con CUDA 13.2.86 para `sm_89` y `sm_120`, lo que permite ejecutar el modelo en RTX 40 y RTX 50.
- Procesamiento de imagenes con el proyector de Unsloth: aunque no se incluye en el repo, el `mmproj-BF16.gguf` funciona sin cambios con este build para tareas multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una medicion con langleak-bench v0.4.0 sobre el adaptador de rango 1, pero el texto citado se corta antes de mostrar cifras. El unico dato de rendimiento concreto es el throughput aproximado de ~59 tok/s en una RTX 4070 Ti Super de 16 GB con contexto de 32K y MTP activado, medido en una respuesta corta en ruso.

## Requisitos de hardware

- VRAM estimada: los dos shards suman 61,2 GiB. La tabla n-gram (40,96 GB) es una lookup table y puede residir en disco o RAM; el resto de tensores puede colocarse en VRAM con `-ngl`.
- En una GPU de 16 GB (RTX 4070 Ti Super) los expertos se reparten entre VRAM y RAM, con ~59 tok/s segun la model card.
- En GPUs de mayor capacidad (A100, H100, RTX 4090 de 24 GB) los expertos caben completos en VRAM.
- El binario `strata-poly.exe` incluye cubins para `sm_89` (RTX 40) y `sm_120` (RTX 50 Blackwell).
- Opciones de despliegue: llama.cpp v1.1.1 o superior (`llama-cli`, `llama-server`), PolyStrata (`strata-poly`), y el flag `--ple` para cargar la tabla n-gram como archivo separado.
- Latencia y throughput: ~59 tok/s en RTX 4070 Ti Super 16 GB con contexto 32K y MTP; no hay mas datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Russian-Fix + BF16 n-gram) | 56,4B totales | No disponible (ejemplos: 8K, 32K) | GGUF Q4_K_XL + Q6_K + BF16 | Apache 2.0 | LoRA ruso fusionado en la cabeza; tabla n-gram en BF16 |
| `unsloth/Qwen4-35B-A3B-GGUF` (UD-Q4_K_XL) | 56,4B totales | No disponible | GGUF Q4_K_XL | Apache 2.0 | Cuantizacion oficial de referencia; tabla n-gram en IQ4_NL |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` | 56,4B totales | No disponible | GGUF | Apache 2.0 | Variante con tabla n-gram BF16 publicada; sin correccion de ruso |
| `sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt` | 56,4B totales | No disponible | Basalt | Apache 2.0 | Mismo merge de LoRA en formato Basalt |

## Limitaciones y advertencias

- El LoRA se fusiona en `output.weight` con una recuantizacion adicional a Q6_K, lo que introduce un redondeo extra en la cabeza de salida respecto al checkpoint oficial.
- La correccion esta orientada exclusivamente al ruso; no hay garantia de mejoras en otros idiomas.
- El smoke test no se ejecuto en el entorno del autor porque sus builds de llama.cpp eran anteriores a v1.1.1; la verificacion se basa en comparacion byte a byte con los archivos de origen.
- El repositorio no incluye el proyector multimodal `mmproj-BF16.gguf`; para entrada de imagen hay que descargarlo aparte de Unsloth.
- El tamano total (61,2 GiB) es elevado para una cuantizacion de 4 bits debido a la tabla n-gram en BF16; en equipos con poca RAM o disco puede ser un cuello de botella.
- No hay datos publicados de benchmarks ni de sesgos; el riesgo de alucinacion es el inherente al modelo base y no se ha caracterizado en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los adaptadores de terceros utilizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Russian-Fix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion oficial Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Tabla n-gram BF16 (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paquete Basalt hermano: https://huggingface.co/sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- PolyStrata: https://github.com/simplexai-labs/PolyStrata
- Binario PolyStrata para este modelo: https://github.com/sergei23090/qwen4-russian-fix-polystrata
- Release v0.1.66-sm89-sm120: https://github.com/sergei23090/qwen4-russian-fix-polystrata/releases/tag/v0.1.66-sm89-sm120
- langleak-bench: https://github.com/baguvics/langleak-bench
