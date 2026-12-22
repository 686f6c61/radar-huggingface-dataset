# Onfa/microduck-duck-lake

## Resumen

Onfa/microduck-duck-lake es una política de control para el robot bípedo MicroDuck de Pollen Robotics, empaquetada como un fichero ONNX y una coreografía en JSON. No es un modelo de lenguaje: es un artefacto de robótica que combina dos habilidades de control preentrenadas (mantenerse de pie y caminar, y sentarse) con una secuencia coreografiada de 20 segundos que el robot ejecuta en el entorno simulado Microduck Arena.

El modelo deriva por fusión (merge) de pollen-robotics/microduck-policies, manteniendo intactas las dos políticas originales y añadiendo únicamente la lógica de conmutación entre ellas y el guion temporal de la danza. Su relevancia es demostrativa: muestra cómo componer habilidades de reinforcement learning ya entrenadas para producir comportamientos complejos y coordinados sin reentrenar, y cómo sincronizar movimiento con audio en un robot de bajo coste.

La model card advierte explícitamente de que solo se ha probado en simulación y nunca en un robot físico. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control en ONNX (dos habilidades de RL conmutadas por el primer valor del comando) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) + coreografía en `timeline.json` |

## Arquitectura y entrenamiento

El artefacto contiene dos políticas de Pollen Robotics sin modificar: `velstand` (mantenerse de pie y caminar) y `alpha_sitstand` (sentarse). El primer número del vector de comando selecciona qué habilidad se ejecuta en cada instante. La política no percibe su orientación absoluta, por lo que los giros se calibraron empíricamente: sobre 12 arranques distintos el robot nunca cayó y terminó a menos de 25 grados del público.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni el algoritmo de RL empleado en las políticas base; esa información corresponde al repositorio pollen-robotics/microduck-policies. La aportación propia es la coreografía (`timeline.json`), que incluye la secuencia de movimientos y el tema del cisne de Tchaikovsky (1876, dominio público) reproducido por el robot.

## Capacidades

- Ejecución de una coreografía de 20 segundos: despertar, balanceo, giro, reverencia, desplazamiento en pasos cortos, segundo giro y caída simulada.
- Conmutación entre dos habilidades de control (de pie/caminar y sentarse) mediante el primer componente del comando.
- Sincronización de movimiento con audio (tema del cisne de Tchaikovsky).
- Calibración de giros para orientarse hacia el público sin percepción de orientación absoluta.
- No dispone de generación de texto, visión, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Demostración en el Microduck Arena: el modelo está pensado para ejecutarse en el espacio de Hugging Face del arena, donde el robot simulado reproduce la coreografía ante el público.
- Composición de habilidades sin reentrenar: sirve como ejemplo de cómo encadenar políticas de RL existentes mediante una máquina de estados simple para obtener secuencias complejas.
- Sincronización movimiento-audio en robótica de bajo coste: el patrón de `timeline.json` es reutilizable para coreografías con pistas de audio en robots bípedos pequeños.
- Evaluación de robustez de políticas de locomoción: los 12 arranques con tolerancia de 25 grados ofrecen un protocolo reproducible de validación de giros.
- Material docente sobre RL aplicado a robótica: ilustra la separación entre políticas de control y capa de orquestación.
- Prototipado de espectáculos robóticos: base para añadir nuevas secuencias o habilidades conmutadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la calibración de giros: 12 arranques distintos, 0 caídas, error final inferior a 25 grados respecto al público.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la inferencia es sobre un fichero ONNX de política de control, no de un modelo generativo.
- GPU recomendadas: no disponible; la ejecución se realiza en el entorno simulado Microduck Arena.
- Cabe en cualquier GPU consumer (y en CPU) por el tamaño del artefacto, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: librería `microduck` (library_name del repo) y el espacio pollen-robotics/microduck-arena.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onfa/microduck-duck-lake | Política de control ONNX (coreografía) | no disponible | no aplica | Apache-2.0 | Hugging Face (0 descargas) |
| pollen-robotics/microduck-policies | Políticas de RL base | no disponible | no aplica | Apache-2.0 | Hugging Face |
| Otras políticas MicroDuck de la comunidad | Políticas de RL empaquetadas | no disponible | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas.

## Limitaciones y advertencias

- Solo simulación: la model card advierte de que nunca se ha probado en un robot físico.
- La política no percibe su orientación absoluta; los giros dependen de una calibración empírica sobre 12 arranques y pueden degradarse con condiciones distintas.
- Depende de dos habilidades externas (velstand y alpha_sitstand) cuyo comportamiento no se documenta en este repositorio.
- Sin datos de sesgos, alucinación ni cobertura idiomática porque no es un modelo de lenguaje.
- Licencia Apache-2.0: permite uso comercial con atribución; debe conservarse el fichero `NOTICE` con la procedencia de las políticas base.
- Repositorio sin descargas ni likes y creado en 2026-12-22; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Onfa/microduck-duck-lake
- Repositorio base: https://huggingface.co/pollen-robotics/microduck-policies
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
