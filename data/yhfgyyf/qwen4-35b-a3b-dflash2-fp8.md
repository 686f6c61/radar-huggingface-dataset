# yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8

## Resumen

Qwen4-35B-A3B-Dflash2-FP8 es un modelo borrador (draft model) cuantizado en FP8, publicado por el usuario yhfgyyf, diseñado especificamente para decodificacion especulativa del modelo Qwen4-35B-A3B-FP8 en SGLang. No se trata de un modelo de proposito general, sino de un componente auxiliar que acelera la inferencia del modelo objetivo prediciendo varios tokens por paso, que el modelo principal verifica despues.

El modelo deriva de RadixArk/Qwen4-35B-A3B-Dflash2, un borrador en BF16 de 790,3 MB y 81 tensores, que aqui se cuantiza con el formato compressed-tensors: pesos FP8 E4M3 por canal con MSE optimo y activaciones FP8 dinamicas por token. El resultado ocupa 533,8 MB, un 32,5 % menos de VRAM, manteniendo una similitud coseno de 0,99966 frente a los pesos BF16 originales en cada capa lineal cuantizada.

Su relevancia es practica: permite ejecutar el pipeline de decodificacion especulativa de Qwen4-35B-A3B-FP8 en una unica GPU de consumo, concretamente una RTX 4090 de 48 GB, mediante el repositorio de despliegue del mismo autor. La licencia es Apache 2.0 y la libreria de referencia es SGLang. El nombre comercial sugiere una familia Qwen4 con 35B de parametros totales y 3B activos (MoE), pero los pesos reales de este repositorio suman 395.158.784 parametros, coherente con un borrador de decodificacion especulativa y no con el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa (dflash2) derivado de Qwen4; componentes de atencion y MLP con convoluciones (attention_conv, mlp_conv) y selector de candidatos |
| Parametros totales | 395.158.784 (segun safetensors del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana deslizante de cuantizacion de 2048 tokens) |
| Tipos de cuantizacion | FP8 E4M3 (pesos, per-channel MSE-optimal) + FP8 dinamico per-token (activaciones); BF16 preservado en kernel_projection, candidate_selector y RMSNorms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa, no un transformer denso convencional. La model card menciona componentes especificos: `attention_conv.kernel_projection`, `mlp_conv.kernel_projection`, un `candidate_selector` con codebooks y proyecciones, y RMSNorms. Esta estructura sugiere un mecanismo de prediccion de tokens candidatos basado en convoluciones y un selector que elige entre multiples propuestas, propio de la familia dflash2. El modelo base es RadixArk/Qwen4-35B-A3B-Dflash2 en BF16.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica documentada es la cuantizacion: pesos FP8 E4M3 por canal con criterio MSE-optimal y activaciones FP8 dinamicas por token, con preservacion en BF16 de las capas sensibles (proyecciones de kernel, codebooks y normalizaciones). El proceso de cuantizacion reporta similitud coseno de 0,99966 frente al BF16 original, con block_size=8 y sliding_window=2048.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: su funcion es proponer secuencias que el modelo objetivo Qwen4-35B-A3B-FP8 verifica en paralelo.
- Aceleracion de inferencia: reduce el numero de pasos secuenciales del modelo principal al predecir varios tokens por iteracion.
- Integracion con SGLang: disenado para el runtime sglang-qwen4-4090 y el flag `--draft-model-path`.
- Cuantizacion FP8 compatible con hardware Ada Lovelace (RTX 4090) y posteriores.
- No es un modelo de chat, razonamiento, codigo ni vision por si mismo; su unica funcion es servir de borrador.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues propias.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B-FP8 en una RTX 4090 de 48 GB: se carga como `--draft-model-path` junto al modelo objetivo y reduce la latencia por token al verificar varias propuestas por paso.
- Despliegue en servidores SGLang con un solo endpoint: el binario `sglang-qwen4-4090` arranca modelo y borrador conjuntamente en el puerto 30000, simplificando la operativa.
- Reduccion de coste en produccion: al ocupar solo 533,8 MB frente a 790,3 MB en BF16, libera VRAM para cache KV o mayor batch, lo que mejora el throughput agregado.
- Experimentacion con decodificacion especulativa: sirve como referencia para medir tasas de aceptacion de tokens y ajustar el numero de tokens propuestos por paso.
- Entornos con VRAM ajustada: permite mantener el pipeline especulativo en GPUs donde el borrador BF16 no cabria junto al modelo principal.
- Reproducibilidad de benchmarks: al fijar pesos FP8 con similitud coseno documentada, facilita comparar resultados entre despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la similitud coseno de 0,99966 entre pesos cuantizados y BF16 originales, junto con la reduccion de VRAM del 32,5 % (de 790,3 MB a 533,8 MB).

## Requisitos de hardware

- VRAM del borrador: 533,8 MB en FP8 (frente a 790,3 MB en BF16).
- GPU objetivo documentada: RTX 4090 de 48 GB (variante de 48 GB), ejecutando modelo y borrador en la misma tarjeta.
- Cabe en GPUs de consumo con suficiente VRAM libre tras cargar Qwen4-35B-A3B-FP8; el borrador en si es de menos de 1 GB.
- Despliegue: SGLang mediante el script `sglang-qwen4-4090` del repositorio yhfgyyf/sglang-Qwen4-35B-A3B-4090.
- Descarga: `huggingface-cli download yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8 --local-dir ./Qwen4-35B-A3B-Dflash2-FP8`.
- Latencia y throughput: no disponibles; dependen de la tasa de aceptacion del borrador y del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Funcion |
|---|---|---|---|---|---|
| yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8 | 395.158.784 | FP8 (compressed-tensors) | no disponible | Apache 2.0 | Borrador especulativo cuantizado |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (790,3 MB, 81 tensores) | BF16 | no disponible | no disponible | Borrador especulativo original |
| Qwen4-35B-A3B-FP8 | no disponible | FP8 | no disponible | no disponible | Modelo objetivo |

No se dispone de informacion sobre otros borradores especulativos comparables (por ejemplo, variantes EAGLE o Medusa) en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B-FP8 y el runtime SGLang no produce salidas utiles.
- La calidad de la aceleracion depende de la tasa de aceptacion de tokens; si el borrador propone tokens que el modelo objetivo rechaza, la ganancia se reduce o desaparece.
- La cuantizacion FP8 introduce una desviacion minima (similitud coseno 0,99966), no identidad exacta con el BF16.
- No hay informacion sobre sesgos, alucinacion o comportamiento multilingue del borrador, ya que su funcion no es generar respuestas finales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay validacion comunitaria publica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el modelo objetivo pueden tener condiciones propias no detalladas aqui.
- El despliegue documentado asume una RTX 4090 de 48 GB; otras GPUs requieren verificar compatibilidad con SGLang y FP8.

## Enlaces

- Hugging Face: https://huggingface.co/yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Espejo en ModelScope: https://modelscope.cn/models/yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8
- Repositorio de despliegue en RTX 4090: https://github.com/yhfgyyf/sglang-Qwen4-35B-A3B-4090
