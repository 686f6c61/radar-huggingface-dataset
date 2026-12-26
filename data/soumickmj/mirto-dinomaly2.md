# soumickmj/MIRTO-Dinomaly2

## Resumen

MIRTO-Dinomaly2 es un modelo de segmentación de anomalías en resonancia magnética cerebral (RM) desarrollado por el usuario soumickmj dentro del proyecto MIRTO. Implementa un método de detección no supervisada basado en Dinomaly2: un pequeño decodificador aprende a reproducir las características extraídas por DINOv2 de cortes cerebrales sanos, y el mapa de error entre la reproducción y las características originales señala las regiones anómalas. El método original procede de Guo et al. (Dinomaly2), pero estos pesos han sido entrenados por el autor del proyecto MIRTO, no por los autores del método.

El modelo trabaja sobre RM cerebral ponderada en T2, con cráneo eliminado (skull-stripped) y en el espacio estereotáxico SRI24; MIRTO prepara las exploraciones originales para llevarlas a ese formato. Para cada exploración devuelve un mapa de anomalía, una segmentación y una decisión booleana (verdadero/falso) por corte y por volumen completo. Se distribuye con 37.337.344 parámetros en formato safetensors (unos 149 MB) y está pensado exclusivamente para uso en investigación.

La relevancia actual reside en que ofrece una línea base reproducible (misma exploración produce siempre el mismo mapa) para detección de anomalías en neuroimagen sin necesidad de ejemplos etiquetados de patología, con pesos listos para ejecutar mediante la CLI y el contenedor del proyecto MIRTO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador sobre caracteristicas de DINOv2 (metodo Dinomaly2) |
| Parametros totales | 37.337.344 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; repo de 0,1 GB) |
| Idiomas soportados | No disponible (modelo de imagen medica; sin textos) |
| Licencia | Codigo Apache-2.0; pesos solo para investigacion (entrenado con MOOD e IXI) |
| Formato de pesos | safetensors (`model.safetensors`, 149 MB, SHA-256 `c64bbfc0fbfb56eb24ffa2bb67512e841fbd7fd47fa1fc38501e01ae0626f692`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema Dinomaly2: extrae características con DINOv2 y se entrena un decodificador pequeño para reconstruir esas características a partir de cortes cerebrales sanos. La diferencia entre las características reconstruidas y las reales constituye el mapa de anomalía. Se procesan todas las secciones de la exploración y la inferencia es determinista, de modo que una misma exploración produce siempre el mismo mapa.

Los datos de entrenamiento son MOOD T1 e IXI T1 y T2, adquiridos a 3 T (Hammersmith). No se dispone de más detalles sobre número de tokens/volúmenes, composición exacta, procesos de RLHF/DPO (no aplica a este tipo de modelo) ni innovaciones adicionales a partir de la información proporcionada.

## Capacidades

- Segmentación de anomalías a nivel de vóxel sobre RM cerebral ponderada en T2 en espacio SRI24.
- Generación de un mapa de anomalía por exploración.
- Salida de segmentación binaria/normalizada además del mapa de anomalía.
- Clasificación booleana por corte y por volumen completo.
- Procesamiento determinista (resultados repetibles).
- Ejecución a través de la CLI de MIRTO (`mirto weights fetch`, `mirto upstream fetch`, `mirto infer`) o mediante un contenedor Docker publicado en `soumickmj/MIRTO-containers`.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento (es un modelo de visión medica).

## Casos de uso

- Apoyo a radiólogos en investigación: cribado no supervisado de RM T2 para señalar cortes y volúmenes con posible anomalía, permitiendo priorizar la revisión manual.
- Detección de anomalías sin etiquetas: entrenado solo con tejido sano, sirve para patologías no incluidas en conjuntos de entrenamiento supervisado.
- Control de calidad de pipelines de neuroimagen: la salida booleana por corte y por volumen detecta volúmenes corruptos o con artefactos que el modelo marcará como anómalos.
- Reproducción de benchmarks: los pesos deterministas y la CLI facilitan reproducir los resultados publicados en `github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md`.
- Integración en entornos de contenedor: el contenedor publicado en Hugging Face contiene todo lo necesario para ejecutar el modelo en entornos aislados de investigación.
- Estudio de casos raros: la arquitectura basada en reconstrucción de características permite generar mapas de anomalía interpretables a nivel de vóxel para análisis cualitativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a los resultados del proyecto en `https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md`, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- Tamaño del checkpoint: ~149 MB (`model.safetensors`), lo que indica que el modelo cabe con holgura en cualquier GPU con al menos 4–6 GB de VRAM en precisión FP32/FP16; además requiere cargar el extractor DINOv2 asociado del upstream de MIRTO.
- GPU recomendadas: GPU consumer como RTX 3060/4070 en adelante son suficientes; se puede ejecutar en CPU para fines de prueba.
- Opciones de despliegue: la CLI de MIRTO (`mirto infer`) con los pesos descargados mediante `mirto weights fetch --method dinomaly2` y `mirto upstream fetch --method dinomaly2`, o mediante el contenedor `soumickmj/MIRTO-containers`.
- Latencia y throughput estimados: no disponible.
- Cuantizaciones soportadas: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-Dinomaly2 | 37.337.344 | No aplica (imagen) | Anomalia RM cerebral | Pesos solo investigacion | Hugging Face, CLI MIRTO |
| Dinomaly2 (original, Guo et al.) | No disponible | No disponible | Deteccion de anomalias general | Apache-2.0 (segun repo original) | GitHub `guojiajeremy/Dinomaly2` |
| Otros metodos en MIRTO | No disponible | No disponible | Anomalia RM cerebral | No disponible | Repo MIRTO |

Nota: Dinomaly2 original es un método generalista de detección de anomalías, mientras que MIRTO-Dinomaly2 es una adaptación concreta a RM cerebral costeada por el proyecto MIRTO.

## Limitaciones y advertencias

- Restricción de licencia: los pesos son solo para investigación (entrenados con MOOD e IXI); el código subyacente es Apache-2.0. No se permite uso clínico ni comercial de los pesos.
- Los pesos no han sido entrenados por los autores del método Dinomaly2, sino por el autor de MIRTO; los resultados pueden diferir del paper original.
- El modelo espera entrada específica: RM T2 ponderada, skull-stripped, espacio SRI24; entradas fuera de esa distribución producen salidas no fiables.
- Riesgo de falsos positivos/negativos en anomalías sutiles no representadas en los datos de entrenamiento (MOOD T1 e IXI T1/T2).
- Sesgos demográficos y de protocolo: los datos provienen de adquisiciones a 3 T (Hammersmith) y un conjunto limitado de estudios; puede no generalizar a otras poblaciones, fabricantes de escáner o intensidades de campo.
- Uso clínico prohibido: solo como herramienta de investigación y apoyo, no como dispositivo médico.
- Determinismo: la misma exploración produce siempre el mismo mapa, lo que facilita la reproducibilidad pero no permite estimación de incertidumbre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-Dinomaly2
- Proyecto MIRTO (código y documentación): https://github.com/soumickmj/MIRTO
- Resultados del proyecto: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Contenedor: https://huggingface.co/soumickmj/MIRTO-containers
- Código original de Dinomaly2: https://github.com/guojiajeremy/Dinomaly2
- Paper MIRTO: https://arxiv.org/abs/2610.02136
- Paper Dinomaly2 (Guo et al.): https://arxiv.org/abs/2510.17611
