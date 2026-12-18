# zelusmeetai/Vortecks-LFM3-1.7B-Heretic-Abliterated-Q4_0-GGUF

## Resumen

Vortecks-LFM3-1.7B-Heretic-Abliterated-Q4_0-GGUF es una cuantizacion pura en formato Q4_0 del modelo Vortecks/LFM3-1.7B-Heretic-Abliterated, un derivado de la familia LFM3 de LiquidAI (1.728.801.600 parametros). Lo publica el usuario zelusmeetai en Hugging Face con el objetivo explicito de disponer de pesos de bloque exclusivamente Q4_0, requisito del backend Qualcomm Hexagon (NPU) de llama.cpp y de su banco de pruebas de GPU propios.

El modelo resuelve un problema de interoperabilidad: los GGUF publicados del modelo base mezclan tipos de cuantizacion, lo que impide usarlos directamente en el backend NPU de llama.cpp. Esta version reempaqueta los pesos con `llama-quantize --allow-requantize --pure` sobre el GGUF de bartowski, generando un unico archivo de 982.037.760 bytes.

Es relevante para despliegues on-device y entornos con NPU o GPU donde se exige un layout de pesos homogeneo Q4_0. La licencia es LFM Open License v1.0, con uso comercial permitido por debajo de 10 millones de USD de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia LFM3 de LiquidAI; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los pesos de bloque cuantizables en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el dataset de entrenamiento ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. El modelo procede de la familia LFM3 de LiquidAI y ha pasado por una cadena de derivaciones: LFM3-1.7B original, posteriormente una variante "Heretic-Abliterated" de Vortecks, despues una cuantizacion GGUF de bartowski y finalmente esta requantizacion pura Q4_0 realizada con `llama-quantize` de la release b13368 de llama.cpp.

La innovacion tecnica destacable de esta ficha no es arquitectonica sino de empaquetado: el flag `--pure` fuerza que todos los pesos de bloque cuantizables queden en Q4_0, lo que permite la ejecucion en el backend Qualcomm Hexagon (NPU) de llama.cpp. El archivo resultante tiene 982.037.760 bytes y SHA-256 `802ed369132b170b30909aa00b9c107801f1b0005defa063ddbf0fb8caf30373`.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` figura en los metadatos del Hub).
- Ejecucion on-device mediante llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Uso con backends que exigen pesos Q4_0 puros, como el backend NPU Qualcomm Hexagon de llama.cpp.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Inferencia on-device en dispositivos con NPU Qualcomm Hexagon: el layout Q4_0 puro es requisito del backend de llama.cpp para esta plataforma, por lo que el modelo se puede desplegar directamente sin reconvertir pesos.
- Prototipado de asistentes conversacionales locales: con 1,7B parametros y ~1 GB en disco, cabe en moviles, mini-PC y portatiles sin GPU dedicada.
- Validacion de pipelines de cuantizacion: sirve como referencia para comprobar que una requantizacion `--pure Q4_0` produce un GGUF cargable por llama.cpp.
- Pruebas de self-test de GPU: el autor indica que su banco de pruebas de GPU necesita pesos Q4_0 de bloque, por lo que este archivo sirve como fixture de validacion.
- Despliegue en entornos con presupuesto de memoria muy ajustado (menos de 1 GB de pesos) donde no es viable un modelo mayor.
- Evaluacion comparativa de derivados "abliterated": permite medir el efecto de la ablacion de rechazos sobre un modelo LFM3 cuantizado en un entorno reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos en Q4_0, mas overhead de contexto y buffers de llama.cpp (tipicamente 1,2-1,5 GB en total, estimacion no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible. El caso de uso declarado es el backend NPU Qualcomm Hexagon de llama.cpp y el self-test de GPU del autor.
- Cabe en GPU consumer: si, por el tamano de pesos (~1 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y cualquier runtime compatible con GGUF Q4_0; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Vortecks-LFM3-1.7B-Heretic-Abliterated-Q4_0-GGUF (este) | 1,73B | no disponible | GGUF Q4_0 puro | LFM Open License v1.0 | Requantizacion pura Q4_0 para NPU Hexagon |
| Vortecks/LFM3-1.7B-Heretic-Abliterated | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva esta cuantizacion |
| bartowski/Vortecks_LFM3-1.7B-Heretic-Abliterated-GGUF | no disponible | no disponible | GGUF (tipos mixtos) | no disponible | Fuente del GGUF Q4_0 requantizado; mezcla tipos de cuantizacion |

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de precision frente a pesos de mayor bit-depth; no se han publicado evaluaciones de degradacion para esta variante.
- El modelo base es una variante "Heretic-Abliterated", lo que implica que se han eliminado o reducido los mecanismos de rechazo; puede producir contenido que el modelo original rechazaria.
- No se documentan idiomas soportados ni longitud de contexto; no se debe asumir cobertura multilingue.
- Licencia LFM Open License v1.0: uso comercial permitido solo por debajo de 10 millones de USD de ingresos anuales; por encima se requiere licencia adicional de LiquidAI.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-18; no hay evidencia de validacion comunitaria ni de pruebas de calidad publicadas.
- El pipeline no esta definido en el Hub, lo que limita la integracion automatica con herramientas que dependen de ese metadato.
- No hay informacion sobre sesgos conocidos ni sobre riesgo de alucinacion especifico de esta variante.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/zelusmeetai/Vortecks-LFM3-1.7B-Heretic-Abliterated-Q4_0-GGUF
- Modelo base: https://huggingface.co/Vortecks/LFM3-1.7B-Heretic-Abliterated
- GGUF fuente de bartowski: https://huggingface.co/bartowski/Vortecks_LFM3-1.7B-Heretic-Abliterated-GGUF
- Licencia LFM Open License v1.0: archivo `LICENSE` en el repositorio del modelo
