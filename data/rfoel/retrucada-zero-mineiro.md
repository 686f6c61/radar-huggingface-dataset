# rfoel/retrucada-zero-mineiro

## Resumen

`retrucada-zero-mineiro` es una red neuronal de política y valor de muy pequeño tamaño (48.651 parámetros) que juega a truco mineiro 1×1, la modalidad estándar del juego Retrucada. La desarrolla el autor rfoel y se entrenó desde cero mediante autoaprendizaje con PPO, sin partidas humanas ni destilación de otros modelos: el agente solo conoce las reglas a través de las acciones legales que le permite el motor del juego.

El modelo es un MLP de tres capas (239 entradas → 128 → 128 con ReLU) con dos cabezas: una de política sobre 10 acciones discretas y otra de valor escalar con activación tanh. Esta versión continúa la anterior con 200 iteraciones adicionales (76.800 partidas) en las que el 50% de los enfrentamientos se juega contra robots con hábitos aleatorios (farol, cantar siempre, retirarse fácil, no subir, jugar boca abajo).

Su interés es más metodológico que de rendimiento bruto: demuestra que un agente de juego de cartas con información imperfecta puede entrenarse íntegramente en TypeScript sin librerías de ML, en una sola CPU y en 18 minutos, alcanzando tasas de victoria del 60-62% frente a los robots del juego.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP (239 → 128 → 128, ReLU) con cabeza de política (10 logits) y cabeza de valor (1 salida, tanh) |
| Parámetros totales | 48.651 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observación es un vector fijo de 239 características) |
| Tipos de cuantización | no disponible (pesos en float32) |
| Idiomas soportados | portugués (pt), inglés (en) — solo para documentación y etiquetas; el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, layout PyTorch `nn.Linear`, `weight` es `[out, in]`) |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa pequeño: 239 entradas que codifican la observación desde el punto de vista de un único jugador (cartas propias, carta volteada, cartas jugadas boca arriba, marcador y estado de apuestas), dos capas ocultas de 128 unidades con ReLU, y dos cabezas lineales: política de 10 acciones y valor con tanh. Nunca ve la mano del oponente. El layout exacto del vector de entrada está documentado en `config.json` (campo `feature_blocks`) y el codificador de referencia es `encode.js`, autocontenido y sin dependencias.

El entrenamiento es PPO puro con recompensa binaria (+1 por ganar la partida, -1 por perder). Cada iteración juega 384 partidas: 20% contra sí mismo, 15% contra versiones pasadas, 15% contra los robots del juego (easy, medium y hard a partes iguales) y 50% contra robots con hábitos aleatorios. Después se aplica una actualización PPO (4 épocas, minibatches de 512, Adam, learning rate 0,0003 con decaimiento lineal hasta 0,0001). Se usó un crítico privilegiado durante el entrenamiento (una segunda red que ve también la mano del oponente para reducir el ruido de las ventajas), que no forma parte del modelo final. Todo el pipeline (red, gradientes, PPO) está escrito en TypeScript sin librerías de ML y se entrenó en una sola CPU en 18 minutos. Versión de reglas 14, versión de características 1.

## Capacidades

- Juego de truco mineiro 1×1 con 10 acciones discretas: `play0`, `play1`, `play2`, `hide0`, `hide1`, `hide2`, `raise`, `accept`, `fold`, `playHand`.
- Selección de acción con máscara de acciones legales aplicada antes del softmax.
- Estimación de valor de estado (cabeza de valor con tanh) utilizable para búsqueda o evaluación.
- Estrategia emergente de farol y gestión de apuestas aprendida por autoaprendizaje, sin supervisión humana.
- No procesa texto, imágenes ni audio; no tiene capacidades de lenguaje, razonamiento simbólico general ni tool calling.
- No soporta agentes multi-paso fuera del bucle de decisión del propio juego.

## Casos de uso

- **Agente de juego en Retrucada**: integración directa como oponente o bot en el juego mediante `encode.js` y la carga de `model.safetensors`; el modelo consume la observación del motor y devuelve una acción legal en microsegundos.
- **Generación de datos de autoaprendizaje**: el agente puede usarse como generador de partidas para entrenar modelos mayores o para crear un dataset de decisiones con valor estimado.
- **Evaluación de bots heurísticos**: sirve como referencia cuantitativa (tasas de victoria del 60-62% frente a easy, medium y hard) para medir la calidad de nuevos robots del juego.
- **Investigación en RL con información imperfecta**: caso de estudio reproducible de PPO con crítico privilegiado en un dominio de cartas, con código de entrenamiento en TypeScript y tiempos de entrenamiento de minutos en CPU.
- **Prototipado de agentes ligeros en el navegador**: al ser un MLP de 48.651 parámetros en float32, puede ejecutarse en JavaScript/WebAssembly sin GPU, adecuado para demos web del juego.
- **Estudio de explotabilidad**: el propio autor documenta que una red entrenada solo contra este modelo congelado le gana el 55,3% de las partidas, lo que lo convierte en un banco de pruebas para métodos de adaptación y explotación de políticas.

## Benchmarks y rendimiento

Resultados publicados por el autor: 2.000 partidas a 12 puntos contra cada oponente, alternando asientos, acciones muestreadas de la política y semillas no usadas en entrenamiento.

| Oponente | Tasa de victoria | Intervalo de confianza al 95% |
|---|---|---|
| easy | 60,2% | 58,0% – 62,3% |
| medium | 61,8% | 59,6% – 63,9% |
| hard | 60,8% | 58,6% – 62,9% |
| versión anterior | 53,6% | 51,4% – 55,8% |

El autor señala que las partidas de mineiro son cortas (unas 6 manos frente a 10 en paulista), por lo que todos los resultados quedan más cerca del 50%; los propios robots del juego también están más igualados en esta modalidad (hard gana a medium aproximadamente el 61% de las veces, frente al 66% en paulista).

## Requisitos de hardware

- VRAM estimada: menos de 1 MB para los pesos en float32 (48.651 parámetros); no requiere GPU.
- GPU recomendadas: ninguna; el modelo está diseñado para ejecutarse en CPU, incluso en un navegador.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (CPU, móvil, WebAssembly).
- Opciones de despliegue: carga directa con `safetensors` y PyTorch (fragmento de código incluido en la model card), o ejecución en JavaScript/TypeScript mediante `encode.js` y una implementación propia de las capas lineales.
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento completo (red, gradientes y PPO) se realizó en una sola CPU en 18 minutos, lo que da una idea del coste computacional mínimo por iteración.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de truco en la información disponible. Como referencia interna, el autor compara contra los robots del propio juego (easy, medium y hard) y contra la versión anterior del modelo, con los resultados de la tabla de benchmarks. No hay datos de otros agentes de truco open source comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre el juego estándar (mineiro): no incluye los rasgos de los oponentes de campaña, amuletos ni barajas modificadas.
- Un cambio de reglas (versión de reglas del juego) puede hacer que el modelo juegue mal; requiere reentrenamiento.
- El rendimiento se ha medido únicamente contra los robots del juego, no contra personas.
- Es explotable: una red entrenada solo contra este modelo congelado gana el 55,3% de las partidas, y un oponente que se adapte a él encontrará debilidades.
- No es un modelo de lenguaje: no procesa texto ni tiene capacidades generales; las etiquetas de idioma (pt, en) se refieren a la documentación.
- El crítico privilegiado usado en entrenamiento no forma parte del modelo y no está disponible para inferencia.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/rfoel/retrucada-zero-mineiro
- Juego Retrucada: https://retrucada.com
