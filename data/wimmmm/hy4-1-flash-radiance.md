# wimmmm/Hy4.1-flash-Radiance

## Resumen

Hy4.1-flash-Radiance es una conversión cuantizada del modelo multimodal Tencent Hy4.1-flash, publicada por el usuario wimmmm bajo el formato `.rad` del motor de inferencia Radiance. El modelo base es un transformer de mezcla de expertos (MoE) con tablas de tokens Engram y un borrador especulativo DFly, orientado a tareas de imagen-texto a texto, aunque esta conversión solo valida el modo texto/razonamiento.

El repositorio empaqueta los pesos para inferencia en cuatro GPU AMD mediante cuantización IQR4 de los expertos enrutados (matrices gate/up) y W4NL64 en las matrices down, manteniendo en BF16 las tablas Engram (aproximadamente 118,02 GiB), la torre de visión y el borrador DFly. El artefacto ocupa 220.261.560.320 bytes (unos 205,13 GiB) y se distribuye bajo la licencia Tencent Hy License 1.0.

Su relevancia radica en ser una de las primeras conversiones públicas del Hy4.1-flash a un runtime no oficial con soporte GPU AMD (ROCM) y decodificación especulativa DFly, algo poco común en el ecosistema, donde la mayoría de cuantizaciones de modelos MoE multimodales se centran en GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con tablas Engram y borrador especulativo DFly |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 configurados; 200.076 tokens probados |
| Tipos de cuantizacion | IQR4 (IQR-V4 trellis, tcq_rows=128, FWHT128) en expertos gate/up; W4NL64 con FWHT128 y libro de codigos en expertos down; BF16 en atencion, expertos compartidos y densos, embeddings, cabeza de salida, engranajes Engram y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, version 1.0 (derivada de Apache 2.0, no es MIT ni Apache 2.0) |
| Formato de pesos | `.rad` (formato propio de Radiance) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) multimodal que incorpora tablas de tokens Engram y un borrador especulativo DFly, según la información del autor de la conversión. La cuantización aplica IQR4 (variante IQR-V4 con trellis y transformada FWHT128) a las matrices gate/up de los expertos enrutados, con bloques de 128 filas para satisfacer las restricciones de layout TP4. Las matrices down de los expertos enrutados usan W4NL64 con FWHT128 y un libro de códigos con planos de escala, servidas sobre el brazo de activación INT8 rotado en gfx1201.

La conversión es un bootstrap sin calibrar: no se proporcionaron Gram matrices de activación y el convertidor usó Hessian=0, por lo que la palabra clave `gptq` de la receta no implica un GPTQ calibrado ni una precisión medida. Se conservan en precisión original BF16 la atención, los expertos compartidos y densos, embeddings, cabeza de salida y tablas Engram (unos 118,02 GiB), así como la torre de visión y el borrador DFly, aunque su calidad de imagen no ha sido probada. El modelo base es tencent/Hy4.1-flash fijado al commit e08355106a4203e212bc512c809912a28d2509ff.

## Capacidades

- Generación de texto y razonamiento: el artefacto está validado para inferencia texto/razonamiento.
- Capacidades multimodales: la torre de visión y los pesos de imagen están preservados, pero la calidad de imagen no ha sido probada.
- Decodificación especulativa DFly con profundidades fijas de borrado de 1 a 5 (profundidad 2 por defecto), con la confianza expuesta como logit crudo.
- El modelo base incluye tablas de tokens Engram para representaciones de memoria adicional, conservadas en BF16.
- El tamaño de contexto configurado alcanza 1.048.576 tokens, aunque los tests reales se limitaron a 200.076.
- Soporte de `image-text-to-text` según el pipeline tag del repositorio.

## Casos de uso

- Generación de texto de gran longitud: con un contexto configurado de 1.048.576 tokens, el modelo permitiría resumir o analizar documentos extensos por ventanas muy largas, si bien solo se han validado 200.076 tokens.
- Razonamiento multimodal (experimental): la torre de visión está preservada, por lo que puede probarse en tareas de descripción de imagen o lectura de documentos escaneados, aunque el autor no ha validado esta ruta.
- Inferencia sobre hardware AMD: el repositorio está empaquetado para cuatro GPU AMD mediante ROCm y el runtime Radiance, lo que lo hace útil para equipos que no disponen de GPU NVIDIA.
- Decodificación especulativa DFly: como aproximación a lower latency, el borrador DFly permite generar tokens en profundidades 1–5, útil para entornos de latencia sensible donde ya exista un runtime Radiance compatible.
- Investigación de cuantización MoE: la receta IQR4/W4NL64 sobre expertos enrutados con Engram en BF16 constituye un banco de pruebas para estudiar el impacto de cuantizar expertos en modelos MoE multimodales.
- Despliegue interno bajo licencia personalizada: para equipos que ya usen Tencent Hy4.1-flash y quieran una conversión no oficial para experimentar con Radiance sin recalibrar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta evaluaciones de precisión, calidad ni throughput más allá de las mediciones locales mencionadas como no reproducidas en una máquina limpia.

## Requisitos de hardware

- VRAM estimada: el artefacto `.rad` ocupa 205,13 GiB, por lo que se necesita una capacidad de memoria total superior a ese tamaño para cargarlo completo; no se indica si la decodificación permite offloading parcial.
- GPU recomendadas: el autor lo probó en un host con cuatro GPU AMD (target gfx1201, ROCm); no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del artefacto y la configuración TP4 no son típicos de una GPU de consumo única.
- Opciones de despliegue: Radiance 2.13.0 con la imagen `quay.io/wvdschel/radiance:2.13.0-hy41-dfly-e2ec056ef5cc` (etiqueta `hy41-dfly`); no se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles más allá de las mediciones locales no verificadas en máquina limpia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Hy4.1-flash-Radiance | no disponible | 1.048.576 configurados | IQR4/W4NL64 en expertos enrutados | Tencent Hy License 1.0 | `.rad` |
| Tencent Hy4.1-flash (base) | no disponible | no disponible | oficial (BF16 y otros) | Tencent Hy License 1.0 | no disponible |
| Otras cuantizaciones GGUF/AWQ del mismo base | no disponible | no disponible | no disponible | misma licencia | GGUF |

No se dispone de alternativas comparables publicadas para el mismo modelo en otros formatos dentro de la información proporcionada.

## Limitaciones y advertencias

- Cuantización no calibrada: Hessian=0 y sin Gram matrices de activación; el autor rechaza explícitamente cualquier equivalencia con el modelo original o con GPTQ calibrado.
- Solo se valida texto/razonamiento; la ruta de visión está presente pero sin evaluar.
- La cuantización a cuatro bits afecta solo a los expertos enrutados; el resto del modelo permanece en BF16, por lo que el artefacto sigue siendo muy grande (205,13 GiB).
- El soporte DFly está limitado a profundidades fijas 1–5; la confianza se expone como logit crudo y no como adaptativo.
- Licencia Tencent Hy License 1.0: no es MIT ni Apache 2.0 a pesar de derivar de Apache; la sección 4 impone obligaciones de aviso y licencia, y la sección 10 establece términos comerciales adicionales para servicios MaaS por encima de ciertos umbrales de ingresos o usuarios activos mensuales, requiriendo licencia escrita separada.
- La doctrina de reproducción: la ficha del autor no es asesoramiento legal ni autoriza redistribución; se debe conservar el LICENSE y el NOTICE.
- El runtime testado es una imagen personalizada publicada en Quay; no se ha reproducido en una máquina limpia.
- Riesgo de alucinación y sesgos: no disponible (el modelo base no aporta evaluaciones en esta información).
- Idiomas soportados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/wimmmm/Hy4.1-flash-Radiance
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash/tree/e08355106a4203e212bc512c809912a28d2509ff
- Licencia base: https://huggingface.co/tencent/Hy4.1-flash/blob/e08355106a4203e212bc512c809912a28d2509ff/LICENSE
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker: https://quay.io/repository/wvdschel/radiance?tab=tags
- Digest de la imagen: quay.io/wvdschel/radiance@sha256:d6271c8935f69d95fac8a3d15a3087d7880fc9c75740492ee23438087c17be4e
- Fork de soporte hy41-dfly: https://codeberg.org/fixnum/radiance/src/branch/hy41-dfly-support
- Commit del fork: https://codeberg.org/fixnum/radiance/commit/e2ec056ef5cc47d28f38f81443b1dd4d8120a894
- Dockerfile del plugin: https://codeberg.org/fixnum/radiance/src/commit/e2ec056ef5cc47d28f38f81443b1dd4d8120a894/docker/hy41-dfly.Dockerfile
