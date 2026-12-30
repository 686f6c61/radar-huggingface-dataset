# soumickmj/MIRTO-IterMask3D

## Resumen

MIRTO-IterMask3D es un modelo de segmentación de anomalías cerebrales en resonancia magnética (RM) 3D, publicado por soumickmj dentro del proyecto MIRTO. Implementa el método IterMask3D, entrenado por el editor del repositorio y no por los autores originales del método, y devuelve para cada exploración un mapa de anomalías, una segmentación y una decisión verdadero/falso por corte y por volumen.

La aproximación es no supervisada: una red 3D reconstruye el cerebro a partir de ruido, de forma iterativa, y aquello que no consigue reconstruir se interpreta como anomalía. El modelo está entrenado sobre la base de datos IXI con imágenes T2 de 1,5 T (Guys) y 3 T (Hammersmith), con el cerebro entero como campo de visión, y sus pesos ocupan 36 MB en `safetensors`.

Su relevancia actual es acotada pero concreta: ofrece un pipeline reproducible (el ruido está sembrado, por lo que la misma exploración produce el mismo mapa en el mismo tipo de dispositivo) para investigación en detección de anomalías sin etiquetas, con licencia CC BY-SA 4.0 para los pesos. Es material de uso exclusivamente investigador, no un modelo de texto ni un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red 3D de refinamiento iterativo de máscaras (IterMask3D); detalles internos no disponibles |
| Parametros totales | 8.906.050 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplicable (modelo de imagen; no dispone de ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-sa-4.0 (pesos); código del proyecto: MIT |
| Formato de pesos | safetensors (`model.safetensors`, 36 MB) más `config.json` |

## Arquitectura y entrenamiento

IterMask3D sigue un esquema de detección y segmentación de anomalías no supervisada basada en reconstrucción: una red 3D recibe ruido y reconstruye progresivamente el cerebro, y las regiones que la red no logra reconstruir tras varias iteraciones se marcan como anomalías. El resultado es un mapa de anomalías, una máscara de segmentación y además una clasificación verdadero/falso a nivel de corte y de volumen. La ficha del modelo no detalla el número de capas, el tipo de bloques convolucionales ni el número de tokens de entrenamiento.

El entrenamiento cubre el cerebro completo, con entrada consistente en RM cerebral T2 con cráneo eliminado en espacio SRI24; la preparación de exploraciones brutas la gestiona MIRTO. Los datos de entrenamiento provienen de IXI, canal T2, con adquisiciones de 1,5 T (Guys) y 3 T (Hammersmith). No se documenta en la información disponible el uso de RLHF, DPO ni otros ajustes por preferencias, algo por otra parte poco habitual en un modelo de segmentación. El método de los autores originales está publicado en arXiv:2504.04911 (Medical Image Analysis 2025) y describe el refinamiento iterativo de máscaras en tiempo de prueba en RM cerebral 3D; la variante de este repositorio remite adicionalmente al artículo de MIRTO, arXiv:2610.02136.

## Capacidades

- Detección de anomalías en RM cerebral 3D de forma no supervisada, por reconstrucción iterativa.
- Segmentación de anomalías en volumen, con salida consistente en máscara 3D.
- Mapa de anomalías por vóxel, interpretable como localización de la región mal reconstruida.
- Clasificación de verdadero/falso por corte individual y por volumen completo.
- Consistencia reproducible: al sembrar el ruido, la misma exploración produce el mismo mapa en el mismo tipo de dispositivo.
- Procesamiento del cerebro entero como campo de visión, sobre entrada T2 con cráneo eliminado en espacio SRI24.
- Integración con el pipeline MIRTO mediante los comandos `mirto weights fetch`, `mirto upstream fetch` y `mirto infer`, además de un contenedor con todo lo necesario.
- Sin soporte de tool calling, agentes, generación de texto, visión natural ni capacidades multilingües: su dominio es exclusivamente imagen médica.

## Casos de uso

- Investigación en detección de anomalías sin etiquetas: sobre un conjunto de RM T2 sin diagnóstico, el modelo genera mapas de anomalía y etiqueta cada corte como verdadero o falso, lo que permite priorizar revisiones posteriores por volumen.
- Evaluación reproducible de un método académico: al estar el ruido sembrado, un laboratorio puede regenerar exactamente los mapas publicados en `docs/results.md` y comparar sus propios datos con la referencia sin variabilidad estocástica.
- Preprocesado dentro de un estudio MIRTO: el comando `mirto transformers` + `mirto infer` encadena la preparación de exploraciones brutas en espacio SRI24 y la inferencia, lo que reduce trabajo manual en pipeline de investigadores.
- Prototipado de herramientas de segundo lector: la segmentación volumétrica y la puntuación por corte sirven para construir interfaces de revisión rápida donde un especialista inspecciona primero los cortes marcados como anómalos.
- Análisis retrospectivo de cohortes IXI-like: al entrenarse en T2 de 1,5 T y 3 T, encaja como análisis exploratorio de bases de datos públicas con características de adquisición similares.
- Reproducción de experimentos en contenedor: el contenedor `soumickmj/MIRTO-containers` permite ejecutar el método en entornos aislados y sin instalación manual, útil para revisión por pares o para clústeres internos.
- Kit docente de segmentación 3D: con 36 MB de pesos y 8,9 millones de parámetros, entra en una GPU de investigación modesta, lo que lo hace viable como ejemplo práctico de un método de reconstrucción iterativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 8,9 millones de parámetros y pesos de 36 MB en `safetensors`, el modelo es muy pequeño, pero el consumo real depende del volumen de entrada (resolución y número de cortes) y de las iteraciones del refinamiento, datos no publicados.
- GPU recomendadas: no disponible. Dado el tamaño, una GPU de investigación como una A100 o una RTX 4090 no es necesaria y una GPU de consumo media debería ser suficiente, pero no se especifica.
- Cabe en GPU de consumo: previsiblemente sí, por tamaño de pesos, aunque no hay confirmación oficial ni lista de tarjetas soportadas.
- Opciones de despliegue: el pipeline MIRTO (`mirto weights fetch --method itermask3d`, `mirto upstream fetch --method itermask3d`, `mirto infer`) y el contenedor `soumickmj/MIRTO-containers`. No se listan vLLM, llama.cpp ni TGI, que no se aplican a un modelo de segmentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MIRTO-IterMask3D (este) | Segmentación 3D no supervisada | 8.906.050 | no aplica | CC BY-SA 4.0 (pesos), MIT (código) | Entrenado en IXI T2, salida por corte y por volumen |
| IterMask3D (autores originales) | Segmentación 3D no supervisada | no disponible | no aplica | no disponible | Implementación de referencia del método, arXiv:2504.04911, repo github.com/ZiyunLiang/IterMask3D |
| Alternativas de detección de anomalías no supervisada en RM | no disponible | no disponible | no aplica | no disponible | No se han identificado en la información disponible otros modelos comparables con datos de parámetros o licencia |

## Limitaciones y advertencias

- Uso investigador exclusivamente: la propia ficha del modelo indica "Research use only", por lo que no debe considerarse un producto sanitario ni un sistema de ayuda al diagnóstico clínico.
- Requisitos de entrada estrictos: solo se ha entrenado con T2 con cráneo eliminado y normalizado en espacio SRI24; exploraciones de otra modalidad, con cráneo intacto u otro preprocesado pueden degradar el resultado.
- Sesgo de dominio: el entrenamiento se limitó a IXI (adquisiciones de 1,5 T y 3 T), con una población determinada; no hay datos de generalización a otros equipos, edades, patologías ni poblaciones.
- Reproducibilidad condicionada al dispositivo: el ruido está sembrado, pero la ficha advierte de que la misma exploración da el mismo mapa "en el mismo tipo de dispositivo", así que implementaciones o hardware distintos pueden no coincidir bit a bit.
- Riesgo inherente de reconstrucción: en detección no supervisada por reconstrucción, las anomalías muy pequeñas o con apariencia normal pueden reconstruirse sin error y pasar inadvertidas; no se publican métricas de sensibilidad ni especificidad.
- Licencia CC BY-SA 4.0 para los pesos: cualquier obra derivada debe distribuirse bajo la misma licencia y con atribución, lo que puede afectar a integraciones en productos propietarios. El código del proyecto MIRTO es MIT.
- No hay resultados de benchmarks publicados en la información disponible que respalden afirmaciones de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-IterMask3D
- Repositorio MIRTO: https://github.com/soumickmj/MIRTO
- Resultados de MIRTO: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Código de los autores originales de IterMask3D: https://github.com/ZiyunLiang/IterMask3D
- Artículo IterMask3D (Medical Image Analysis 2025): https://arxiv.org/abs/2504.04911
- Artículo del proyecto MIRTO: https://arxiv.org/abs/2610.02136
