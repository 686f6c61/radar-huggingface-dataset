# rumezhak/microduck-tug-cup8-own-league

## Resumen

`rumezhak/microduck-tug-cup8-own-league` es una política de aprendizaje por refuerzo entrenada para la prueba de "Tug of War" de la Microduck Arena de Pollen Robotics, una competición semanal en simulador sobre el robot MicroDuck. El autor la entrenó desde cero partiendo de la política de referencia de la propia Arena (`t20-500`), sin incorporar pesos de otros participantes, y la exporta como red neuronal en formato ONNX para ejecutarse con la librería `microduck`.

El modelo resuelve un problema muy acotado: controlar los servos de un MicroDuck simulado para ganar el pulso de la cuerda, cobrando recompensa por el terreno que ganan el marcador y los troncos y por el foso. Se entrenó con PPO durante unas 7 horas en un MacBook, con 162 millones de pasos de control, combatiendo contra entradas públicas de copas anteriores y versiones antiguas de sí mismo.

Su relevancia es de nicho pero instructiva: es un ejemplo reproducible de cómo la Arena permite entrenar políticas competitivas en hardware de consumo, con una evaluación pública abierta (125,9 cm en sus cinco rondas de rating) y un historial de enfrentamientos medido con el código oficial. No es un modelo de lenguaje ni de propósito general: es un controlador de robótica simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política con red de valor (PPO), exportada a ONNX; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (política de control; no hay ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponibles (modelo de control robótico, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según los tags del repositorio) |

## Arquitectura y entrenamiento

Se trata de una política de aprendizaje por refuerzo entrenada con PPO, acompañada de una red de valor que observa el estado de ambos patos (el propio y el rival) durante el combate. El entrenamiento se ejecutó en una copia paralela del combate de la Arena, replicando el mismo circuito, la cuerda, los servos y el ruido de arranque del simulador oficial. Se realizaron unos 162 millones de pasos de control en aproximadamente 7 horas sobre un MacBook.

La política jugó combates completos desde el inicio, incluyendo la fase de asentamiento, contra entradas públicas de copas anteriores y versiones más antiguas de sí misma. La función de recompensa premia el terreno ganado por el marcador y los troncos, así como el foso; romper la cuerda o provocar un reinicio del simulador cuenta como derrota, lo que explica que las roturas sean raras. El archivo entregado es la red sin modificaciones: juega sus propias cinco rondas de rating sin episodios pregrabados ni reproducción de combates.

## Capacidades

- Generación de acciones de control para los servos de un MicroDuck simulado en la prueba de Tug of War.
- Toma de decisiones en tiempo de ejecución dentro del bucle de simulación de la Arena, a partir de observaciones del estado de ambos patos.
- Comportamiento competitivo multi-agente: la red de valor modela explícitamente al oponente.
- Gestión implícita de riesgos: evita romper la cuerda porque la rotura se penaliza como derrota.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de razonamiento ni capacidades de visión o audio más allá de las observaciones que proporcione el simulador.

## Casos de uso

- Competición en la Microduck Arena: presentar la política a la copa semanal de Tug of War, donde se evalúa automáticamente contra otras entradas con las reglas oficiales.
- Referencia de entrenamiento reproducible: usar el flujo descrito (PPO sobre el combate de la Arena, partiendo de `t20-500`, 162 millones de pasos) como plantilla para entrenar políticas propias en hardware de consumo.
- Banco de pruebas de oponentes: enfrentar esta política a nuevas entradas para medir su rendimiento antes de presentarlas a una copa, con 20 combates por oponente y lados intercambiados.
- Investigación en aprendizaje competitivo: estudiar el efecto de la recompensa por rotura de cuerda y el entrenamiento con historial de oponentes sobre el comportamiento emergente.
- Docencia y divulgación en robótica: ilustrar un ciclo completo de entrenamiento por refuerzo (entorno, recompensa, PPO, exportación a ONNX) con un caso acotado y verificable.
- Evaluación de robustez frente a estilos nuevos: servir como política de referencia frente a la que medir la generalización de controladores entrenados con otras estrategias.
- Integración en pipelines de simulación: cargar el ONNX con la librería `microduck` para ejecutar combates masivos y generar datos de evaluación.

## Benchmarks y rendimiento

Rating propio en las cinco rondas públicas de la Arena, ejecutadas con el código oficial en x86: **125,9 cm**.

Resultados en combates medidos con el código oficial (reglas de copa, semillas nuevas, lados intercambiados, 20 combates por oponente; ganados–perdidos–nadie):

| Oponente | Resultado |
|---|---|
| DenRakEiw / songkran-duck-tug13 | 18–0–2 |
| HlibPlakhtii / quicksilver-tug-rating-nov18-v2 | 20–0–0 |
| lphatnguyen / tug-of-war-v2 | 20–0–0 |
| nootxlm / tug-entry-3 | 19–0–1 |
| greecree / tug-of-war-tug-super-v11 | 18–2–0 |
| suraj-phanindra / tug-hc10-aifund | 18–0–2 |
| GinDuck / Tug Norris (Arena en iPhone: app QuackPack) | 15–0–5 |
| azukiq / titan-v3 | 18–0–2 |
| jrubiosainz / tug-cup5-g20p2-6d2f13e2 | 17–0–3 |
| SSH111111 / tug-p12 | 17–1–2 |
| Unique007 / tug-dat-v4 | 18–0–2 |
| littlebeanhp / tug-tab-v1 | 20–0–0 |
| betsyxw / tug-a3 | 20–0–0 |
| ctcheung / osmium-beta | 20–0–0 |
| a1rb4Ck / tug | 19–0–1 |
| djduecaster / dfreq-tug-specialist | 20–0–0 |

Resumen: 340 victorias, 3 derrotas y 21 combates sin ganador sobre 364 enfrentamientos. El autor indica que la política se entrenó para ganar combates de copa, no para maximizar la cifra de rating.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y es una red pequeña de control, pero el autor no publica el tamaño de los pesos.
- GPU recomendadas: no disponible. El entrenamiento se realizó en un MacBook, lo que sugiere que la inferencia es viable en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio y el uso de ONNX como formato de ejecución; el autor no aporta mediciones.
- Opciones de despliegue: ejecución con la librería `microduck` dentro del código de combate de la Microduck Arena; el formato ONNX permite además ejecución con runtimes estándar de ONNX.
- Latencia y throughput estimados: no disponibles. El autor solo reporta el tiempo de entrenamiento (unas 7 horas para 162 millones de pasos de control).

## Comparativa con modelos similares

| Modelo | Tipo | Rating / resultado | Licencia | Disponibilidad |
|---|---|---|---|---|
| rumezhak/microduck-tug-cup8-own-league | Política PPO para Tug of War (ONNX) | 125,9 cm; 340–3–21 contra 16 oponentes | no disponible | Pública en Hugging Face |
| DenRakEiw / songkran-duck-tug13 | Entrada pública de Tug of War | 0–18–2 frente a esta política | no disponible | Pública en Hugging Face |
| lphatnguyen / tug-of-war-v2 | Entrada pública de Tug of War | 0–20–0 frente a esta política | no disponible | Pública en Hugging Face |
| greecree / tug-of-war-tug-super-v11 | Entrada pública de Tug of War | 2–18–0 frente a esta política | no disponible | Pública en Hugging Face |

El resto de entradas comparadas (nootxlm, suraj-phanindra, azukiq, jrubiosainz, SSH111111, Unique007, littlebeanhp, betsyxw, ctcheung, a1rb4Ck, djduecaster y GinDuck) pertenecen a la misma categoría y fueron derrotadas por esta política con los marcadores recogidos en la tabla de benchmarks. No se dispone de datos de arquitectura, parámetros ni licencia de ninguna de ellas.

## Limitaciones y advertencias

- Ajustada al simulador de la Arena y a los estilos de pato vistos en copas anteriores: un estilo nuevo puede sorprenderla.
- No debe cargarse en un MicroDuck físico; está pensada exclusivamente para simulación.
- La licencia no está declarada en el repositorio, lo que impide asumir permisos de uso comercial o de redistribución.
- No se documentan la arquitectura interna, el número de parámetros ni los detalles de las observaciones, lo que dificulta la reproducibilidad exacta.
- El rendimiento reportado es autoinformado por el autor con el código de la Arena; no hay una evaluación independiente publicada.
- El modelo no tiene capacidades de lenguaje, visión, tool calling ni agentes: cualquier uso fuera del control del Tug of War no está soportado.
- El autor advierte de que el desarrollo contó con asistencia de IA para construir, entrenar y medir la entrada, lo que conviene tener en cuenta al auditar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-tug-cup8-own-league
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
