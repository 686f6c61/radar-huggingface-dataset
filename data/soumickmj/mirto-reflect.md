# soumickmj/MIRTO-REFLECT

## Resumen

MIRTO-REFLECT es un modelo de segmentación de anomalías cerebrales en resonancia magnética (MRI) publicado por el usuario soumickmj, que implementa el método REFLECT (Rectified Flows for Efficient Brain Anomaly Correction Transport) dentro del ecosistema MIRTO. El modelo toma una MRI cerebral ponderada en T2, con el cráneo eliminado y normalizada al espacio SRI24, y desplaza el código latente de cada corte hacia una anatomía sana en un único paso, mostrando a continuación qué regiones han cambiado. Es decir, no predice directamente una máscara de lesión, sino que genera un mapa de diferencias entre la anatomía observada y la reconstrucción "sana" inferida.

Los pesos han sido entrenados por el autor del repositorio, no por los autores originales del método, y se distribuyen como un único fichero `model.safetensors` de 1030 MB con 257.472.004 parámetros. El modelo está pensado exclusivamente para investigación: la propia model card advierte de que no es un dispositivo médico y de que un mapa limpio no implica un cerebro sano. Su relevancia radica en que ofrece una alternativa determinista (la misma exploración produce siempre el mismo mapa) a los métodos generativos de corrección de anomalías, y se integra en un pipeline reproducible mediante la herramienta de línea de comandos `mirto`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (método REFLECT basado en rectified flows sobre un autoencoder latente; se requiere el backbone `vae_medical_kl_f8`) |
| Parametros totales | 257.472.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 (pesos); el código de los autores no declara licencia |
| Formato de pesos | safetensors (`model.safetensors`, 1030 MB, SHA-256 `7e7c5d984223e445881bfee76b69b94123a2b1fb6fa9ba96271e71f516719fb2`) |

## Arquitectura y entrenamiento

El método REFLECT se describe en el artículo "REFLECT: Rectified Flows for Efficient Brain Anomaly Correction Transport" (Beizaee et al., MICCAI 2025, arXiv:2508.02889), y esta ficha corresponde a los pesos entrenados por soumickmj para el proyecto MIRTO (arXiv:2610.02136). La idea central es transportar el código latente de cada corte de MRI hacia la variedad de anatomía sana mediante rectified flows, un formalismo de flujos continuos que permite hacer el desplazamiento en un solo paso en lugar de requerir un proceso iterativo de difusión. El mapa de anomalía se obtiene comparando el corte original con su versión corregida.

El entrenamiento se realizó sobre el conjunto IXI, con imágenes T2 ponderadas procedentes de dos centros: Guys (1.5 T) y Hammersmith (3 T). El modelo procesa todos los cortes que contienen cerebro y es determinista: la misma exploración produce siempre el mismo mapa. No se dispone de información sobre el número de tokens, la composición exacta del dataset, ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo. Como dependencia obligatoria se necesita el autoencoder `vae_medical_kl_f8`, publicado en el repositorio MIRTO-backbones.

## Capacidades

- Segmentación de anomalías cerebrales en MRI T2 mediante mapas de diferencia respecto a una reconstrucción sana.
- Transporte latente en un solo paso (rectified flows), sin muestreo iterativo.
- Procesamiento de todos los cortes con cerebro de una exploración completa.
- Salida determinista y repetible para una misma entrada.
- Integración con el pipeline MIRTO: preparación de exploraciones crudas al espacio SRI24 y eliminación de cráneo.
- Ejecución mediante CLI (`mirto infer --method reflect`) o contenedor preempaquetado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en detección de anomalías cerebrales: el modelo genera un mapa de cambios entre el corte original y su versión "sana", que puede usarse como señal de anomalía en estudios comparativos frente a métodos supervisados.
- Validación de pipelines de neuroimagen: al ser determinista, permite comprobar la reproducibilidad de un flujo completo (preprocesado SRI24, inferencia y postprocesado) en entornos de investigación.
- Estudios de variabilidad entre centros: entrenado con datos de 1.5 T (Guys) y 3 T (Hammersmith), puede emplearse para analizar cómo cambia el mapa de anomalía según la intensidad del campo.
- Generación de datos sintéticos de anatomía sana: la reconstrucción corregida de cada corte puede servir como referencia en experimentos de aumento de datos o de armonización.
- Evaluación de métodos de corrección de anomalías: el mapa de diferencias proporciona una línea base cuantitativa para comparar con enfoques generativos iterativos.
- Docencia y demostraciones de neuroimagen computacional: el contenedor de MIRTO facilita reproducir el ejemplo completo sin configurar dependencias manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los pesos ocupan 1030 MB en safetensors, por lo que el consumo mínimo rondará ese tamaño más el del backbone `vae_medical_kl_f8` y las activaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño de los pesos (aproximadamente 1 GB) es plausible que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: CLI de MIRTO (`mirto weights fetch --method reflect`, `mirto upstream fetch --method reflect`, `mirto infer --method reflect`) y contenedor en `soumickmj/MIRTO-containers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni referencias a modelos comparables de segmentación de anomalías cerebrales.

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo médico y no debe emplearse para diagnóstico ni para decisiones de tratamiento.
- Un mapa limpio no implica un cerebro sano: la ausencia de cambios detectados no descarta patología.
- Entrada restringida: solo MRI T2 ponderada, con cráneo eliminado y en espacio SRI24; las exploraciones crudas deben preprocesarse con MIRTO.
- Entrenado únicamente con IXI (1.5 T y 3 T); se desconoce su comportamiento con otras secuencias, campos magnéticos o poblaciones.
- Licencia CC BY-SA 4.0 en los pesos: obliga a compartir las obras derivadas bajo la misma licencia y a dar atribución, lo que puede condicionar su uso comercial.
- El código de los autores originales no declara licencia, lo que introduce incertidumbre jurídica en la reutilización del método.
- Determinista por diseño, pero sin datos publicados de sensibilidad o especificidad que permitan estimar su fiabilidad clínica.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-REFLECT
- Paper del método REFLECT (MICCAI 2025): https://arxiv.org/abs/2508.02889
- Paper de MIRTO: https://arxiv.org/abs/2610.02136
- Código y documentación de MIRTO: https://github.com/soumickmj/MIRTO
- Código de los autores de REFLECT: https://github.com/farzad-bz/REFLECT
- Contenedores MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Backbones MIRTO (`vae_medical_kl_f8`): https://huggingface.co/soumickmj/MIRTO-backbones
