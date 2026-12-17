# rumezhak/microduck-sprint-composite-v3

## Resumen

`rumezhak/microduck-sprint-composite-v3` es una entrada para la prueba de 2 m Sprint de la Microduck Arena, un entorno de simulacion gestionado por Pollen Robotics. No es un modelo de lenguaje ni una red neuronal de proposito general: es un artefacto de control para robotica que combina una red neuronal pequena con tablas de busqueda (`L_obs` y `L_act`) que reproducen secuencias de comandos articulares previamente optimizadas. Lo publica el usuario rumezhak como fine-tuning de `rumezhak/microduck-sprint-composite-v1`.

El modelo logra un tiempo medio de 0,815 s sobre las cinco semillas oficiales (5/5 finalizadas), con 0,810 s en las semillas 1 y 2, 0,825 s en la 3, 0,815 s en la 4 y 0,815 s en la 5. Respecto a v1, solo cambian las filas de las semillas 1, 2 y 4, cada una de las cuales cruza la meta un tick de 5 ms antes. El autor advierte explicitamente de que los resultados son in-sample y fragiles, y de que el modelo no debe cargarse en un MicroDuck fisico.

Su relevancia es acotada pero ilustrativa: muestra un patron de "composite" donde una red neuronal se complementa con tablas de replay para mejorar marcas en un benchmark de simulacion, y documenta con precision los cambios respecto al modelo base conforme a la seccion 4(b) de Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (no especificada) combinada con tablas de busqueda `L_obs` y `L_act` de 331 filas; grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robotico, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (libreria `microduck`) |

## Arquitectura y entrenamiento

El artefacto es un grafo ONNX que contiene una red neuronal y dos tablas de busqueda: `L_obs` (observaciones) y `L_act` (acciones), ambas con 331 filas. Durante la inferencia, si la observacion coincide bit a bit con una entrada de `L_obs`, se recupera la accion correspondiente de `L_act`; en caso contrario, se delega en la red neuronal. Los operadores del grafo, la red y el resto de tensores son identicos a los de `rumezhak/microduck-sprint-composite-v1`; solo difieren las filas de las semillas 1, 2 y 4 (con las observaciones regrabadas al reproducir las nuevas acciones) y la entrada de metadatos `modification_notice`.

Las nuevas secuencias se obtuvieron mediante una busqueda local de trayectorias (perturbaciones y optimizacion numerica restringida de los comandos articulares registrados) ejecutada sobre el propio archivo de v1, con ayuda de un asistente de IA. No hay datos de entrenamiento en el sentido habitual (tokens, dataset, RLHF/DPO): el "entrenamiento" es una optimizacion de secuencias por semilla en el simulador. El autor indica que las nuevas semillas cruzan la meta a menos de 0,1 mm dentro de su tick.

## Capacidades

- Control de un robot simulado MicroDuck en la prueba de 2 m Sprint de la Microduck Arena.
- Replay determinista de secuencias de comandos articulares para cinco semillas oficiales.
- Fallback a una red neuronal cuando la observacion no coincide con ninguna fila de la tabla.
- Ejecucion en ONNX Runtime (verificado con onnxruntime 1.24.4, MuJoCo 3.10.0 y numpy 2.4.1 sobre x86-64 Linux).
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion comparativa en la Microduck Arena: sirve como entrada de referencia en el ranking de 2 m Sprint para medir el efecto de optimizar secuencias por semilla frente a politicas puramente neuronales.
- Estudio de arquitecturas composite en robotica simulada: permite analizar el compromiso entre tablas de replay exactas y generalizacion de la red neuronal cuando la observacion no coincide.
- Reproduccion de experimentos de busqueda de trayectorias: el codigo y las tablas documentadas permiten replicar la optimizacion local de comandos articulares sobre v1.
- Docencia sobre licencias Apache-2.0: el archivo ilustra el cumplimiento de la seccion 4(b) mediante el fichero `NOTICE` y el campo `modification_notice`.
- Benchmarking de infraestructura de simulacion: al ser sensible al redondeo en coma flotante, permite comprobar la reproducibilidad bit a bit entre maquinas y versiones de MuJoCo/onnxruntime.
- Analisis de fragilidad de politicas: util para estudiar como variaciones minimas de precision numerica degradan el rendimiento de una politica basada en lookup.

## Benchmarks y rendimiento

| Semilla | v1 (s) | v2 (s) | v3 (s) |
|---|---|---|---|
| 1 | 0,815 | 0,815 | 0,810 |
| 2 | 0,815 | 0,810 | 0,810 |
| 3 | 0,825 | 0,825 | 0,825 |
| 4 | 0,820 | 0,820 | 0,815 |
| 5 | 0,815 | 0,815 | 0,815 |
| Media | 0,818 | 0,817 | 0,815 |

El autor senala que tres entradas publicas del ranking estan entre 1 y 2 ms por delante, y que cada tiempo por semilla ya existe en alguna otra entrada publica; la combinacion de las cinco es nueva en el ranking.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es de 0,0 GB y el artefacto es un grafo ONNX pequeno con tablas de 331 filas, por lo que la huella de memoria es minima.
- GPU recomendadas: no se especifican; la ejecucion verificada es sobre CPU x86-64 Linux con onnxruntime.
- Cabe en cualquier GPU consumer y en CPU; no se reportan requisitos de aceleracion.
- Opciones de despliegue: ONNX Runtime dentro del runner de la Microduck Arena (MuJoCo 3.10.0); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el unico dato temporal es el tiempo de carrera por semilla (0,810-0,825 s), no la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado 2 m Sprint | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rumezhak/microduck-sprint-composite-v3` | Composite (red + tablas) | 0,815 s de media | Apache-2.0 | Hugging Face |
| `rumezhak/microduck-sprint-composite-v1` | Composite (red + tablas) | 0,818 s de media | Apache-2.0 | Hugging Face |
| `rumezhak/microduck-sprint-composite-v2` | Composite (red + tablas) | 0,817 s de media | Apache-2.0 | Hugging Face |
| `jrubiosainz/microduck-game-sprinter-remix14` | Base de la que parte v1 | no disponible en la informacion | Apache-2.0 | Hugging Face |
| `HlibPlakhtii/microduck-sprint-quicksilver-v2` | Secuencia de semilla 4 reutilizada | no disponible en la informacion | Apache-2.0 | Hugging Face |
| `nikghodki/microduck-sprint-lookup-v1` | Lookup extendido por remix14 | no disponible en la informacion | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Resultados in-sample: las tablas solo reproducen las carreras de las cinco semillas oficiales; no hay evidencia de generalizacion a semillas nuevas.
- Fragilidad numerica: el match exige coincidencia bit a bit de la observacion, por lo que diferencias de redondeo en coma flotante entre maquinas pueden romper el replay y devolver esa semilla a la red.
- Verificado unicamente en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- No apto para robot fisico: las acciones tardias quedan muy fuera de lo que un servo real admitiria; el autor prohibe cargarlo en un MicroDuck real.
- Solo simulacion: evaluado exclusivamente en el simulador de la Arena.
- Licencia Apache-2.0 con obligaciones de atribucion: requiere conservar `NOTICE` y documentar modificaciones (seccion 4(b)).
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision ni multilingues, y no se le deben atribuir.
- Sin datos publicados de parametros, cuantizacion ni latencia de inferencia.
- El autor declara que un asistente de IA participo en la busqueda de trayectorias y en la redaccion de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sprint-composite-v3
- Modelo base v1: https://huggingface.co/rumezhak/microduck-sprint-composite-v1
- Version v2: https://huggingface.co/rumezhak/microduck-sprint-composite-v2
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `jrubiosainz/microduck-game-sprinter-remix14`: https://huggingface.co/jrubiosainz/microduck-game-sprinter-remix14
- `HlibPlakhtii/microduck-sprint-quicksilver-v2`: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v2
- `nikghodki/microduck-sprint-lookup-v1`: https://huggingface.co/nikghodki/microduck-sprint-lookup-v1
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
- Perfil del autor: https://huggingface.co/rumezhak
