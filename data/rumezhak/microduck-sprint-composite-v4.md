# rumezhak/microduck-sprint-composite-v4

## Resumen

`rumezhak/microduck-sprint-composite-v4` es una política de control para el robot simulado MicroDuck, publicada por el usuario rumezhak como entrada para la prueba de 2 m Sprint de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un artefacto ONNX de robótica que combina una red neuronal con tablas de búsqueda (`L_obs` y `L_act`) para generar secuencias de consignas articulares que completan la carrera en el simulador.

La versión v4 es un ajuste fino (finetune) de `microduck-sprint-composite-v1` en el que se han sustituido las secuencias de acción de las cinco semillas oficiales por otras que cruzan la meta un tick de 5 ms antes en cada una. El resultado declarado es una media de 0,813 s sobre las cinco semillas (5/5 finalizadas), frente a 0,818 s en v1.

Su relevancia es acotada pero clara: documenta un método de búsqueda de trayectorias sobre tablas de búsqueda preexistentes y muestra los límites de las políticas "in-sample" en entornos simulados, donde el redondeo en coma flotante de otra máquina puede invalidar la reproducción. El autor advierte explícitamente de que no debe cargarse en un MicroDuck físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (heredada de v1) más tablas de búsqueda `L_obs` y `L_act` de 330 filas; grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

El artefacto mantiene idénticos el grafo de operadores, la red neuronal y el resto de tensores respecto a `microduck-sprint-composite-v1`. La única diferencia son las tablas de búsqueda `L_obs` y `L_act`, que pasan de 331 a 330 filas: se reemplazan las filas de las cinco semillas y se vuelven a registrar las observaciones reproduciendo las nuevas acciones. También se añade una entrada de metadatos `modification_notice`, conforme a la sección 4(b) de Apache-2.0.

Las nuevas secuencias provienen de una búsqueda local de trayectorias ejecutada sobre el propio archivo de v1: se varían secuencias de objetivos articulares, se estima el tiempo de llegada entre los pasos del simulador de 5 ms y se usan las distancias de contacto y los límites articulares para elegir los cambios. El autor indica que un asistente de IA ejecutó esa búsqueda y colaboró en la redacción de la model card. Los seeds 1, 2 y 4 reutilizan las secuencias de v3; los seeds 3 y 5 son nuevos en esta versión. Las secuencias no comparten ninguna fila de acción con las de bp-tsuji, Daviw, jrubiosainz (d15), HlibPlakhtii (v5), GinDuck, alinalabaz (tape-v2) ni nikghodki.

## Capacidades

- Generación de secuencias de consignas articulares para el robot simulado MicroDuck en la prueba de 2 m Sprint.
- Ejecución de una política de control en el simulador de la Microduck Arena (MuJoCo), con pasos de 5 ms.
- Reproducción determinista de las carreras de las cinco semillas oficiales mediante tablas de búsqueda, siempre que la observación coincida bit a bit.
- No dispone de generación de texto, razonamiento, código, visión, audio ni capacidades multilingües.
- No dispone de tool calling, function calling ni soporte de agentes.
- Solo funciona en simulación; no está destinado a control de hardware real.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el archivo se carga en el runner de la Arena para competir en la prueba de 2 m Sprint y comparar tiempos por semilla con otras entradas públicas.
- Estudio de búsqueda de trayectorias: sirve como referencia de cómo una búsqueda local sobre tablas de búsqueda existentes puede mejorar el tiempo de llegada tick a tick sin modificar la red.
- Análisis de robustez in-sample: permite medir cómo el redondeo en coma flotante de distintas plataformas rompe la coincidencia bit a bit de la observación y devuelve el control a la red neuronal.
- Reproducción de experimentos: con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 sobre x86-64 Linux se pueden replicar los tiempos declarados por semilla.
- Comparación de métodos de control: útil para contrastar políticas basadas en tablas de búsqueda frente a políticas puramente neuronales en tareas de locomoción simulada de corta duración.
- Docencia y divulgación sobre evaluación en simulación: ilustra de forma concreta la diferencia entre rendimiento in-sample y generalización, y los riesgos de transferir políticas simuladas a hardware.

## Benchmarks y rendimiento

Tiempos declarados en la model card para la prueba de 2 m Sprint (segundos, cinco semillas oficiales):

| Semilla | v1 | v3 | v4 (este archivo) |
|---|---|---|---|
| 1 | 0,815 | 0,810 | 0,810 |
| 2 | 0,815 | 0,810 | 0,810 |
| 3 | 0,825 | 0,825 | 0,820 |
| 4 | 0,820 | 0,815 | 0,815 |
| 5 | 0,815 | 0,815 | 0,810 |
| Media | 0,818 | 0,815 | 0,813 |

El autor aclara que 0,813 s no es una media mejor que la mejor entrada pública: `Microduck Lab 2m` de bp-tsuji ya obtuvo 0,813 s, con un reparto distinto por semilla (un tick más rápido en la semilla 4 y un tick más lento en la semilla 5). Los tiempos de las semillas 1 a 4 ya existían en otras entradas públicas; 0,810 s en la semilla 5 no estaba en el tablero. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y se trata de un artefacto ONNX de robótica, no de un modelo de lenguaje.
- GPU recomendadas: no disponible; la model card solo documenta ejecución en CPU sobre x86-64 Linux con onnxruntime 1.24.4.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runner de la Microduck Arena y onnxruntime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato temporal es el paso de simulación de 5 ms y los tiempos de carrera por semilla.
- Entorno verificado: MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1, x86-64 Linux.

## Comparativa con modelos similares

| Modelo | Tipo | Media 2 m Sprint | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sprint-composite-v4 (este) | Política ONNX con tablas de búsqueda | 0,813 s | Apache-2.0 | Hugging Face |
| microduck-sprint-composite-v1 | Política ONNX con tablas de búsqueda | 0,818 s | Apache-2.0 | Hugging Face |
| microduck-sprint-composite-v3 | Política ONNX con tablas de búsqueda | 0,815 s | Apache-2.0 | Hugging Face |
| Microduck Lab 2m (bp-tsuji) | Entrada de la Arena | 0,813 s | no disponible | Hugging Face |

Otras entradas citadas en la model card como comparables en la Arena: Daviw, jrubiosainz (d15), HlibPlakhtii (v5), GinDuck, alinalabaz (tape-v2) y nikghodki (sprint-lookup-v1). No se dispone de sus tiempos medios en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son in-sample: las tablas de búsqueda solo reproducen las carreras de las cinco semillas oficiales.
- La coincidencia exige que la observación sea idéntica bit a bit; el redondeo en coma flotante de otra máquina puede romper la reproducción y devolver esa semilla a la red neuronal.
- Las nuevas semillas cruzan la meta a menos de 0,1 mm dentro de su tick, por lo que el margen es muy estrecho.
- Solo se ha verificado en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- No debe cargarse en un MicroDuck físico: las acciones tardías quedan muy fuera de lo que se pediría a un servo real.
- La media de 0,813 s no supera a la mejor entrada pública; el reparto por semilla difiere del de bp-tsuji.
- Licencia Apache-2.0 con obligaciones de atribución (sección 4(b)); las créditos completos están en `NOTICE` y en la model card de jrubiosainz.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sprint-composite-v4
- Modelo base v1: https://huggingface.co/rumezhak/microduck-sprint-composite-v1
- Versión v3: https://huggingface.co/rumezhak/microduck-sprint-composite-v3
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- jrubiosainz/game-sprinter-remix14: https://huggingface.co/jrubiosainz/microduck-game-sprinter-remix14
- HlibPlakhtii/quicksilver-v2: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v2
- nikghodki/sprint-lookup-v1: https://huggingface.co/nikghodki/microduck-sprint-lookup-v1
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
