# thelamapi/Next-Drive

## Resumen

Next Drive es un pequeño conductor aprendido para un cruce de ciudad simulado, desarrollado por el usuario thelamapi y publicado bajo licencia Apache 2.0. No es un modelo de lenguaje ni un sistema de conducción autónoma real: es una política de control que, cada 0,1 segundos, elige una de seis acciones longitudinales (frenar fuerte, frenar, soltar acelerador, mantener velocidad, acelerar, acelerar fuerte) para seguir una ruta recta, a la izquierda o a la derecha a través de un semáforo, un paso de peatones, un coche líder que frena de repente, tráfico en sentido contrario y transversal, y coches aparcados que ocultan a un peatón.

El modelo es una red MLP de 21 entradas, dos capas ocultas de 64 neuronas y 6 salidas, entrenada mediante clonación de comportamiento sobre 300 conducciones de un experto (59.750 estados) y tres rondas de DAgger. Se distribuye como pesos en `policy.safetensors` (PyTorch) y en `model.json` (NumPy y navegador), con un port en JavaScript que permite ejecutar la inferencia directamente en el navegador.

Su relevancia es educativa y de investigación: sirve como banco de pruebas reproducible para estudiar imitación, DAgger, comprobaciones de seguridad y evaluación de políticas en simulación. El propio autor advierte explícitamente que no está conectado a ningún vehículo real y que sus resultados no dicen nada sobre seguridad en carretera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) 21→64→64→6 sobre características hechas a mano |
| Parametros totales | no disponible (red pequeña; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación por paso de 0,1 s con características del entorno |
| Tipos de cuantizacion | no disponible (pesos en safetensors y JSON; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `policy.safetensors` (PyTorch) y `model.json` (NumPy y navegador) |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa de tres capas (21 entradas, 64 y 64 neuronas ocultas, 6 salidas) que opera sobre características diseñadas manualmente: velocidad, estado del semáforo, distancia a la línea de parada, hueco con el coche líder, tiempo hasta la colisión bajo tres aceleraciones, distancias a peatones visibles y a oclusiones, y la ruta planificada. Cada 0,1 s produce una de seis acciones longitudinales discretas. No hay visión por imagen ni percepción aprendida: la percepción es simbólica y proviene del simulador.

El entrenamiento combina clonación de comportamiento sobre 300 conducciones de un experto (59.750 estados) con tres rondas de DAgger; la iteración 2 se seleccionó sobre semillas de validación. El experto evalúa secuencias de acciones en dos fases (1 s + 2 s) a resolución de 0,25 s con predicciones de velocidad constante, el calendario de semáforos conocido, un hueco de seguimiento de 2 m + 1,2 s y un límite de velocidad que permite detenerse antes de huecos ocluidos. Sobre la política aprendida se aplica una comprobación de seguridad: solo se conserva una acción si frenar a −6 m/s² tras 0,5 s evita toda colisión prevista y toda entrada en rojo; en caso contrario se elige la deceleración segura más fuerte. El simulador usa carreteras de un carril, señales norte-sur y este-oeste con amarillo y todo-rojo, tráfico tipo IDM, peatones y oclusión por línea de visión de coches aparcados; el coche ego percibe siempre los coches y los peatones solo cuando son visibles a menos de 60 m.

## Capacidades

- Control longitudinal discreto en simulación: seis acciones (frenar fuerte, frenar, soltar, mantener, acelerar, acelerar fuerte) cada 0,1 s.
- Seguimiento de rutas fijas: recta, giro a la izquierda y giro a la derecha.
- Gestión de semáforos con amarillo y todo-rojo, línea de parada y cumplimiento de la luz roja.
- Interacción con un coche líder que frena de repente, con tráfico en sentido contrario y transversal, y con peatones en paso de peatones.
- Razonamiento sobre oclusión: percibe peatones solo cuando son visibles a menos de 60 m y debe anticipar huecos ocultos por coches aparcados.
- Comprobación de seguridad integrada que filtra acciones inseguras antes de ejecutarlas.
- Inferencia en navegador mediante un port línea a línea en JavaScript (paridad verificada con Node: 8 conducciones completas, 0 discrepancias).
- No dispone de tool calling, agentes, capacidades multilingües, visión por imagen ni modo de razonamiento extendido.

## Casos de uso

- Docencia de imitación y DAgger: el repositorio permite reproducir el pipeline completo (experto, clonación, tres rondas de DAgger, selección de iteración) con semillas fijas, lo que lo hace adecuado para prácticas de aprendizaje por imitación.
- Investigación en comprobaciones de seguridad: la capa de seguridad (frenar a −6 m/s² tras 0,5 s) es un ejemplo concreto y medible de filtro de seguridad sobre una política aprendida, útil para estudiar el compromiso entre seguridad y tasa de éxito.
- Evaluación reproducible de políticas: los 450 escenarios de test por conductor con semillas ≥ 10000 y densidad 3 no vista en entrenamiento permiten comparar políticas de forma controlada.
- Desarrollo de simuladores y ports: el port a JavaScript con paridad verificada sirve como referencia para llevar políticas de control a entornos web o embebidos.
- Análisis de fallos: las 138 fallas de los conductores aprendidos están listadas en `evaluation.json` y se pueden reproducir en el Space, lo que facilita el análisis cualitativo de errores.
- Comparación de baselines: el conductor basado en reglas (IDM más reglas de línea de parada, peatón visible y ceda el paso) ofrece una referencia clara frente a la política aprendida y el experto.
- Demostración interactiva: el Space permite elegir escena, densidad y conductor, generar la conducción en el navegador y reproducirla con sus eventos críticos, útil para comunicación científica y divulgación.

## Benchmarks y rendimiento

Resultados en escenas de test no vistas (450 por conductor; semillas ≥ 10000; densidad 3 nunca vista en entrenamiento):

| Conductor | Colisiones | Violaciones de rojo | Objetivo alcanzado | Frenadas fuertes / conducción | Tiempo al objetivo (s) | Decisión ms (media / p95) |
|---|---:|---:|---:|---:|---:|---:|
| Aprendido + comprobación de seguridad | 4,4% | 0,4% | 89,1% | 1,67 | 21,0 | 0,34 / 0,47 |
| Aprendido | 4,4% | 10,0% | 89,8% | 0,95 | 19,3 | 0,28 / 0,40 |
| Basado en reglas | 27,1% | 0,0% | 71,1% | 0,95 | 23,3 | 0,02 / 0,07 |
| Experto (profesor) | 2,7% | 1,3% | 93,6% | 1,01 | 19,2 | 1,61 / 2,38 |

Tasa de colisión y objetivo alcanzado por tipo de escena:

| Escena | Aprendido + seguridad | Aprendido | Basado en reglas | Experto |
|---|---:|---:|---:|---:|
| light | 4% / 96% | 2% / 98% | 1% / 99% | 1% / 99% |
| crosswalk | 7% / 93% | 1% / 99% | 9% / 86% | 0% / 100% |
| lead_brake | 8% / 92% | 1% / 99% | 3% / 97% | 2% / 98% |
| occlusion | 2% / 79% | 10% / 73% | 68% / 32% | 7% / 82% |
| mixed | 1% / 86% | 8% / 80% | 54% / 42% | 3% / 89% |

Tasa de colisión por densidad de tráfico:

| Densidad | Aprendido + seguridad | Aprendido | Basado en reglas | Experto |
|---|---:|---:|---:|---:|
| 1 | 1% | 2% | 23% | 0% |
| 2 | 5% | 3% | 23% | 3% |
| 3 (no vista) | 7% | 8% | 35% | 5% |

La latencia de decisión se midió en Python sobre una NVIDIA L4, en un solo proceso; el Space reporta su propio tiempo en navegador. Todas las 138 fallas de los conductores aprendidos están listadas en `evaluation.json` y se pueden reproducir en el Space.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; la red tiene 21→64→64→6 neuronas y el repositorio ocupa 0.0 GB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; la medición oficial de latencia se hizo en una NVIDIA L4 con 0,34 ms de media y 0,47 ms p95 por decisión (conductor aprendido + seguridad).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU; también se ejecuta en navegador mediante el port JavaScript.
- Opciones de despliegue: `inference.py` con PyTorch y pesos en `policy.safetensors`; NumPy con `model.json`; port JavaScript en el Space de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,28 ms de media y 0,40 ms p95 por decisión para el conductor aprendido; 0,34 / 0,47 ms con comprobación de seguridad; 0,02 / 0,07 ms para el basado en reglas; 1,61 / 2,38 ms para el experto (medido en Python sobre NVIDIA L4, proceso único).

## Comparativa con modelos similares

No se dispone de información sobre otros modelos comparables en la información proporcionada. La comparación más directa disponible es interna al propio repositorio, entre el conductor aprendido, el conductor aprendido con comprobación de seguridad, el basado en reglas y el experto (véanse las tablas de benchmarks).

| Conductor | Colisiones | Violaciones de rojo | Objetivo alcanzado | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Aprendido + seguridad | 4,4% | 0,4% | 89,1% | Apache 2.0 | Pesos en safetensors y JSON |
| Aprendido | 4,4% | 10,0% | 89,8% | Apache 2.0 | Pesos en safetensors y JSON |
| Basado en reglas | 27,1% | 0,0% | 71,1% | Apache 2.0 | Incluido en el repositorio |
| Experto (profesor) | 2,7% | 1,3% | 93,6% | Apache 2.0 | Incluido en el repositorio |

## Limitaciones y advertencias

- Solo simulación y educación: no está conectado a ningún vehículo real, nunca se ha probado en uno y nada de lo presentado respalda afirmaciones sobre seguridad en carretera real.
- Control únicamente longitudinal sobre rutas fijas: sin cambios de carril, sin errores de dirección y sin ruido de sensores más allá de la oclusión.
- Los demás usuarios de la vía siguen un comportamiento scriptado simple y nunca reaccionan al coche ego.
- El experto también es imperfecto (2,7% de colisiones, 1,3% de violaciones de rojo) y el conductor aprendido copia sus hábitos, incluido el frenado frecuente en semáforos amarillos (1,67 frenadas fuertes por conducción con la comprobación de seguridad).
- La comprobación de seguridad reduce las violaciones de rojo del 10,0% al 0,4%, pero no elimina las colisiones (4,4%) y reduce el objetivo alcanzado del 89,8% al 89,1%.
- El rendimiento cae en escenas de oclusión y mixtas (79% y 86% de objetivo alcanzado con seguridad) y con densidad 3 no vista en entrenamiento (7% de colisiones con seguridad).
- Todas las cifras provienen de este simulador y no dicen nada sobre conducción real.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor restringe el alcance a simulación y educación; no debe presentarse como sistema de seguridad vial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/Next-Drive
- Space interactivo: https://huggingface.co/spaces/thelamapi/Next-Drive
- Vídeo de repetición: `replay.mp4` (incluido en el repositorio)
- Resultados de evaluación: `evaluation.json` (incluido en el repositorio)
- Pesos PyTorch: `policy.safetensors` (incluido en el repositorio)
- Pesos para NumPy y navegador: `model.json` (incluido en el repositorio)
- Script de inferencia: `inference.py` (incluido en el repositorio)
