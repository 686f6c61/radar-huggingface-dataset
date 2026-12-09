# Pilcothink/Qwen4-35B-A3B-DFlash2-NVFP4-Quarter-dome

## Resumen

Qwen4-35B-A3B-DFlash2-NVFP4-Quarter-dome es un checkpoint de borrador (draft) para decodificacion especulativa, publicado por Pilcothink como cuantizacion NVFP4 del modelo incoai/Qwen4-35B-A3B-DFlash2. No es un modelo generativo autonomo, sino el componente "draft" que acelera la inferencia de un modelo mayor (Qwen4-35B-A3B) mediante decodificacion especulativa en hardware DGX Spark con soporte NVFP4.

El checkpoint pesa 707,09 MB en safetensors (incluyendo una cabeza LM dedicada) y contiene 36 proyecciones lineales cuantizadas en NVFP4 W4A4, mas una cabeza LM NVFP4 independiente. El repositorio ocupa 0,7 GB y la licencia es Apache 2.0.

Su relevancia es acotada: se trata de un artefacto de infraestructura para despliegues vLLM sobre DGX Spark, no de un modelo para uso general. La model card indica que las instrucciones de servicio estan "coming soon", por lo que su adopcion en produccion depende de documentacion aun no publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (checkpoint draft para decodificacion especulativa DFlash2) |
| Parametros totales | 395.158.784 (segun safetensors del repo) |
| Parametros activos | no disponible (el modelo base es A3B/MoE, pero este checkpoint es el draft) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (36 lineales de proyeccion + cabeza LM dedicada); etiqueta 8-bit en metadatos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con ModelOpt) |

## Arquitectura y entrenamiento

El checkpoint es un draft de decodificacion especulativa asociado al modelo base incoai/Qwen4-35B-A3B-DFlash2, que a su vez deriva de la familia Qwen4 (tag qwen3/qwen4). La arquitectura del draft no se detalla en la informacion disponible; lo que si se especifica es que las proyecciones del draft (36 lineas) y la cabeza LM estan cuantizadas en NVFP4 W4A4 mediante un exportador PTQ propio de Pilcothink construido con PyTorch.

No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO. El workflow de cuantizacion sigue la conversion previa Raon DFlash2 NVFP4 del mismo autor. La innovacion tecnica destacable es la combinacion de decodificacion especulativa con cuantizacion NVFP4 (4 bits) orientada a DGX Spark y vLLM, lo que reduce el coste de memoria y acelera la generacion de tokens del modelo objetivo.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: actua como draft para el modelo Qwen4-35B-A3B, proponiendo tokens que el modelo mayor verifica.
- Cuantizacion NVFP4 W4A4: inferencia de baja precision en hardware compatible (DGX Spark).
- Integracion con vLLM: el tag vllm sugiere soporte para el motor de serving, aunque las instrucciones de uso estan pendientes.
- No es un modelo generativo autonomo: no se documentan capacidades de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues.
- Cabeza LM dedicada en NVFP4 para el draft.

## Casos de uso

- Aceleracion de serving en DGX Spark: desplegar el draft junto al modelo objetivo en vLLM para reducir la latencia por token mediante decodificacion especulativa, aprovechando el soporte NVFP4 del hardware.
- Reduccion de memoria en despliegues multi-modelo: al ocupar solo 0,7 GB, el draft se puede mantener residente junto al modelo principal sin agotar la VRAM.
- Investigacion en decodificacion especulativa: usar el checkpoint como referencia para estudiar el impacto de NVFP4 W4A4 en la tasa de aceptacion de tokens del draft.
- Reproduccion de pipelines PTQ: el exportador de Pilcothink permite replicar el flujo de cuantizacion sobre otros drafts DFlash2.
- Evaluacion de vLLM con NVFP4: probar el rendimiento del motor con pesos de 4 bits en entornos DGX Spark.
- Benchmarking de hardware: medir throughput y aceptacion especulativa en plataformas con soporte NVFP4 frente a FP8/FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB para los pesos del draft (707,09 MB de payload safetensors).
- GPU recomendadas: DGX Spark (hardware objetivo declarado, con soporte NVFP4); se requiere hardware compatible con NVFP4 para aprovechar la cuantizacion.
- Consumer GPU: el tamano permite alojarlo en cualquier GPU consumer moderna, pero la inferencia NVFP4 W4A4 depende de soporte hardware especifico; no confirmado en RTX consumer.
- Despliegue: vLLM (tag declarado); otras opciones no documentadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pilcothink/Qwen4-35B-A3B-DFlash2-NVFP4-Quarter-dome | 395 M (draft) | no disponible | NVFP4 W4A4 | apache-2.0 | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 (base) | no disponible | no disponible | original (sin cuantizar) | no disponible | Hugging Face |
| Pilcothink/Raon-1-mini-dflash2-nvfp4 | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |

No se dispone de datos de rendimiento para comparar tasas de aceptacion o throughput entre estas alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como draft de decodificacion especulativa junto a un modelo objetivo compatible.
- Instrucciones de serving pendientes ("coming soon"): no hay guia de despliegue publicada, lo que dificulta su uso en produccion.
- Dependencia de hardware NVFP4: sin soporte NVFP4 nativo, la cuantizacion no aporta ventajas y puede degradar el rendimiento.
- Sin datos de benchmarks, idiomas ni contexto: imposible evaluar calidad o cobertura linguistica.
- Riesgo de alucinacion y sesgos: no evaluables por falta de informacion; al ser un draft, los tokens propuestos se verifican por el modelo mayor, lo que mitiga parcialmente el riesgo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-DFlash2-NVFP4-Quarter-dome
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo objetivo NVFP4: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-NVFP4-Quarter-dome
- Conversion previa Raon DFlash2: https://huggingface.co/Pilcothink/Raon-1-mini-dflash2-nvfp4
- PyTorch: https://github.com/pytorch/pytorch
