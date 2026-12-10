# Praha-Labs/Loom-MOE-2B-Stage4

## Resumen

Loom-MOE-2B-Stage4 es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por Praha-Labs, construido mediante "upcycling" a partir de Qwen3.5-2B. El modelo se encuentra en su fase Stage-4, descrita por el autor como la etapa final de mid-training orientada a contexto largo. Cuenta con 2.732.483.008 parametros totales segun los pesos en safetensors, y se distribuye en un repositorio de 10,9 GB de tamano.

La model card es extremadamente escueta: se limita a indicar que el checkpoint proviene de `ckpt/s4_A_dl2.pt` (un state_dict de entrenamiento que incluye route_scale y argumentos), y que la carpeta de Hugging Face se ha generado con el script `serve/export_hf.py` en el formato del plugin loom para vLLM. Se trata, por tanto, de una copia de seguridad privada de un experimento de investigacion, no de un modelo con documentacion de producto.

La relevancia de esta ficha es acotada: el modelo no presenta pipeline declarado, no declara idiomas soportados, no incluye datos de benchmarks ni una licencia estandar (figura como "other" sin texto adicional). Cualquier evaluacion en produccion requeriria inspeccionar directamente los pesos y los scripts de exportacion, que no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada por upcycling de Qwen3.5-2B; tag de libreria `qwen3_5_text` |
| Parametros totales | 2.732.483.008 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona "long-context / mid-training" sin cifra) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia en la informacion disponible) |
| Formato de pesos | safetensors; exportado en formato del plugin loom para vLLM |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos, obtenido por upcycling del modelo denso Qwen3.5-2B: se parte de los pesos de un modelo denso y se replican o reorganizan subredes para formar expertos, anadiendo un mecanismo de enrutamiento. La model card menciona explicitamente un parametro `route_scale` guardado junto al state_dict, lo que confirma la presencia de un router con escala de ruta ajustable. El identificador "arm A dl2" sugiere una variante concreta dentro de una busqueda de configuraciones (un "brazo" experimental con profundidad o numero de capas MoE determinado).

El checkpoint corresponde al Stage-4, definido por el autor como la fase final de mid-training centrada en contexto largo, posterior a las fases iniciales de entrenamiento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La exportacion a Hugging Face se realiza con un script propio (`serve/export_hf.py`) que genera el formato esperado por el plugin loom de vLLM, lo que indica que el autor prioriza la inferencia con vLLM frente a otros runners.

## Capacidades

- Generacion de texto autoregresiva, heredada de la base Qwen3.5-2B.
- Razonamiento y codigo: presumiblemente conserva las capacidades de la base, aunque no hay evaluacion publicada que lo confirme.
- Contexto largo: la fase Stage-4 se describe como entrenamiento de contexto largo, sin que se publique la ventana efectiva.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible; el modelo no declara lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Investigacion sobre upcycling de modelos densos a MoE: el checkpoint permite reproducir y analizar como se comporta un modelo de 2,7 mil millones de parametros totales con enrutamiento por expertos frente a su base densa Qwen3.5-2B, comparando perplejidad y calidad por dominio.
- Experimentacion con contexto largo en vLLM: al estar exportado en el formato del plugin loom, se puede desplegar directamente en vLLM para medir el rendimiento en secuencias largas y validar la afirmacion de mid-training de contexto largo del autor.
- Estudio de escalado de expertos con `route_scale`: el state_dict incluye el parametro de escala de ruta, lo que facilita experimentos controlados sobre el balanceo de carga entre expertos y su efecto en la calidad.
- Base para fine-tuning especifico de dominio: con 2,7 mil millones de parametros totales y pesos safetensors, es viable ajustarlo en una sola GPU de 24-40 GB para tareas concretas de clasificacion, extraccion o generacion asistida.
- Evaluacion comparativa de tecnicas de upcycling: sirve como punto de referencia en estudios que comparen upcycling frente a entrenamiento MoE desde cero con el mismo presupuesto de computo.
- Despliegue interno de bajo coste en tareas de generacion de texto: si el rendimiento resulta aceptable tras validacion, el tamano permite servir el modelo en una unica GPU consumer o de gama profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 5,5 GB solo para pesos, mas cache KV y overhead del runtime; en la practica, entre 8 y 12 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3 GB para pesos; en 4 bits, alrededor de 1,5-2 GB, aunque no se distribuyen pesos cuantizados en el repositorio.
- GPU recomendadas: A100 o H100 para evaluacion a contexto largo y alto throughput; RTX 4090 o RTX 3090 para desarrollo e inferencia en BF16.
- GPU consumer: cabe en tarjetas con 12 GB o mas en BF16 con contexto moderado; en 8 GB requeriria cuantizacion, no publicada.
- Opciones de despliegue: vLLM con el plugin loom (formato de exportacion declarado por el autor); otros runners como llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles; dependerian de la configuracion de expertos activos, que no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Loom-MOE-2B-Stage4 | 2,73 B | no disponible | other | Hugging Face, 0 descargas |
| Qwen3.5-2B (base densa) | ~2 B (no confirmado en la informacion) | no disponible | no disponible | no disponible |
| Alternativas MoE de ~2-3 B | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe datos de entrenamiento, idiomas, contexto ni evaluaciones; no es un modelo listo para produccion sin validacion propia.
- Licencia "other" sin texto: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con Praha-Labs o localizar el texto de licencia antes de cualquier despliegue.
- Riesgo de alucinacion y sesgos: sin evaluaciones publicadas ni filtrado documentado, no hay garantias sobre sesgos de genero, raza o idioma, ni sobre tasas de alucinacion.
- Cobertura idiomatica desconocida: al no declararse idiomas, el comportamiento en castellano no esta verificado.
- Origen experimental: se describe como "copia de seguridad privada" de un experimento de upcycling, con un identificador de brazo ("arm A dl2") que sugiere que puede no ser la mejor variante del proyecto.
- Dependencia de un plugin propio: el formato de exportacion esta ligado al plugin loom de vLLM, lo que puede limitar la portabilidad a otros motores de inferencia.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Praha-Labs/Loom-MOE-2B-Stage4
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
