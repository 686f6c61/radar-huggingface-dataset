# toriset/Qwen4-35B-A3B-Engram-Mixed

## Resumen

`toriset/Qwen4-35B-A3B-Engram-Mixed` es un ajuste fino (finetune) del modelo base `Qwen/Qwen4-35B-A3B`, publicado por el usuario `toriset` en Hugging Face. Por la nomenclatura del identificador, se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 35 000 millones de parametros totales y unos 3 000 millones activos por token, aunque la model card no detalla la arquitectura de forma explicita. El sufijo "Engram" sugiere una modificacion orientada a memoria o recuperacion de conocimiento, y "Mixed" apunta a una mezcla de componentes o formatos, pero ninguno de estos extremos esta documentado en la informacion disponible.

El repositorio ocupa 16,0 GB y emplea las etiquetas `exl3` y `vqengine`, que apuntan a pesos cuantizados en formato EXL3 (ExLlamaV3) y a un motor de inferencia denominado VQEngine, en lugar de los formatos habituales safetensors o GGUF. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0 y el modelo base pertenece a la familia Qwen4 de Alibaba.

Su relevancia es limitada por el momento: cero descargas y cero "likes" en el momento de la consulta, sin pipeline declarado, sin idiomas especificados y sin documentacion tecnica en la informacion proporcionada. Debe tratarse como un experimento comunitario de cuantizacion y ajuste, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), inferida del identificador "A3B"; no detallada en la model card |
| Parametros totales | 35 000 millones (segun el identificador del modelo) |
| Parametros activos | 3 000 millones (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (etiqueta `exl3`); no se detallan niveles de bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 / VQEngine (etiquetas `exl3` y `vqengine`); no disponible si existen safetensors o GGUF |

Datos adicionales del repositorio: tamano 16,0 GB, creado el 2026-12-14, actualizado el mismo dia, acceso gated, pipeline no disponible.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos de 35 000 millones de parametros totales y 3 000 millones activos. El ajuste "Engram-Mixed" aplicado por `toriset` no viene acompanado de descripcion alguna en la informacion disponible: se desconoce el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otra tecnica de alineamiento, y en que consiste exactamente el componente "Engram" ni la mezcla "Mixed".

La unica innovacion tecnica verificable es el formato de pesos: el uso de EXL3 (ExLlamaV3) y del motor VQEngine indica una apuesta por cuantizacion de baja precision para reducir el tamano del repositorio a 16,0 GB frente a los aproximadamente 70 GB que ocuparian 35 000 millones de parametros en FP16. No se especifica el esquema de cuantizacion por capa, el grupo de cuantizacion ni la perdida de calidad asociada.

## Capacidades

- Generacion de texto: capacidad esperada por herencia del modelo base Qwen4, no verificada en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible; no hay indicios de modalidad visual en las etiquetas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades especiales derivadas del ajuste "Engram": no disponibles.

## Casos de uso

- Evaluacion experimental de cuantizacion EXL3: el modelo permite medir la degradacion de calidad de un MoE de 35 000 millones de parametros al comprimirlo a 16,0 GB, comparando sus salidas con el modelo base `Qwen/Qwen4-35B-A3B` en tareas de generacion de texto. Es adecuado porque el repositorio existe precisamente como artefacto cuantizado.
- Pruebas de integracion con VQEngine: sirve como banco de pruebas para validar el soporte de este motor de inferencia con pesos EXL3 y arquitectura MoE, verificando carga, velocidad y consumo de memoria.
- Investigacion sobre ajustes "Engram": si el autor documenta el metodo en el futuro, el modelo seria un punto de partida para reproducir o comparar tecnicas de memoria externa o recuperacion de conocimiento en MoE.
- Despliegue en entornos con VRAM limitada: con 16,0 GB de pesos, el modelo puede cargarse en GPUs de 24 GB (por ejemplo, RTX 4090) reservando el resto para cache KV, algo inviable con el base en precision completa. Es un caso realista solo si se acepta la perdida de calidad de la cuantizacion.
- Base para nuevos ajustes comunitarios: al estar bajo Apache 2.0 y con acceso gated, puede servir como punto de partida para finetunes derivados en la misma linea experimental.
- Comparativa de formatos de cuantizacion: util para estudios que contrasten EXL3 frente a GGUF o AWQ en modelos MoE de esta escala, midiendo perplejidad y throughput.

No se recomienda ningun caso de uso en produccion con clientes reales dado que no hay benchmarks, ni documentacion de capacidades, ni historial de descargas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB solo para los pesos (tamano del repositorio); con cache KV y overhead del runtime, el minimo practico ronda los 18-20 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) como minimo para cargar los pesos; A100 40/80 GB y H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores; no cabe en GPUs de 16 GB o menos sin offload a CPU.
- Opciones de despliegue: VQEngine (etiqueta `vqengine`) y ExLlamaV3 (etiqueta `exl3`) son las opciones coherentes con el formato; no hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI con estos pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| toriset/Qwen4-35B-A3B-Engram-Mixed | 35B totales / 3B activos (segun identificador) | no disponible | Apache 2.0 | Gated, 0 descargas | Pesos EXL3, 16,0 GB |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (segun identificador) | no disponible | no disponible | Publico en Hugging Face | Referencia oficial; sin datos de benchmark en esta ficha |
| Otros MoE de ~30-40B con ~3B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar |

La comparativa se limita al modelo base por falta de informacion sobre alternativas concretas en la busqueda proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card con arquitectura, datos de entrenamiento, idiomas ni capacidades; cualquier uso en produccion es una apuesta a ciegas.
- Cero descargas y cero "likes": no existe evidencia de que el modelo haya sido validado por terceros.
- Riesgo de alucinacion: desconocido y no mitigado; no hay datos de alineamiento ni de evaluacion de fidelidad.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponibles; el campo de idiomas no esta informado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso esta gated y el modelo base puede tener condiciones propias no reflejadas en esta ficha; conviene revisar la licencia de `Qwen/Qwen4-35B-A3B`.
- Formato propietario: los pesos EXL3/VQEngine no son compatibles con los runtimes estandar (vLLM, llama.cpp, Ollama), lo que limita su portabilidad.
- Perdida de calidad por cuantizacion: no se ha medido la degradacion respecto al base.
- Fecha de creacion muy reciente (2026-12-14) con actualizacion el mismo dia: posible version preliminar o inestable.
- Etiquetas `base_model:finetune` y `region:us` sin detalle adicional sobre el proceso de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/toriset/Qwen4-35B-A3B-Engram-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
