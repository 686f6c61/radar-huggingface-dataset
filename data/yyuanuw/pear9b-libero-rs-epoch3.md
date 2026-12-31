# yyuanuw/PEAR9B-LIBERO-RS-epoch3

## Resumen

PEAR9B-LIBERO-RS-epoch3 es un checkpoint de investigacion en formato Hugging Face publicado por el autor `yyuanuw`. Corresponde a la exportacion del run `small9b/s9_rs` en su epoca 3 (`epoch3`), y su model card lo define como una politica PEAR LIBERO afinada con perdidas de prediccion de observaciones y rejection sampling. No es un modelo de proposito general, sino un punto de control experimental orientado a tareas de manipulacion robotica evaluadas con el harness PEAR.

El checkpoint se apoya en la arquitectura `qwen3_5` (segun las etiquetas del Hub) y declara 9.409.813.744 parametros en los metadatos, lo que situa al modelo en la categoria de 9B. El repositorio ocupa 18,8 GB y contiene unicamente pesos en formato `safetensors`, sin estado del optimizador. La model card recomienda evaluarlo con el harness PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus y PRO (`ext3500_p3k`).

Su relevancia es acotada pero clara: se trata de un artefacto reproducible de investigacion en el ambito VLA / robotica, con 0 descargas y 0 likes en el momento de la consulta. No dispone de licencia declarada ni de listado de idiomas soportados, por lo que cualquier uso fuera del contexto de evaluacion experimental debe considerarse no cubierto por la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (segun etiqueta del Hub); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos `safetensors` sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `safetensors` |
| Tamano del repositorio | 18,8 GB |
| Runtime / framework | no disponible |
| Tag de region | `region:us` |

## Arquitectura y entrenamiento

La model card identifica el checkpoint como parte del run `small9b/s9_rs`, en su epoca 3, y lo describe como una politica PEAR LIBERO afinada mediante perdidas de prediccion de observaciones y rejection sampling. La etiqueta del Hub apunta a la familia `qwen3_5` como base arquitectonica, aunque no se publican detalles sobre el numero de capas, cabezas de atencion, uso de atencion lineal o mecanismos MoE. Tampoco se indica si hay parametros activos reducidos, por lo que no puede confirmarse una configuracion dispersa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre la receta exacta de rejection sampling. El autor explicita que los pesos exportados no incluyen estado del optimizador y que el checkpoint debe evaluarse con el harness PEAR a bajo esfuerzo de razonamiento sobre los conjuntos LIBERO-Plus y PRO (`ext3500_p3k`). Se desconoce la duracion total del entrenamiento, la tasa de aprendizaje y cualquier tecnica de decodificacion especulativa o aceleracion asociada.

## Capacidades

- Politica de manipulacion robotica en el marco LIBERO: el checkpoint se presenta como politica PEAR LIBERO, por lo que su funcion principal es mapear observaciones a acciones en tareas de manipulacion.
- Perdidas de prediccion de observaciones: el entrenamiento incorpora prediccion de observaciones, lo que sugiere capacidad de modelado del entorno durante el afinado.
- Rejection sampling: se emplea como tecnica de mejora durante el ajuste, segun la model card.
- Evaluacion con harness PEAR: el modelo esta preparado para ser evaluado con el harness PEAR bajo configuracion de bajo esfuerzo de razonamiento.
- Compatibilidad con LIBERO-Plus y LIBERO PRO: el autor indica explicitamente estos benchmarks y la variante `ext3500_p3k` como entorno de evaluacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la propia model card recomienda evaluar a bajo esfuerzo de razonamiento, sin describir capacidades de agente.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la documentacion; el caracter LIBERO implica observaciones del entorno, pero no se detalla la modalidad exacta.

## Casos de uso

- Evaluacion reproducible de investigacion en robotica: cargar el checkpoint con el harness PEAR y ejecutar los episodios de LIBERO-Plus y PRO (`ext3500_p3k`) para comparar la epoca 3 del run `small9b/s9_rs` frente a otras epocas o runs del mismo autor. Es el uso explicitamente previsto por la model card.
- Reproduccion de experimentos de rejection sampling: al proceder de un run con esta tecnica, el checkpoint sirve como referencia para validar si el rejection sampling mejora las metricas de exito en LIBERO frente a un afinado sin el.
- Analisis de politicas VLA en entornos simulados: usar el modelo como politica base para estudiar el comportamiento ante perturbaciones en LIBERO-Plus, que agrupa variantes extendidas de las tareas originales.
- Comparacion de epocas dentro de una misma familia: al estar etiquetado como `epoch3`, permite trazar la curva de rendimiento por epoca del run `small9b/s9_rs` y decidir que checkpoint exportar en futuras iteraciones.
- Punto de partida para afinado posterior: los pesos en `safetensors` pueden cargarse como inicializacion para nuevos ciclos de ajuste sobre tareas LIBERO, siempre que se resuelva la ausencia de licencia y se documente el origen experimental.
- Auditoria de artefactos de investigacion: el checkpoint permite revisar el empaquetado de pesos (18,8 GB, 9,4B de parametros, sin optimizador) y validar la reproducibilidad de las exportaciones del autor en el Hub.
- Integracion en pipelines de evaluacion automatizada: dado que la model card indica un harness y un protocolo concretos (`ext3500_p3k`, bajo esfuerzo de razonamiento), el modelo encaja en jobs de evaluacion en lote siempre que se disponga de la infraestructura de simulacion LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona el protocolo de evaluacion (harness PEAR, bajo esfuerzo de razonamiento, LIBERO-Plus y PRO con `ext3500_p3k`), sin aportar tasas de exito, puntuaciones ni comparaciones numericas.

## Requisitos de hardware

- Parametros: 9.409.813.744 (~9,4B). En pesos `bf16`/`fp16` esto exige aproximadamente 18,8 GB solo para los pesos, valor coherente con el tamano del repositorio.
- VRAM estimada para inferencia (orientativa, calculada a partir del numero de parametros): ~19-21 GB en `fp16`/`bf16` incluyendo reserva para activaciones; ~10-12 GB en cuantizacion de 8 bits; ~6-8 GB en cuantizacion de 4 bits. No se han publicado pruebas de cuantizacion especificas para este checkpoint.
- GPU con memoria suficiente en `bf16`: A100 40 GB, A100 80 GB, H100 80 GB, L40S 48 GB y RTX A6000 48 GB pueden cargarlo con holgura. Las GPU de 24 GB (RTX 4090, RTX 3090) solo son viables con cuantizacion o con un tiempo de carga ajustado y sin margen amplio para activaciones.
- GPU consumer: si cabe en RTX 4090 / RTX 3090 (24 GB) en 4 u 8 bits; la inferencia en `bf16` completo no cabe en 24 GB sin offloading.
- Opciones de despliegue: al ser un checkpoint `safetensors` con etiqueta `qwen3_5`, son candidatas las herramientas habituales para modelos Qwen (`vLLM`, TGI, `llama.cpp`/GGUF tras conversion, Ollama tras conversion). No obstante, al tratarse de una politica LIBERO y no de un modelo conversacional, el despliegue realista pasa por el harness PEAR mencionado en la model card.
- Latencia y throughput: no disponibles. Dependen del entorno LIBERO, del numero de pasos por episodio y del esfuerzo de razonamiento, parametros que la model card no cuantifica.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de metadatos suficientes para establecer una comparativa rigurosa con politicas VLA o checkpoints LIBERO alternativos. La tabla siguiente recoge unicamente los campos verificables del propio checkpoint frente a referencias genericas de la misma categoria, marcando como no disponible todo lo que no aparece en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR9B-LIBERO-RS-epoch3 (`yyuanuw`) | 9,41B | no disponible | sin datos publicados | no disponible | Hugging Face, 0 descargas |
| Alternativa LIBERO / VLA de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa Qwen3.5 de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de licencia: la ficha del Hub no declara licencia. Sin ella no puede asumirse permiso de uso comercial, redistribucion ni modificacion; el checkpoint debe tratarse como material experimental de investigacion.
- Checkpoint de investigacion, no producto: el autor lo etiqueta explicitamente como `Research checkpoint (HF export)` de una epoca concreta (`epoch3`) del run `small9b/s9_rs`. No hay garantias de estabilidad ni de soporte.
- Sin estado del optimizador: no es posible reanudar el entrenamiento tal cual desde este repositorio; solo sirve para inferencia o como inicializacion de nuevos ciclos.
- Sin datos de rendimiento: no hay tasas de exito publicadas en LIBERO-Plus ni en PRO, por lo que no puede afirmarse que la epoca 3 sea la mejor del run.
- Dependencia del harness y del protocolo: la evaluacion requiere el harness PEAR y la variante `ext3500_p3k` a bajo esfuerzo de razonamiento. Fuera de ese protocolo, las metricas no son comparables.
- Idiomas no declarados: al ser una politica orientada a tareas de manipulacion, no hay evidencia de capacidades linguisticas generales; no debe usarse como modelo de texto conversacional.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos, tasas de alucinacion o comportamiento fuera de distribucion en tareas no vistas de LIBERO. En entornos simulados, el modelo puede fallar silenciosamente en configuraciones no representadas en el entrenamiento.
- Sin datos de cuantizacion: no se han publicado conversiones GGUF ni pruebas con vLLM; el rendimiento real en cuantizaciones de 4 u 8 bits esta sin verificar.
- Sin senales de adopcion: 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que implica ausencia de validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR9B-LIBERO-RS-epoch3
