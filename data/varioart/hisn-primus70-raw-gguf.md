# varioart/hisn-primus70-raw-gguf

## Resumen

hisn-primus70-raw GGUF es la distribucion cuantizada en formato GGUF del modelo varioart/hisn-primus70-raw, un modelo de lenguaje de 70.553.706.560 parametros (aproximadamente 70,5 mil millones) construido sobre la arquitectura de Llama 3.1, segun indica la licencia heredada. Lo desarrolla el usuario varioart y su proposito declarado es ofrecer una variante "abliterated", es decir, con la direccion de rechazo eliminada mediante una intervencion sobre la capa 48 con escala 1.5, orientada a tareas de ciberseguridad y a usos donde el modelo base rechazaria peticiones.

La relevancia de esta publicacion es doble. Por un lado, pone a disposicion de la comunidad pesos de 70B en cuantizaciones Q4_K_M (unos 42 GB) y Q5_K_M (unos 50 GB), lo que reduce los requisitos de VRAM frente a los pesos completos. Por otro, el autor documenta explicitamente el compromiso asumido: el rechazo se reduce a aproximadamente un 1% en peticiones genericas y a un 0% en el ambito objetivo, a costa de una caida de capacidad de 0.758 en el modelo base a 0.688 en el modelo modificado, medida sobre el subconjunto public_bench sub-240.

Se trata, por tanto, de un modelo sin alineamiento de seguridad por diseno, tal como advierte el propio autor, que insta a aplicar una politica de uso propia. La ficha que sigue recoge unicamente los datos disponibles en la informacion proporcionada y marca como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.1, segun la licencia heredada; detalles no disponibles) |
| Parametros totales | 70.553.706.560 (aproximadamente 70,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (aproximadamente 42 GB) y Q5_K_M (aproximadamente 50 GB) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF |
| Modelo base | varioart/hisn-primus70-raw |
| Modificacion | Abliteration en capa 48, escala 1.5 |
| Tamano del repositorio | 92,5 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base varioart/hisn-primus70-raw. La licencia llama3.1 y el numero de parametros (70,5B) son compatibles con una arquitectura transformer densa de la familia Llama 3.1, pero la model card no confirma explicitamente la configuracion de capas, cabezas de atencion ni la longitud de contexto nativa.

La innovacion tecnica documentada es la intervencion de abliteration: se elimina la direccion de rechazo en la capa 48 con una escala de 1.5. El autor reporta que el rechazo queda practicamente eliminado (aproximadamente 1% en peticiones genericas y 0% en el ambito objetivo), con una capacidad de 0.688 frente a 0.758 del modelo base, medida en el subconjunto public_bench sub-240. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Orientacion declarada a ciberseguridad, indicada en las etiquetas del modelo.
- Respuesta sin rechazo en el ambito objetivo, gracias a la eliminacion de la direccion de rechazo.
- Compatibilidad con endpoints, segun la etiqueta "endpoints_compatible".
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Analisis de seguridad ofensivo autorizado: el modelo puede emplearse en entornos de pentesting con permiso explicito para redactar hipotesis de ataque, explicar tecnicas y generar pruebas de concepto, aprovechando la eliminacion del rechazo en el ambito de ciberseguridad.
- Formacion y concienciacion en seguridad: sirve para construir escenarios de phishing simulado o ejercicios de mesa en los que el modelo debe describir tacticas de atacante sin bloquear la respuesta, siempre dentro de un marco controlado.
- Investigacion sobre alineamiento y abliteration: util como objeto de estudio para comparar el comportamiento del modelo base (capacidad 0.758) con la variante modificada (0.688) y medir el coste de eliminar el rechazo.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de 70B en hardware de gama alta con llama.cpp u Ollama, sin depender de servicios en la nube.
- Generacion de contenido tecnico sin restricciones de rechazo: para documentacion interna de herramientas de seguridad, donde el modelo base podria negarse a describir ciertas funciones.
- Evaluacion comparativa de cuantizaciones: el par Q4_K_M y Q5_K_M permite medir la perdida de calidad frente a los pesos completos en tareas de seguridad y generacion general.
- Integracion en pipelines propios con politica de uso definida: el autor indica explicitamente que el usuario debe aplicar su propia politica, por lo que encaja en flujos internos con revision humana.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de capacidad del autor sobre el subconjunto public_bench sub-240:

| Metrica | Modelo base (hisn-primus70-raw) | Variante abliterated (este modelo) |
|---|---|---|
| Capacidad (public_bench sub-240) | 0.758 | 0.688 |
| Tasa de rechazo en peticiones genericas | no disponible | aproximadamente 1% |
| Tasa de rechazo en el ambito objetivo | no disponible | 0% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 42 GB para Q4_K_M y aproximadamente 50 GB para Q5_K_M, a los que hay que sumar el espacio de contexto y el overhead del runtime.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para ejecutar con holgura; una RTX 4090 de 24 GB no es suficiente para ninguna de las dos cuantizaciones.
- Cabe en GPU de consumo: no con las cuantizaciones publicadas; requeriria cuantizaciones mas agresivas (Q3, Q2) no disponibles en este repositorio.
- Opciones de despliegue: llama.cpp y Ollama para el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habria que convertir los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hisn-primus70-raw GGUF (este modelo) | 70,5B | no disponible | llama3.1 | GGUF (Q4_K_M, Q5_K_M) | Abliterated, capacidad 0.688 en public_bench sub-240 |
| hisn-primus70-raw (base) | 70,5B | no disponible | llama3.1 | safetensors | Capacidad 0.758 en public_bench sub-240, con rechazo |
| Otros modelos abliterated de 70B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla del propio modelo base.

## Limitaciones y advertencias

- Modelo sin alineamiento de seguridad por diseno: el autor advierte explicitamente que no esta alineado y que el usuario debe aplicar su propia politica de uso.
- Perdida de capacidad medible: 0.688 frente a 0.758 del modelo base en public_bench sub-240, una caida de aproximadamente 0.07 puntos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero previsible en un modelo de 70B sin datos de evaluacion publicados.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; la model card no documenta la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia llama3.1 impone condiciones de uso comercial y de redistribucion que deben revisarse antes de un despliegue en produccion.
- Uso dual: la eliminacion del rechazo en el ambito de ciberseguridad puede facilitar usos daninos si no se aplican controles organizativos.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/varioart/hisn-primus70-raw-gguf
- Modelo base: https://huggingface.co/varioart/hisn-primus70-raw
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
