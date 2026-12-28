# OpenIntelligenceNet/Ling-3.3-flash-OBLITERATED-GGUF

## Resumen

Ling-3.3-flash-OBLITERATED-GGUF es una distribucion cuantizada en formato GGUF del modelo Ling-3.3-flash-OBLITERATED, un derivado de Ling-3.3-flash con el comportamiento de rechazo (refusal) eliminado mediante tecnicas de abliteration. Lo publica OpenIntelligenceNet, con licencia MIT, y esta pensado para ejecutarse en llama.cpp mediante un fork especifico (XylolabsInc/llama.cpp, rama `ling-3.3`).

Los pesos completos del modelo base rondan los 564.000 millones de parametros segun los metadatos del Hub, con una arquitectura de tipo MoE identificada por el tag `bailingmoe3`. El repositorio ocupa 640,9 GB e incluye distribuciones K-quant estandar sin matriz de importancia (imatrix) en Q2_K y Q3_K_M. Solo contiene pesos de texto: no se incluye proyector de vision.

Su relevancia es acotada y muy especifica: es una opcion de despliegue local para usuarios que necesHot disponibles los K-quants sin el sistema de refusals del modelo original, y que esten dispuestos a usar un fork no principal de llama.cpp. No se declaran benchmarks ni idiomas soportados, y las descargas registradas son minimas (3), lo que indica un artefacto recien publicado y poco contrastado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `bailingmoe3`), transformer con expertos enrutados |
| Parametros totales | 564.013.730.368 (aprox. 564 B segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M (K-quants estandar, sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (folder completo Q2_K y Q3_K_M; apuntar al fichero `-00001-of-`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE (`bailingmoe3`) segun los tags de la model card, con aproximadamente 564.000 millones de parametros totales. El proceso de abliteration, aplicado por el autor del modelo base OBLITERATUS/Ling-3.3-flash-OBLITERATED, elimina el comportamiento de rechazo (refusal) modificando los pesos; no se detalla la metodologia exacta ni los datos de entrenamiento originales en la informacion disponible.

La cuantizacion a GGUF se realizo sin matriz de importancia: Q3_K_M usa Q3_K para los expertos enrutados (proyecciones down en Q4_K) y Q8_0 para el resto de matrices grandes; Q2_K usa Q2_K para los expertos enrutados (proyecciones down en Q3_K) y Q8_0 para las demas matrices grandes. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational`, endpoints compatibles).
- Modelo abliterated: el comportamiento de rechazo ha sido eliminado, por lo que no aplica filtros de seguridad del modelo original.
- Razonamiento y codigo: no confirmado por la informacion disponible; el modelo base es un Ling-3.3-flash, pero la card no documenta capacidades concretas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision: no incluida (solo pesos de texto, sin proyector).
- Modo thinking: no disponible.

## Casos de uso

- Despliegue local de un modelo de ~564 B parametros en formato GGUF: util para experimentar con MoE de gran escala en infraestructura propia usando llama.cpp (fork XylolabsInc) o motores compatibles con GGUF.
- Investigacion sobre abliteration: permite estudiar el efecto de la eliminacion de refusals en un modelo MoE de gran tamano, comparando Q2_K y Q3_K_M como variantes de bajo bitwidth.
- Generacion de texto sin restricciones de seguridad para entornos controlados: escenarios de red teaming o evaluacion de robustez donde se necesita un modelo sin refusal, siempre con las cautelas legales de licencia MIT.
- Inferencia en GPU con VRAM limitada: las cuantizaciones Q2_K/Q3_K_M reducen el huella de memoria frente a BF16, aunque el modelo sigue siendo muy grande; util para investigacion con cuantizacion agresiva.
- Integracion en pipelines conversacionales: el tag `conversational` y `endpoints_compatible` permiten exponerlo via API compatible con Hugging Face Endpoints.
- Estudio de rendimiento de K-quants sin imatrix: comparar la degradacion de calidad de Q2_K y Q3_K_M frente a cuantizaciones con imatrix o BF16 en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "No benchmarks are claimed".

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con ~564 B parametros, la inferencia en BF16 requeriria varios cientos de GB. Q2_K y Q3_K_M reducen sustancialmente el consumo, pero el tamano del repo (640,9 GB) sugiere que incluso las cuantizaciones bajas requieren infraestructura de multiples GPU.
- GPU recomendadas: no disponibles. Por el tamano, se espera que solo sea viable en configuraciones multi-GPU de clase A100/H100; no cabe en GPU consumer (RTX 4090, 24 GB).
- Opciones de despliegue: llama.cpp (fork XylolabsInc, rama `ling-3.3`, apuntando al fichero `-00001-of-`). vLLM, Ollama o TGI no estan documentados como compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-flash-OBLITERATED (base) | ~564 B (metadatos) | no disponible | MIT | Hugging Face |
| Ling-3.3-flash-OBLITERATED-GGUF (este) | ~564 B (metadatos) | no disponible | MIT | Hugging Face, GGUF Q2_K/Q3_K_M |
| Otros modelos MoE de ~500 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento. La unica diferencia documentada con el modelo base es el formato (GGUF cuantizado frente a pesos originales) y la ausencia del proyector de vision.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. La abliteration puede alterar el comportamiento del modelo de formas no controladas; no hay evaluaciones publicadas.
- Riesgo de alucinacion: no evaluado; sin benchmarks no puede estimarse.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia MIT: permite uso comercial, pero el modelo es un derivado abliterated; el autor no asume responsabilidad por contenido generado.
- Compatibilidad: requiere un fork especifico de llama.cpp (`XylolabsInc/llama.cpp`, rama `ling-3.3`); la version principal no pudo abrir el modelo segun la card. Es un riesgo de mantenimiento.
- Solo texto: sin vision; no tiene proyector.
- Cuantizacion sin imatrix: la calidad de Q2_K y Q3_K_M no esta contrastada con benchmarks.
- Artefacto recien publicado (3 descargas, 0 likes): sin validacion comunitaria.
- Repo de 640,9 GB: coste de almacenamiento y descarga elevado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenIntelligenceNet/Ling-3.3-flash-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED
- Fork de llama.cpp: https://github.com/XylolabsInc/llama.cpp (rama `ling-3.3`)
