# Onfa/microduck-duck-bolt

## Resumen

Microduck-duck-bolt es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo Microduck de Pollen Robotics, entrenada específicamente para la carrera de 2 m de la Microduck Arena. Lo publica el usuario Onfa como un fine-tune del modelo comunitario Microduck-arena-comet de cagataydev, y se distribuye en formato ONNX bajo licencia Apache-2.0.

A diferencia de políticas que memorizan trayectorias, duck-bolt se presenta como un "runner general": una única red neuronal que reacciona a lo que el robot percibe, sin grabaciones de runs ni tabla de salidas predefinidas para las posiciones oficiales de salida. El resultado en simulación es de 200 de 200 llegadas en 0,865 s de media sobre salidas aleatorias no vistas en entrenamiento, y 5 de 5 en las cinco salidas oficiales con 0,866 s.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento PPO en un simulador propio de un robot open source, entrenado en unos 95 minutos en un portátil y exportado a ONNX para inferencia ligera. No es un modelo de lenguaje ni tiene relación con tareas de texto: es una política de robótica de muy baja dimensionalidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (feedback network) para control robótico; detalles de capas no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control en tiempo real a 50 Hz) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

Interfaz de la política según la model card: 61 observaciones de entrada, 14 acciones de salida, frecuencia de 50 Hz, escala de acción 1.0, normalizador incluido y reescalado interno de la consigna de avance (0,2 a 1,2 m/s).

## Arquitectura y entrenamiento

La política es una red de feedback entrenada con PPO en el simulador propio de la Microduck Arena. Parte de la red de feedback de Comet (cagataydev), que obtenía 1,04 s de media en salidas aleatorias. Sobre esa base se aplicó una búsqueda de postura de 17 desplazamientos (lo que siente el robot y el offset y tamaño del movimiento de cada articulación), plegada en los pesos, lo que bajó el tiempo a 0,99 s.

A continuación se ejecutó PPO sobre salidas aleatorias durante aproximadamente 95 minutos en un portátil, con una segunda búsqueda de postura durante el proceso, con una progresión de tiempos de 0,94, 0,91, 0,87 y finalmente 0,866 s. Las grabaciones de runs de Comet para las salidas oficiales no se utilizaron en el entrenamiento. La red se entrenó y validó con ayuda de un agente de IA.

Un comportamiento emergente documentado: en pistas más largas el robot cae hacia los 2,4 m, porque la política aprendió por sí misma que lanzarse sobre la línea ahorra tiempo.

## Capacidades

- Control locomotor de carrera en línea recta para el Microduck simulado en la Microduck Arena (prueba de 2 m).
- Generalización a posiciones de salida arbitrarias: reacciona a las observaciones en lugar de reproducir trayectorias grabadas.
- Consigna de velocidad de avance entre 0,2 y 1,2 m/s, reescalada internamente por la red.
- Ejecución determinista y consistente entre plataformas: los cinco tiempos oficiales son idénticos en Apple silicon y en Linux x86-64.
- No dispone de tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento: es una política de control numérico.
- Comportamiento de llegada agresivo: se lanza sobre la línea y cae, lo que forma parte del óptimo aprendido para la prueba.

## Casos de uso

- Benchmark de referencia en la Microduck Arena: usar duck-bolt como línea base de tiempo (0,866 s en las salidas oficiales) para comparar nuevas políticas entrenadas en el mismo simulador.
- Entrenamiento de políticas por refuerzo en robótica educativa: sirve como ejemplo completo de un pipeline PPO con búsqueda de postura ejecutado en un portátil en menos de dos horas.
- Pruebas de generalización de políticas de control: evaluar el modelo sobre salidas aleatorias no vistas permite medir si una arquitectura reacciona a la percepción o memoriza posiciones.
- Validación de exportación ONNX para inferencia a 50 Hz: el modelo permite comprobar cadenas de exportación e inferencia de bajo coste en Apple silicon y Linux x86-64.
- Investigación sobre comportamiento emergente: el caso del salto sobre la línea a partir de unos 2,4 m de pista es un ejemplo documentado de compensación aprendida entre tiempo y estabilidad.
- Integración en simulaciones de enjambre o carreras multi-robot dentro del simulador de la Arena, donde una política ligera y determinista a 50 Hz reduce el coste computacional.
- Docencia sobre políticas de feedback frente a controladores basados en tablas de posiciones, con métricas reproducibles publicadas en la model card.

## Benchmarks y rendimiento

Resultados publicados en la model card (simulación, Arena runner v5):

| Prueba | Llegadas | Tiempo medio |
|---|---|---|
| 200 salidas aleatorias no usadas ni para entrenar ni para elegir la red | 200 de 200 | 0,865 s |
| Las cinco salidas oficiales, nunca usadas en entrenamiento | 5 de 5 | 0,866 s |

Progresión durante el desarrollo: 1,04 s (red de feedback de Comet) → 0,99 s (búsqueda de postura) → 0,94 s → 0,91 s → 0,87 s → 0,866 s (PPO). No se han publicado resultados de benchmarks adicionales ni comparativas numéricas con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la red tiene 61 entradas y 14 salidas, por lo que el modelo es de tamaño despreciable.
- GPU recomendadas: no se indica ninguna; el entrenamiento PPO se completó en aproximadamente 95 minutos en un portátil.
- Cabe en cualquier GPU de consumo e incluso en CPU: el modelo es una política ONNX de muy pocos parámetros ejecutada a 50 Hz.
- Opciones de despliegue: inferencia ONNX con la librería `microduck` (library_name declarado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la única restricción conocida es la frecuencia de control de 50 Hz.
- Consistencia entre plataformas: los cinco tiempos oficiales coinciden en Apple silicon y en Linux x86-64.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Salidas aleatorias | Salidas oficiales | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Onfa/microduck-duck-bolt | Política PPO + búsqueda de postura | no disponible | 0,865 s (200/200) | 0,866 s (5/5) | Apache-2.0 | Hugging Face |
| cagataydev/microduck-arena-comet | Modelo base del fine-tune | no disponible | 1,04 s | no disponible | no disponible | Hugging Face |
| Otras políticas de la Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa publicada es frente a Comet, su modelo base: duck-bolt reduce el tiempo medio en salidas aleatorias de 1,04 s a 0,865 s, sin usar las grabaciones de Comet para las salidas oficiales.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que nunca se ha probado en un robot real y de que no debe cargarse en un Microduck físico.
- Siempre corre a fondo: una consigna cero no lo detiene, lo que impide usarlo en tareas que requieran parada controlada.
- Se lanza sobre la línea y cae: en pistas más largas falla hacia los 2,4 m por el salto aprendido.
- Riesgo de sobreajuste al simulador: aunque generaliza a salidas aleatorias, el entrenamiento se realizó íntegramente en el simulador de la Arena v5 y no hay datos de transferencia a otros simuladores o al mundo real.
- Sin información sobre sesgos, robustez a perturbaciones, ruido de sensores o variaciones de fricción.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE`, que nombran créditos a cagataydev y a Pollen Robotics.
- Procedencia inusual: el entrenamiento y la validación contaron con ayuda de un agente de IA, según declara el autor.
- Metadatos incompletos: sin idiomas, sin número de parámetros, sin resultados de benchmarks fuera de la prueba de 2 m y con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Onfa/microduck-duck-bolt
- Modelo base (Comet): https://huggingface.co/cagataydev/microduck-arena-comet
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
