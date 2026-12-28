# Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD

## Resumen

NemoChonk-Flash-422B-IQ3R-RAD es una cuantizacion en formato Radiance del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario Pearcenator. Se trata de una variante de 422B parametros totales con arquitectura Mixture of Experts (A24B indica 24B parametros activos) orientada a tareas de image-text-to-text, es decir, generacion multimodal con entrada de imagen y texto. El repositorio ocupa 378,5 GB y fue creado el 19 de diciembre de 2026.

El modelo resuelve el problema de ejecutar un modelo multimodal de gran tamano en hardware con VRAM limitada mediante cuantizacion agresiva (IQ3R, un esquema de cuantizacion de baja precision de la familia de Radiance), manteniendo el paradigma de pesos abiertos del ecosistema Mistral. Su relevancia actual es principalmente historica y de transicion: la propia model card lo marca como deprecado y redirige a una version podada.

La model card indica explicitamente que este contenedor ha sido retirado en favor de Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD, que ocupa 165,60 GiB tras un podado sin perdida, frente al contenedor sin podar de 176,27 GiB que se anuncia como eliminado. El modelo esta gobernado por la Mistral 5 Ecosystem Open Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) basada en mistralai/NemoChonk-Flash-422B-A24B-Preview; detalles internos no disponibles |
| Parametros totales | 422B (segun el identificador del modelo) |
| Parametros activos | 24B (según el sufijo A24B del identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3R (esquema Radiance de baja precision); la release activa usa IQ3R GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (license: other) |
| Formato de pesos | Radiance (.rad) |
| Tamano del repositorio | 378,5 GB |
| Pipeline | image-text-to-text |
| Descargas | 1.326 |
| Likes | 9 |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo base como mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo de tipo Mixture of Experts con 422B parametros totales y 24B activos, orientado a tareas image-text-to-text. El sufijo A24B del identificador confirma la naturaleza MoE: solo una fraccion de los parametros se activa por token, lo que reduce el coste computacional de inferencia frente a un denso de tamano equivalente. No se dispone de datos sobre el numero de expertos, la dimension de las capas, la head count ni el mecanismo de enrutamiento.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal en el modelo base. La model card del repositorio cuantizado no aporta detalles de entrenamiento; unicamente documenta las caracteristicas de la cuantizacion Radiance y la migracion a una release podada. La version activa (Pruned-IQ3R-GPTQ-RAD) menciona cifras de inferencia: 162,0 tok/s en decodificacion ponderada, 371,6 tok/s con concurrencia c=8 y 4.668,4 tok/s en prefill en frio de 64K, medidas sobre 4x R9700 con Radiance v2.13.0, Tensor Parallel 4 y ABI 53, a 210 W.

## Capacidades

- Generacion de texto multimodal con entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: no disponible en la documentacion, aunque el modelo base es un LLM de gran escala.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): la vision esta confirmada por el pipeline; modo thinking y audio no disponibles.
- Despliegue en tensor parallel: la release activa documenta configuraciones de servicio TP4 y TP2, y streaming de 1M.

## Casos de uso

- Procesado de documentos escaneados con descripcion textual: al aceptar imagen y texto (image-text-to-text), el modelo permite extraer y resumir contenido de capturas, formularios o paginas escaneadas combinando la instruccion textual con la imagen como entrada.
- Analisis visual asistido en entornos de investigacion: con 24B parametros activos y cuantizacion IQ3R, puede ejecutarse en despliegues con multiples GPU para tareas de descripcion, VQA o analisis de imagenes en pipelines de laboratorio.
- Evaluacion de cuantizacion y estudios de eficiencia: el repositorio es un caso de estudio de compresion extrema (IQ3R) de un modelo multimodal de 422B, util para investigadores que comparan precision frente a tamano de contenedor y rendimiento en tok/s.
- Prototipado de asistentes visuales en local: la cuantizacion IQ3R reduce el peso a nivel de decenas de GiB, lo que permite prototipos en estaciones con 4 GPU de 32 GB como las R9700 documentadas por el autor.
- Inferencia de alto rendimiento con tensor parallel: la release activa reporta 371,6 tok/s con concurrencia 8 y 4.668,4 tok/s en prefill de 64K sobre TP4, un perfil adecuado para servicios de generacion multimodal con carga concurrente.
- Migracion y mantenimiento de repositorios de modelos: la model card sirve como referencia operativa para redirigir dependencias del contenedor retirado hacia la release podada, evitando almacenamiento duplicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados corresponden a la release activa NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD, medidos con BetterBench 26.12.2.2 sobre 4x R9700:

| Metrica | Valor |
|---|---|
| Decodificacion ponderada (TP4, 210 W) | 162,0 tok/s |
| Decodificacion con concurrencia c=8 | 371,6 tok/s |
| Prefill en frio 64K | 4.668,4 tok/s |
| Tamano del contenedor activo | 165,60 GiB (frente a 176,27 GiB del retirado) |

Estos datos pertenecen a la release podada en GPTQ, no directamente a este repositorio IQ3R-RAD.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor IQ3R retirado pesaba 176,27 GiB; el repositorio ocupa 378,5 GB de tamano total en disco. La release activa ocupa 165,60 GiB en VRAM.
- GPU recomendadas: el autor documenta ejecucion en 4x AMD R9700 (32 GB cada una, 210 W) con Tensor Parallel 4, ABI 53 y Radiance v2.13.0. GPUs NVIDIA (A100, H100) no estan documentadas en la informacion disponible.
- Cabe en GPU de consumo: no se dispone de datos que confirmen ejecucion en una unica GPU de consumo; los datos publicados implican 4 GPU de 32 GB (128 GB combinados) con TP4.
- Opciones de despliegue: runtime Radiance (libreria `radiance`, ABI 53, version v2.13.0), con configuraciones de servicio TP4, TP2 y streaming de 1M. vLLM, llama.cpp, Ollama y TGI no estan mencionados para este formato.
- Latencia y throughput: 162,0 tok/s de decodificacion ponderada y 371,6 tok/s con concurrencia 8; 4.668,4 tok/s en prefill de 64K (datos de la release podada en TP4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD (este) | 422B / 24B activos | no disponible | Radiance (.rad) | Mistral 5 Ecosystem Open Weight License | Deprecado, redirige |
| Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD | 422B / 24B activos | no disponible | Radiance (IQ3R GPTQ) | Mistral 5 Ecosystem Open Weight License | Activo, 165,60 GiB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | no disponible | no disponible | Mistral 5 Ecosystem Open Weight License | Modelo base |
| Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD | 95B / 7B activos | no disponible | Radiance (IQ8R) | no disponible | Activo, 54,93 GiB, 100% VRAM en 4x 32 GB |

El modelo base es mistralai/NemoChonk-Flash-422B-A24B-Preview. La alternativa mas directamente comparable es la release podada de la misma cuantizacion, que es la que recomienda el propio autor. La variante Nano 95B-A7B es un modelo mucho menor (54,93 GiB) pensado para el mismo hardware de 4x 32 GB; su contexto y benchmarks de calidad no estan disponibles.

## Limitaciones y advertencias

- Repositorio deprecado: la model card lo marca como retirado y redirige a Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD. Usar este contenedor implica mantenimiento obsoleto y posibles enlaces rotos a ficheros auxiliares (`nemochonk-draft-vocab.txt`, `mistrallarge5.jinja`, `SHA256SUMS.txt`), que ahora residen en la release activa.
- Contenedor sin podar: 176,27 GiB frente a 165,60 GiB del podado, con mayor huella de VRAM.
- Cuantizacion IQ3R de baja precision: es una cuantizacion agresiva sobre un modelo de 422B; el autor no publica evaluaciones de degradacion de calidad frente al modelo base.
- Licencia: Mistral 5 Ecosystem Open Weight License (license: other). Es necesario leer `LICENSE.md` antes de cualquier uso comercial; restricciones concretas no disponibles en la informacion proporcionada.
- Idiomas soportados no documentados, por lo que el comportamiento multilingue no puede garantizarse.
- Contexto maximo no documentado; la referencia a "1M-streaming" proviene de la release activa y no de este repositorio.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible.
- Requiere runtime especifico: libreria Radiance y ABI 53; no hay soporte documentado para vLLM, llama.cpp u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD
- Release activa: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Variante Nano 95B: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md (referenciado en el repositorio)
