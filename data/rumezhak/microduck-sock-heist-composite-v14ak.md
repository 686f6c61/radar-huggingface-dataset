# rumezhak/microduck-sock-heist-composite-v14ak

## Resumen

Microduck Sock Heist Composite v14ak es una política de control para robótica simulada, publicada por el usuario rumezhak en Hugging Face bajo el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje: es un artefacto de inferencia en formato ONNX que combina una red neuronal de respaldo (heredada de `lphatnguyen/microduck-sock-heist-6m-v3`) con tablas de búsqueda (`L_obs` y `L_act`) que reproducen trayectorias pregrabadas para cinco semillas concretas del entorno Sock Heist de la Microduck Arena.

El modelo resuelve una tarea muy específica: completar el recorrido de 6 metros de Sock Heist en el simulador de Pollen Robotics en el menor tiempo posible. Según la model card, logra una media de 4,757 s en las cinco semillas oficiales, ligeramente por debajo de las 4,760 s de su predecesor v13 y de las 4,758-4,760 s de entradas rivales como `sock-ca3-n19b` de jrubiosainz y `gin-sock-c19` de GinDuck.

Es relevante únicamente en el contexto de la Microduck Arena: se trata de una reentrada idéntica de v14 bajo un nombre nuevo, con las mismas redes y secuencias. El autor advierte explícitamente que está sobreajustado a las cinco semillas oficiales, que no debe cargarse en un robot físico y que su licencia es fragmentaria (Apache-2.0 solo para las partes que la declaran).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de búsqueda (`L_obs`, `L_act`) para reproducción de trayectorias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | Fragmentaria: Apache-2.0 solo para el layout de grafo y el mecanismo de lookup de `a1rb4Ck/microduck-heist@94cd2cfe`; el repositorio en su conjunto no está etiquetado Apache-2.0 y las partes de terceros no se relicencian |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0.0 GB (según Hugging Face) |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Pipeline | robotics |
| Libreria | microduck |
| Entorno de evaluacion | Microduck Arena (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1, x86-64) |

## Arquitectura y entrenamiento

La política combina un grafo ONNX con una red neuronal de respaldo y un mecanismo de lookup que indexa observaciones y acciones. Las tablas `L_obs` y `L_act` contienen 1317 filas grabadas a partir de las cinco secuencias oficiales; cuando la observación coincide con una clave registrada, se reproduce la acción pregrabada y, en caso contrario, se delega en la red de respaldo (la v3 de lphatnguyen). El grafo, la red de respaldo y el mecanismo de lookup son idénticos a los de composite v13; solo cambian las filas de las tablas y los metadatos de modificación.

El entrenamiento no es un entrenamiento neuronal convencional: las secuencias se optimizaron mediante CMA-ES separable sobre las últimas filas, búsqueda coordenada por articulación (método publicado por HlibPlakhtii) y búsqueda sobre ramas de historial de contacto que parten de un kick de un ulp y se repulen. Cada candidato se replicó en el runner de la Arena. El proceso consumió varias horas en una máquina x86-64 de 32 núcleos. Las trayectorias de partida proceden de `sock-heist-6m-v5` de lphatnguyen (semillas 1-4) y de `nov17-v3` de Hlib (semilla 5), acreditadas en la card de v13.

## Capacidades

- Control de locomoción en el simulador Microduck Arena para la tarea Sock Heist de 6 metros.
- Reproducción determinista de cinco trayectorias pregrabadas (semillas 1 a 5) en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy.
- Fallback a una red neuronal (v3 de lphatnguyen) cuando la observación no coincide con ninguna clave de lookup.
- Inferencia en formato ONNX, ejecutable con onnxruntime.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye visión, audio ni modo de razonamiento.

## Casos de uso

- Participación en la Microduck Arena: enviar la política al Space de Pollen Robotics para competir en la clasificación de Sock Heist 6 m con un tiempo medio de 4,757 s en las cinco semillas oficiales.
- Reproducción de resultados: verificar en una máquina x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 que las cinco secuencias cruzan la meta en los ticks declarados (921,967; 1.012,999; 929,551; 934,728; 957,000).
- Estudio de técnicas de optimización de trayectorias: usar las tablas de lookup y el método de búsqueda (CMA-ES separable, búsqueda coordenada, ramas de historial de contacto) como referencia para experimentos propios en la Arena.
- Base para pulir colas de trayectoria: el autor señala que cualquiera puede tomar estas filas y optimizar los extremos para igualar o batir el tiempo; sirve como punto de partida documentado.
- Docencia sobre sobreajuste y evaluación en simulador: caso ilustrativo de una política que solo rinde en las semillas registradas y cae a la red de respaldo fuera de ellas.
- Análisis de linaje y atribución de licencias: ejemplo práctico de composición de artefactos con partes de varios autores y licencias heterogéneas (Apache-2.0 parcial, partes sin licencia declarada).

## Benchmarks y rendimiento

Resultados declarados por el autor en las cinco semillas oficiales de la Arena, con el scorer propio de la Arena en x86-64 (un tick = 5 ms; tiempo de cruce en pasos de física entre paréntesis):

| Semilla | Composite v13 | v14ak (este archivo) |
|---|---|---|
| 1 | 4,615 s (922,022) | 4,610 s (921,967) |
| 2 | 5,070 s (1.013,925) | 5,065 s (1.012,999) |
| 3 | 4,650 s (929,788) | 4,650 s (929,551) |
| 4 | 4,675 s (934,795) | 4,675 s (934,728) |
| 5 | 4,790 s (957,102) | 4,785 s (957,000) |
| Media | 4,760 s | 4,757 s |

Comparativa con entradas rivales en la misma Arena (según la card): 4,758 s para `sock-ca3-n19b` de jrubiosainz, 4,759 s para `gin-sock-c19` de GinDuck y 4,760 s para composite v13. La puntuación es idéntica en todos los comandos porque las claves de lookup no incluyen el comando; la Arena la puntúa a 0,20 m/s. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el grafo ONNX más las tablas de lookup son de tamaño reducido, por lo que la inferencia cabe holgadamente en CPU.
- GPU recomendadas: no aplica; la evaluación se realizó en CPU x86-64. No se documenta uso de GPU.
- Cabe en consumer GPU: sí, por el tamaño del artefacto, aunque el autor no publica requisitos de GPU.
- Opciones de despliegue: onnxruntime (versión fijada 1.24.4), junto con MuJoCo 3.10.0 y numpy 2.4.1 para el entorno de la Arena.
- Latencia y throughput: no se publican cifras de latencia; el rendimiento se mide en tiempo de cruce de la tarea (media de 4,757 s en cinco semillas), no en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tiempo medio (5 semillas) | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sock-heist-composite-v14ak (este) | 4,757 s | Lookup + red de respaldo, sobreajustado a 5 semillas | Fragmentaria (Apache-2.0 parcial) | Hugging Face |
| microduck-sock-heist-composite-v13 (rumezhak) | 4,760 s | Lookup + red de respaldo | no disponible | Hugging Face |
| sock-ca3-n19b (jrubiosainz) | 4,758 s | no disponible | no disponible | Hugging Face |
| gin-sock-c19 (GinDuck) | 4,759 s | no disponible | no disponible | Hugging Face |

Las diferencias entre las cuatro entradas son de milisegundos (1-3 ms de media), dentro del margen de un tick de 5 ms, por lo que la comparativa debe interpretarse con cautela: el autor reconoce que el liderato es efímero y que cualquiera puede igualarlo puliendo las colas de las trayectorias.

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales, el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Determinismo frágil: las réplicas solo son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1. Otra CPU puede romper alguna secuencia; dos semillas quedan a 0,0014 y 0,0003 pasos de un tick. Un Mac da números ligeramente distintos y su lookup puede fallar.
- No apto para robot físico: las acciones registradas están muy fuera de lo que se pediría a servomotores reales; el autor prohíbe explícitamente cargarlo en un MicroDuck físico.
- Licencia ambigua: el repositorio en su conjunto no está etiquetado Apache-2.0; varias fuentes (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5` y entradas propias anteriores) no declaran licencia y sus partes no se relicencian. El uso comercial queda por tanto sin garantías claras.
- Riesgo de retirada: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; si alguno objeta, la entrada se retirará.
- Sin datos de sesgos, alucinación o multilingüismo: no aplican a una política de control, pero tampoco se documentan métricas de robustez más allá de las cinco semillas.
- Ventaja marginal: los pocos milisegundos de diferencia pueden ser igualados o superados por cualquiera que tome las filas y pula los extremos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ak
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida semillas 1-4: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo (v3): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida semilla 5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Layout de grafo y mecanismo de lookup (Apache-2.0): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
