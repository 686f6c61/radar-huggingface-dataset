# tooltd/Qwen4-35B-A3B-Multilingual-Fix-LoRA-patch-all-gguf

## Resumen

Este repositorio no contiene un modelo completo, sino un parche de pesos para el modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador). El autor, tooltd, publica un unico tensor: la cabeza de lenguaje (`output.weight`, de dimensiones 248320 × 2048) con la LoRA Multilingual-Fix de LPFchan ya fusionada. El objetivo es permitir aplicar esa correccion multilingue sobre un GGUF ya descargado sin necesidad de bajar los aproximadamente 33 GiB del modelo completo, fusionar y recuantizar todo el archivo.

La relevancia practica es de ingenieria: la LoRA original solo afecta a `lm_head`, de modo que basta con sustituir un tensor en el GGUF existente. Cuando el tipo de cuantizacion del parche coincide con el del tensor destino, la operacion es un parche in situ que tarda segundos y no consume disco adicional; cuando difiere, la herramienta reescribe el archivo y recalcula todas las offsets. El repositorio incluye los tensores en cuatro precisiones (BF16, Q5_K, Q6_K y Q8_0) con errores medidos frente a la fusion en FP32, junto con el pipeline reproducible y el script de empalme.

El paquete se distribuye bajo licencia Apache 2.0 y esta pensado para llama.cpp (build b13186, commit d317870). El repositorio ocupa 2,3 GB y, en el momento de la consulta, no registra descargas ni likes, ademas de estar marcado como privado en la propia model card, lo que exige autenticacion previa con `hf auth login` o la variable `HF_TOKEN`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen4-35B-A3B); este repositorio contiene solo el tensor `output.weight` (cabeza LM) parcheado |
| Parametros totales | 35.000 millones (modelo base, segun nomenclatura); el tensor publicado es 248320 × 2048 |
| Parametros activos | 3.000 millones (modelo base, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q5_K, Q6_K, Q8_0 |
| Idiomas soportados | no disponible (la LoRA se denomina Multilingual-Fix) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tensor crudo `.bin` con sidecar `.json`) |
| Tamano del repositorio | 2,3 GB |
| Libreria | llama.cpp |
| Modelo base | Qwen/Qwen4-35B-A3B + LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. La LoRA Multilingual-Fix tiene rango r = 37, `lora_alpha = 37` (escala efectiva 1,0, no rsLoRA) y `target_modules: ["lm_head"]`, con matrices `lora_A` de [37, 2048] y `lora_B` de [248320, 37]. La fusion se realiza segun la definicion de PEFT: `W' = W + (alpha/r) · (B @ A)`, calculada en FP32 sobre las filas BF16. El delta resultante tiene rms de 0,0058 y afecta al 90,1 % de las 248.320 filas del vocabulario, lo que indica una correccion distribuida y no un ajuste puntual de unos pocos tokens.

El proceso de construccion evita descargar el modelo completo: se lee la cabecera del safetensors del shard 32 y se solicita por HTTP `Range` unicamente el rango de bytes de `lm_head.weight` (1,02 GB en lugar de 113 GB). Despues se descarga el adaptador (18,5 MB), se fusiona en FP32, se cuantiza con `llama-quantize --pure` y se extraen los bytes crudos del tensor. La verificacion incluye una pasada completa de decodificacion y comparacion, ademas de sha256 sobre el archivo entero. Una comprobacion independiente en float64 sobre un bloque de 16.384 filas confirma que `(merged − base)` coincide con `B @ A` hasta 7,5e-09 absoluto (1,4e-07 relativo, redondeo de float32) y que la diferencia tiene el mismo rango que la parte muestreada de `B`.

## Capacidades

- Parcheo selectivo de la cabeza de lenguaje de un GGUF de Qwen4-35B-A3B sin re-descargar ni recuantizar el modelo completo.
- Aplicacion de la correccion multilingue de la LoRA Multilingual-Fix sobre el tensor `output.weight`.
- Cuatro precisiones disponibles con error medido: BF16 (rmse 0,0000296, 0,14 % relativo), Q8_0 (0,000106, 0,56 %), Q6_K (0,000348, 1,85 %) y Q5_K (0,000702, 3,74 %).
- Empalme in situ cuando el tipo de cuantizacion coincide, con backup opcional del tensor original y posibilidad de deshacer.
- Empalme con cambio de tipo, que reescribe el archivo y recalcula todas las offsets.
- Soporte automatico de GGUFs divididos en shards (`-00001-of-0000N`).
- Verificacion previa de sha256 del `.bin` contra su sidecar y comprobacion estricta de dimensiones antes de escribir.
- Pipeline reproducible completo (`fetch_st.py`, `merge_lora.py`, `mk_gguf.py`, `extract_local.py`, `dequant.py`, `quality.py`, `review_merge.py`) bajo `run_pipeline.sh`.

## Casos de uso

- Correccion multilingue sobre un GGUF ya desplegado: si se dispone de un Qwen4-35B-A3B en Q6_K y se quiere aplicar la LoRA Multilingual-Fix, se sustituye solo `output.weight` en segundos, sin volver a descargar 33 GiB ni recuantizar el modelo entero.
- Ahorro de ancho de banda en entornos con red limitada: el pipeline descarga 1,02 GB del shard 32 mediante peticiones HTTP `Range` en lugar de los 113 GB del checkpoint completo, lo que resulta adecuado para maquinas con cuotas de transferencia.
- Actualizacion controlada de un modelo en produccion: el modo `--backup-tensor` conserva el tensor original y permite revertir el parche con un unico comando, lo que facilita pruebas A/B de la correccion multilingue sobre el mismo archivo.
- Cambio de precision del tensor de salida: se puede insertar un Q8_0 en un modelo Q4_K para mejorar la calidad de la cabeza LM; la herramienta reescribe el archivo y recalcula offsets, dejando el original intacto.
- Auditoria de calidad de cuantizacion: los sidecars `.json` con tipo, dimensiones, tamano en bytes y sha256, junto con la tabla de rmse frente a la fusion FP32, permiten documentar y verificar el impacto numerico de cada variante.
- Integracion en pipelines de CI para artefactos GGUF: los scripts de verificacion (sha256, comprobacion de forma, decodificacion y comparacion) se pueden encadenar para validar que un parche no corrompe el archivo antes de publicarlo.
- Investigacion sobre LoRAs de cabeza LM: al estar el tensor fusionado disponible en BF16 sin perdida, se puede recuantizar a cualquier tipo o analizar el delta `B @ A` para estudiar como afecta la correccion al vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente proporciona metricas de error de cuantizacion del tensor parcheado frente a la fusion en FP32:

| Variante | Tipo | Tamano | bpw | rmse vs FP32 | Relativo | Max abs |
|---|---|---|---|---|---|---|
| `BF16/output.weight.bin` | BF16 | 970,0 MiB | 16,000 | 0,0000296 | 0,14 % | 0,000764 |
| `Q5_K/output.weight.bin` | Q5_K | 333,4 MiB | 5,500 | 0,000702 | 3,74 % | 0,006778 |
| `Q6_K/output.weight.bin` | Q6_K | 397,9 MiB | 6,562 | 0,000348 | 1,85 % | 0,005959 |
| `Q8_0/output.weight.bin` | Q8_0 | 515,3 MiB | 8,500 | 0,000106 | 0,56 % | 0,001480 |

El tensor de referencia en FP32 tiene rms = 0,02102; la columna "relativo" es rmse / rms. Tiempos medidos en el pipeline sobre 16 nucleos: aproximadamente 1 minuto de descarga, 11 segundos de fusion y unos 3 segundos por tipo de cuantizacion.

## Requisitos de hardware

- El repositorio en si no requiere GPU: el empalme es una operacion de E/S sobre el archivo GGUF y funciona con Python 3.8+, sin pip, sin red y sin torch.
- Espacio en disco: el parche in situ no consume espacio adicional; el modo con cambio de tipo necesita espacio libre igual al tamano del archivo GGUF destino.
- El tensor BF16 anade 970 MiB al GGUF objetivo si se inserta directamente; Q8_0 anade 515,3 MiB, Q6_K 397,9 MiB y Q5_K 333,4 MiB.
- Para ejecutar el modelo parcheado se necesita el hardware del Qwen4-35B-A3B completo (no disponible en la informacion proporcionada); el parche solo modifica la cabeza LM.
- Despliegue: llama.cpp (build b13186, commit d317870) es el entorno de referencia; el formato GGUF es compatible con otros runners basados en ggml, aunque no se documentan en la model card.
- Latencia y throughput del modelo parcheado: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este repositorio (parche LM head) | LoRA original (LPFchan) | GGUF completo de Qwen4-35B-A3B |
|---|---|---|---|
| Contenido | Tensor `output.weight` fusionado en 4 precisiones | Adaptador PEFT (18,5 MB) | Modelo completo cuantizado |
| Tamano de descarga | 333-970 MiB por variante | 18,5 MB | aproximadamente 33 GiB |
| Requiere fusion manual | No (ya fusionado) | Si (merge + recuantizacion) | No |
| Aplicacion | Empalme sobre GGUF existente | Entrenamiento o merge con PEFT | Uso directo en llama.cpp |
| Licencia | Apache 2.0 | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el GGUF base de Qwen4-35B-A3B el tensor publicado no es utilizable.
- El repositorio figura como privado en la model card; es necesario autenticarse (`hf auth login` o `HF_TOKEN`) para descargarlo, y sin ello `hf download` devuelve 401.
- El parche solo corrige la cabeza de lenguaje; no modifica el resto de pesos del modelo, por lo que cualquier limitacion del modelo base en capas internas persiste.
- La comprobacion de forma aborta si las dimensiones no coinciden exactamente; un vocabulario distinto indica otro modelo y el tensor no se puede reutilizar.
- El empalme con cambio de tipo reescribe el archivo completo y requiere espacio libre equivalente al GGUF destino; un fallo a mitad de proceso puede dejar un archivo parcial si no se usa `--out`.
- Los errores de cuantizacion son medidos sobre el tensor, no sobre la calidad final del modelo; no se aportan evaluaciones de perplexity ni de tareas downstream.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica real de la correccion multilingue.
- Aunque la licencia del repositorio es Apache 2.0, no se detallan las condiciones de la LoRA original ni del modelo base para uso comercial; conviene verificar ambas antes de desplegar.
- El proyecto tiene cero descargas y cero likes en el momento de la consulta, y no se documentan pruebas de integracion con runners distintos de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tooltd/Qwen4-35B-A3B-Multilingual-Fix-LoRA-patch-all-gguf
- LoRA original: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de descarga referenciado en la model card: https://huggingface.co/tooltd/Qwen4-35B-A3B-GGUF-output-weight-merged
- llama.cpp: https://github.com/ggml-org/llama.cpp
