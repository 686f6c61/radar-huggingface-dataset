# sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated es una cuantizacion de 3 bits en formato EXL3 de un checkpoint de DeepSeek V4.1 Flash, publicada por el usuario sousekd. El modelo base inmediato es la cuantizacion EXL3 de 3 bits de Diffbot, pensada para ejecutarse en dos GPU RTX PRO 6000, y sobre ella se ha aplicado una "abliteracion": la sustitucion byte a byte de 132 tensores de pesos y escalas en FP8 correspondientes a `attn.wo_b` y `ffn.shared_experts.w2` en las capas 4 a 36, tomados del modelo WARMIND-1017 v1.1 (`orth4c`) de jcartu. El resto de tensores conserva los bytes originales de Diffbot.

El resultado es un modelo de generacion de texto de aproximadamente 218.700 millones de parametros (segun los safetensors del repositorio), con licencia MIT y un repositorio de 520 GB. La abliteracion busca reducir los rechazos del modelo ante peticiones que el alineamiento original bloquearia, manteniendo el resto de capacidades intactas segun el autor. Es relevante para quienes necesitan desplegar un modelo grande cuantizado a 3 bits en hardware profesional con poca memoria por GPU, y para quienes investigan los efectos de la abliteracion sobre modelos de gran tamano.

Conviene senalar que la model card es extremadamente escueta: no documenta arquitectura detallada, datos de entrenamiento, idiomas ni resultados de evaluacion. La mayor parte de la informacion tecnica de esta ficha procede de los metadatos del repositorio y de la model card del modelo base, y varios campos quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek V4.1 Flash; pesos en formato EXL3) |
| Parametros totales | 218.691.507.682 (~218,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3 bits por peso (3 bpw); tensores FP8 en `attn.wo_b` y `ffn.shared_experts.w2` de capas 4-36 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato EXL3, pensado para vLLM) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base DeepSeek V4.1 Flash en la documentacion proporcionada. Los metadatos indican que el checkpoint esta en formato EXL3, un esquema de cuantizacion de 3 bits por peso que empaqueta los pesos para su carga en vLLM, y que el modelo base de Diffbot esta optimizado para ejecutarse en dos GPU RTX PRO 6000 (arquitectura SM120). Los tensores de `attn.wo_b` (proyeccion de salida de atencion) y `ffn.shared_experts.w2` (segunda proyeccion de los expertos compartidos de la capa FFN) de las capas 4 a 36 se conservan en FP8, lo que sugiere la presencia de expertos compartidos en la FFN, aunque no se confirma si el modelo es un MoE.

El proceso de abliteracion consistio en reemplazar esos 132 tensores por los equivalentes del modelo WARMIND-1017 v1.1 de jcartu, sin reentrenamiento adicional. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation.
- Razonamiento y generacion de codigo: no documentado en la model card, pero esperable en un modelo de esta familia; no confirmado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta relleno).
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Abliteracion: el modelo reduce los rechazos ante peticiones que el modelo alineado original bloquearia, segun la intencion declarada del autor.

## Casos de uso

- Investigacion sobre abliteracion: comparar el comportamiento del modelo abliterado frente al checkpoint original de Diffbot para medir el efecto de sustituir los tensores de atencion y FFN en las capas 4-36 sobre las tasas de rechazo y la calidad general.
- Despliegue en hardware de gama profesional: el formato EXL3 a 3 bpw y la guia de Diffbot para dos RTX PRO 6000 permiten servir un modelo de ~219.000 millones de parametros en un nodo de dos GPU, algo inviable en precision completa.
- Generacion de texto a gran escala con licencia permisiva: la licencia MIT facilita su uso en productos comerciales sin las restricciones de otras licencias de modelos abiertos.
- Evaluacion de cuantizacion extrema: servir como referencia para estudiar la degradacion de calidad de un modelo grande cuantizado a 3 bits frente a versiones de mayor precision.
- Fine-tuning o destilacion sobre una base cuantizada: usar los pesos EXL3 como punto de partida para experimentos de adaptacion con recursos limitados.
- Pruebas de robustez y seguridad: analizar como responde un modelo abliterado ante prompts adversarios, util para equipos de red teaming que necesitan un modelo sin filtros de rechazo para evaluar defensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un archivo `BENCHMARKS.md`, pero su contenido no forma parte de los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 520 GB, por lo que la inferencia requiere al menos ese orden de magnitud de memoria agregada; a 3 bpw, los ~218.700 millones de parametros ocupan aproximadamente 82 GB solo en pesos, mas overhead de escalas, cache KV y activaciones.
- GPU recomendadas: el modelo base de Diffbot esta disenado para dos RTX PRO 6000 (SM120); tambien es plausible su uso en A100 80 GB o H100 80 GB en configuraciones multi-GPU, aunque no esta documentado.
- GPU de consumo: no cabe en una GPU de consumo individual; se necesitarian varias unidades de 24 GB o mas en configuracion multi-GPU, sin confirmacion del autor.
- Opciones de despliegue: vLLM (formato EXL3), siguiendo la guia de inicio rapido de Diffbot y el directorio `recipe/` incluido en la descarga.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated | ~218,7 mil millones | no disponible | EXL3 3 bpw | MIT | Abliterado sobre base Diffbot |
| diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible | no disponible | EXL3 3 bpw | MIT | Modelo base, sin abliterar |
| jcartu/WARMIND-1017 (v1.1, orth4c) | no disponible | no disponible | no disponible | MIT | Fuente de los tensores de abliteracion |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa entre estos modelos.

## Limitaciones y advertencias

- La abliteracion elimina parte de los mecanismos de rechazo del modelo, lo que puede aumentar la probabilidad de generar contenido danino, ofensivo o inseguro; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La cuantizacion a 3 bits puede degradar la calidad respecto al modelo original en tareas de razonamiento complejo, matematicas o codigo; no hay evaluaciones publicadas que lo cuantifiquen.
- La model card no documenta sesgos conocidos, idiomas soportados ni limites de contexto, por lo que no se pueden evaluar riesgos especificos de sesgo o cobertura linguistica.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos para este checkpoint.
- El modelo es una combinacion de dos trabajos ajenos (Diffbot y jcartu); el autor original solo combina sus bytes, sin entrenamiento adicional.
- El repositorio es muy grande (520 GB) y su descarga y despliegue requieren infraestructura significativa.
- La licencia MIT se hereda de los modelos base, pero conviene verificar el archivo `LICENSING.md` del repositorio para confirmar las condiciones exactas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated
- Modelo base (Diffbot): https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000
- Guia de inicio rapido de Diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000/blob/df0e545faadd14f8becaee09334b40870a8de141/README.md#quick-start
- Modelo WARMIND-1017 de jcartu (revision orth4c): https://huggingface.co/jcartu/WARMIND-1017/tree/a6382f222da49b7109586eecbe1e53a10a4e0637
- Revision v1.1.0: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated/tree/v1.1.0
- Revision v1.0.0: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated/tree/v1.0.0
- Benchmarks del repositorio: BENCHMARKS.md (incluido en el repositorio)
- Notas de construccion: BUILD.md (incluido en el repositorio)
- Licencias: LICENSING.md (incluido en el repositorio)
