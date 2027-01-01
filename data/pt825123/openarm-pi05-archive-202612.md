# pt825123/openarm-pi05-archive-202612

## Resumen

`pt825123/openarm-pi05-archive-202612` es un archivo de 10 checkpoints derivados de `lerobot/pi05_base` (modelo visión-lenguaje-acción pi0.5) afinados para el brazo izquierdo de un robot OpenArm. El repositorio agrupa distintas iteraciones de entrenamiento (v12 a v17, más un control entrenado solo con simulación) con pesos, configuraciones y estadísticas de normalización, pero sin registros de entrenamiento ni medios. Cada subcarpeta es autocontenida y se carga con LeRobot 0.6.1.

El modelo recibe dos imágenes de cámara (cabeza y muñeca izquierda), un vector de estado de 8 valores (7 ángulos articulares en radianes más la apertura del cierre) y una instrucción en inglés, y devuelve 32 pasos de acción a 15 Hz, equivalentes a unos 2,1 segundos de trayectoria. Está entrenado sobre todo con datos de simulación y una pequeña porción de grabaciones reales de la misma tarea (poner objetos en una cesta), por lo que su generalización fuera de ese dominio es limitada.

Su interés práctico radica en que documenta de forma abierta y comparativa el proceso de afinado de un VLA robótico: qué checkpoints funcionan mejor para cada tarea, qué fallos aparecen y cómo cambian las métricas entre versiones. El tamaño del repositorio (93,5 GB) corresponde a los 10 checkpoints completos, no a un único modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (VLA) pi0.5: codificador visual SigLIP congelado + backbone de lenguaje y cabeza de acciones sobre LeRobot |
| Parametros totales | 3,7 mil millones entrenables; el codificador visual SigLIP queda congelado (total exacto del conjunto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | zh, en (instrucciones de tarea en inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (repositorio LeRobot, 93,5 GB) |

## Arquitectura y entrenamiento

El modelo deriva de `lerobot/pi05_base`, un VLA de 3,7 mil millones de parámetros entrenables con el codificador visual SigLIP congelado. El flujo de inferencia combina dos cámaras (cabeza a 672×376 recortada y redimensionada a 224×160; muñeca izquierda a 640×480 redimensionada a 224×168) con un estado de 8 dimensiones y una instrucción textual en inglés, y emite bloques de 32 acciones a 15 Hz. El tokenizador proviene de `google/paligemma-3b-pt-224`, cuya licencia debe aceptarse por separado.

Cada versión se afinó con la misma configuración base (lote de 32, visión congelada, 3,7 mil millones de parámetros actualizados) y una tasa de aprendizaje que decae de 2,5e-5 a 2,5e-6 en v12, v16 y v17, y desde 1,2e-5 en v13 y v14. Las mezclas de datos varían: v17 combina un 15 % de datos reales de colocación en cesta, un 22 % de tazas, un 14 % de mesas altas o irregulares, un 18 % de mesas elevadas, un 18 % de simulación antigua, un 8 % de correcciones de apilado y un 5 % de bloques; v16 reparte 15 % real, 14 % tazas, 28 % mesas elevadas, 28 % simulación antigua, 8 % correcciones y 7 % bloques. Las 410 grabaciones reales son todas de colocación en cesta; tazas, apilado y bloques solo se vieron en simulación. La simulación está publicada en `pt825123/pi05-openarm-sim-train`; los datos reales no.

## Capacidades

- Generación de trayectorias de acción para el brazo izquierdo: 32 pasos a 15 Hz, 8 dimensiones por paso (7 articulaciones más cierre).
- Condicionamiento multimodal: dos cámaras (cabeza y muñeca) más estado propioceptivo.
- Seguimiento de instrucciones en inglés de una frase, del tipo "pick up the red cube and place it in the white basket".
- Control de tareas de manipulación: colocar cubos en una cesta, apilar cubos y bloques, manipular tazas.
- Adaptación al entorno condicionada por imagen: el modelo responde a variaciones de altura de mesa y de iluminación dentro del rango visto en entrenamiento.
- Acepta cámara de muñeca en negro si falta la señal, aunque el rendimiento de agarre empeora.
- No dispone de tool calling, modo de razonamiento explícito, visión general ni generación de texto libre fuera de la política.

## Casos de uso

- Colocación de cubos en cesta en banco de laboratorio: usar `v16_step045000`, el checkpoint con más pruebas reales (170 intentos, 150 agarres correctos, 88 %) y el recomendado por el autor para esta tarea.
- Recogida de tazas en tareas de servicio doméstico simulado: `v17_step015000` o `v17_step012500`, aunque el autor advierte que la tarea de tazas sigue siendo poco fiable (12/23 en tazas dispersas, 3/14 en torres de más de dos niveles).
- Base para nuevo afinado: `v17_step015000` como punto de partida por ser el más reciente, con 15 000 pasos adicionales sobre `v16_step045000`.
- Línea base de comparación simulación-frente-a-real: `sim_only_step045000`, entrenado sin ninguna imagen real, sirve para cuantificar cuánto aporta el 15 % de datos reales.
- Investigación en evaluación de políticas VLA: el archivo permite reproducir la curva de rendimiento entre v12 y v17 y analizar regresiones concretas (por ejemplo, el estancamiento cuando la cesta ya contiene tres objetos del mismo color).
- Integración en pipelines de LeRobot 0.6.1 para pruebas de agarre controladas: los preprocesadores y posprocesadores incluidos convierten las salidas en ángulos absolutos listos para el controlador.
- Validación de robustez ante cambios de altura: los checkpoints v16 incorporan un 28 % de datos de mesa elevada, lo que permite medir el efecto de esa mezcla en escenarios con soportes de distinta altura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta evaluaciones propias en simulación (Isaac Sim, 188 escenas fijas, escala 0-100, margen de error de 9 puntos) y pruebas en robot real:

| Modelo | Simulación (188 escenas) | Pruebas reales |
|---|---|---|
| `v17_step015000` | No evaluado | No probado |
| `v17_step012500` | No evaluado | Cubos 4/4; tazas 12/23; torres 3/14 |
| `v16_step045000` | 67 | Agarre 150/170 (88 %); apilado cubos 3/12, bloques 10/16; tazas 0/5 |
| `v16_step037500` | 70 | No probado |
| `sim_only_step045000` | 69 | Agarre 59/100, colocación 43/51 (31/12); agarre 24/35, colocación 16/24; apilado 2/5; tazas 0/3 |
| `v14_step020000` | No evaluado | 34/39 objetos; agarre 17/22 en mesa, 15/29 en un nivel, 10/37 en dos niveles; apilado 3/13 |
| `v14_step015000` | 58 | Agarre 32/46 en mesa, 4/27 en un nivel, 1/5 en dos niveles; apilado 3/9, bloques 15/21 |
| `v13_step010000` | 98/120 (conjunto antiguo) | Sin datos utilizables (latencia de red) |
| `v12_merged_25k_30k` | 95/120 (conjunto antiguo) | Cubo azul 5/11; otros colores 10/11 |
| `v12_step030000` | 94/120 (conjunto antiguo) | No probado |

Las cifras de simulación y reales no son directamente comparables entre fechas, porque las condiciones de montaje e iluminación cambiaron.

## Requisitos de hardware

- Memoria: el repositorio pesa 93,5 GB por los 10 checkpoints; cada checkpoint individual ronda los 7-9 GB en safetensors, pero el dato exacto por carpeta no está disponible.
- VRAM estimada: no disponible en la información proporcionada; con 3,7 mil millones de parámetros entrenables, la inferencia requiere al menos el peso del modelo más las activaciones del codificador visual.
- GPU recomendadas: no especificadas; el ejemplo del autor ejecuta la política en CUDA (`.to("cuda")`), sin indicar modelo de GPU.
- GPU de consumo: no confirmado; por tamaño, un modelo de ~4 mil millones de parámetros cabe en tarjetas de 24 GB como la RTX 4090 en precisión de entrenamiento, aunque el dato no está verificado por el autor.
- Despliegue: el único stack soportado documentado es LeRobot 0.6.1 con `PI05Policy`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El posprocesado se ejecuta en CPU (`device_processor: cpu`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pt825123/openarm-pi05-archive-202612` | 3,7 mil millones entrenables (SigLIP congelado) | No disponible | Simulación 58-70 y 94-98/120; real hasta 88 % de agarre | gemma | Público en Hugging Face, 0 descargas |
| `lerobot/pi05_base` | No disponible | No disponible | No disponible | No disponible en esta ficha | Público en Hugging Face |
| `google/paligemma-3b-pt-224` (solo tokenizador) | No disponible | No disponible | No aplica (no es política robótica) | No disponible en esta ficha | Público en Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Tazas poco fiables: la mano suele detenerse a unos 2 cm del objeto y agarrar solo con las puntas, lo que provoca caídas; si la mano tapa la torre, el modelo coloca en la posición fija vista en entrenamiento.
- Estancamiento con objetos repetidos: si la cesta ya contiene tres o más objetos del mismo color, el modelo suele creer que ha terminado. Afecta a v16, v17 y `sim_only_step045000`.
- Apilado impreciso: el error medio de liberación es de 1,4 cm en simulación (v16, paso 45 000), y por encima de 2 cm la pieza cae.
- Sin capacidad de desapilar: quitar un cubo de la cima de una torre falla en v14 y v16 porque esos movimientos no están en los datos.
- Dominio cerrado: solo se entrenó con cubos, botellas, pelotas, tazas y bloques de espuma; otros objetos domésticos no están cubiertos y el brazo derecho no se ha entrenado.
- Requisito de tokenizador externo: hace falta aceptar la licencia de `google/paligemma-3b-pt-224` para usar el tokenizador.
- Licencia `gemma`: conviene revisar los términos de uso comercial de la licencia Gemma antes de desplegar el modelo en producto.
- Riesgo de alucinación de acciones: aunque no es un modelo de texto, puede generar trayectorias coherentes en apariencia pero inválidas fuera de su distribución; el autor recomienda no comparar cifras entre fechas distintas.
- Sin registros de entrenamiento ni medios: el archivo no permite auditar el proceso completo, solo el estado de los pesos y ciertas estadísticas de normalización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pt825123/openarm-pi05-archive-202612
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de simulación de entrenamiento: https://huggingface.co/datasets/pt825123/pi05-openarm-sim-train
- Tokenizador: https://huggingface.co/google/paligemma-3b-pt-224
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
