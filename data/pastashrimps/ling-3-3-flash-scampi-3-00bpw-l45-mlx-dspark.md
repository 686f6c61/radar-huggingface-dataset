# pastashrimps/Ling-3.3-Flash-Scampi-3.00bpw-L45-MLX-DSpark

## Resumen

Ling 3.3 Flash Scampi 3.00 BPW L45 MLX DSpark es una cuantizacion mixta de pesos en formato MLX del modelo multimodal Ling 3.3 Flash de InclusionAI, publicada por el usuario pastashrimps. El objetivo es empaquetar en un solo repositorio el modelo principal con vision, el draft DSpark de tres capas y el router BF16, todo en un total de 199,30 GiB en disco para ejecutarse en un Mac con memoria unificada de 256 GB.

La cuantizacion almacena aproximadamente 2,999965 bits por parametro (sin contar el draft) manteniendo los 512 expertos por capa enrutada y los routers en BF16. La capa 45 conserva las proyecciones gate, up y down en 2,5 bits tras evaluar 28 capas candidatas, mientras que las otras 27 parejas usan gate y up en 2 bits con proyecciones down recalibradas. Se incluye un draft DSpark de tres capas en 2 bits para decodificacion especulativa.

Esta revision ahorra 9,19 GiB respecto a Scampi 3.14 y esta pensada para Apple Silicon mediante la libreria MLX, con soporte para oMLX y un runner propio (vMLX). No es una version oficial de InclusionAI: se convirtio desde los pesos FP8 originales sin fine-tuning ni edicion de rechazos, y presenta una licencia compuesta (MITNC-1.0 para las contribuciones de pastashrimps y los terminos originales para el material upstream).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con vision (bailing_moe_v3_vl) |
| Parametros totales | no disponible (el recuento del repo es 4.366 entradas de tensor; no se infiere tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: ~3,00 bits por peso ponderado; capa 45 con gate/up/down a 2,5 bits; otras 27 parejas con gate/up a 2 bits y down recalibrado; routers en BF16 |
| Idiomas soportados | en, zh |
| Licencia | scampi-component-licenses (MITNC-1.0 para contribuciones originales + terminos upstream) |
| Formato de pesos | safetensors (MLX), 70 archivos para el modelo con vision + 1 archivo para el draft DSpark |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Ling 3.3 Flash de InclusionAI, con arquitectura bailing_moe_v3_vl: un transformer de mezcla de expertos con capacidad de vision (pipeline image-text-to-text). En esta revision se mantienen los 512 expertos por capa enrutada y los routers en BF16, y se cuantizan las proyecciones gate, up y down con precision mixta. La capa 45 se trato de forma especial: mantiene 2,5 bits en las tres proyecciones tras evaluar 28 capas candidatas. El resto de parejas usan 2 bits en gate y up con proyecciones down recalibradas.

La conversion se realizo desde los pesos FP8 originales de InclusionAI sin fine-tuning y sin ediciones de rechazo. Incluye un draft DSpark de tres capas en 2 bits (2,17 GiB) para decodificacion especulativa, con 100 entradas de tensor. El repositorio total ocupa 213.999.648.248 bytes (199,30 GiB en disco), con 71 archivos de pesos y 4.366 entradas de tensor. El modelo base indica un contexto y unos parametros concretos que esta fuente no detalla; no se dispone de esos valores aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Comprension de imagenes y texto conjunto (image-text-to-text).
- Razonamiento con modo "thinking" opcional (flag `--think` en el runner).
- Decodificacion especulativa mediante el draft DSpark de tres capas (activo por defecto en el runner).
- Soporte multimodal con vision habilitada en oMLX ("MLX VLM").
- Multilingue limitado a ingles y chino.
- Integracion con oMLX (requiere parche oMLX ZeroScampi Patcher) y con el runner vMLX incluido.

## Casos de uso

- Asistente multimodal local en Mac: el modelo procesa texto e imagenes en un unico checkpoint en MLX, adecuado para prototipos de vision-lenguaje sin salir de la maquina (requiere 256 GB de memoria unificada).
- Descripcion y analisis de imagenes en flujos offline: el runner `--image` permite analizar capturas o fotografias con un prompt de texto dirigido, con inferencia totalmente local (el setup descarga dependencias; la inferencia es offline).
- Chat interactivo de larga duracion en escritorio: la interfaz interactiva de `runner/scampi.py` permite conversaciones con `/reset` para limpiar contexto, util para prototipado rapido de asistentes.
- Experimentacion en investigacion sobre cuantizacion extrema: el repositorio conserva routers en BF16 y pesos de 2-2,5 bits, lo que permite reproducir evaluaciones de calidad frente a controles de 4 bits.
- Evaluacion de decodificacion especulativa: el draft DSpark de 2 bits permite medir aceleraciones con `--think` desactivado y distintos niveles de profundidad adaptativa (recomendado empezar en profundidad 3).
- Pruebas de integracion en oMLX: mediante el patcher v0.2.0 se puede cargar el modelo como MLX VLM con vision habilitada para evaluar pipelines multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos completos en la informacion disponible. La model card menciona una seccion de "quality checks" para comparar esta build con un control de 4 bits, pero no desglosa cifras en la informacion proporcionada.

| Dato de rendimiento | Valor |
|---|---|
| Rendimiento en M5 Ultra | mencionado en la model card, cifras no disponibles |
| Ahorro frente a Scampi 3.14 | 9,19 GiB en archivos de pesos |
| Incremento neto frente a la build 3.00 previa | 25 MiB en disco |

## Requisitos de hardware

- VRAM/memoria unificada: recomendado 256 GB de memoria unificada; probado en un M5 Ultra de 256 GB.
- Espacio en disco: 230 GB libres.
- GPU recomendadas: Apple Silicon (M5 Ultra probado). No se indica compatibilidad con GPU NVIDIA ni CUDA.
- No cabe en consumer GPU convencionales (199,30 GiB de pesos totales).
- Opciones de despliegue: MLX con el runner vMLX incluido (`runner/scampi.py`), oMLX 0.8.9 build 4515 con el oMLX ZeroScampi Patcher v0.2.0. Un cargador MLX afine generico no puede leer el formato "scampi-guard-v2".
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables ni cifras de terceros.

## Limitaciones y advertencias

- Es una cuantizacion no oficial; no proviene de InclusionAI. La fidelidad frente al modelo FP8 original no ha sido auditada en la model card, que senala explicitamente donde la build queda por debajo del control de 4 bits.
- No se aplico fine-tuning ni edicion de rechazo: los sesgos y comportamiento de seguridad del modelo base persisten sin mitigacion.
- Solo soporta ingles y chino; no hay evaluacion multilingue adicional.
- Requiere un cargador especifico ("scampi-guard-v2") o el patcher de oMLX; herramientas genericas MLX no son compatibles.
- La licencia es compuesta (MITNC-1.0 + terminos upstream); para uso comercial debe revisarse LICENSING.md y la licencia de InclusionAI.
- Consumo de recursos muy alto para macOS: 230 GB de disco y 256 GB de memoria unificada recomendados; no es apto para equipos consumer.
- El modelo base puede alucinar; no hay evaluaciones publicadas en esta fuente que acoten la tasa de alucinacion.
- Versionado complejo: los pesos corresponden a la revision `scampi-3.00.0-l45`; usar otras revisiones con este runner no es valido.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/Ling-3.3-Flash-Scampi-3.00bpw-L45-MLX-DSpark
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Draft DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Revision original 3.14: https://huggingface.co/pastashrimps/Ling-3.3-Flash-Scampi-3.00bpw-L45-MLX-DSpark/tree/32e723d4f81f3f5f4870e09120c6e0794264c9ae
- Licencias: https://huggingface.co/pastashrimps/Ling-3.3-Flash-Scampi-3.00bpw-L45-MLX-DSpark/blob/main/LICENSING.md
- Licencia MITNC-1.0: https://huggingface.co/pastashrimps/Ling-3.3-Flash-Scampi-3.00bpw-L45-MLX-DSpark/blob/main/LICENSE-MITNC-1.0.txt
- Checksums: https://huggingface.co/pastashrimps/Ling-3.3-Flash-Scampi-3.00bpw-L45-MLX-DSpark/blob/main/SHA256SUMS
- Notas de conversion: https://huggingface.co/pastashrimps/Ling-3.3-Flash-Scampi-3.00bpw-L45-MLX-DSpark/blob/main/CONVERSION.md
- oMLX ZeroScampi Patcher v0.2.0: https://github.com/pastashrimps/oMLX-ZeroScampi-Patcher/releases/tag/v0.2.0
- Backport de arquitectura Ling en oMLX: https://github.com/jundot/omlx/pull/7096
- vMLX (revision fijada): https://github.com/jjang-ai/vmlx/tree/0291a23318619cbccda3336e5a74861caf65ce10
- Guia de CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
