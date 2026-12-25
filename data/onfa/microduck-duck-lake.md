# Onfa/microduck-duck-lake

## Resumen

`Onfa/microduck-duck-lake` es una política de control para el robot bípedo MicroDuck (proyecto de Pollen Robotics) que ejecuta una coreografía de 20 segundos en el simulador Microduck Arena: baile, giros sobre un pie, voltereta frontal y caída final. No es un modelo de lenguaje, sino una red neuronal de refuerzo (política PPO) que mapea observaciones del robot y comandos de cuerpo a acciones articulares, exportada en formato ONNX.

El modelo integra seis habilidades bajo un único selector numérico: mantenerse de pie y caminar, sentarse, correr, giro sobre pie derecho, giro sobre pie izquierdo y voltereta frontal. Se construye por fusión y ajuste fino de tres políticas base de la comunidad MicroDuck (`pollen-robotics/microduck-policies`, `zhoumiaosen/microduck-running`, `tfrere/microduck-move-base-roulade`), todas con licencia Apache-2.0.

Es relevante como ejemplo de entrenamiento de habilidades complejas de robótica con PPO en CPU (Mac) sobre un simulador por lotes, y por documentar de forma explícita sus límites de simulación a realidad: el autor advierte que nunca se ha probado en un robot físico y que no debe ejecutarse en uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (reinforcement learning, PPO); arquitectura interna no disponible; exportada como ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

Ficha adicional del repositorio: pipeline `robotics`, librería `microduck`, tamaño del repo 0.0 GB, 65 descargas, 0 likes, creado el 2026-12-22. El repositorio incluye `timeline.json` (coreografía y "canción", tema del cisne de Tchaikovsky de 1876, dominio público) y `NOTICE`.

## Arquitectura y entrenamiento

La política combina seis redes o modos seleccionables mediante el primer número de cuerpo del comando: 1) mantenerse de pie y caminar, 2) sentarse, 3) correr, 4) giro sobre el pie derecho, 5) giro sobre el pie izquierdo y 6) voltereta frontal. Un séptimo ajuste no usa red: las patas permanecen plegadas y solo se mueve la cabeza, produciendo la caída final. Los giros se entrenaron a partir de momentos guardados de la propia actuación, con un empuje inicial que debe coincidir con el momento correcto de la zancada, que se repite cada 0,22 s (un desfase de 0,1 s hace que la cabeza roce el suelo).

La voltereta frontal se resuelve como un "headspring": el robot apoya la cabeza, lanza las patas por encima y aterriza con los pies, porque la altura de salto del simulador no permite una voltereta aérea limpia. Primero se buscó el movimiento sobre articulaciones de piernas y cuello, luego una red aprendió a copiarlo y finalmente se afianzó con práctica. Todo el entrenamiento nuevo se hizo con PPO sobre la CPU de un Mac, en una copia por lotes del simulador de la arena.

Procedencia de los componentes: caminar y sentarse sin cambios desde `pollen-robotics/microduck-policies`; correr ajustada desde `zhoumiaosen/microduck-running`; voltereta frontal ajustada desde `tfrere/microduck-move-base-roulade` (un rodamiento hacia delante). La coreografía, los giros, el headspring y el selector son nuevos.

## Capacidades

- Control de un robot bípedo simulado (simulación exclusivamente, en el entorno MicroDuck Arena).
- Caminar y mantenerse de pie, así como sentarse.
- Correr, con ajuste fino desde una política específica de carrera.
- Giro sobre el pie derecho: mediana de 4,9 vueltas desde un empuje, tras un paso de preparación de aproximadamente media vuelta; 3 o más vueltas en 58 de 60 inicios.
- Gran pirueta sobre el pie izquierdo: mediana de 7,1 vueltas; 5 o más en 57 de 60 inicios.
- Voltereta frontal (headspring): aterriza de pie en 58 de 60 inicios y la espalda no toca el suelo en 58 de 60.
- Caída y reposo: completa "muere y queda quieto" en 60 de 60 inicios.
- Secuencia completa en una sola actuación: 47 de 60 inicios; permanece dentro de un escenario de 2,6 x 3,8 m en 50 de 60.
- Selector de habilidad por comando numérico y cronología sincronizada con música (`timeline.json`).
- No soporta tool calling, agentes, multilingüe ni visión: no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo para locomoción bípeda: la política sirve como referencia de cómo componer habilidades entrenadas con PPO y fusionarlas en una única red ONNX siguiendo una línea temporal.
- Benchmark de simulación en Microduck Arena: la coreografía con criterios medibles (vueltas contadas con el otro pie en el aire, aterrizaje de la voltereta, permanencia en escenario) permite comparar políticas y curricula entre equipos.
- Evaluación de transferencia simulación-realidad: dado que la política explota bordes del simulador (giro sobre la punta del pie, empuje desde la cabeza), es un caso de estudio de por qué falla el sim-to-real y qué métricas detectan ese riesgo.
- Desarrollo de habilidades acrobáticas: el proceso de búsqueda de movimiento más imitación más PPO para el headspring es reutilizable para diseñar saltos, volteretas o recuperaciones en robots pequeños.
- Controlador de habilidades para demos y exposiciones: el selector de seis modos más la pista de coreografía permite reproducir una actuación sincronizada con audio en simulador, útil para divulgación.
- Base para ajuste fino de nuevas habilidades: la red de carrera y la de voltereta son puntos de partida (fine-tuning) para entrenar variantes de movimiento adicionales sobre la misma interfaz de comandos ONNX.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a la ejecución del espectáculo completo en simulación desde 60 puntos de inicio distintos:

| Etapa | Resultado (simulación, 60 inicios) |
|---|---|
| Giro sobre pie derecho | Mediana de 4,9 vueltas desde un empuje; 3 o más en 58 espectáculos |
| Gran pirueta sobre pie izquierdo | Mediana de 7,1 vueltas desde un empuje; 5 o más en 57 espectáculos |
| Voltereta frontal | Aterriza de pie en 58; la espalda nunca toca el suelo en 58 |
| Cae y permanece quieto | 60 espectáculos |
| Solo los pies tocan el suelo antes de la voltereta | 51 espectáculos |
| Todo el espectáculo completo | 47 espectáculos |
| Permanece dentro del escenario de 2,6 x 3,8 m | 50 espectáculos |

Una vuelta se contabiliza solo mientras el otro pie permanece en el aire. No se han publicado resultados de benchmarks en la información disponible para comparar con otras políticas.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es una política de control pequeña exportada a ONNX y pensada para ejecutarse en el simulador, no para inferencia sobre GPUs de gran tamaño.
- GPU recomendadas: no se indican. El entrenamiento mencionado se realizó íntegramente en CPU de Mac.
- GPU de consumo: no se especifican modelos soportados; por el tamaño del repositorio (0,0 GB) la inferencia no debería ser un cuello de botella en CPU ni en GPU de consumo.
- Opciones de despliegue: carga mediante la librería `microduck` con `policy.onnx` y `timeline.json`; el entorno de ejecución es el simulador de Microduck Arena. No se indican soportes de vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Relación con este modelo |
|---|---|---|---|
| `pollen-robotics/microduck-policies` | Política microduck (caminar, estar de pie, sentarse) | Apache-2.0 | Base sin cambios para tres habilidades; este modelo añade coreografía, giros, voltereta y selector |
| `zhoumiaosen/microduck-running` | Política microduck (correr) | Apache-2.0 | Base ajustada para la habilidad de carrera |
| `tfrere/microduck-move-base-roulade` | Política microduck (rodamiento frontal) | Apache-2.0 | Base ajustada para la voltereta frontal |

Los tres modelos comparables son las propias políticas base. No se dispone de datos para comparar rendimiento con otras políticas de robótica de la misma categoría: no disponible.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente que nunca se ha probado en un robot real y desaconseja ejecutarla en uno. La voltereta aterriza y se impulsa desde la cabeza, y el espectáculo termina con una caída deliberada.
- Brecha sim-to-real: los giros se realizan sobre la punta de un pie y el suelo simulado apenas frena ese movimiento; en un suelo real cabe esperar muchas menos vueltas.
- Sensibilidad temporal: el empuje de los giros debe coincidir con un instante concreto de la zancada (periódico cada 0,22 s); un desfase de 0,1 s provoca contacto de la cabeza con el suelo.
- Percepción limitada: la política no consigue ver hacia qué lado está orientada, por lo que puede terminar mirando hacia cualquier dirección.
- Exitosidad incompleta: la secuencia completa funciona en 47 de 60 inicios y la permanencia dentro del escenario en 50 de 60, según los datos publicados.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con atribución y cumplimiento de la licencia; debe preservarse el archivo `NOTICE` que documenta la procedencia de los componentes.
- Sin herramientas de NLP: no tiene capacidades de lenguaje, tool calling, agentes ni multilingüismo, y las etiquetas de idioma no están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Onfa/microduck-duck-lake
- Microduck Arena (Space de simulación): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base de caminar y sentarse: https://huggingface.co/pollen-robotics/microduck-policies
- Política base de carrera: https://huggingface.co/zhoumiaosen/microduck-running
- Política base de rodamiento frontal: https://huggingface.co/tfrere/microduck-move-base-roulade
