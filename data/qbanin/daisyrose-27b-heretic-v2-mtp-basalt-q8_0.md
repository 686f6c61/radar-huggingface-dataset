# QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-Q8_0

## Resumen

DaisyRose-27B-Heretic-v2-MTP-Basalt-Q8_0 es un pack de inferencia en formato `.basalt` del modelo DaisyRose-27B-Heretic-v2-MTP, un finetune en BF16 de 27B parámetros construido sobre la arquitectura `qwen35` (derivada de Qwen3.5). Lo publica el usuario QBANIN, que actúa como conversor y empaquetador: no entrena el modelo, sino que transforma los pesos BF16 del finetune original de kelsey1337 en un fichero único optimizado para el motor de inferencia Basalt, especializado en GPUs Blackwell (sm_120).

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización Q8_0 (int8) sobre una arquitectura híbrida que combina atención densa, capas de tipo SSM (el pack menciona tensores `ssm_out` y parámetros GDN alpha/beta en BF16) y una cabeza MTP (multi-token prediction) para decodificación especulativa. Por otro, ilustra un formato de distribución alternativo a safetensors/GGUF: un único fichero `.basalt` de ~30,4 GB que incluye pesos, tensores de visión (mmproj), vocabulario y metadatos.

El modelo base es un finetune "Heretic" de 27B densos con capacidades multimodales (visión) y decodificación multi-token. La información disponible no detalla el dataset de entrenamiento ni los resultados de benchmarks, por lo que esta ficha marca explícitamente como "no disponible" todo aquello que no consta en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen35` (basada en Qwen3.5): transformer denso + capas SSM/GDN + cabeza MTP + proyector de visión (mmproj) |
| Parámetros totales | 27B (denso) + cabeza MTP (blk.64); recuento exacto no disponible |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (int8) en matrices densas; BF16 en embeddings de tokens y en alpha/beta de GDN. El motor admite además NVFP4_PLANES y F8_E4M3 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (pack de un solo fichero, ~30,4 GB, SHA-256 `8cf84f08...b188e8`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parámetros sobre la arquitectura `qwen35`, que según los tensores presentes en el pack combina bloques de atención con bloques de tipo SSM (state space model) y normalización/compuertas GDN (gated delta network, presumiblemente), además de una cabeza MTP en el bloque 64 para predicción multi-token. Incorpora también un proyector multimodal (mmproj) para entrada de imágenes, lo que lo convierte en un modelo con visión. El pack Q8_0 cuantiza a int8 las matrices de atención, FFN, `ssm_out`, salida y MTP, mientras mantiene en BF16 los embeddings de tokens y los parámetros alpha/beta de las capas GDN, una decisión habitual para preservar estabilidad numérica en las partes más sensibles del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el finetune "Heretic" empleó RLHF, DPO u otras técnicas de alineación. La model card del pack tampoco documenta el proceso de entrenamiento del modelo base, solo su conversión: el pack se generó con `convert.py --checkpoint ... --head q8_0` a partir del finetune BF16 de kelsey1337 el 13 de diciembre de 2026. La innovación técnica destacable es el propio formato Basalt y el motor asociado, optimizado para GPUs Blackwell, junto con la cabeza MTP que habilita decodificación especulativa multi-token.

## Capacidades

- Generación de texto y razonamiento general, heredados del finetune DaisyRose-27B-Heretic-v2-MTP.
- Procesamiento de imágenes: el pack incluye los tensores de visión (mmproj), por lo que el modelo es multimodal entrada-imagen.
- Decodificación multi-token (MTP): la cabeza `blk.64` permite predecir varios tokens por paso, lo que puede acelerar la inferencia.
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking explícito: no disponible.

## Casos de uso

- Inferencia local en GPU Blackwell: el pack está pensado para cargarse directamente con el motor Basalt en tarjetas sm_120 (RTX 5090 y similares), lo que permite desplegar un modelo de 27B con visión en una sola GPU consumer de gama alta.
- Prototipado multimodal: al incluir el proyector de visión, se puede usar para tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados, siempre que el motor Basalt exponga la interfaz correspondiente.
- Evaluación de formatos de cuantización: útil para comparar Q8_0 frente a NVFP4 y F8_E4M3 del mismo modelo en términos de calidad y velocidad sobre hardware Blackwell.
- Generación de texto asistida de contexto medio: como modelo denso de 27B, es adecuado para redacción, resumen y reescritura, aunque la longitud de contexto no está documentada y debe verificarse antes de usarlo en producción.
- Investigación sobre decodificación especulativa: la cabeza MTP permite experimentar con técnicas de aceleración de inferencia y medir su impacto en latencia y throughput.
- Base para pipelines de inferencia autoalojada: con licencia Apache 2.0, se puede integrar en servicios internos sin restricciones de uso comercial, siempre que se valide el soporte del motor Basalt en el entorno objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa ~30,4 GB en disco; en memoria se necesita espacio adicional para el contexto KV y buffers, por lo que se recomienda un mínimo de 32 GB de VRAM y, en la práctica, 40 GB o más para contextos largos.
- GPU recomendadas: exclusivamente GPUs Blackwell (sm_120), como la RTX 5090 (32 GB) o GPUs profesionales Blackwell con más memoria. El motor Basalt no soporta arquitecturas anteriores según la model card.
- GPU consumer: sí cabe en una RTX 5090 por tamaño de pesos, aunque el margen para contexto es ajustado.
- Opciones de despliegue: motor Basalt (`basalt run ...`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` no es safetensors ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| DaisyRose-27B-Heretic-v2-MTP-Basalt-Q8_0 | 27B denso + MTP | no disponible | `.basalt` Q8_0 | apache-2.0 | Blackwell (sm_120) |
| DaisyRose-27B-Heretic-v2-MTP-Basalt-NVFP4 | 27B denso + MTP | no disponible | `.basalt` FP4 (~20,5 GB) | apache-2.0 | Blackwell (sm_120) |
| DaisyRose-27B-Heretic-v2-MTP-Basalt-F8_E4M3 | 27B denso + MTP | no disponible | `.basalt` FP8 (~30 GB) | apache-2.0 | Blackwell (sm_120) |
| kelsey1337/DaisyRose-27B-Heretic-v2-MTP | 27B denso + MTP | no disponible | BF16 (transformers) | no disponible | Amplio (GPU con suficiente VRAM) |

La comparación con modelos de otras familias (Qwen3.5 oficial, Gemma, Llama) no está disponible en la información proporcionada; las alternativas documentadas son las otras cuantizaciones del mismo modelo publicadas por QBANIN.

## Limitaciones y advertencias

- Dependencia de hardware muy restrictiva: solo funciona en GPUs Blackwell con el motor Basalt; no es portable a otros stacks de inferencia sin reconversión.
- Formato propietario: `.basalt` no es un estándar abierto ampliamente adoptado; la herramienta de conversión y el motor provienen de un repositorio de GitHub concreto, lo que añade riesgo de mantenimiento.
- Información incompleta: no se documentan contexto, idiomas, dataset de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos de evaluación que permitan cuantificarlo.
- Sesgos: no documentados; el finetune "Heretic" sugiere un ajuste que podría alterar el comportamiento de alineación por defecto, sin que la model card lo detalle.
- Licencia Apache 2.0 declarada, pero conviene verificar que el modelo base y los datos de entrenamiento permitan ese uso comercial, ya que la card del pack no lo aclara.
- Sin métricas de rendimiento publicadas: no se puede garantizar latencia ni throughput en producción.
- Recuento de descargas y likes a cero en el momento de la consulta: ecosistema muy incipiente, sin validación comunitaria.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-Q8_0
- Modelo base: https://huggingface.co/kelsey1337/DaisyRose-27B-Heretic-v2-MTP
- Cuantización NVFP4 del mismo modelo: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-NVFP4
- Cuantización F8_E4M3 del mismo modelo: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-F8_E4M3
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt: https://github.com/jesdga95/basalt/tree/main/docs
