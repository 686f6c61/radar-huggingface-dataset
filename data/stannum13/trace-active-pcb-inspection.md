# stannum13/Trace-Active-PCB-Inspection

## Resumen

Trace es una política de percepción activa de código abierto desarrollada por el usuario stannum13 y publicada en Hugging Face como research preview. Su tarea no es inspeccionar una placa de circuito impreso (PCB) de extremo a extremo, sino decidir qué baldosa de una ventana de imagen conviene medir a continuación para determinar si existe una conexión entre dos contactos. El sistema separa explícitamente la política de decisión (un modelo muy pequeño, con 3.977 parámetros entrenables) de un verificador de grafos que solo declara una conexión cuando todas las completaciones posibles de los píxeles ocultos coinciden.

El modelo es relevante porque demuestra que una política aprendida puede reducir el número medio de mediciones necesarias (2,821 de nueve baldosas en el conjunto anotado) frente a estrategias sin realimentación, y porque hace explícita la frontera entre lo que la política puede hacer (elegir mal una baldosa) y lo que no puede hacer (declarar una conexión). Es un ejemplo de diseño verificable para inspección industrial asistida por IA, con inferencia en CPU y sin necesidad de GPU ni claves de API. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de percepción activa sobre grafo de píxeles; no se especifica la arquitectura exacta de la red neuronal |
| Parámetros totales | 3.977 parámetros entrenables |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre ventanas de imagen de 9 baldosas) |
| Tipos de cuantización | no disponible; los checkpoints se distribuyen como arrays numéricos en formato `.npz` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en la información proporcionada |
| Formato de pesos | `.npz` (`policy.npz` y `auto-policy.npz`), cargados con pickle deshabilitado |

## Arquitectura y entrenamiento

Trace combina una política aprendida con un verificador gráfico determinista. La imagen de entrada se representa como un grafo de cuatro vecinos sobre los píxeles oscuros de un escaneo de DeepPCB. El exterior de una ventana, una plantilla alineada y una miniatura simulada de cinco niveles están disponibles de forma gratuita. Cada acción revela la máscara de primer plano exacta de una baldosa. El verificador intenta tanto rellenos vacíos como sólidos de todo lo que sigue oculto y, si los resultados discrepan, solicita otra medición. La miniatura nunca actúa como restricción dura.

La política se entrenó sobre ventanas anotadas y también sobre ventanas propuestas automáticamente (una rejilla fija ordenada por desacuerdo con la plantilla). Se evaluaron tres semillas de entrenamiento; la semilla 41 es el checkpoint principal. La nota de investigación indica que la ventaja sobre un planificador con un modelo simple de las baldosas faltantes es frágil: al promediar tres semillas, Trace ahorra 0,019 baldosas frente al planificador (intervalo pareado del 95 % de −0,003 a +0,043) y un único grupo explica toda la ganancia neta. En ventanas propuestas automáticamente, una política reentrenada con propuestas coincidentes usó 0,052 baldosas más (+0,027 a +0,077).

## Capacidades

- Selección secuencial de la siguiente baldosa a medir en una ventana de PCB, entre nueve candidatas.
- Actualización de la clasificación tras cada observación (comparada con una clasificación inicial congelada: 2,821 frente a 3,404 baldosas medias).
- Integración con un verificador de conectividad que decide cuándo detener la inspección.
- Inferencia en CPU sin GPU ni claves de API tras la instalación.
- Ejecución de cuatro ejemplos sintéticos mediante `demo.py`, con modo manual (`--manual`).
- Exposición programática de `next_tile(model, template, rim, coarse, reveals)` en `policy.py`, que acepta solo las baldosas medidas junto al contexto visible.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión general, tool calling ni razonamiento multi-paso en el sentido habitual.

## Casos de uso

- Inspección de continuidad en PCB simulada: el modelo elige qué baldosa medir a continuación y el verificador de grafos decide cuándo existe evidencia suficiente para declarar una conexión o una separación. Es adecuado porque separa la política de la decisión final y permite auditar cada acción.
- Investigación en percepción activa: sirve como banco de pruebas para comparar políticas aprendidas con planificadores por programación dinámica o con estrategias de orden fijo, usando la misma regla de parada.
- Evaluación de estrategias de adquisición de evidencia: permite medir cuántas mediciones ahorra la realimentación frente a una clasificación congelada o frente a una permutación aleatoria uniforme (6,213 baldosas de media).
- Prototipado de sistemas de inspección verificables: el diseño en el que la política no puede declarar una conexión es un patrón reutilizable para otros dominios donde se requiere trazabilidad de la decisión.
- Docencia y reproducción de resultados: el artículo interactivo (`Trace.html`) y la nota de investigación (`Trace.pdf`) permiten reproducir el experimento en local sin descargar el dataset.
- Análisis de robustez ante propuestas automáticas: el checkpoint `auto-policy.npz` permite estudiar el comportamiento cuando las ventanas se seleccionan por desacuerdo con la plantilla en lugar de por anotación manual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ventanas anotadas (861) y ventanas automáticas (701). La métrica es el número medio de baldosas reveladas hasta probar una ruta o una separación; menor es mejor.

| Estrategia de inspección | Ventanas anotadas · 861 | Ventanas automáticas · 701 |
|---|---:|---:|
| Trace entrenado con ventanas anotadas, semilla 41 | **2,821** | 2,827 |
| Trace entrenado con ventanas automáticas, semilla 41 | 2,955 | 2,820 |
| Recalcular la probabilidad de cambiar la conectividad de cada baldosa | 2,958 | 2,773 |
| Replanificar por programación dinámica | 2,852 | **2,753** |
| Prueba mínima con hindsight | 2,704 | 2,665 |

Comparación del valor de la realimentación (ventanas anotadas, misma regla de parada):

| Política u orden | Baldosas medias | Resueltas en tres o menos |
|---|---:|---:|
| Permutación aleatoria uniforme, expectativa exacta | 6,213 | 10,7 % |
| Mejor orden único en el conjunto de entrenamiento | 4,611 | 40,8 % |
| Bloque 18 de Inkling 2 Mini congelado con orden one-shot aprendido | 3,944 | 57,8 % |
| Trace con su clasificación inicial congelada | 3,404 | 61,6 % |
| Trace actualizando tras cada observación | **2,821** | **84,3 %** |

La política igualó la prueba mínima posible en 770 de 861 tareas (89,4 %). El baseline de Inkling 2 Mini tiene entradas distintas y no usa realimentación; el experimento no ordena modelos de propósito general.

## Requisitos de hardware

- Inferencia en CPU; la model card indica explícitamente que la demo no necesita GPU ni clave de API tras la configuración.
- Se requiere un compilador C++17, Python y los paquetes de `requirements.txt`; probado en macOS con Python 3.14.
- La primera importación compila localmente el pequeño solver de grafos.
- No se dispone de estimaciones de VRAM, GPU recomendadas, latencia ni throughput en la información proporcionada.
- Opciones de despliegue: ejecución local con `demo.py` y uso programático de `policy.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Los únicos baselines citados son estrategias algorítmicas (permutación aleatoria, orden único, programación dinámica, prueba mínima con hindsight) y un bloque congelado de Inkling 2 Mini, que no es un modelo equivalente.

| Método | Tipo | Baldosas medias (anotadas) | Realimentación | Licencia |
|---|---|---:|---|---|
| Trace (semilla 41) | Política aprendida | 2,821 | Sí | no disponible |
| Planificador por programación dinámica | Algorítmico | 2,852 | Sí | no aplica |
| Trace con clasificación congelada | Política aprendida | 3,404 | No | no disponible |
| Inkling 2 Mini, bloque 18 congelado | Modelo de propósito general | 3,944 | No | no disponible |

## Limitaciones y advertencias

- Es un research preview; la model card lo declara explícitamente y no incluye fotografías originales, archivos de anotación, máscaras por imagen ni decisiones de producción.
- La ventaja sobre el planificador por programación dinámica es frágil: 0,019 baldosas de ahorro con intervalo del 95 % que cruza el cero (−0,003 a +0,043) y una sola dirección explica la ganancia neta.
- En ventanas propuestas automáticamente, la política reentrenada con propuestas coincidentes usó 0,052 baldosas más que el planificador (+0,027 a +0,077).
- El benchmark es de adquisición local: no mide tiempo de inspección de extremo a extremo, recall de propuestas, continuidad eléctrica, capacidad de corriente, enrutado multicapa ni rendimiento de fabricación.
- Una expansión o contracción de un píxel del primer plano oculto cambió 41 de 861 respuestas.
- No existe prueba física de continuidad para estas consultas; los datos de DeepPCB tienen términos de solo investigación.
- La licencia del modelo no está disponible en la información proporcionada; deben respetarse los términos de solo investigación del dataset DeepPCB.
- No se especifican sesgos conocidos ni riesgo de alucinación en el sentido de modelos generativos, pero la política puede elegir una baldosa subóptima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stannum13/Trace-Active-PCB-Inspection
- Nota de investigación (PDF): https://huggingface.co/stannum13/Trace-Active-PCB-Inspection/resolve/main/Trace.pdf
- Artículo interactivo (HTML): https://huggingface.co/stannum13/Trace-Active-PCB-Inspection/resolve/main/Trace.html?download=true
- Dataset DeepPCB: https://github.com/tangsanli5201/DeepPCB
- Términos del dataset DeepPCB: https://github.com/tangsanli5201/DeepPCB#notification
- Paper DeepPCB: https://arxiv.org/abs/1902.06197
- Stochastic Boolean function evaluation: https://arxiv.org/abs/1303.0726
- Limited-query connectivity: https://arxiv.org/abs/2302.13036
- Connectivity-based PCB inspection: https://citeseerx.ist.psu.edu/document?doi=030f17f7dc6d21db517397d69fcfecaeb9b747e8&repid=rep1&type=pdf
