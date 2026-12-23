# UnikAILab/graphite-pencil

## Resumen

Graphite Pencil es un modelo de aprendizaje por refuerzo desarrollado por UnikAI Lab (BIB-3) orientado al control de procesos industriales, energéticos y de gestión de recursos. A diferencia de los modelos de lenguaje, no procesa texto: selecciona en cada paso de decisión una entre las configuraciones predefinidas que un sitio industrial ya permite, actuando como capa de control sobre el sistema existente. El modelo empaqueta tres tareas entrenadas (bombas de agua, ajuste de máquina y reposición de inventario) en un único archivo de pesos de aproximadamente 0,2 GB.

Su relevancia radica en el enfoque de despliegue: funciona en CPU con solo numpy, no requiere retropropagación durante el aprendizaje en producción y no puede inventar configuraciones fuera del espacio permitido por el operador. Incorpora salvaguardas como un 10 % de decisiones asignadas a la regla convencional del sitio para medir el ahorro real y revertir a la configuración habitual si el rendimiento empeora. La arquitectura concreta no se detalla en la información disponible; se indica únicamente que la versión para Windows incluye una implementación en Rust más rápida que la versión numpy.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de aprendizaje por refuerzo sin retropropagación) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | NPZ (`graphite-pencil.npz`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo, más allá de identificarlo como un sistema de aprendizaje por refuerzo sin retropropagación (tag `no-backprop`) con capacidad de aprendizaje continuo en producción. El modelo se distribuye como un archivo NPZ que contiene tres tareas entrenadas simultáneamente: `pumps`, `shop` y `machine`. La interfaz Python expone la clase `Pencil`, con métodos para cargar el archivo, seleccionar una tarea (`job`) y ejecutar decisiones (`act`), así como para añadir nuevas tareas personalizadas indicando número de lecturas y configuraciones.

El entrenamiento de la tarea `machine` se realizó sobre el Industrial Benchmark de Siemens, un simulador de turbina con desgaste oculto, costes diferidos y carga variable, aprendiendo únicamente a partir de las señales de recompensa sin simulador de práctica. La tarea `pumps` se entrenó sobre un simulador construido a partir de curvas de bomba y demanda reales de una planta. El modelo admite aprendizaje en el puesto de trabajo mediante recompensas por decisión, y puede construir un gemelo digital del sitio a partir de lecturas propias para practicar antes de actuar sobre el sistema real.

## Capacidades

- Selección de configuraciones de control entre las opciones predefinidas por el sitio industrial.
- Aprendizaje continuo en producción a partir de señales de recompensa, sin retropropagación.
- Ejecución en CPU con dependencia única de numpy (versión Rust opcional en Windows, aproximadamente tres veces más rápida).
- Tres tareas preentrenadas: control de bombas de agua, ajuste de máquina (Industrial Benchmark de Siemens) y reposición de inventario (`gym-invmgmt`).
- Construcción de un gemelo digital del sitio a partir de lecturas propias para práctica previa.
- Modo `advise_only` para operar solo en modo consejo antes de habilitar la actuación.
- Salvaguarda automática: un 10 % de las decisiones se asignan a la regla convencional del sitio para medir el ahorro y revertir si el rendimiento empeora.
- Servidor HTTP local (`graphite-pencil serve`) para integración con sistemas del sitio.
- No procesa texto ni lenguaje natural; no dispone de tool calling, visión ni capacidades multilingües.

## Casos de uso

- Control de bombas de agua en plantas de tratamiento: el modelo selecciona configuraciones de bombeo entre las permitidas por la planta, con un ahorro medido de aproximadamente el 7 % frente a la regla ajustada del sitio en 16 plantas simuladas nuevas (más barato en 14 de ellas).
- Ajuste de turbinas y maquinaria industrial: aplicable al Industrial Benchmark de Siemens, donde reduce el coste por paso un 8 % frente a la regla del sitio en 64 tramos de carga nuevos, con aprendizaje a partir de las señales de coste.
- Gestión de inventario y reposición: mejora de aproximadamente el 3 % en beneficio frente a la regla ajustada en 10 tiendas simuladas con `gym-invmgmt`.
- Despliegue en entornos con restricciones de cómputo: al ejecutarse en CPU con numpy, es adecuado para controladores industriales o servidores sin GPU.
- Integración con sistemas SCADA o de control existentes: la interfaz JSON línea a línea (`graphite-pencil run`) y el servidor HTTP local permiten conectar el modelo a un controlador que ya gestione las lecturas y las configuraciones.
- Aprendizaje de nuevas tareas en el propio sitio: mediante `pencil.job("fan", readings=4, settings=3)` se puede enseñar al mismo archivo una tarea nueva con sus propias lecturas y configuraciones, sin partir de un modelo preentrenado.
- Planificación con gemelo digital: si se proporciona la tarifa eléctrica, el modelo construye un gemelo del sitio a partir de lecturas propias y practica sobre él; en el caso de bombas, el coste bajó a 502 por día frente a 506 congelado y 572 de la regla ajustada.

## Benchmarks y rendimiento

Costes medios sobre casos no vistos, con el aprendizaje desactivado (menor es mejor):

| Tarea | Graphite Pencil | Regla ajustada del sitio | Mejor sin red neuronal | DQN (retropropagación) |
|---|---|---|---|---|
| Bombas de agua (dinero/día) | 563 | 603 | 600 | 565 |
| Ajuste de máquina (coste/paso) | 146,0 | 158,7 | 150,9 | 145,6 |
| Reposición de tienda (dinero/día; negativo es beneficio) | -9,6 | -9,3 | -9,3 | -9,6 |

Datos adicionales de la tarea de máquina: un planificador con acceso a todas las variables ocultas obtuvo 145,4, lo que indica poco margen de mejora restante. Durante el propio aprendizaje, el modelo ya costaba aproximadamente 6,5 por paso menos que la regla del sitio.

## Requisitos de hardware

- Inferencia en CPU con numpy; no requiere GPU.
- Tamaño del archivo de pesos: aproximadamente 0,2 GB.
- Versión Rust opcional para Windows (rueda `cp310-abi3-win_amd64`), aproximadamente tres veces más rápida que la versión numpy.
- Opciones de despliegue: línea de comandos (`graphite-pencil run`), servidor HTTP local (`graphite-pencil serve`) y API Python (`Pencil.load`).
- Latencia y throughput estimados: no disponibles.
- Una práctica sobre el gemelo digital tarda aproximadamente medio minuto; la siguiente respuesta espera a que termine.

## Comparativa con modelos similares

| Modelo | Enfoque | Rendimiento (bombas / máquina / tienda) | Licencia |
|---|---|---|---|
| Graphite Pencil | RL sin retropropagación, multijob en un archivo | 563 / 146,0 / -9,6 | CC-BY-SA-4.0 |
| DQN (retropropagación) | RL estándar con red neuronal | 565 / 145,6 / -9,6 | No disponible |
| Regla ajustada del sitio | Control heurístico sin aprendizaje | 603 / 158,7 / -9,3 | No aplica |
| Mejor sin red neuronal | Regla de relojería sin aprendizaje | 600 / 150,9 / -9,3 | No aplica |

Graphite Pencil iguala a DQN en las tres tareas y supera a la regla ajustada del sitio entre un 3 % y un 8 %. Su ventaja diferencial no es el rendimiento bruto, sino el empaquetado de varias tareas en un único archivo, la ausencia de retropropagación y las salvaguardas de despliegue.

## Limitaciones y advertencias

- Solo probado en simuladores; nunca se ha ejecutado en una planta real. El propio autor recomienda empezar en modo `advise_only` y mantener los límites de seguridad propios.
- La tarea de máquina está entrenada únicamente sobre la máquina simulada de Siemens; una máquina real requiere su propio aprendizaje.
- En bombas, el tanque salió de su rango seguro 0,27 minutos al día en la peor prueba congelada; la regla ajustada nunca lo hizo. El modelo no puede compensar una bomba de seguridad desgastada.
- El año de demanda del examen de bombas (2012) se usó también para examinar versiones anteriores; las plantas sí son nuevas.
- Los precios de la tarea de bombas son ficticios, por lo que los ahorros deben leerse como porcentajes, no como dinero real.
- El aprendizaje de nuevas tareas requiere recompensas por decisión y, para reproducir los experimentos, el código fuente completo, que no es público todavía.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinación no aplicable en el sentido habitual, pero el modelo depende de que las lecturas estén dentro de rango: si falta una lectura o está fuera de rango, se ejecuta la configuración por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/UnikAILab/graphite-pencil
- Industrial Benchmark de Siemens: https://github.com/siemens/industrialbenchmark
