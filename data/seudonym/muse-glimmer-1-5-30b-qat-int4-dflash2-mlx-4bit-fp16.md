# seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16

## Resumen

Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16 es un modelo borrador (draft model) auxiliar para decodificacion especulativa, derivado de la familia Muse-Glimmer 1.5 de 30B de meta-models y publicado por el usuario seudonym. No es un modelo generativo autonomo: actua como drafter DFlash2 junto a un modelo objetivo (por ejemplo, Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit o Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit) para acelerar la inferencia en Apple Silicon.

Esta variante concreta es un build "offline-FP16" de 1,87 GB (1,74 GiB, un unico shard) pensado para Macs con Apple M1 y M2, que carecen de ALUs nativas de BF16. Incluye 36 tensores de pesos QAT de 4 bits empaquetados en uint32 (identicos byte a byte al original) y 117 tensores convertidos de bfloat16 a float16 sin NaN ni Inf. Su relevancia radica en que permite usar decodificacion especulativa en hardware Apple antiguo evitando la emulacion software de BF16 en las 5 capas del drafter, las convoluciones dinamicas y el selector de candidatos.

La ficha se refiere al repositorio MLX con licencia Apache-2.0 sujeto a la USAGE_POLICY de Meta. El modelo base pertenece a la arquitectura qwen3 con soporte multimodal (mlx-vlm) aunque las capacidades concretas de la familia original no constan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetas qwen3, mlx-vlm); modelo borrador DFlash2 de 5 capas segun la model card |
| Parametros totales | Corresponde a la familia de 30B, pero el recuento de parametros del repositorio no esta verificado; no disponible |
| Parametros activos | No disponible (no se indica arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos QAT INT4 (4 bits, group_size=64, affine) empaquetados en uint32; scales, biases, norm y demas tensores en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0, sujeta a la USAGE_POLICY de Meta |
| Formato de pesos | safetensors (un unico shard, model.safetensors de 1.870.223.894 bytes); libreria mlx |
| Tamano del repositorio | 1,9 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-INT4-assistant; seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit |

## Arquitectura y entrenamiento

Se trata de un drafter DFlash2 para decodificacion especulativa emparejado con un modelo objetivo Muse-Glimmer 1.5. La model card describe una estructura de 5 capas con convoluciones dinamicas y un selector de candidatos, coherente con los tags qwen3 y mlx-vlm del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni proceso de RLHF/DPO.

La innovacion principal de este repositorio es la conversion determinista a FP16: los 36 tensores QAT de 4 bits se mantienen byte a byte identicos al build BF16 original (seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit), mientras que los 117 tensores en bfloat16 se castean a float16 (max|v| = 18,1250, 0 NaN/Inf, 105 subnormales que pasan a cero). El config.json se actualiza con dtype float16. Segun el autor, en Apple M5 Max con BF16 nativo el build BF16 es mas rapido (107,2 frente a 93,5 tok/s en edicion de codigo, y 96,1 frente a 76,0 tok/s en muestreo sobre QAD-INT4), mientras que este build FP16 es preferible en M1/M2 por evitar la emulacion de BF16.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa: no genera respuestas finales, propone secuencias candidatas que el modelo objetivo verifica.
- Aceleracion de inferencia en Apple Silicon (M1 y M2) mediante DFlash2 con block_size configurable (8 en el ejemplo de configuracion).
- Modo de verificacion adaptativo (dflash_verify_mode: "adaptive").
- Integracion con oMLX 0.8.7 o superior mediante configuracion JSON con dflash_enabled y dflash_draft_model.
- Compatibilidad con modelos objetivo cuantizados, como Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit y Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit.
- Soporte de vision heredado de la arquitectura mlx-vlm del modelo base, aunque las capacidades concretas no estan documentadas en la informacion disponible.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente autonomo para este build.

## Casos de uso

- Aceleracion de chat local en Mac M1/M2: emparejando este drafter con el modelo objetivo QAD-INT4 en oMLX, el usuario obtiene generacion de texto mas rapida sin emulacion de BF16 en el borrador.
- Autocompletado y edicion de codigo en IDE: con bloques de 8 tokens y verificacion adaptativa, el drafter acelera la escritura asistida en editores que consumen modelos locales via MLX.
- Generacion de texto en portatiles con memoria unificada limitada: el drafter pesa solo 1,87 GB, por lo que la huella adicional sobre el modelo objetivo es reducida.
- Asistentes de documentacion offline: el par drafter-objetivo permite ejecutar tareas de redaccion sin conexion en equipos Apple sin GPU dedicada.
- Prototipado de pipelines de decodificacion especulativa: util para investigadores que evaluan configuraciones DFlash2 (tamano de bloque, verificacion adaptativa, cuantizacion del borrador).
- Respuesta en tiempo real en aplicaciones de escritorio: en M5 Max el autor mide hasta 107,2 tok/s en edicion de codigo con el build BF16, referencia que este build FP16 busca acercar en M1/M2.
- Despliegue embebido en flujos oMLX: la configuracion is_hidden: true permite que el drafter no aparezca en el selector de modelos del usuario final.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones A/B del autor sobre Apple M5 Max comparando el build BF16 frente a este build FP16:

| Escenario | BF16 (tok/s) | FP16 (tok/s) |
|---|---|---|
| Edicion de codigo | 107,2 | 93,5 |
| Muestreo sobre QAD-INT4 | 96,1 | 76,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el drafter ocupa 1,87 GB en disco; no se proporciona estimacion de memoria en inferencia. No debe inferirse VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: Apple Silicon exclusivamente (libreria MLX). M1 y M2 son el objetivo principal de este build FP16; para M3, M4 y M5 el autor recomienda el build BF16.
- Inferencia en consumer GPU: no aplica a GPUs NVIDIA/AMD; requiere Mac con Apple Silicon.
- Opciones de despliegue: oMLX 0.8.7+ (el ejemplo de configuracion exige dflash_draft_quant_enabled: false, dflash_block_size: 8 y dflash_verify_mode: "adaptive"). No se documentan otros servidores (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no se publican mediciones especificas para M1/M2; solo las cifras comparativas en M5 Max incluidas en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Este build (FP16) | Drafter DFlash2 | No verificado | No disponible | Inferior al BF16 en M5 Max; recomendado en M1/M2 | Apache-2.0 | Apple MLX |
| seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | Drafter DFlash2 BF16 | No verificado | No disponible | 107,2 tok/s (edicion de codigo) y 96,1 tok/s (muestreo) en M5 Max | Apache-2.0 | Apple MLX |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | Modelo objetivo | Familia 30B | No disponible | No disponible | Apache-2.0 | Apple MLX |
| Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit | Modelo objetivo | Familia 30B | No disponible | No disponible | Apache-2.0 | Apple MLX |

No se dispone de datos de modelos drafter equivalentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: la propia model card indica que es un "companion draft model" y debe emparejarse con un modelo objetivo compatible; usarlo solo produce salidas sin sentido.
- Sesgos conocidos: no disponible; al no ser un modelo generativo final, los sesgos del sistema dependen del modelo objetivo.
- Riesgo de alucinacion: no aplica directamente al drafter, pero los borradores propuestos se filtran mediante la verificacion del modelo objetivo; la calidad final depende de ese paso.
- Compatibilidad hardware: en M3/M4/M5 el autor recomienda el build BF16; usar este build FP16 puede reducir el rendimiento por los casts BF16 a FP16 frente al modelo objetivo.
- Configuracion obligatoria: dflash_draft_quant_enabled debe ser false; cuantizar de nuevo el drafter degrada el selector de candidatos y las convoluciones.
- Licencia: Apache-2.0, pero sujeta a la USAGE_POLICY de Meta, que puede imponer restricciones adicionales al uso comercial; conviene revisarla antes de desplegar.
- Datos incompletos: no se documentan idiomas soportados, longitud de contexto, parametros verificados ni resultados de benchmarks estandar.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion y actualizacion el 2026-12-29; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16
- Build BF16 original: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo objetivo QAD-INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo objetivo oQ6e 6-bit: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Coleccion Muse-Glimmer 1.5 30B MLX DFlash2: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
