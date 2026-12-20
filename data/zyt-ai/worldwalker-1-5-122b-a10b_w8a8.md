# ZYT-AI/WorldWalker-1.5-122B-A10B_w8a8

## Resumen

WorldWalker-1.5-122B-A10B_w8a8 es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por ZYT-AI en Hugging Face, con un total de 122B parametros y aproximadamente 10B parametros activos por token, segun se deduce de la nomenclatura "122B-A10B". El identificador de arquitectura en los tags es `qwen3_5_moe`, lo que indica que se trata de un modelo derivado o basado en la familia Qwen 3.5 MoE, y el sufijo `w8a8` junto con el tag `compressed-tensors` apunta a una cuantizacion de pesos y activaciones a 8 bits.

El modelo se distribuye en formato safetensors con un tamano de repositorio de 101,0 GB, lo que es coherente con pesos cuantizados a 8 bits de un modelo de 122B parametros. La ficha del repositorio no incluye informacion sobre licencia, idiomas soportados, pipeline ni datos de entrenamiento, por lo que muchos apartados de esta ficha quedan marcados como "no disponible".

Su relevancia radica en que representa un ejemplo de modelo MoE de gran escala cuantizado a 8 bits para despliegue, una combinacion que reduce los requisitos de memoria frente a los pesos en precision completa (fp16/bf16) manteniendo un numero elevado de parametros totales. No obstante, la ausencia de documentacion y de datos de benchmarks limita seriamente su evaluacion y su uso en produccion sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen3_5_moe`, derivada de Qwen 3.5 MoE) |
| Parametros totales | 122B |
| Parametros activos | ~10B (segun nomenclatura "A10B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 (pesos y activaciones a 8 bits), formato `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts, segun el tag `qwen3_5_moe`. En un MoE, cada token activa solo un subconjunto de los expertos (aqui aproximadamente 10B de los 122B parametros totales), lo que reduce el coste computacional por token en inferencia respecto a un modelo denso del mismo tamano. El modelo se publica cuantizado a 8 bits en pesos y activaciones (`w8a8`) mediante `compressed-tensors`, una libreria de compresion compatible con frameworks de inferencia como vLLM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Todos estos datos deben considerarse "no disponibles".

## Capacidades

- Generacion de texto autoregresiva en arquitectura MoE.
- Capacidad de razonamiento y codigo inferida por su base Qwen 3.5, aunque no documentada en el repositorio.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Cuantizacion W8A8 para reducir huella de memoria en inferencia.

## Casos de uso

- Despliegue en servidores con GPU de gran memoria: el modelo, al estar cuantizado a 8 bits, ocupa aproximadamente 101 GB en disco, lo que permite cargarlo en configuraciones con 2-4 GPUs de 40-80 GB (por ejemplo, A100 80GB o H100) y servir peticiones de generacion de texto en entornos de investigacion.
- Investigacion sobre modelos MoE cuantizados: sirve como caso de estudio para evaluar el impacto de la cuantizacion W8A8 en la calidad de salida de un MoE de 122B, comparando con versiones en bf16 si estuvieran disponibles.
- Experimentacion con arquitecturas derivadas de Qwen 3.5: util para quienes quieren probar variantes de la familia Qwen 3.5 MoE sin partir de los pesos completos.
- Evaluacion de pipelines de inferencia con `compressed-tensors`: permite validar la integracion de este formato de cuantizacion en vLLM u otros motores compatibles.
- Generacion de texto por lotes en entornos con presupuesto de memoria limitado: la reduccion a 8 bits facilita el procesamiento por lotes en comparacion con pesos en fp16.
- Benchmarking interno de calidad: al no haber datos publicados, el modelo puede usarse como sujeto de pruebas internas de razonamiento o codigo, siempre que se valide su comportamiento antes de cualquier uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 101 GB para los pesos en W8A8, mas memoria adicional para el contexto KV cache y overhead del runtime. En la practica, se requiere un total de 120-140 GB de VRAM para un despliegue funcional.
- GPU recomendadas: configuraciones multi-GPU con A100 80GB (2 unidades), H100 80GB (2 unidades) o similar.
- Cabe en consumer GPU: no. Un modelo de 122B parametros, incluso cuantizado a 8 bits, supera la VRAM de cualquier GPU de consumo (RTX 4090 con 24 GB, por ejemplo).
- Opciones de despliegue: vLLM (compatible con `compressed-tensors`), TGI y otros motores que soporten el formato. llama.cpp y Ollama no estan confirmados para este formato W8A8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldWalker-1.5-122B-A10B_w8a8 | 122B | ~10B | no disponible | no disponible | Hugging Face (ZYT-AI) |
| Qwen 3.5 MoE (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de ~100B+ | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos concretos de la misma categoria, dado que no hay informacion sobre licencia, contexto ni rendimiento del modelo evaluado ni de sus competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card con detalles de entrenamiento, datos, licencia ni idiomas, lo que impide evaluar su idoneidad para uso comercial o produccion.
- Licencia no disponible: no se puede asumir permiso de uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinacion: al no haber benchmarks ni evaluaciones publicadas, no se conoce su tasa de alucinacion ni su robustez.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Cuantizacion W8A8: la cuantizacion a 8 bits puede degradar la calidad de salida respecto a los pesos originales en bf16, especialmente en tareas de razonamiento complejo; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Repositorio con muy baja traccion (11 descargas, 0 likes): no hay evidencia de validacion por parte de la comunidad.
- Compatibilidad de despliegue limitada: el formato `compressed-tensors` W8A8 no es universalmente soportado por todos los motores de inferencia; verificar compatibilidad antes de invertir en infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/ZYT-AI/WorldWalker-1.5-122B-A10B_w8a8
