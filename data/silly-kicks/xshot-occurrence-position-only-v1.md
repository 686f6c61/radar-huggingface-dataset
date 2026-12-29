# silly-kicks/xshot-occurrence-position-only-v1

## Resumen
xShotOccurrence v1 (`sc_extended_position_only`) es un modelo tabular de clasificación binaria desarrollado por silly-kicks que estima la probabilidad de que el equipo en posesión intente un disparo en aproximadamente un segundo tras un fotograma de tracking. Resuelve el problema de puntuar fotogramas sin velocidades por jugador (por ejemplo, freeze-frames de StatsBomb-360), para lo cual prescinde de las cinco características derivadas de velocidad en lugar de rellenarlas con NaN. Su variante `sc_extended_position_only` está entrenada sobre 115 partidos (7 IDSSE y 108 SkillCorner) y 711.059 filas con un 2,78 % de positivos, y se distribuye únicamente en Hugging Face por motivos de licencia de los datos de entrenamiento. Su relevancia es doble: la release 4.159.0 de silly-kicks la retiró y la 4.160.0 la rehabilitó con un ajuste que supera la tasa base en Sportec. El pipeline es `tabular-classification` con 26 características de posición, libro `silly-kicks` y licencia MIT. La evaluación exploratoria sobre 100 partidos SkillCorner arroja un Brier skill de 0,196 frente a 0,153 de la variante empaquetada `position_only` (diferencia +0,043 con intervalo del 95 % de +0,035 a +0,051).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No especificada; clasificador tabular con 26 características de posición en coordenadas relativas a portería (helper `_geometry`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo tabular sin ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (metadatos `en`); el modelo no procesa texto, las etiquetas de documentación están en inglés |
| Licencia | MIT para los pesos; los datos de entrenamiento subyacentes (SkillCorner owner-tier) no son redistribuibles |
| Formato de pesos | No disponible explícitamente; se carga mediante `XShotOccurrenceModel.load(folder)` tras `snapshot_download` de `huggingface_hub` |

## Arquitectura y entrenamiento
El modelo es un clasificador tabular binario que consume 26 características puramente posicionales en coordenadas relativas a la portería, calculadas mediante el helper compartido `_geometry`. Respecto a la variante completa, se eliminan cinco características derivadas de velocidad en lugar de sustituirlas por NaN, de modo que puede puntuar fotogramas que no contienen velocidad por jugador. Aplica un filtro de dominio de balón vivo y tercio de ataque. El objetivo de etiqueta es si el equipo en posesión dispara dentro de aproximadamente un segundo tras el fotograma.

El corpus de entrenamiento de la variante `sc_extended_position_only` es de 115 partidos (7 IDSSE y 108 SkillCorner, incluidos 98 de nivel owner-tier), con 711.059 filas y 19.773 positivos, una tasa positiva del 2,78 %. Los archivos anteriores a la release 4.140.0 no son comparables en PR-AUC porque usaban otras etiquetas; el primer archivo (`1ce63ef`, tasa positiva del 18,9 %, PR-AUC 0,528) era defectuoso por contar cualquier acción como disparo (ADR-126). Desde la 4.160.0 los disparos de los 7 partidos DFL llevan la marca temporal del tracking (ADR-147) y los fotogramas y acciones proceden del bridge (ADR-148); frente al archivo de 4.160.0 han desaparecido 206 filas y 8 filas adicionales son positivas. La validación cruzada retenida de 5 pliegues da PR-AUC 0,3204 (± 0,0129), Brier 0,0219 y Brier skill +0,190, superando las diez puertas de aceptación (ADR-131, ADR-132).

## Capacidades
- Clasificación binaria tabular: estima P(disparo intentado en ~1 s) a partir de 26 características posicionales.
- Puntuación de fotogramas sin velocidad: no requiere características de velocidad por jugador, lo que permite aplicar el modelo a freeze-frames (por ejemplo, StatsBomb-360).
- Filtrado de dominio integrado: solo considera balón vivo y tercio de ataque.
- Coordenadas relativas a portería mediante el helper `_geometry`.
- Carga directa de versiones concretas del repositorio con `snapshot_download(..., revision=...)` y `XShotOccurrenceModel.load(folder)`.
- Integración con la librería `silly-kicks` vía `from_variant("sc_extended_position_only")` desde la versión 4.160.0.
- No dispone de generación de texto, razonamiento simbólico, visión ni tool calling; su única salida es una probabilidad calibrada.

## Casos de uso
- Selección de marcos candidatos para análisis de xG: el modelo puntúa cada fotograma de tracking en el tercio de ataque y prioriza heurísticamente los marcos con mayor probabilidad de disparo, reduciendo el cómputo de modelos más costosos.
- Enriquecimiento de datos StatsBomb-360: al no necesitar velocidad por jugador, permite puntuar freeze-frames aislados y anotar contexto ofensivo en el dataset de eventos.
- Modelos xG player-level y por acción: la probabilidad de intento sirve como covariable para ponderar acciones previas al disparo y ajustar el impacto de acciones sin disparo final.
- Scouting automatizado de porteros y defensas: el modelo marca momentos de alta propensión al disparo en posesión rival, útiles para evaluar posicionamiento defensivo y anticipación.
- Detección de sesgos de institucionalización entre proveedores: la comparativa entre `sc_extended_position_only` y `position_only` (Brier skill 0,196 frente a 0,153) permite auditar cómo cambia la estimación según la composición del corpus de entrenamiento.
- Investigación en analítica deportiva: la variante está documentada con ADR, gates de aceptación y tests reproducibles (`xs100.json`, `xs98.json`) con commits y scripts cuyos hashes se publican, lo que facilita la replicabilidad de experimentos.
- Filtrado de vistas en aplicaciones en tiempo real: con una salida por fotograma y un coste de inferencia tabular mínimo, puede ejecutarse sobre secuencias de tracking a 25 Hz para alimentar alertas o líneas de tiempo.

## Benchmarks y rendimiento
| Evaluación | Métrica | Resultado |
|---|---|---|
| Validación cruzada retenida (5 pliegues, out-of-fold) | PR-AUC | 0,3204 (± 0,0129) frente a tasa positiva 0,0278 |
| Validación cruzada retenida (5 pliegues, out-of-fold) | Brier | 0,0219 frente a Brier de tasa base 0,0270 |
| Validación cruzada retenida (5 pliegues, out-of-fold) | Brier skill | +0,190 |
| Ajuste 4.160.0 | PR-AUC | 0,3100 (± 0,0062) |
| Ajuste 4.160.0 | Brier skill | +0,186 |
| Test exploratorio en 100 partidos SkillCorner | Brier skill | 0,196 frente a 0,153 de `position_only`; diferencia +0,043 (+0,035 a +0,051) |
| Subconjunto de 71 partidos sin equipos vistos en entrenamiento | Brier skill | +0,041 (+0,031 a +0,049) |
| Test exploratorio en 98 partidos SkillCorner (mismo club) | Brier skill | +0,055 (+0,047 a +0,063) |
| Test en 7 partidos DFL | Brier skill | 0,181 frente a 0,168; diferencia +0,013 (+0,002 a +0,026) |

Los test exploratorios indicados se puntuaron sobre el archivo de 4.160.0 (commit `660e4435`), no sobre el archivo actual del repositorio; un archivo anterior (`1ce63ef`) obtuvo PR-AUC 0,528 con tasa positiva del 18,9 %, pero su etiquetado era defectuoso y no es comparable. La mejora en PR-AUC de CV (0,3204 frente a 0,3100) es inferior a la dispersión entre pliegues (0,0129).

## Requisitos de hardware
- Modelo tabular de tamaño no especificado; el coste de inferencia es pequeño y se ejecuta típicamente en CPU sobre filas de 26 características.
- No se ha publicado VRAM estimada; no aplica cuantización, ya que no es un transformer con pesos en safetensors/GGUF.
- No se recomienda GPU específica; cualquier CPU moderna es suficiente para lotes de miles a millones de filas.
- No procede una estimación de latencia y throughput; la clave es el tamaño del lote tabular.
- Despliegue mediante la librería Python `silly-kicks` (`from_variant("sc_extended_position_only")` o `XShotOccurrenceModel.load`) y `huggingface_hub.snapshot_download`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Requiere `huggingface_hub` para descargar el snapshot; las releases 4.158.0 a 4.160.0 y posteriores cargan el último commit del repositorio, y la 4.159.0 retiró la variante.

## Comparativa con modelos similares
| Modelo | Corpus | Distribución | Brier skill (test SkillCorner) | Uso recomendado |
|---|---|---|---|---|
| `sc_extended_position_only` (este repo) | 115 partidos (7 IDSSE + 108 SkillCorner, 98 owner-tier); 711.059 filas | Hugging Face, restringido por licencia | 0,196 (archivo 4.160.0, 100 partidos) | Fotogramas sin velocidad cuando es posible descargar el snapshot |
| `position_only` (empaquetado) | Corpus público | Incluido en la rueda de `silly-kicks` | 0,153 | Valor por defecto para fotogramas sin velocidad |
| `sc_extended` | Mismo corpus owner-tier que el 2-Feature | HF en variantes equivalentes | No disponible | Tracking con velocidades |

No se han publicado resultados de benchmarks de terceros ni comparaciones con modelos de analítica deportiva no incluidos en la librería `silly-kicks` en la información disponible.

## Limitaciones y advertencias
- El test de 100 partidos SkillCorner se realizó sobre el archivo de 4.160.0 (commit `660e4435`), no sobre el archivo actual del repositorio; el archivo actual se entrenó con los mismos 115 partidos y ninguno de los 100 de test, pero no se ha puntuado directamente.
- El test previo de 98 partidos tiene sesgo de club: un modelo había entrenado con otros partidos del mismo club, y en el caso de 7 partidos DFL la muestra es pequeña (0,181 frente a 0,168, intervalo +0,002 a +0,026); además, ese modelo se puntuó con sus cinco ajustes retenidos, no con su archivo.
- No se ha determinado si la diferencia observada se debe al número o a la elección de partidos de entrenamiento.
- La variante está restringida por licencia: los datos owner-tier de SkillCorner no pueden redistribuirse y solo se publican los parámetros aprendidos; no se empaqueta en la rueda.
- Los archivos anteriores a 4.140.0 no son comparables en PR-AUC porque usaban otras etiquetas; el archivo inicial tenía una tasa positiva errónea del 18,9 %.
- Tasa positiva muy baja (2,78 %): el PR-AUC de 0,32 exige calibrar y validar umbrales según el caso de uso, ya que precisiones absolutas bajas son el comportamiento esperado.
- Solo aplica a fotogramas sin velocidad; con tracking con velocidades, la variante `default` empaquetada extrae señal adicional.
- El idioma de los metadatos es inglés; la salida es numérica, no textual, por lo que no hay comportamiento multilingüe que evaluar.
- Riesgo de deriva si los datos de entrada (coordenadas, filtro de tercio de ataque, definición de disparo) no coinciden con los del entrenamiento; cambios de etiquetado en versions futuras (ADR-137, ADR-147, ADR-148) ya alteraron el corpus.

## Enlaces
- Hugging Face: https://huggingface.co/silly-kicks/xshot-occurrence-position-only-v1
- Artículo de referencia (arXiv:2512.00203): https://arxiv.org/abs/2512.00203
- Librería `silly-kicks` (documentación de variantes): no disponible como URL en la información proporcionada
- Snapshot con revisiones concretas: `snapshot_download("silly-kicks/xshot-occurrence-position-only-v1", revision="660e4435c2de18d4e94f498cfb939fe27599d98f")` (archivo 4.160.0–4.163.0) y `revision="7aa47a1b4e02d95b44f1fe2cd08adf1f014dc0e7"` (archivo 4.140.0)
