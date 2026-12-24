# rumezhak/microduck-hill-remix-leader5

## Resumen

`rumezhak/microduck-hill-remix-leader5` es un modelo de control para robótica publicado por el usuario rumezhak en Hugging Face, pensado exclusivamente para la prueba de 1,5 m de escalada ("Hill Climb") del entorno de simulación Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un artefacto de política de control con grafo ONNX y tablas de búsqueda (`L_obs` y `L_act`) que produce secuencias de acciones para el robot simulado MicroDuck.

El modelo es un fine-tune de `rumezhak/microduck-hill-remix-leader4b` en el que solo se han sustituido las filas correspondientes a las semillas 3 y 5 de las tablas de búsqueda, mejorando cada una en un tick de 5 ms (de 0,740 s a 0,735 s), lo que deja una media de 0,735 s sobre las cinco semillas oficiales. La relevancia es acotada: es una entrada de competición con resultados in-sample y sin aplicaciones fuera del simulador.

El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y su uso está restringido por el propio autor a la simulación, con advertencia explícita de no cargarlo en un MicroDuck físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control basada en grafo ONNX con tablas de búsqueda (`L_obs`, `L_act`) y red neuronal; no es un transformer |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el control opera en pasos de 5 ms) |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, con tablas de búsqueda `L_obs` y `L_act` de 310 filas |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base | rumezhak/microduck-hill-remix-leader4b (finetune) |
| Tamano del repositorio | 0,0 GB |
| Entorno verificado | x86-64 Linux, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 |

## Arquitectura y entrenamiento

El artefacto deriva de la línea de archivos iniciada por `a1rb4Ck/microduck-hill-1m5` (Apache-2.0), de la que hereda el grafo, la red, la máscara y las ejecuciones de partida. Respecto a `microduck-hill-remix-leader4b`, solo cambian las tablas de búsqueda `L_obs` y `L_act` (310 filas antes y después, con las filas de las semillas 3 y 5 reemplazadas) y la entrada de metadatos `modification_notice`, conforme a la sección 4(b) de Apache-2.0. El grafo, la red, la máscara, la tolerancia y el resto de tensores permanecen sin cambios.

El proceso de construcción combinó tres pasos: primero, transferencia de ritmo entre ejecuciones propias mediante un tracker de mínimos cuadrados amortiguados sobre un conjunto de rollouts (8 a 11 pasos de control cada vez), haciendo que la semilla 3 siguiera el movimiento de la nueva ejecución de la semilla 5 y la semilla 5 el de la ejecución de la semilla 4; segundo, múltiples búsquedas cortas de evolución de matriz de covarianza sobre los objetivos articulares en paralelo, ordenadas por tiempo de finalización interpolado entre los pasos de 5 ms del simulador; y tercero, verificación mediante repetición bit a bit en x86-64, regrabación de las observaciones de búsqueda en el runner de la Arena y puntuación con el scorer oficial. El autor indica que un asistente de IA (Claude) construyó las herramientas, ejecutó las búsquedas y ayudó con la model card.

## Capacidades

- Control de locomoción del robot simulado MicroDuck en la prueba de 1,5 m de escalada del Microduck Arena.
- Ejecución de secuencias de acciones precalculadas mediante tablas de búsqueda indexadas por observación.
- Reproducción determinista de las cinco semillas oficiales en x86-64 Linux con las versiones exactas de MuJoCo, onnxruntime y numpy indicadas.
- Transferencia de ritmos de marcha entre ejecuciones propias mediante tracker de mínimos cuadrados amortiguados.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Participación en la prueba de 1,5 m de Hill Climb del Microduck Arena: el modelo sirve como entrada de competición con una media de 0,735 s sobre las cinco semillas oficiales, igualando la mejor marca pública de jrubiosainz.
- Reproducción de resultados de la Arena en un entorno controlado: con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 sobre x86-64 Linux se puede replicar bit a bit la puntuación declarada.
- Estudio de técnicas de transferencia de ritmo entre rollouts: el método de tracker con mínimos cuadrados amortiguados sobre 8 a 11 pasos de control es reutilizable para investigar cómo trasladar patrones de marcha entre condiciones iniciales distintas.
- Experimentación con búsqueda por evolución de matriz de covarianza sobre objetivos articulares: el flujo de búsquedas cortas en paralelo, ordenadas por tiempo interpolado entre pasos de 5 ms, sirve como referencia metodológica para optimización de políticas de control.
- Comparación de robustez entre semillas: el modelo permite analizar cómo un cambio de una sola fila en las tablas de búsqueda afecta al tiempo de finalización (0,740 s a 0,735 s en las semillas 3 y 5).
- Docencia sobre fine-tuning de artefactos ONNX y cumplimiento de la sección 4(b) de Apache-2.0: el repositorio incluye `NOTICE` y `modification_notice` como ejemplo de trazabilidad de modificaciones.

## Benchmarks y rendimiento

| Semilla | hill-remix-leader4b (s) | Este archivo (s) | Ticks de 5 ms ganados |
|---|---|---|---|
| 1 | 0,735 | 0,735 | 0 |
| 2 | 0,740 | 0,740 | 0 |
| 3 | 0,740 | 0,735 | 1 |
| 4 | 0,730 | 0,730 | 0 |
| 5 | 0,740 | 0,735 | 1 |
| Media | 0,737 | 0,735 | — |

Los resultados son in-sample: la búsqueda solo reproduce las ejecuciones de las cinco semillas oficiales y la coincidencia exige la observación bit a bit, por lo que el redondeo en coma flotante de otra máquina puede romper la reproducción y devolver esa semilla a la red. El autor señala que la media de 0,735 s no supera la mejor marca pública, ya que la entrada de jrubiosainz también registra 0,735 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un grafo ONNX con tablas de 310 filas, por lo que la huella es mínima.
- GPU recomendadas: no disponible; el autor solo verificó la ejecución en x86-64 Linux, sin especificar GPU.
- Cabe en GPU de consumo: no disponible como dato explícito, aunque el tamaño del repositorio (0,0 GB) sugiere que no requiere acelerador dedicado.
- Opciones de despliegue: onnxruntime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, a través del runner de la Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles; el único dato temporal es el tiempo de finalización de la prueba (0,735 s de media) medido con el scorer de la Arena.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Hill Climb (media 5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|
| rumezhak/microduck-hill-remix-leader5 | Fine-tune de tablas de búsqueda sobre ONNX | 0,735 s | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| rumezhak/microduck-hill-remix-leader4b | Modelo base del anterior | 0,737 s | Apache-2.0 | Hugging Face |
| a1rb4Ck/microduck-hill-1m5 | Origen del grafo, la red y la máscara | No disponible | Apache-2.0 | Hugging Face |
| Entrada de jrubiosainz (remix9) | Entrada pública de la Arena | 0,735 s | No disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento fuera de la prueba de Hill Climb para ninguno de los modelos comparados.

## Limitaciones y advertencias

- Resultados in-sample: la búsqueda solo reproduce las cinco semillas oficiales y exige coincidencia bit a bit de la observación; el redondeo en coma flotante de otra máquina puede invalidar la reproducción y devolver la semilla a la red.
- Verificación limitada a x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; no hay datos de otros sistemas o versiones.
- No apto para robot físico: el autor advierte explícitamente que las acciones tardías quedan muy fuera de lo que se pediría a un servo real y que no debe cargarse en un MicroDuck físico.
- Uso restringido a simulación: evaluado solo en el simulador de la Arena.
- No supera la mejor marca pública: la media de 0,735 s iguala la entrada de jrubiosainz, no la mejora.
- Sin datos de sesgos, alucinación o cobertura lingüística porque no es un modelo de lenguaje.
- Licencia Apache-2.0 con obligación de mantener el `NOTICE` y la notificación de modificaciones de la sección 4(b); el autor indica que el archivo conserva la licencia del base.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación externa.
- El autor declara que un asistente de IA (Claude) construyó las herramientas, ejecutó las búsquedas y ayudó con la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-hill-remix-leader5
- Modelo base: https://huggingface.co/rumezhak/microduck-hill-remix-leader4b
- Origen de la línea de archivos: https://huggingface.co/a1rb4Ck/microduck-hill-1m5
- Perfil de a1rb4Ck: https://huggingface.co/a1rb4Ck
- Perfil de jrubiosainz: https://huggingface.co/jrubiosainz
- Perfil de Pollen Robotics: https://huggingface.co/pollen-robotics
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
