# oahosoh/IWC-Qwen-27B-OW-V5-RP

## Resumen

IWC Qwen 27B OW-V5-RP es un repositorio de investigación publicado por el autor independiente Y.Y.N. Li (cuenta `oahosoh`) que documenta evidencia sobre computación en el espacio de pesos ("in-weight computing") y programación del espacio de pesos. El trabajo explora si un modelo puede emplear una relación semántica presentada en tiempo de inferencia para seleccionar y componer cómputo previamente congelado en el espacio de pesos, mediante enrutado lógico hacia estados de pesos congelados.

El proyecto se apoya en el cargador público fijado V3/V2, cuyo modelo base observado fue Qwen/Qwen3.8-27B (el commit exacto del modelo base no se certificó de forma independiente). No es un lanzamiento oficial de Qwen. Los resultados reportados cubren dos cohortes prospectivas fijas de 32 rutas cada una (16 familias de tareas y 32 mapas A/B distintos), con un 63/64 (98,44 %) de éxito conjunto estricto y 0 evaluaciones de gradiente.

Es relevante ahora porque propone una metodología reproducible (verificación en CPU sin tokens, con `cpu_reproduce.zip` y un notebook de Colab) para estudiar composición de operadores congelados y generalización composicional, un área poco cubierta por benchmarks convencionales. Conviene subrayar que el repositorio es evidencia y documentación, no un checkpoint listo para inferencia: no incluye pesos completos ni endpoints públicos de ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B, según el cargador fijado V3/V2; detalles de arquitectura interna no disponibles) |
| Parámetros totales | 27B (según el nombre del modelo base; no verificado de forma independiente) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | No se incluyen pesos completos; el repositorio contiene documentación y un paquete de verificación en CPU (`cpu_reproduce.zip`) |

## Arquitectura y entrenamiento

El mecanismo descrito combina un modelo base de 27B con un esquema de enrutado externo fijo. El modelo restaurado recibe hechos semánticos sintéticos y una consulta objetivo, y emite un código de relación como token top de vocabulario completo. Un host externo aplica un mapeo fijo (código 2 → dirección lógica 1; código 7 → dirección 4) e instala el estado de pesos congelado correspondiente. Después, una primera ejecución del operador congelado emite otro código nativo que selecciona un segundo estado de pesos, y una segunda ejecución produce el dígito final. Las rutas inválidas se detienen sin sustitución por oráculo.

La cadena acotada probada se formaliza como y = F_B(P_B, D(F_A(P_A, D(r(P))))), donde r(P) es el código de relación, D el mapeo del host y F_A, F_B las lecturas nativas de los operadores. Las llamadas A/B comparten el mismo conjunto de endpoints congelados (componente dependiente de dirección L7 compartido con el componente común L47). No hubo entrenamiento ni ajuste en línea: 0 evaluaciones de gradiente y 0 ajustes online en las 737 llamadas forward registradas. El experimento no aprendió una nueva base de representación, no demostró un circuito interno de relaciones y la regla de enrutado es un control externo fijo, no un selector autónomo inferido.

## Capacidades

- Selección nativa de relaciones semánticas en la cohorte R2-FIX1 (8 familias sobre 4 esquemas de relación) y en la cohorte R4 (8 familias nuevas sobre 8 esquemas nuevos con estructuras D3/D4 directas e inversas).
- Composición en dos etapas de operadores congelados mediante enrutado lógico hacia direcciones del espacio de pesos.
- Generalización composicional sobre relaciones sintéticas presentadas en tiempo de inferencia, incluidas variantes contrafactuales y expresiones en prosa y en listas de hechos.
- Ejecución con estados congelados restaurados de forma temporal, sin actualización de pesos.
- Verificación reproducible en CPU sin consumo de tokens mediante paquete y notebook públicos.
- Capacidades conversacionales, de código, matemáticas o visión: no disponibles en la documentación del repositorio, que no es un checkpoint de inferencia funcional.

## Casos de uso

- Validación experimental de composición de operadores congelados: el paquete `cpu_reproduce.zip` y el notebook `OW_V5_CPU_VERIFY.ipynb` permiten replicar en CPU las puntuaciones de comportamiento (esperado: 32/32 y 31/32, con 13 y 15 puertas respectivamente) para auditar los resultados antes de cualquier trabajo en GPU.
- Investigación en programación del espacio de pesos: los esquemas D3/D4 directos e inversos sirven como banco de pruebas acotado para estudiar enrutado lógico sobre direcciones de pesos sin reentrenamiento.
- Auditoría de integridad de endpoints: el archivo registra comprobaciones de identidad de endpoints (7/7 y 7/7) y comprobaciones de reinicio exacto (12/12 y 13/13), útil para protocolos de reproducibilidad en laboratorios.
- Diseño de experimentos de generalización composicional: la metodología de familias correlacionadas (4 rutas por familia, 16 familias, 32 mapas A/B) puede reutilizarse para preregistrar cohortes nuevas antes de ejecutar.
- Docencia y divulgación técnica: la especificación de la cadena y = F_B(P_B, D(F_A(P_A, D(r(P))))) y la separación entre control externo y cómputo del modelo ofrecen un caso concreto de estudio sobre qué se aprende y qué se instala.
- Establecimiento de líneas base condicionales: las comparaciones registradas (brazo base 0/64, brazo aleatorio 2/64, arranque fijo 64/128, arranque opuesto 0/64) sirven como referencia descriptiva para cohortes futuras.

## Benchmarks y rendimiento

| Métrica registrada | M5-R2-FIX1 | M5-R4 | Total descriptivo agrupado |
|---|---:|---:|---:|
| Éxito conjunto estricto (R, A, B correctos) | 32/32 | 31/32 | 63/64 (98,44 %) |
| Salida final compartida correcta | 32/32 | 31/32 | 63/64 |
| Contexto completo restaurado en tiempo de ejecución | 3/32 | 3/32 | 6/64 |
| Brazo con operador base | 0/32 | 0/32 | 0/64 |
| Brazo con operador aleatorio | 2/32 | 0/32 | 2/64 |
| Arranque fijo (dos arranques por ruta) | 32/64 | 32/64 | 64/128 |
| Arranque opuesto | 0/32 | 0/32 | 0/64 |
| Puertas de comportamiento prespecificadas | 13/13 | 15/15 | 28/28 |
| Comprobaciones de reinicio exacto archivadas | 12/12 | 13/13 | 25/25 |
| Comprobaciones de identidad de endpoints | 7/7 | 7/7 | 14 |
| Llamadas forward del modelo | 363 | 374 | 737 |
| Evaluaciones de gradiente / ajuste online | 0 / 0 | 0 / 0 | 0 / 0 |

Desglose R4 por esquema: D3-directo 8/8, D3-inverso 8/8, D4-directo 7/8 y D4-inverso 8/8; prosa 16/16 y hechos 15/16. El único fallo (M5R4-F05/facts/S1) se originó en la selección nativa de la relación y se conserva en la evidencia pública. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible (no se distribuyen pesos; el modelo base se describe como de 27B, sin datos de cuantización publicados).
- GPU recomendadas: no disponibles; el repositorio indica que la reproducción oficial disponible es en CPU y que una repetición pública en GPU con auditoría nativa queda como tarea de publicación separada.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles. No hay endpoints congelados públicos ni despliegue de inferencia en vivo; las llamadas del experimento usaron un cargador fijado V3/V2 de acceso restringido, con 737 llamadas forward registradas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | IWC Qwen 27B OW-V5-RP | Qwen3.8-27B (modelo base citado) | No disponible |
|---|---|---|---|
| Tipo de artefacto | Repositorio de evidencia y documentación | Checkpoint de modelo | No se identifica un segundo comparador en la información |
| Parámetros | 27B (base) | 27B (según nombre) | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | No disponible | No disponible en esta ficha | No disponible |
| Uso comercial | No disponible | No disponible | No disponible |

La comparación con el modelo base Qwen no es un benchmark del Qwen sin modificar: según el autor, la comparativa de contexto completo emplea el mismo entorno restaurado y un prompt explícito combinado, y no está igualada en cómputo. La ventaja registrada es descriptiva y condicional a la tarea.

## Limitaciones y advertencias

- No es un modelo desplegable: no incluye pesos completos, endpoints públicos ni despliegue de inferencia; el repositorio de 0,0 GB es solo documentación y material de verificación.
- La regla de enrutado (2 → dirección 1; 7 → dirección 4) es un control externo fijo, no un selector autónomo: no hay evidencia de enrutado endógeno ni de superioridad de razonamiento general frente a Qwen estándar.
- El modelo base exacto y su commit no se certificaron de forma independiente; el nombre observado fue Qwen/Qwen3.8-27B y no es un lanzamiento oficial de Qwen.
- Las cohortes preregistradas no estaban cegadas al propietario y, tras la publicación, dejan de ser conjuntos de retención frescos.
- Las 16 familias aportan 4 rutas correlacionadas cada una (dos formas por dos variantes contrafactuales), por lo que no equivalen a 64 observaciones independientes; las profundidades D3/D4 cuentan posiciones incluidas el paso final de código y no profundidad de razonamiento sin restricciones.
- La verificación en CPU no puede regenerar logits, bytes de endpoints ni comprobaciones de reinicio: no se incluyen logits completos ni registros privados brutos, solo resúmenes de procedencia.
- Riesgo de alucinación y sesgos: no evaluados en la documentación disponible.
- Licencia no especificada: hay que consultar a la fuente antes de cualquier uso comercial.
- No se reivindican certificación M5 completa, enrutado totalmente endógeno ni ausencia amplia de degradación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V5-RP
- Space de evidencia interactiva archivada: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v5-rp
- Predecesor V4: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP
- Modelo base citado: https://huggingface.co/Qwen/Qwen3.8-27B
