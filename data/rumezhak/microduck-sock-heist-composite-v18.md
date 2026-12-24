# rumezhak/microduck-sock-heist-composite-v18

## Resumen

`rumezhak/microduck-sock-heist-composite-v18` es una política de control para robótica, empaquetada en formato ONNX y publicada por el usuario rumezhak, que constituye una entrada para la prueba "6 m Sock Heist" de la Microduck Arena (un espacio de Hugging Face gestionado por Pollen Robotics). No es un modelo de lenguaje: es un artefacto de control que contiene tablas de búsqueda de observaciones y acciones (`L_obs`, `L_act`) más una red de respaldo, y que produce secuencias de acciones articulares para un robot simulado MicroDuck.

Se trata de un *finetune* de `rumezhak/microduck-sock-heist-composite-v17b` en el que solo cambian las tablas de búsqueda (1302 filas frente a 1316) y los metadatos de modificación; el grafo, la red de respaldo y el resto de tensores son idénticos al modelo base. La mejora consiste en una nueva secuencia de arranque para las semillas oficiales 1 a 5, con un tiempo medio de 4,700 s frente a los 4,755 s de v17b.

Su relevancia es acotada: sirve como referencia metodológica de optimización de trayectorias asistida por IA (seguimiento de horizonte decreciente con Gauss-Newton y búsqueda CMA-ES separable) dentro de un banco de pruebas de simulación, no como componente desplegable en producción ni en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control basada en tablas de búsqueda de observaciones/acciones y red de respaldo, según la model card; no se especifica topología) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; ventana de control de 5 ms por paso, 30 pasos de seguimiento inicial) |
| Tipos de cuantizacion | No disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible como licencia global del repositorio; se indica que Apache-2.0 aplica solo a partes concretas (disposición del grafo y mecanismo de búsqueda de observaciones de `a1rb4Ck/microduck-heist@94cd2cfe`, y modificaciones propias de los contribuyentes). El repositorio en su conjunto no está etiquetado como Apache-2.0 |
| Formato de pesos | ONNX (librería `microduck`; tamaño del repo 0,0 GB) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal convencional. El artefacto se compone de un grafo ONNX con un mecanismo de búsqueda de observaciones (`L_obs`) y de acciones (`L_act`), más una red de respaldo heredada sin cambios de composite v17b (procedente de `lphatnguyen/microduck-sock-heist-6m-v3`). Para las cinco semillas oficiales, la política reproduce trayectorias grabadas; fuera de ellas, delega en la red de respaldo. Respecto a v17b, solo difieren las tablas `L_obs` y `L_act` (1302 filas en lugar de 1316) y el campo de metadatos `modification_notice`.

El proceso de construcción, según el autor, tuvo tres fases. Primero, un seguimiento de horizonte decreciente (Gauss-Newton por diferencias finitas sobre los objetivos articulares, ejecutado en el simulador de la Arena) hace que el pato siga durante los primeros 30 pasos de control la moción de arranque de la entrada de 2 m Sprint de bp-tsuji (`Microduck Lab 2m`, semilla 5, 0,813 s), cuya trayectoria procede a su vez de `sprint-quicksilver-v5` de HlibPlakhtii; las acciones de esa entrada no se reutilizan porque no se reproducen en el entorno de sock heist. Segundo, una búsqueda CMA-ES separable sobre los pasos de control siguientes ("puente") lleva al pato desde ese arranque hasta la marcha de la secuencia anterior para la misma semilla. Tercero, el rastreador sigue la moción de la secuencia previa desplazada hacia delante en el carril: parada ante la luz roja, espera dentro del círculo de 3 cm y segunda etapa, conservando sin cambios las últimas filas de acción de cada ejecución. Todas las candidatas se reprodujeron a la resolución oficial de 5 ms y se puntuaron con el scorer de la Arena (microduck-arena 0.7.0). El autor indica que un asistente de IA (Claude) construyó el rastreador, ejecutó las búsquedas y ayudó con la model card.

## Capacidades

- Generación de secuencias de acciones articulares para el robot simulado MicroDuck en la prueba "6 m Sock Heist" de la Microduck Arena.
- Ejecución determinista de trayectorias grabadas para las semillas oficiales 1, 2, 3, 4 y 5.
- Arranque rápido basado en el seguimiento de una moción de referencia de 2 m Sprint, que sitúa al robot entre 0,12 y 0,27 m más adelante en el carril al alcanzar la luz roja.
- Parada ante la luz roja, espera dentro de un círculo de 3 cm y segunda etapa de la prueba, heredadas de composite v17b.
- Generalización fuera de las semillas oficiales mediante la red de respaldo de composite v17b (no acelerada).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el archivo se envía como entrada a la prueba "6 m Sock Heist" y se puntúa con el scorer oficial (`python -m arena.cli score`, microduck-arena 0.7.0) sobre las semillas 1 a 5, donde obtiene 4,700 s de media con 5/5 ejecuciones completadas.
- Referencia metodológica para optimización de trayectorias: sirve para estudiar el uso combinado de un rastreador de horizonte decreciente con Gauss-Newton por diferencias finitas y una búsqueda CMA-ES separable para empalmar un arranque externo con una marcha existente.
- Banco de pruebas de reproducibilidad: permite verificar la determinismo de las reproducciones en x86-64 con las versiones fijadas por la Arena (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1).
- Estudio de transferencia de mociones entre pruebas: documenta cómo una moción de 2 m Sprint puede usarse como referencia de seguimiento en un entorno distinto (sock heist) sin reutilizar sus acciones, por las diferencias de ruido de arranque y retardos de servo.
- Análisis de linaje y atribución en artefactos derivados: el archivo incluye `NOTICE` y una tabla de autoría que permite auditar qué partes proceden de qué repositorios y bajo qué licencia.
- Comparación de variantes de una misma familia: al diferir de composite v17b solo en 14 filas de las tablas de búsqueda, es un caso limpio para medir el efecto de un cambio de arranque sobre el tiempo total (mejoras de 7 a 17 ticks de 5 ms por semilla).
- Docencia sobre riesgos de sobreajuste a semillas: ilustra un caso explícito de política in-sample con red de respaldo para el resto de condiciones iniciales.

## Benchmarks y rendimiento

Los únicos datos disponibles son los tiempos de la prueba "6 m Sock Heist" con el scorer oficial de la Arena, comparando v18 con su base v17b:

| Semilla | v17b (s) | v18 (s) | Ticks de 5 ms ganados |
|---|---|---|---|
| 1 | 4,610 | 4,565 | 9 |
| 2 | 5,065 | 5,030 | 7 |
| 3 | 4,645 | 4,580 | 13 |
| 4 | 4,675 | 4,590 | 17 |
| 5 | 4,780 | 4,735 | 9 |
| Media | 4,755 | 4,700 | — |

Resultado global: 4,700 s en las cinco semillas oficiales, con 5/5 ejecuciones completadas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, por lo que el artefacto es muy pequeño y cabe en CPU.
- GPU recomendadas: no se especifican; la puntuación oficial se ejecutó en x86-64 con `python -m arena.cli score`, sin mención de GPU.
- Cabe en GPU de consumo: no disponible como dato explícito; por el tamaño del repositorio y el uso de onnxruntime en CPU, no se requiere GPU.
- Opciones de despliegue: el flujo documentado es la Microduck Arena con microduck-arena 0.7.0 y onnxruntime 1.24.4; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponibles; el único dato temporal es la duración de la prueba (4,700 s de media) a resolución de control de 5 ms.
- Entorno de reproducibilidad: x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados por la Arena; el autor advierte de que el redondeo de otra CPU podría romper alguna reproducción.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en Sock Heist 6 m | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v18` | Política de control ONNX (tablas de búsqueda + red de respaldo) | No disponible | No aplica | 4,700 s de media en semillas 1-5 | No disponible como licencia global; Apache-2.0 solo en partes concretas | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v17b` | Política de control ONNX (modelo base de v18) | No disponible | No aplica | 4,755 s de media en semillas 1-5 | No disponible | Hugging Face |
| `lphatnguyen/microduck-sock-heist-6m-v3` | Política de control (origen de la red de respaldo) | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| `bp-tsuji/microduck-lab-sprint-aacc8fc8` | Política de control para 2 m Sprint (referencia de moción de arranque) | No disponible | No aplica | No aplica (prueba distinta: 2 m Sprint) | Apache-2.0 | Hugging Face |
| `HlibPlakhtii/microduck-sprint-quicksilver-v5` | Política de control para 2 m Sprint (origen de la trayectoria de arranque) | No disponible | No aplica | No aplica (prueba distinta: 2 m Sprint) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales, el archivo se comporta como la red de respaldo de su base; solo las cinco trayectorias grabadas son rápidas.
- Solo simulación: el autor indica explícitamente que no debe cargarse en un MicroDuck físico ("Not for a real robot"); se evaluó únicamente en el simulador de la Arena.
- Acciones no realistas: las acciones grabadas quedan muy fuera de lo que se pediría a servos reales.
- Determinismo frágil: las reproducciones son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo de otra CPU podría invalidar alguna ejecución.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; Apache-2.0 cubre solo la disposición del grafo y el mecanismo de búsqueda de observaciones de `a1rb4Ck/microduck-heist@94cd2cfe` y las modificaciones propias de los contribuyentes. Varios repositorios de origen (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5` y entradas previas del autor) no declaran licencia, y sus partes no se relicencian aquí.
- Falta de consentimiento de autores: el autor declara no haber consultado a bp-tsuji, HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar, y ofrece retirar la entrada si alguno presenta objeción.
- Uso comercial: no disponible; la ausencia de una licencia global clara impide asumir permisos de uso comercial.
- Sesgos conocidos: no disponibles (no es un modelo de lenguaje; no se documentan sesgos de datos).
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo equivalente es la divergencia de comportamiento fuera de las semillas grabadas, cubierta por la red de respaldo.
- Limitaciones de contexto o idioma: no aplican; el alcance se limita a la prueba "6 m Sock Heist" de la Microduck Arena.
- Construcción asistida por IA: el autor indica que Claude construyó el rastreador, ejecutó las búsquedas y ayudó con la model card, lo que conviene tener en cuenta al auditar la metodología.

## Enlaces

- Repositorio del modelo: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Modelo base (composite v17b): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v17b
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Entrada de 2 m Sprint de bp-tsuji (referencia de moción de arranque): https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8
- Trayectoria de arranque de HlibPlakhtii: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- Perfil de bp-tsuji: https://huggingface.co/bp-tsuji
- Perfil de HlibPlakhtii: https://huggingface.co/HlibPlakhtii
- Mecanismo de búsqueda de observaciones de a1rb4Ck: https://huggingface.co/a1rb4Ck/microduck-heist@94cd2cfe
- Red de respaldo de lphatnguyen: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
