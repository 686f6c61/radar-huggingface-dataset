# silly-kicks/xshot-occurrence-position-only-v1

## Resumen

xShotOccurrence v1 (`sc_extended_position_only`) es un modelo de clasificación tabular desarrollado por silly-kicks que estima la probabilidad P(que el equipo en posesión intente un disparo en aproximadamente 1 segundo desde un frame de tracking). Su particularidad es que utiliza únicamente características posicionales: las 5 características derivadas de velocidad se eliminan (no se rellenan con NaN), de modo que el modelo puede puntuar frames que no contienen velocidad por jugador, como los freeze-frames de StatsBomb-360.

El modelo se distribuye exclusivamente en Hugging Face porque se entrenó con datos restringidos de nivel propietario de SkillCorner (115 partidos: 7 IDSSE y 108 SkillCorner, de ellos 98 propietarios) que no pueden redistribuirse en el paquete. Solo se publican los parámetros aprendidos, no datos crudos del proveedor. Se integra en la librería silly-kicks (>= 4.94.0, excluyendo la 4.159.0) mediante `from_variant("sc_extended_position_only")` y convive con la variante `position_only` incluida en el paquete.

Su relevancia actual radica en que habilita la predicción de propensión al disparo en escenarios de datos de tracking sin velocidades, con una mejora medida de Brier skill de 0,196 frente a 0,153 de la variante incluida (diferencia +0,043, IC 95 % +0,035 a +0,051) en 100 partidos de SkillCorner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador tabular sobre 26 características posicionales) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (clasificación por frame individual, ventana temporal de ~1 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | MIT |
| Formato de pesos | no disponible (carga mediante `XShotOccurrenceModel.load(folder)` de silly-kicks; sin formato declarado) |

## Arquitectura y entrenamiento

El modelo es una clasificación tabular de un único candidato entrenada con 26 características posicionales, con coordenadas relativas a portería obtenidas mediante el helper `_geometry` compartido. Se aplica un filtro de dominio: balón en juego y tercio de ataque. El corpus de entrenamiento comprende 711.265 filas con 19.765 positivos, una tasa positiva del 2,78 %, procedente del mismo corpus propietario que la variante `sc_extended`. Se produjo con una ejecución de un solo candidato y dos proveedores (IDSSE y SkillCorner); el `training_commit` figura en `metadata.json`.

La validación cruzada retenida de 5 pliegues (out-of-fold) arroja PR-AUC 0,3100 (± 0,0062) frente a una tasa base de 0,0278, Brier 0,0220 frente a 0,0270 de la tasa base y Brier skill +0,186. Los diez controles de aceptación (ADR-131, ADR-132) se superan. Respecto a la variante fiel con velocidades, la discriminación baja de PR-AUC 0,330 a 0,310, a cambio de poder ejecutarse en frames sin velocidad. Las versiones anteriores del archivo no son comparables en PR-AUC porque aprendieron de etiquetas distintas: la primera (`1ce63ef`, tasa positiva 18,9 %, PR-AUC 0,528) era defectuosa al contar cualquier acción como disparo (ADR-126); las de 4.138.0 y 4.140.0 usaban la etiqueta corregida (1,34 %, PR-AUC 0,115). En el archivo actual los disparos de los 7 partidos DFL usan el tiempo del tracking (ADR-147) y los frames y acciones provienen del puente (ADR-148).

## Capacidades

- Clasificación binaria tabular: estima P(disparo dentro de ~1 s) por frame de tracking.
- Funcionamiento con frames sin velocidad (position-only), apto para freeze-frames únicos.
- Filtro de dominio incorporado: balón en juego y tercio de ataque.
- Coordenadas relativas a portería mediante geometría compartida (`goal-relative-2`, suelo >= 4.74.0).
- Carga fail-closed: `load()` verifica el contrato de características y la huella de quiralidad (ADR-040).
- Control de versiones del repositorio: cada release lee el commit con el que fue probado (ADR-149); `from_hub(revision=...)` permite leer otro commit.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Selección de freeze-frames en StatsBomb-360: puntuar frames que carecen de velocidad por jugador y priorizar los instantes con mayor propensión de disparo para anotación manual o análisis posterior.
- Enriquecimiento de pipelines de datos de tracking sin velocidades: aplicar el modelo a datasets de proveedores que no publican velocidad por jugador y obtener una señal de propensión al disparo comparable.
- Análisis de posesión en el tercio de ataque: cuantificar la probabilidad de disparo en cada frame para estudiar la progresión de jugadas y la toma de decisiones en zonas de finalización.
- Evaluación de porteros y defensas sin datos de velocidad: generar métricas contextuales de propensión al disparo en conjuntos de freeze-frames donde los modelos con velocidad no pueden ejecutarse.
- Segmentación automática de eventos: usar la probabilidad como filtro previo para localizar frames candidatos a disparo antes de aplicar detectores más costosos sobre el vídeo o el tracking completo.
- Investigación y reproducibilidad: comparar la variante HF con la variante incluida `position_only` en partidos no vistos, replicando la evaluación de Brier skill sobre SkillCorner (100 partidos, diferencia +0,043).
- Integración en flujos de la librería silly-kicks: sustituir la variante incluida por `sc_extended_position_only` en entornos donde la descarga desde el Hub esté permitida y se busque mayor Brier skill.

## Benchmarks y rendimiento

| Metrica | Valor (CV 5 pliegues, out-of-fold) | Referencia |
|---|---|---|
| PR-AUC | 0,3100 (± 0,0062) | tasa positiva 0,0278 |
| Brier | 0,0220 | Brier de tasa base 0,0270 |
| Brier skill | +0,186 | 0 |

| Evaluacion exploratoria | Resultado |
|---|---|
| 100 partidos SkillCorner (vs `position_only` incluido 4.160.0) | Brier skill 0,196 frente a 0,153; diferencia +0,043 (IC 95 % +0,035 a +0,051) |
| 71 de esos partidos sin ninguno de los dos equipos visto en entrenamiento | diferencia +0,041 (IC 95 % +0,031 a +0,049) |
| Evaluacion previa en 98 partidos SkillCorner (un solo club, visto en entrenamiento) | +0,055 (IC 95 % +0,047 a +0,063) |
| 7 partidos DFL (puntuado con sus cinco ajustes retenidos, no con el archivo del repo) | 0,181 frente a 0,168; diferencia +0,013 (IC 95 % +0,002 a +0,026) |

Las estimaciones de CV no corresponden al ajuste publicado. Dos comprobaciones del script de la evaluacion previa fallaron y se corrigieron antes de leer la puntuacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los parametros totales no estan declarados).
- GPU recomendadas: no disponible; al ser una clasificacion tabular sobre 26 caracteristicas, la inferencia por fila es de coste reducido respecto a modelos neuronales grandes, aunque no hay mediciones publicadas.
- Compatibilidad con GPU de consumo: no disponible; por la naturaleza del modelo no se espera que sea un cuello de botella, pero no hay datos confirmados.
- Opciones de despliegue: carga mediante la librería silly-kicks (`pip install silly-kicks[xshot]`, >= 4.94.0, con suelo de geometria >= 4.74.0), `XShotOccurrenceModel.from_variant("sc_extended_position_only")`, `XShotOccurrenceModel.load(folder)` sobre un `snapshot_download` con `revision=`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Corpus | Disponibilidad | Brier skill en evaluacion SkillCorner | PR-AUC CV | Licencia |
|---|---|---|---|---|---|
| `sc_extended_position_only` (este repo) | 115 partidos (7 IDSSE + 108 SkillCorner, 98 propietarios) | solo Hugging Face, descarga requerida | 0,196 | 0,3100 (± 0,0062) | MIT |
| `position_only` (incluido en silly-kicks 4.160.0) | corpus publico | incluido en el paquete | 0,153 | no disponible en la informacion | no disponible en la informacion |
| `sc_extended` (con velocidades, mismo corpus propietario) | 115 partidos | no disponible en la informacion para este archivo | no aplica (necesita velocidades) | 0,330 | no disponible en la informacion |
| `default` (incluido, con velocidades) | corpus publico | incluido en el paquete | no disponible | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Las pruebas se limitan a datos de SkillCorner y DFL; no hay validacion en otros proveedores de tracking.
- La evaluacion de 100 partidos no permite determinar si la diferencia se debe al numero de partidos de entrenamiento o a su eleccion.
- El archivo actual leido por versiones de silly-kicks 4.158.0 o anteriores no esta probado: esas versiones leen el ultimo commit del repositorio sin garantia.
- La version 4.159.0 retiro el modelo porque su ajuste era peor que la tasa base en Sportec; debe evitarse esa version.
- El archivo de 4.140.0 se recupera solo con una revision concreta (`7aa47a1b4e02d95b44f1fe2cd08adf1f014dc0e7`) y no es comparable en PR-AUC con el actual por usar etiquetas distintas.
- La evaluacion en los 7 partidos DFL se hizo con los cinco ajustes retenidos y no con el archivo del repositorio, y la muestra es pequena.
- El modelo necesita frames con balón en juego y en el tercio de ataque; fuera de ese dominio no esta pensado para puntuar.
- Requiere silly-kicks >= 4.94.0 para reconocer la clave de variante; versiones anteriores no la cargan.
- Entrenado con datos propietarios de SkillCorner: no se redistribuyen datos crudos, solo parametros; el uso redistributivo del modelo esta cubierto por MIT, pero la dependencia del Hub es obligatoria para cargarlo.
- No hay datos declarados de sesgos, alucinacion ni limitaciones de idioma mas alla de la etiqueta `en` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/silly-kicks/xshot-occurrence-position-only-v1
- Articulo referenciado por el tag del modelo: arxiv:2512.00203
