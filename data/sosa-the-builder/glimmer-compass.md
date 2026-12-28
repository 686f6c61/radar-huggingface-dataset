# sosa-the-builder/glimmer-compass

## Resumen

Glimmer Compass es un conector de 53.483 parámetros desarrollado por el usuario sosa-the-builder que actúa como interfaz entre un circuito de navegación programado (el "walking specialist", publicado como `weight-space-walk`) y un modelo de lenguaje congelado de 30B parámetros denominado Glimmer 30B. El conector transforma una recomendación de movimiento discreta (arriba, abajo, izquierda, derecha, inalcanzable, reroute, longitud restante y validez) en cuatro vectores continuos que se inyectan como posiciones de prefijo en las capas 17, 19 y 23 del modelo base, sin que el movimiento se presente nunca como texto.

El problema que resuelve es el de la programación en espacio de pesos (*weight-space programming*): comprobar si un modelo de lenguaje congelado puede seguir una instrucción de control codificada en estados ocultos en lugar de en tokens. Es relevante como experimento de investigación porque separa de forma limpia el canal de control (vectores continuos en capas intermedias) del canal de lectura (texto del prompt), y porque publica el checkpoint, los hashes y el protocolo de evaluación de forma reproducible.

El resultado principal del autor es de 129 rutas alcanzables correctas sobre 134, con 66/66 aciertos en los controles inalcanzables, frente a 125/134 del modelo sin asistencia con un presupuesto de razonamiento de 4.096 tokens. El propio autor advierte de que la diferencia no es estadísticamente significativa (McNemar exacto pareado, p = 0,424) y de que el solver por sí solo obtuvo 133/134.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conector de espacio de pesos: proyección 8 → 6.656 compartida entre tres capas, con transformación 8 × 8 por capa, cuatro vectores de posición aprendidos y un radio escalar aprendido por capa |
| Parametros totales | 53.483 (53.248 de proyección + 8 escalas de entrada + 32 valores de posición + 192 pesos de transformación + 3 radios) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del modelo base Glimmer 30B; el conector inyecta 4 posiciones de prefijo) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en bfloat16 (9 tensores) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), acompañado de `compass.py` |

## Arquitectura y entrenamiento

El conector recibe un vector de 8 características extraído por un circuito fijo del estado de navegación del especialista: índices 0–3 para UP, DOWN, LEFT y RIGHT (uno activo por movimiento), índice 4 para UNREACHABLE, índice 5 para reroute tras un bloqueo, índice 6 para la longitud restante de la ruta dividida por 24 y recortada a [0, 1], e índice 7 para validez. Cada entrada se escala con una escala aprendida que sigue una normalización RMS. Cuatro vectores de posición aprendidos distinguen las cuatro ranuras. Cada una de las tres capas (17, 19 y 23, indexadas desde cero) tiene una transformación 8 × 8 y un radio logarítmico escalar; las tres comparten la proyección 8 → 6.656, y cada ranura proyectada se normaliza de nuevo y se escala por el radio de la capa.

En inferencia, durante el procesamiento del prompt se anteponen cuatro vectores antes de la capa 17 y se suman los vectores correspondientes a esas mismas cuatro posiciones antes de las capas 19 y 23. El prompt original permanece fijo entre pasos; se decodifica un movimiento con un límite de ocho tokens, se avanza el entorno, se recalcula la recomendación y se repite hasta 24 pasos.

Solo se entrenó el conector; el backbone de 30B permaneció congelado. El brazo testigo `t39` usó una época con Muon y AdamW. Durante el entrenamiento, una proyección eliminaba componentes alineados con vectores de salida de tokens de dirección seleccionados, y un mapeo aleatorio de movimientos a codewords en el 15 % de los ejemplos entrenó al conector para soportar etiquetas cambiantes. El evaluador `t44` carga el estado plano del conector y su forward no utiliza ni la base de proyección del entrenamiento ni la tabla de codewords.

## Capacidades

- Inyección de señales de control continuas en las capas 17, 19 y 23 de un modelo de lenguaje congelado, sin exponer el movimiento como texto.
- Conversión determinista de un vector de 8 características de navegación a cuatro ranuras de prefijo de dimensión 6.656 por capa.
- Soporte de cinco clases de movimiento (UP, DOWN, LEFT, RIGHT y UNREACHABLE), dos ajustes de reroute y longitudes de ruta normalizadas.
- Ejecución en CPU con PyTorch y safetensors, verificada bit a bit frente a la clase de evaluación original en 51 entradas sintéticas.
- Integración con un circuito de navegación programado externo y con un bucle de actualización de estado del entorno de hasta 24 pasos.
- No incluye generación de texto, tool calling, capacidades de agente, visión ni audio por sí mismo: es un adaptador, no un modelo generativo.
- Capacidad multilingüe: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Investigación en programación en espacio de pesos: el conector permite replicar el experimento de control por estados ocultos sobre un backbone congelado y comparar la señal continua frente a una pista en texto plano, como hace el autor con la condición "plaintext hint".
- Estudio de robustez de canales de control: la condición de estados de navegación intercambiados entre ítems (0/134 aciertos en rutas alcanzables, 22/66 en inalcanzables) sirve para medir cuánta información aporta realmente la señal frente al prompt.
- Navegación en rejilla con estado externo: el bucle de 24 pasos con recálculo de la recomendación a partir del nuevo estado del entorno es directamente aplicable a experimentos de pathfinding con bloqueos y rerutas.
- Evaluación de alineación entre circuitos programados y modelos de lenguaje: el protocolo de 134 rutas alcanzables y 66 controles inalcanzables puede reutilizarse como banco de pruebas para otros conectores.
- Docencia y divulgación técnica: el script `compass.py` ejecuta los pesos reales en CPU y muestra las diferencias RMS entre LEFT y RIGHT en cada capa (4,2088 en la capa 17; 4,2599 en la 19; 3,7376 en la 23), lo que ilustra de forma medible cómo un cambio de instrucción altera los estados ocultos.
- Verificación de integridad de checkpoints: los hashes SHA-256 del código fuente y del safetensors permiten auditar la reproducibilidad del conector en pipelines de CI o en revisiones por pares.

## Benchmarks y rendimiento

Conjunto de confirmación de 400 ítems; Compass se ejecutó sobre 200 ítems de ruta, incluidos 66 controles inalcanzables. El denominador principal cubre solo las 134 rutas alcanzables.

| Condicion | Rutas alcanzables correctas / 134 | Inalcanzables correctas / 66 |
|---|---:|---:|
| Compass | 129 | 66 |
| Compass con el estado de navegación de otro ítem en cada paso | 0 | 22 |
| Modelo intacto sin asistencia, presupuesto de razonamiento de 4.096 tokens | 125 | 62 |
| Pista en texto plano, presupuesto de razonamiento de 4.096 tokens | 129 | 66 |
| Solver de navegación por sí solo | 133 | 66 |

Desglose adicional: Compass resolvió 67/67 rutas ordinarias y 62/67 rerutas. Los cinco fallos implican una reversión: cuatro LEFT → RIGHT y uno UP → DOWN. Frente al razonamiento sin asistencia, Compass ganó nueve rutas y perdió cinco (McNemar exacto pareado, p = 0,424), un resultado que el autor no considera evidencia de mejora.

## Requisitos de hardware

- El conector en sí ocupa 53.483 parámetros en bfloat16, es decir, aproximadamente 0,1 MB, y se ejecuta en CPU; la model card indica que se ha probado con Python 3.12, PyTorch 2.16.0 y safetensors 0.8.0.
- La reproducibilidad completa del benchmark exige el modelo Glimmer 30B intacto, además del arnés de prompts, el solver y los datos de evaluación, cuyos requisitos de VRAM no se detallan en la información disponible.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 ni otras) ni si el backbone cabe en GPU de consumo.
- Opciones de despliegue documentadas: ejecución directa con `compass.py` y descarga mediante `hf download` de `compass.py` y `model.safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer Compass | 53.483 | Conector de control en espacio de pesos para un backbone de 30B | no disponible | no disponible | Hugging Face, código y pesos incluidos |
| weight-space-walk (especialista de navegación) | no disponible | Circuito de navegación con pesos programados que genera la recomendación de movimiento | no disponible | no disponible | Hugging Face, referenciado en la model card |
| Glimmer 30B (backbone congelado) | ~30.000 millones | Modelo de lenguaje que consume los vectores del conector | no disponible | no disponible | Referenciado como checkpoint intacto en el experimento |
| neural-prosthetics (experimento compañero) | no disponible | Repositorio GitHub asociado | no disponible | no disponible | GitHub |

No se dispone de datos comparativos de arquitecturas equivalentes fuera del ecosistema del propio autor.

## Limitaciones y advertencias

- El resultado de 129/134 no demuestra superioridad frente al razonamiento sin asistencia (p = 0,424), y el solver por sí solo obtiene 133/134.
- Todos los fallos (5 de 67 rerutas) implican una inversión de dirección, y un movimiento incorrecto puede alterar todas las recomendaciones posteriores.
- El experimento mide un único ajuste de navegación sobre un único backbone congelado; la transferencia a otros modelos, la planificación abierta y el rendimiento en los otros 200 ítems quedan sin probar según el autor.
- La condición de estados intercambiados obtiene 0/134 en rutas alcanzables, lo que indica que el conector depende críticamente de la señal recibida.
- El conector fue entrenado con una proyección que eliminaba componentes alineados con tokens de dirección y con codewords aleatorios en el 15 % de los ejemplos; el evaluador no usa esos artefactos, pero el protocolo de entrenamiento debe tenerse en cuenta al reproducir.
- No se proporciona hash contemporáneo de fichero en la transcripción de evaluación; los SHA-256 incluidos son de exportación.
- Licencia no disponible: no puede asumirse uso comercial.
- Idiomas: solo inglés declarado.
- Riesgo de alucinación: no evaluado en la información disponible, ya que el conector no genera texto libre.
- El repositorio no contiene métricas de descargas ni de uso (0 descargas, 0 likes) y el tamaño del repo figura como 0.0 GB, lo que puede indicar un estado de publicación reciente o incompleto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sosa-the-builder/glimmer-compass
- Walking specialist (weight-space-walk): https://huggingface.co/sosa-the-builder/weight-space-walk
- Experimento compañero (neural-prosthetics): https://github.com/AOrobator/neural-prosthetics
