# tinkerloop/microduck-roller-stride

## Resumen

Microduck roller stride es una política de aprendizaje por refuerzo (RL) para el robot bípedo Microduck de Pollen Robotics equipado con patines de ruedas en línea. Desarrollada por el usuario tinkerloop, la política sustituye la marcha convencional con ambos pies en el suelo por una técnica de patinaje alterno: rueda, empuja con una pierna, equilibra sobre la otra y cambia. El modelo se distribuye como un grafo ONNX (`policy.onnx`, iteración 1699 de PPO) y resuelve el problema de locomoción rodada sobre un robot de 15 actuadores y observaciones de 65 dimensiones a 50 Hz.

Es relevante ahora porque demuestra que una política PPO entrenada íntegramente en simulación (mjlab sobre MuJoCo Warp) puede generar un ciclo de patinaje emergente con una métrica propia de calidad de ciclo (44% de un ciclo ideal) y sin caídas en 12 arranques rodados de 8 s. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0.0 GB (solo contiene el ONNX, scripts y vídeos). Se trata de un artefacto de investigación en simulación, no de un modelo listo para hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal (PPO) exportada a ONNX; 65 observaciones de entrada, 15 acciones de salida a 50 Hz, action scale 1.0 |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control reactiva; ventana de observación instantánea, ciclo de 140 pasos = 2.8 s a 50 Hz) |
| Tipos de cuantizacion | No disponible (se distribuye únicamente el ONNX sin cuantizar) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; salida numérica de control) |
| Licencia | Apache 2.0 (los vídeos con modelos 3D de Pollen Robotics están bajo CC BY-NC-SA 4.0) |
| Formato de pesos | ONNX (`policy.onnx`), con el normalizador de observaciones ya integrado |

## Arquitectura y entrenamiento

La política es una red neuronal entrenada con PPO en el simulador mjlab (MuJoCo Warp), partiendo de la tarea de patinaje sobre ruedas de Pollen Robotics en `microduck_rl`. El entrenamiento usó 4096 robots en paralelo durante 1700 iteraciones. La recompensa principal premia coincidir con la pose que indica un metrónomo externo inyectado en las observaciones (los slots no usados de "body pose command", obs[58] y obs[59], codifican sin/cos con periodo de 140 pasos); sin el término de velocidad, solo se paga el 20% de la recompensa. El 95% de los intentos comenzaban ya rodando en una pose aleatoria del ciclo, y el 80% tras la iteración 1000.

La aleatorización de dominio cubrió centro de masas, masa corporal, fricción de servos, retrasos de sensores, voltaje de batería, empujones y fricción de ruedas. Una particularidad importante es que la política no es un reemplazo directo de una política de marcha: requiere que el runtime genere el metrónomo descrito. Además, el autor sustituyó las ruedas de colisión originales, que son mallas facetadas que apenas ruedan, por elipsoides suaves. El entrenamiento se publica tal cual se usó, con comentarios en ruso, y se registra como tarea `Mjlab-Velocity-Flat-MicroDuck-Rollers-ToePush`.

## Capacidades

- Locomoción rodada bípeda: alterna piernas en un ciclo de patinaje en línea a unos 0.44–0.49 m/s desde parado.
- Mantenimiento de equilibrio: sin caídas en 12 arranques rodados de 8 s en simulación.
- Seguimiento parcial de fase: responde al metrónomo externo (sin/cos en obs[58], obs[59]) para sincronizar el ciclo de 140 pasos.
- Ciclo de una pierna: 21% del tiempo en una sola pierna, con un máximo de 0.32 s de rodadura sobre una pierna.
- Métrica propia de calidad de ciclo: 44% de un ciclo ideal según la recompensa del autor.
- Control de velocidad: limitado; ignora la consigna solicitada (0.3, 0.45 o 0.6 m/s producen ~0.45 m/s).
- Sin capacidad de giro ni de parada: nunca fue entrenada para ello.
- No soporta tool calling, agentes, multilingüismo, visión, audio ni modo de razonamiento (no es un modelo de lenguaje).

## Casos de uso

- Investigación en RL de locomoción: reproducir el entrenamiento con mjlab/MuJoCo Warp y el archivo `training/toe_push.py` para estudiar recompensas basadas en fase y metrónomo en robots bípedos con ruedas.
- Estudio de ciclos de patinaje emergentes: analizar la métrica de ciclo y el tiempo en una pierna (21% frente al 28% objetivo) en experimentos de ablación sobre la recompensa.
- Benchmark de simulación a hardware: usar la política como punto de partida antes de la transferencia a un Microduck físico, aprovechando la aleatorización de dominio y los vídeos de referencia.
- Educación y divulgación: los vídeos de rodadura a velocidad real y cámara lenta sirven para ilustrar control bípedo con RL en clase o en charlas.
- Integración en pipelines de robótica simulada: ejecutar `play.py --headless` en CI para validar la política (sin caídas, velocidad medible) tras cambiar el entorno o la fricción de ruedas.
- Comparación de políticas de patinaje: usarla como baseline frente a `bluepanda/microduck-rollerblade` y `microduck-roller-turn` para evaluar equilibrio, velocidad y ciclos.
- Estudio de sensibilidad a fricción: reproducir la tabla de velocidad frente a fricción del rodamiento (0.0005 a 0.003 N·m) para entender el impacto en el desplazamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en simulación, sin ruido de exploración y con fricción de rueda de 0.0005 N·m:

| Medida | Resultado |
|---|---|
| Velocidad desde parado | 0.44 m/s en el segundo 2; después 0.44–0.49 m/s |
| Caídas | 0 en 12 arranques rodados de 8 s |
| Tiempo sobre una pierna | 21% (objetivo del ciclo: 28%) |
| Rodadura máxima sobre una pierna | 0.32 s |
| Puntuación de ciclo de patinaje | 44% de un ciclo ideal |

Sensibilidad a la fricción del rodamiento (12 s de rodadura):

| Fricción por rueda | Velocidad tras 12 s |
|---|---|
| 0.0005 N·m (entrenamiento: 0.0003–0.0007) | 0.47 m/s |
| 0.001 N·m | 0.14 m/s |
| 0.003 N·m (valor por defecto del script de inferencia de Pollen) | 0.04 m/s |

En las tres pruebas no hubo caídas; solo se redujo la velocidad.

## Requisitos de hardware

- VRAM estimada: no disponible (el ONNX es minúsculo; el tamaño del repositorio es de 0.0 GB, por lo que cabe en CPU).
- GPU recomendadas: no aplica; la inferencia de la política es trivial y el coste real está en la simulación MuJoCo/MuJoCo Warp.
- Cabe en GPU de consumo: sí, cualquier GPU o incluso CPU para la política; el simulador se beneficia de GPU (Warp).
- Opciones de despliegue: runtime ONNX (ONNX Runtime) embebido en el script `play.py` de `microduck_rl`; modo ventana o `--headless`.
- Latencia y throughput: control a 50 Hz (paso de 20 ms); latencia real de inferencia no disponible.

## Comparativa con modelos similares

| Modelo | Autor | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| microduck-roller-stride (este) | tinkerloop | Política RL ONNX para patinaje alterno | Apache 2.0 | HF, 0 descargas | Simulación; velocidad ~0.45 m/s, sin giro ni parada |
| bluepanda/microduck-rollerblade | bluepanda | Política RL anterior de patinaje sobre una pierna para Microduck | No disponible | HF | Referencia previa consultada por el autor |
| microduck-roller-turn | tinkerloop | Política RL ONNX para mantener línea recta y girar a velocidad | Apache 2.0 (según la ficha del autor) | HF | También solo simulación; complementaria a esta |

## Limitaciones y advertencias

- Solo simulación: no se ha probado en un Microduck real. El autor advierte de sujetar el robot y tener a mano el corte de corriente en caso de prueba física.
- Ignora la velocidad solicitada: 0.3, 0.45 o 0.6 m/s producen ~0.45 m/s; no fue entrenada para parar ni girar.
- Deriva lateral: 69 cm de media en 12 s (unos 5 m de desplazamiento); la entrada de orientación fue siempre cero en entrenamiento, por lo que no percibe que ha girado.
- Rodadura sobre una pierna corta: 0.32 s como máximo.
- Ruedas idealizadas: las ruedas de colisión originales son mallas facetadas que apenas ruedan; se sustituyeron por elipsoides suaves.
- Fricción de ruedas no medida: es una suposición y afecta mucho; con 0.003 N·m la velocidad cae a 0.04 m/s.
- No es un reemplazo directo de una política de marcha: requiere que el runtime inyecte el metrónomo de 140 pasos en obs[58] y obs[59]; un runtime con comando constante no funciona.
- Los vídeos usan modelos 3D de Pollen Robotics bajo CC BY-NC-SA 4.0 (no comercial), pese a que el código y la política son Apache 2.0.
- El archivo de entrenamiento publicado tiene los comentarios en ruso, lo que dificulta su lectura si no se conoce el idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinkerloop/microduck-roller-stride
- Repositorio `microduck_rl` de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Robot Microduck: https://github.com/pollen-robotics/microduck
- Simulador mjlab: https://github.com/mujocolab/mjlab
- Política relacionada `microduck-roller-turn`: https://huggingface.co/tinkerloop/microduck-roller-turn
- Política anterior `bluepanda/microduck-rollerblade`: https://huggingface.co/bluepanda/microduck-rollerblade
- Licencia CC BY-NC-SA 4.0 de los modelos 3D de Pollen: https://creativecommons.org/licenses/by-nc-sa/4.0/
