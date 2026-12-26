# soumickmj/MIRTO-REFLECT

## Resumen

MIRTO-REFLECT es un modelo de segmentación de imagen orientado a la detección y corrección de anomalías en resonancia magnética (RM) cerebral. Lo publica el usuario soumickmj como parte del proyecto MIRTO, y corresponde a la implementación de los pesos de REFLECT (Rectified Flows for Efficient Brain Anomaly Correction Transport), método que transporta el código latente de cada corte hacia una anatomía sana en un solo paso y muestra qué ha cambiado.

El modelo resuelve el problema de localizar anomalías cerebrales sin necesidad de máscaras de referencia durante la corrección: para cada exploración devuelve un mapa de anomalías, una segmentación y una etiqueta verdadera o falsa por corte y por volumen. Es relevante porque aplica *rectified flows* en un único paso, lo que evita la iteración lenta típica de los modelos de difusión y hace viable el despliegue sobre volumenes de RM completos.

Los pesos ocupan 1,0 GB y suman 257.472.004 parámetros; se entrenaron sobre imágenes T2 de campo 1,5 T y 3 T del dataset IXI, con entrada de RM cerebral T2 *skull-stripped* en espacio SRI24. El uso declarado es exclusivamente de investigación.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transporte de flujos rectificados sobre un autoencoder VAE (REFLECT); requiere el backbone `vae_medical_kl_f8` |
| Parámetros totales | 257.472.004 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen 3D por corte; no aplica contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | CC BY-SA 4.0 (pesos); el código de los autores no declara licencia |
| Formato de pesos | safetensors (`model.safetensors`, 1030 MB) |

## Arquitectura y entrenamiento

REFLECT combina un autoencoder variacional médico (`vae_medical_kl_f8`) con un transporte de flujos rectificados que desplaza el código latente de cada corte hacia la variedad de anatomía sana. En lugar de realizar decenas de pasos de difusión, el modelo realiza el transporte en un único paso y produce dos salidas complementarias: el mapa de anomalías y la segmentación resultante. La evaluación se hace corte a corte, considerando todos los cortes que contienen cerebro, y el procedimiento es determinista: la misma exploración produce siempre el mismo mapa.

El entrenamiento se realizó con imágenes T2 del repositorio IXI, procedentes de los escáneres de 1,5 T de Guys y de 3 T de Hammersmith. La entrada esperada son estudios T2 cerebrales con el cráneo eliminado y normalizados al espacio SRI24; el pipeline MIRTO se encarga de preparar las exploraciones crudas. No se han publicado en la información disponible el número de tokens volcados, la composición detallada del dataset ni detalles de ajuste con RLHF o DPO, que no aplican a una tarea de segmentación.

## Capacidades

- Segmentación de anomalías cerebrales en RM T2, con salida de máscara por píxel/voxel.
- Generación de un mapa de anomalías que representa la diferencia entre la anatomía observada y la reconstrucción sana.
- Clasificación binaria (verdadero/falso) por corte y por volumen completo.
- Transporte en un único paso, sin bucle iterativo de difusión.
- Inferencia determinista y repetible sobre la misma exploración.
- Procesamiento de todos los cortes que contienen cerebro dentro del volumen.
- No dispone de capacidades de texto, visión general, tool calling, razonamiento o multilingüismo: es un modelo especializado de imagen médica.

## Casos de uso

- **Triage de estudios de RM en investigación:** procesar volúmenes T2 de IXI o de nuevos escáneres y obtener un mapa de anomalías y una etiqueta por volumen para priorizar revisión radiológica.
- **Generación de candidatos a segmentación en estudios de neurociencia:** usar la máscara devuelta por el modelo como propuesta inicial que un revisor valida manualmente, reduciendo el tiempo de anotación.
- **Análisis de lateralidad y simetría cerebral:** comparar el mapa de anomalías de cada hemisferio sobre el espacio SRI24 para caracterizar asimetrías.
- **Control de calidad en pipelines de neuroimagen:** aplicar el modelo a estudios T2 con skull-stripping previo y comprobar que la reconstrucción sana no introduce artefactos, usando la puntuación por corte como señal de alarma.
- **Validación de métodos de detección de anomalías:** servir como referencia cuantitativa frente a enfoques basados en autoencoders o en difusión iterativa, dado su transporte en un solo paso y su determinismo.
- **Docencia y demostración metodológica:** el repositorio MIRTO y la imagen de contenedor permiten reproducir el método completo (descarga de pesos, preparación de la entrada y ejecución) sin una GPU de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos ocupan 1,0 GB en safetensors, pero debe sumarse la memoria del backbone `vae_medical_kl_f8` y la de los tensores de activación por corte.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la información disponible no indica si el modelo cabe en tarjetas consumer.
- Opciones de despliegue: pipeline `mirto` (comandos `mirto weights fetch`, `mirto upstream fetch` y `mirto infer`), la imagen de contenedor del proyecto (`soumickmj/MIRTO-containers`) y la librería estándar de safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables de detección de anomalías cerebrales con transporte por flujos rectificados.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MIRTO-REFLECT | 257.472.004 | no aplica | CC BY-SA 4.0 | Hugging Face y repo MIRTO |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card declara "Research use only", por lo que no debe emplearse en diagnóstico clínico.
- Entrada muy restringida: solo admite RM cerebral T2, con cráneo eliminado y normalizada al espacio SRI24; aplicarla a otra modalidad, contraste o espacial será fuera de distribución.
- Entrenamiento limitado a un único dataset (IXI) y a dos escáneres, lo que puede introducir sesgos de dominio (intensidades, resolución, protocolos).
- Riesgo de falsos positivos y negativos al etiquetar anomalías no representadas en los datos de entrenamiento.
- Licencia CC BY-SA 4.0 para los pesos: exige atribución y compartir bajo la misma licencia las obras derivadas, lo que condiciona su uso comercial.
- El código de los autores originales de REFLECT no declara licencia en la información disponible, lo que genera incertidumbre sobre el uso en producción.
- El modelo no es completable sin `vae_medical_kl_f8`; descargar solo los pesos de REFLECT no permite ejecutar la inferencia.
- Los parámetros de los metadatos del Hub (257.472.004) corresponden a los pesos publicados; la información disponible no detalla la distribución entre el flujo rectificado y el autoencoder.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-REFLECT
- Backbones necesarios: https://huggingface.co/soumickmj/MIRTO-backbones
- Contenedor: https://huggingface.co/soumickmj/MIRTO-containers
- Código y documentación de MIRTO: https://github.com/soumickmj/MIRTO
- Resultados de MIRTO: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Código original de REFLECT: https://github.com/farzad-bz/REFLECT
- Paper de REFLECT (MICCAI 2025): https://arxiv.org/abs/2508.02889
- Paper de MIRTO: https://arxiv.org/abs/2610.02136
