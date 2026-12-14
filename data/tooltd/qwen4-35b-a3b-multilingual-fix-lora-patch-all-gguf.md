# tooltd/Qwen4-35B-A3B-Multilingual-Fix-LoRA-patch-all-gguf

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LoRA-patch-all-gguf es un repositorio de parches de pesos, no un modelo completo. Lo publica el usuario tooltd y contiene un unico tensor, `output.weight` (la cabeza LM, de dimensiones 248320 × 2048), extraido del modelo base Qwen/Qwen4-35B-A3B tras aplicarle el adaptador LoRA Multilingual-Fix de LPFchan, que actua exclusivamente sobre `lm_head`. Se distribuye en cuatro precisiones (BF16, Q5_K, Q6_K y Q8_0) junto con una herramienta en Python que permite insertar ese tensor en un GGUF ya descargado sin tener que volver a bajar los 33 GiB del modelo ni recomprimir todos los pesos.

El problema que resuelve es muy concreto: aplicar un LoRA que solo toca la cabeza de salida normalmente obliga a fusionar el adaptador sobre los pesos completos y recuantizar el modelo entero, un proceso caro en tiempo y disco. Este repositorio reduce la operacion a sustituir un unico tensor mediante un script de biblioteca estandar, con verificacion de sha256 y de forma antes de escribir. El resultado es una correccion multilingue aplicable en segundos sobre una cuantizacion existente.

El modelo base es un MoE de 35B parametros totales con 3B activos (segun la nomenclatura A3B), si bien el repositorio no incluye la model card completa del base ni sus especificaciones detalladas. La relevancia actual reside en la ergonomia del parcheo: demuestra un flujo de trabajo reproducible para distribuir correcciones de pesos sobre GGUF sin recompresion total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun nomenclatura del modelo base Qwen4-35B-A3B); este repo contiene solo el tensor `output.weight` de la cabeza LM |
| Parametros totales | no disponible en este repositorio (el nombre indica 35B en el modelo base, dato no verificado) |
| Parametros activos | no disponible en este repositorio (el nombre indica 3B en el modelo base, dato no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q5_K, Q6_K, Q8_0 |
| Idiomas soportados | no disponible (el LoRA aplicado se denomina "Multilingual-Fix") |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tensor suelto en `.bin` con sidecar `.json`; herramienta de parcheo en Python) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: produce un tensor derivado. El proceso documentado parte de `lm_head.weight`, en BF16 con forma [248320, 2048], alojado en el shard 32 de Qwen/Qwen4-35B-A3B. Mediante una peticion HTTP `Range` sobre la cabecera safetensors se descargan solo 1,02 GB en lugar de los 113 GB del checkpoint completo. Despues se descarga el adaptador PEFT (18,5 MB) con `lora_A` [37, 2048] y `lora_B` [248320, 37], r = 37 y lora_alpha = 37, y se fusiona en FP32 con la formula `W' = W + (alpha/r) · (B @ A)`, es decir, escala 1.0. El delta tiene rms 0.0058 y afecta al 90,1% de las 248.320 filas del vocabulario, lo que indica una correccion distribuida y no puntual.

La cuantizacion se realiza con `llama-quantize --pure` de llama.cpp (build b13186, commit d317870) partiendo del tensor FP32, y despues se extraen los bytes crudos del tensor. El repositorio incluye una verificacion independiente de la fusion con una implementacion en float64 sobre un bloque de 16.384 filas: la diferencia entre el tensor fusionado y el base coincide con `B @ A` con error absoluto de 7,5e-09 (redondeo float32) y la relacion de magnitudes es exactamente 1.000000, lo que confirma la escala `alpha/r` frente a la de rsLoRA (`alpha/sqrt(r)`). El pipeline completo (`fetch_st.py`, `merge_lora.py`, `mk_gguf.py`, `extract_local.py`, `dequant.py`, `quality.py`) se ejecuta en aproximadamente 1 minuto de descarga, 11 segundos de fusion y 3 segundos por tipo de cuantizacion en 16 nucleos.

## Capacidades

- El repositorio no es un modelo ejecutable por si mismo: aporta un tensor de cabeza LM corregido para insertarlo en un GGUF del modelo base.
- Aplicacion de la correccion multilingue del LoRA Multilingual-Fix sobre la cabeza de salida, sin recompresion del resto del modelo.
- Parcheo in situ cuando el tipo de cuantizacion del tensor coincide con el del GGUF destino (segundos, sin disco adicional).
- Parcheo con cambio de tipo (por ejemplo, Q8_0 sobre un modelo Q4_K) reescribiendo el fichero y recalculando todos los offsets.
- Soporte de GGUF divididos (`-00001-of-0000N`) con parcheo seguro dentro del shard que contiene el tensor.
- Verificacion previa de sha256 contra el sidecar y de forma (`dims`) antes de escribir; aborta si el vocabulario no coincide.
- Copia de seguridad opcional del tensor original (`--backup-tensor`) y procedimiento de deshacer documentado.
- Herramienta sin dependencias: Python 3.8+, solo biblioteca estandar, sin pip, red ni torch.

## Casos de uso

- Correccion de un GGUF ya descargado: si un usuario tiene una cuantizacion Q6_K del modelo base y detecta problemas de calidad en idiomas distintos del ingles, puede insertar el tensor Q6_K con `--backup-tensor` en segundos sin volver a descargar 33 GiB ni recuantizar.
- Distribucion de parches en produccion: un equipo que sirve el modelo con llama.cpp puede publicar actualizaciones de la cabeza LM como ficheros de ~400 MiB en lugar de redistribuir el modelo completo, reduciendo ancho de banda y tiempo de despliegue.
- Experimentacion con precisiones de la cabeza: al ofrecer BF16, Q5_K, Q6_K y Q8_0 con errores medidos, permite evaluar el impacto de la precision de `lm_head` en la perplejidad o en la calidad multilingue manteniendo fijo el resto del modelo.
- Reconstruccion reproducible del tensor: el directorio `pipeline/` permite regenerar los `.bin` desde los pesos base y el adaptador, util para auditar la fusion o adaptarla a otras revisiones del modelo.
- Integracion en pipelines de CI/CD de modelos: el script de parcheo, con dry-run, verificacion de hash y de forma, encaja como paso automatizado de validacion antes de promover una version del modelo a un endpoint.
- Auditoria de adaptadores LoRA: la verificacion independiente de la fusion (rank del delta, escala aplicada, coincidencia con `B @ A`) sirve como plantilla para validar otros adaptadores que solo tocan la cabeza de salida.
- Actualizacion de despliegues con Ollama o llama.cpp: al trabajar sobre GGUF estandar, el modelo parcheado se carga con las mismas herramientas que el original, sin cambios en la infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio unicamente documenta el error de cuantizacion del tensor respecto a la fusion en FP32:

| Fichero | Tipo | Tamano | bpw | rmse vs fusion FP32 | Relativo | Max abs |
|---|---|---|---|---|---|---|
| `BF16/output.weight.bin` | BF16 | 970,0 MiB | 16,000 | 0,0000296 | 0,14% | 0,000764 |
| `Q5_K/output.weight.bin` | Q5_K | 333,4 MiB | 5,500 | 0,000702 | 3,74% | 0,006778 |
| `Q6_K/output.weight.bin` | Q6_K | 397,9 MiB | 6,562 | 0,000348 | 1,85% | 0,005959 |
| `Q8_0/output.weight.bin` | Q8_0 | 515,3 MiB | 8,500 | 0,000106 | 0,56% | 0,001480 |

El tensor de referencia en FP32 tiene rms 0,02102, por lo que la columna relativa es rmse/rms.

## Requisitos de hardware

- Este repositorio no ejecuta inferencia: solo requiere Python 3.8+ y biblioteca estandar para el parcheo, con un consumo de CPU y disco minimo.
- Disco: entre 333 MiB (Q5_K) y 970 MiB (BF16) para el tensor a insertar; el parcheo in situ no necesita espacio adicional, mientras que el cambio de tipo requiere espacio libre igual al fichero destino.
- Memoria: el parcheo in situ opera sobre rangos de bytes del GGUF; el cambio de tipo reescribe el fichero completo, por lo que el limite practico es el tamano del modelo destino.
- VRAM para inferencia: no disponible en este repositorio; depende del modelo base y de la cuantizacion completa, no del tensor aqui distribuido.
- GPU recomendadas: no disponible (no aplica al parcheo; para la inferencia del modelo parcheado habria que consultar los requisitos del base).
- Opciones de despliegue del modelo resultante: llama.cpp y cualquier runtime compatible con GGUF (Ollama, servidores basados en llama.cpp); los tags del repositorio incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles; el tiempo de parcheo documentado es de segundos en el caso in situ.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada repositorios comparables de parches de tensor para cabezas LM en formato GGUF, ni datos de rendimiento del modelo base frente a alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un GGUF compatible del modelo base Qwen/Qwen4-35B-A3B, los tensores no son utilizables.
- El parcheo exige coincidencia exacta de `dims`; un vocabulario distinto provoca el aborto del script, lo que impide aplicar el tensor a modelos de otra familia.
- El cambio de tipo de cuantizacion reescribe el fichero completo y necesita espacio libre equivalente al modelo destino; solo el parcheo del mismo tipo es in situ.
- El LoRA solo modifica `lm_head`; no corrige sesgos, alucinaciones ni limitaciones del resto del modelo, y el alcance real de la mejora multilingue no esta cuantificado en la informacion disponible.
- No hay datos publicados sobre idiomas cubiertos, contexto, sesgos ni tasas de alucinacion del modelo resultante.
- El recuento de parametros del nombre (35B totales, 3B activos) no esta verificado en este repositorio.
- La licencia apache-2.0 del repositorio no garantiza por si sola los derechos de uso del modelo base; conviene revisar la licencia del modelo Qwen subyacente antes de un uso comercial.
- El repositorio tiene un volumen de descargas bajo (66) y una sola marca de "me gusta", por lo que la validacion por parte de la comunidad es escasa.
- El script de parcheo modifica ficheros GGUF; conviene usar siempre `--dry-run` y `--backup-tensor` antes de sobrescribir un modelo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tooltd/Qwen4-35B-A3B-Multilingual-Fix-LoRA-patch-all-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- llama.cpp (runtime y `llama-quantize`): https://github.com/ggml-org/llama.cpp
