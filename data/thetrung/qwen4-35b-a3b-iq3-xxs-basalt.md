# thetrung/qwen4-35b-a3b-iq3-xxs-basalt

## Resumen

`thetrung/qwen4-35b-a3b-iq3-xxs-basalt` es un empaquetado en formato `basalt` de una cuantizacion GSQ-RCO IQ3_XXS del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Lo publica el usuario thetrung sobre el modelo base de Qwen y lo distribuye como un unico fichero `.basalt` de 29.229.916.459 bytes (unos 27,2 GiB) que incluye el modelo cuantizado y un drafter DFlash 2 de bloques para decodificacion especulativa, de modo que no requiere descargas adicionales.

Su relevancia practica es que comprime un MoE de 35B hasta un tamano que puede servirse en GPUs de gama alta de consumo o en nodos de inferencia modestos, manteniendo el modelo activo pequeno (~3B) y anadiendo decodificacion especulativa integrada para reducir la latencia de generacion. Es un artefacto de nicho orientado al runtime `basalt`, no un modelo nuevo: no aporta pesos entrenados propios, sino una conversion y un repack verificados byte a byte frente al GGUF de origen.

La informacion disponible es limitada: no hay model card de capacidades, benchmarks ni datos de idiomas del modelo base en la ficha consultada, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con hyper-connections; cuantizacion GSQ-RCO |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | ~3B (segun nombre del modelo base) |
| Longitud de contexto | 180224 tokens (valor de `--max-context` usado al servir el pack) |
| Tipos de cuantizacion | IQ3_XXS-family: expertos enrutados en IQ2/IQ3, proyecciones densas en Q4_K/Q5_K/Q6_K/Q8_0, hyper-connections en BF16; 20 tensores `attn_k`/`attn_v` requantizados de BF16 a Q8_0 en la v2; drafter en NVFP4 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | basalt pack (`.basalt`, unico fichero con seccion `dflash2`); origen GGUF |
| Tamano del pack | 29.229.916.459 bytes (~27,2 GiB), incluyendo ~430 MB de `dflash2` |
| Drafter incluido | DFlash 2 block drafter (RadixArk/Qwen4-35B-A3B-Dflash2) |
| Vision | No (el GGUF de origen no incluye tensores de vision) |
| sha256 (v2) | 79f059d66e379db44b94b34b07e986728d707ea510f8f54b4c51a7b67d9a6067 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y ~3B activos, e incluye hyper-connections (tensores que en este pack se conservan en BF16). Este repositorio no entrena ni ajusta el modelo: parte de la cuantizacion GSQ-RCO IQ3_XXS publicada por ISTA-DASLab (`ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`) y la convierte al formato `basalt` con `tools/convert/convert.py`, verificando 1022 tensores byte a byte contra el GGUF de origen (0 diferencias, salvo los 20 tensores corregidos en la v2).

La innovacion tecnica del pack es doble. Por un lado, integra in situ un drafter DFlash 2 de bloques como seccion `dflash2`, con proyecciones redondeadas segun las ventanas de decodificacion del motor (NVFP4 donde las dimensiones encajan, Q8_0 en el resto); los borradores se verifican de forma exacta, por lo que el redondeo afecta a la velocidad y no a la salida. Por otro, la revision v2 corrige la incompatibilidad con el cargador native-dense del motor: los 20 tensores densos `attn_k`/`attn_v` (bloques 3, 7, ..., 39) se requantizan de BF16 a Q8_0 y se reescriben sus filas en `dense.index` (`kind=0`, `code_bits=8`, `group_elems=32`), dejando el resto de secciones byte-identicas. No hay informacion sobre datos de entrenamiento, tokens vistos, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto en modo texto unicamente; no hay soporte de vision en este pack.
- Razonamiento y generacion de codigo presumiblemente heredados del modelo base Qwen4-35B-A3B, aunque no se documentan en la ficha.
- Decodificacion especulativa integrada mediante el drafter DFlash 2, con verificacion exacta de borradores.
- Contexto de servicio configurado hasta 180224 tokens con `--kv nvfp4`.
- Soporte de tool calling, function calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de un MoE de 35B en hardware limitado: el pack de ~27,2 GiB permite cargar el modelo en una GPU de 32-48 GB o repartirlo entre varias, con solo ~3B parametros activos por token, lo que reduce el coste computacional por peticion.
- Generacion de texto de baja latencia: el drafter DFlash 2 incluido acelera la decodificacion sin descargas adicionales ni cambios en la salida, adecuado para aplicaciones interactivas donde importa el tiempo hasta el primer token y el throughput.
- Procesamiento de documentos largos: con `--max-context 180224` y KV en NVFP4, el modelo puede abordar analisis de contratos, informes o codebases extensos en una sola pasada.
- Evaluacion de cuantizaciones IQ3_XXS: util para investigadores que quieran medir la perdida de calidad de una cuantizacion agresiva de un MoE de 35B frente al modelo en BF16.
- Despliegue en el runtime basalt: equipos que ya usan el motor `basalt` pueden servir el pack con un solo comando (`./bin/basalt serve --model ...`) y aprovechar el formato nativo.
- Prototipado de decodificacion especulativa: el pack sirve como banco de pruebas para estudiar el efecto de un drafter DFlash 2 acoplado a un MoE cuantizado, con rollback posible mediante `--undo-dir`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~27,2 GiB solo para los pesos del pack; hay que sumar la cache KV en NVFP4 para el contexto configurado (180224 tokens), cuyo consumo exacto no se documenta.
- GPU recomendadas: GPUs con 32 GB o mas (por ejemplo, A100 40 GB, H100, RTX 5090 o profesionales de 48 GB); con 24 GB no cabe el pack completo salvo offload.
- Cabe en consumer GPU solo en modelos de 32 GB o superiores; en 24 GB requeriria descarga parcial a RAM.
- Opciones de despliegue: runtime `basalt` (clonar `github.com/thetrung/basalt`, compilar con `make` y ejecutar `./bin/basalt serve --model Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-v2.basalt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor advierte de que los packs autoconvertidos corren mas lentos que los packs oficiales optimizados de basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| thetrung/qwen4-35b-a3b-iq3-xxs-basalt | 35B totales, ~3B activos | 180224 (configurado) | basalt pack con DFlash 2 | Apache-2.0 | Cuantizacion IQ3_XXS, solo texto |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | safetensors (presumible) | Apache-2.0 | Modelo base sin cuantizar; referencia de calidad |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | no disponible | GGUF | Apache-2.0 | Origen de la cuantizacion; sin drafter integrado |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Drafter DFlash 2 usado en este pack |

## Limitaciones y advertencias

- Cuantizacion agresiva IQ3_XXS (expertos en IQ2/IQ3): es esperable cierta degradacion de calidad frente al modelo base en BF16, aunque no se aportan mediciones.
- Solo texto: el pack no incluye vision, por lo que cualquier capacidad multimodal del modelo base queda fuera.
- Dependencia del runtime `basalt`: no es un GGUF estandar ni safetensors; no se puede cargar en llama.cpp, vLLM u Ollama sin conversion.
- El autor advierte de que los packs autoconvertidos son mas lentos que los packs oficiales optimizados de basalt.
- La v2 corrige un fallo de carga native-dense de la v1; hay que usar `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-v2.basalt` y verificar el sha256.
- El drafter redondea sus proyecciones (NVFP4/Q8_0), lo que afecta a la velocidad pero no a la salida, segun el autor.
- No hay datos de idiomas, sesgos, alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache-2.0 heredada del modelo base; sin restricciones adicionales documentadas para uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thetrung/qwen4-35b-a3b-iq3-xxs-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de origen: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime basalt: https://github.com/thetrung/basalt
