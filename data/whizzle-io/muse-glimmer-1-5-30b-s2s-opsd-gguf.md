# whizzle-io/Muse-Glimmer-1.5-30B-S2S-OPSD-GGUF

## Resumen
Muse-Glimmer-1.5-30B-S2S-OPSD-GGUF es una cuantización en formato GGUF publicada por el usuario whizzle-io sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un transformer de aproximadamente 27,85 mil millones de parámetros (27.854.794.240 según los metadatos del Hub). El repositorio aplica una fusión de un adaptador denominado S2S-OPSD (rango 16, alpha 32, aplicado en las capas 24 a 51) y genera artefactos GGUF optimizados para `llama.cpp` mediante asignación de sensibilidad LDLQ empírica, con una matriz de importancia (`imatrix`) calibrada con muestras autogeneradas de razonamiento y código.

La particularidad técnica más destacable es que mantiene `token_embd.weight` en BF16 sin cuantizar, lo que según la model card evita consumo de VRAM en `llama.cpp` para esa matriz, y ofrece dos niveles de cuantización: 2,5 bits por peso (fichero de 11,063 GB) y 3,1 bits por peso (fichero de 13,094 GB). El repo ocupa 24,2 GB en total y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque permite ejecutar un modelo de clase 30B en GPUs de consumo con requisitos de VRAM estimados entre 13,38 GB y 15,25 GB para evaluación, algo fuera del alcance de las versiones en BF16. No obstante, la información pública disponible es muy limitada: no hay datos de benchmarks, idiomas soportados ni detalles del entrenamiento del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según tags y modelo base; detalles específicos no disponibles) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 2,5 bpw y 3,1 bpw (asignación de sensibilidad LDLQ empírica, `imatrix` calibrada); artefactos EXL3 2,50 bpw y 3,05 bpw en repositorios hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`); artefactos EXL3 en safetensors en repositorios relacionados |

## Arquitectura y entrenamiento
El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, del que no se dispone en la información proporcionada de detalles sobre arquitectura interna (si es denso o MoE, tipo de atención, número de capas o dimensión de contexto). La model card del repositorio cuantizado indica que se ha fusionado un adaptador S2S-OPSD con rango 16, alpha 32 y aplicación en las capas 24 a 51, lo que sugiere un ajuste fino tipo LoRA sobre la mitad superior de la pila de capas.

El proceso de cuantización emplea asignación de sensibilidad LDLQ empírica, un método que distribuye el presupuesto de bits entre tensores según su impacto medido en la pérdida, y una `imatrix` generada con muestras autogeneradas de razonamiento y código para calibrar la cuantización. Se mantiene `token_embd.weight` en BF16 sin cuantizar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y generación de código: la `imatrix` se calibró con muestras de razonamiento y código, lo que indica que el modelo está orientado a estas tareas, aunque no hay evaluación publicada.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se dispone de información sobre soporte de tool calling, function calling, agentes, capacidades multilingües, visión, audio o modo de razonamiento explícito.

## Casos de uso
- Ejecución local en GPU de consumo: con las cuantizaciones de 2,5 y 3,1 bpw, el modelo cabe en GPUs de 16 GB (por ejemplo, RTX 4080 o RTX 4060 Ti de 16 GB) usando `llama.cpp`, lo que permite prototipar un modelo de clase 30B sin infraestructura de centro de datos.
- Asistente de programación en estación de trabajo: la calibración con muestras de código sugiere un uso razonable en autocompletado y explicación de código en un entorno local, aunque no hay benchmarks que lo respalden.
- Chat conversacional de propósito general: el tag `conversational` indica que el ajuste S2S-OPSD está orientado a diálogo; puede desplegarse con `llama.cpp` o servidores compatibles con endpoints.
- Evaluación de técnicas de cuantización: el repositorio documenta asignación LDLQ y `imatrix` calibrada, por lo que es útil como caso de estudio para investigadores que comparan métodos de cuantización a 2,5 y 3,1 bpw.
- Integración en pipelines con endpoints: el tag `endpoints_compatible` sugiere compatibilidad con servicios de inferencia tipo API, adecuado para pruebas de integración en entornos con presupuesto de VRAM limitado.
- Experimentación con adaptadores LoRA fusionados: al aplicar S2S-OPSD en las capas 24 a 51, sirve para estudiar el efecto de adaptadores de rango bajo en el rendimiento tras cuantización agresiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: 13,38 GB para la cuantización de 2,5 bpw (8,28 GB de pesos en GPU estimados) y 15,25 GB para la de 3,1 bpw (10,15 GB de pesos en GPU estimados), según las estimaciones de la model card para evaluación.
- Tamaño de fichero: 11,063 GB (2,5 bpw) y 13,094 GB (3,1 bpw).
- GPU recomendadas: no disponible en la información proporcionada; por las cifras de VRAM, encajaría en GPUs de 16 GB o más (RTX 4080, RTX 4060 Ti 16 GB, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en modelos con al menos 16 GB de VRAM según las estimaciones.
- Opciones de despliegue: `llama.cpp` (formato GGUF nativo); la model card menciona también artefactos EXL3 en repositorios hermanos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables en la documentación proporcionada, por lo que la comparativa detallada no está disponible. Como referencia estructural, el propio repositorio ofrece dos niveles de cuantización del mismo modelo:

| Variante | bpw | Tamaño fichero | VRAM estimada (evaluación) | Licencia |
|---|---|---|---|---|
| GGUF 2,5 bpw | 2,5 | 11,063 GB | 13,38 GB | Apache 2.0 |
| GGUF 3,1 bpw | 3,1 | 13,094 GB | 15,25 GB | Apache 2.0 |
| EXL3 2,50 bpw | 2,50 | 12,441 GB (safetensors total) | 8,301 GB pesos GPU | Apache 2.0 |
| EXL3 3,05 bpw | 3,05 | 14,308 GB (safetensors total) | 10,167 GB pesos GPU | Apache 2.0 |

## Limitaciones y advertencias
- No hay benchmarks publicados que permitan verificar la calidad tras la cuantización a 2,5 o 3,1 bpw; la degradación frente al modelo base es desconocida.
- La información sobre idiomas soportados no está disponible; no se puede asumir un buen rendimiento en castellano.
- No se dispone de datos sobre contexto máximo, sesgos, tasas de alucinación ni comportamiento en producción.
- La cuantización a 2,5 bpw es agresiva y puede degradar tareas sensibles a precisión (matemáticas, código complejo); se recomienda validar antes de uso productivo.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`, cuyos términos no se detallan en la información disponible.
- El repositorio tiene un historial muy reciente (creado y actualizado el 2026-12-29) y pocas descargas (55), por lo que la validación comunitaria es escasa.
- Los artefactos EXL3 referenciados pertenecen a otro autor (`miyurusagarage`), no a `whizzle-io`; conviene verificar la procedencia antes de usarlos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/whizzle-io/Muse-Glimmer-1.5-30B-S2S-OPSD-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Artefactos EXL3 2,50 bpw: https://huggingface.co/miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-2.50bpw
- Artefactos EXL3 3,05 bpw: https://huggingface.co/miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-3.05bpw
- Artefactos GGUF (autor miyurusagarage): https://huggingface.co/miyurusagarage/Muse-Glimmer-1.5-30B-S2S-OPSD-GGUF
- Búsqueda web: único resultado relevante encontrado (https://www.snapchat.com/tag/cameo), sin relación con el modelo.
