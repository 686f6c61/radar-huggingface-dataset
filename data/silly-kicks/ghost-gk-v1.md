# silly-kicks/ghost-gk-v1

## Resumen

Ghost-GK v1 es un modelo de estimación de densidad condicional para la posicionamiento de porteros en fútbol, desarrollado por silly-kicks dentro de la biblioteca de analítica deportiva silly-kicks (programa de investigación GKDV, TF-18, capa 2). Resuelve una pregunta previa a las métricas tradicionales de evaluación de porteros (xGOT, porcentaje de paradas, goles evitados): dado el estado actual del juego, ¿dónde debería estar colocándose un portero medio de la liga?

En lugar de devolver una única estimación puntual, el modelo genera una rejilla de probabilidad 2D de 60×64 celdas (3.840 celdas a resolución de 0,5 m), lo que permite capturar posicionamientos multimodales (por ejemplo, la división entre palo corto y zona central cuando el balón está en banda). Está entrenado sobre 179 partidos (328.712 fotogramas) de datos de tracking de competiciones profesionales de Sportec (DFL, Bundesliga), SkillCorner y Gradient Sports.

El modelo es relevante para la analítica de tracking y para el desarrollo de métricas como el GK Deterrent Value (GKDV), que cuantifica el posicionamiento como elemento disuasorio comparando la posición real del portero con la posición "fantasma" predicha. El artefacto distribuido es solo de parámetros (sin datos de entrenamiento por muestra), se serializa sin pickle (npz + JSON + sidecar SHA-256) y la inferencia vectorizada evalúa 1.000 fotogramas en menos de 1 segundo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RFCDE: árboles de decisión (`HistGradientBoostingRegressor`, 500 árboles, profundidad máxima 8) sobre 26 características tabulares, con ponderación por coocurrencia de hojas y KDE gaussiana 2D |
| Parámetros totales | no disponible (no son pesos neuronales; son dos ensembles de árboles de gradiente, aprox. 2,3 MB en disco) |
| Parámetros activos | no aplica (no es un MoE) |
| Longitud de contexto | no aplica (modelo tabular por fotograma; ventana de features por instante) |
| Tipos de cuantización | no disponible (serialización en npz/JSON, no GGUF ni safetensors) |
| Idiomas soportados | inglés (etiqueta `en`; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | npz (arrays NumPy) + JSON (metadatos) + sidecar SHA-256; sin pickle |

## Arquitectura y entrenamiento

El modelo implementa RFCDE (Pospisil y Lee 2018) adaptado al posicionamiento de porteros. En primer lugar, extrae 26 características relativas a la portería por fotograma: estado del balón (7), geometría defensiva (8), geometría atacante (5) y contexto de juego (6). La variable `phase` se entrena de forma numérica (no categórica) para que el recorrido numérico de árboles sin pickle coincida exactamente con sklearn (ADR-016). Después, un `HistGradientBoostingRegressor` entrenado sobre la coordenada x del portero particiona el espacio de características mediante asignaciones de hojas. Los fotogramas de entrenamiento que comparten asignaciones de hojas con el fotograma de consulta reciben mayor peso (enfoque Dutta et al. 2024 NFL Ghosts). Finalmente, una KDE gaussiana ponderada sobre las posiciones (x, y) de los fotogramas ponderados produce la superficie de densidad (moda y media).

La estimación puntual servida (`ghost_gk_x/y`) procede de un segundo `HistGradientBoostingRegressor` entrenado sobre la coordenada y del portero; ambas salidas son la media potenciada exacta de los dos ensembles, reconstruida sin pickle como `baseline + Σ_trees leaf_value` (sin sklearn en inferencia, ADR-016). El paso de KDE (`predict_density`) requiere las posiciones por muestra del entrenamiento y solo está disponible en un modelo ajustado localmente; el artefacto distribuido es solo de parámetros (ADR-044).

Los datos de entrenamiento provienen de 179 partidos con datos de tracking licenciados de fútbol profesional: Sportec (DFL, Bundesliga, con identificación nativa de porteros), SkillCorner (múltiples ligas, identificación derivada de porteros, ADR-007) y Gradient Sports (FIF). La rejilla cubre x en [0, 30] m desde la línea de gol e y en [18, 50] m a lo ancho del campo, con resolución de 0,5 m (60×64 celdas).

## Capacidades

- Estimación de densidad condicional 2D: devuelve una rejilla de probabilidad de 60×64 celdas (3.840 celdas a 0,5 m) en lugar de un único punto (x, y), capturando posicionamientos multimodales.
- Estimación puntual (`ghost_gk_x`, `ghost_gk_y`) como media potenciada exacta de los dos ensembles de árboles.
- Lectura de densidad (`predict_density`) sobre modelos ajustados localmente.
- Inferencia vectorizada con operaciones de arrays NumPy: 1.000 fotogramas por lote en menos de 1 segundo.
- Serialización sin pickle (npz + JSON + SHA-256) en toda la ruta de carga y guardado.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling ni razonamiento agente multi-paso.
- Multilingüe: no; el modelo es un regresor tabular y las etiquetas de idioma solo indican `en`.

## Casos de uso

- Cálculo de métricas de posicionamiento (GKDV): comparar la posición real del portero con la posición "fantasma" predicha para cuantificar el posicionamiento como elemento disuasorio, integrando el modelo en una tubería de analítica de tracking.
- Evaluación de porteros a partir de datos de tracking: complementar xGOT, porcentaje de paradas y goles evitados con una medida previa al disparo que responde a "¿dónde debería estar el portero?".
- Análisis táctico de la línea defensiva: usar las características de geometría defensiva (`defensive_line_x`, `defensive_line_depth`, `deepest_defender_x`, `defending_team_compactness`) para estudiar cómo la posición del portero se desplaza con la profundidad de la línea.
- Scouting comparativo de porteros: medir el desvío sistemático de la posición real respecto a la densidad "media de la liga" en muchos partidos para identificar sesgos de estilo (adelantado frente a conservador).
- Investigación en analítica deportiva: reutilizar la rejilla de 60×64 como base para modelos de probabilidad de disparo o de cobertura angular en estudios académicos (referencias arXiv:2406.17220 y arXiv:1804.05753).
- Generación de visualizaciones de "portero fantasma": representar sobre el campo la moda y la media de la densidad predicha para material de retransmisión o informes de rendimiento.
- Validación de proveedores de tracking: comparar las predicciones de posicionamiento entre competiciones y proveedores (Bundesliga frente a varias ligas de SkillCorner) como control de calidad de la identificación de porteros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no requiere GPU. Son dos ensembles de árboles de gradiente de aprox. 2,3 MB en disco.
- GPU recomendadas: no aplica. La inferencia se ejecuta en CPU con NumPy.
- Cabida en GPU de consumo: no aplica; el artefacto es lo suficientemente pequeño para ejecutarse en cualquier CPU.
- Opciones de despliegue: biblioteca `silly-kicks` (variante `default` incluida en el wheel; variante `full` descargada desde el Hub con `pip install silly-kicks[ghost-gk]`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: predicción por lotes de 1.000 fotogramas en menos de 1 segundo con recorrido numérico de árboles vectorizado en NumPy.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Rejilla/contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghost-GK v1 | RFCDE sobre HGBR (26 features) | no disponible (aprox. 2,3 MB) | 60×64 celdas, x en [0, 30] m, resolución 0,5 m | MIT | Hugging Face y `silly-kicks` |
| ghost-gk-sweeper-v1 | Variante de Ghost-GK para régimen de barrido alto | no disponible | Rejilla extendida con x_max = 52,5 m | MIT (según repo) | Hugging Face |
| ghost-gk-sweeper-position-only-v1 | Variante sin velocidad de Ghost-GK | no disponible | Rejilla extendida (x_max = 52,5 m) | MIT (según repo) | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Saturación del dominio: las variantes `default` y `full` entrenan sobre una caja fija x ∈ [0, 30] m relativa a la portería y saturan a 30 m; no pueden colocar a un portero en posesión que haya subido a 30–45 m. Para ese régimen hay que usar `ghost-gk-sweeper-v1` o `ghost-gk-sweeper-position-only-v1`.
- El artefacto distribuido es solo de parámetros: `predict_density` (la lectura de la superficie de densidad) solo está disponible en un modelo ajustado localmente, porque requiere las posiciones por muestra del entrenamiento.
- Depende de la licencia de los datos de tracking subyacentes (Sportec/DFL, SkillCorner, Gradient Sports); el artefacto distribuido no incluye datos por muestra, pero los términos de uso de la biblioteca `silly-kicks` deben revisarse en producción.
- Sesgo geográfico y de competición: el corpus se concentra en fútbol profesional europeo con identificación nativa de porteros en Bundesliga e identificación derivada en SkillCorner (ADR-007), lo que puede introducir sesgos según liga y proveedor.
- No procesa texto ni imágenes; no es un modelo generativo y no tiene capacidades de razonamiento simbólico.
- No se han publicado resultados de benchmarks en la información disponible, por lo que el rendimiento frente a alternativas no está cuantificado.
- Idiomas soportados limitados a la etiqueta `en`; las características y salidas son numéricas y relativas a la portería (x = 0 en la portería defendida, y = 34 en el centro del campo).
- No se aplica RLHF, DPO ni ningún alineamiento lingüístico; el riesgo de "alucinación" se traduce aquí en estimaciones fuera de la distribución de entrenamiento cuando el estado de juego se aleja del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/ghost-gk-v1
- Repositorio del autor: https://github.com/karsten-s-nielsen/silly-kicks
- Variante de barrido alto: https://huggingface.co/silly-kicks/ghost-gk-sweeper-v1
- Variante de barrido sin velocidad: https://huggingface.co/silly-kicks/ghost-gk-sweeper-position-only-v1
- Referencia arXiv: https://arxiv.org/abs/2406.17220
- Referencia arXiv: https://arxiv.org/abs/1804.05753
