# prepneo/DeepGS-1

## Resumen

DeepGS-1 es un modelo fundacional en fase de pre-lanzamiento desarrollado por Prepneo, orientado a lo que el autor denomina "verdad física" (physical truth). Su entrada es un vídeo de interacciones humano-objeto y su salida es una representación 4D estructurada y tokenizada que codifica propiedades físicas, geométricas, semánticas y de materiales con incertidumbre acotada, pensada para que modelos posteriores puedan aprender de ella. Se etiqueta como modelo de robótica e interacción humano-objeto dentro del ámbito de los world models.

La propuesta técnica parte de una premisa distinta a la de los modelos fundacionales habituales: en lugar de tratar el fotograma de vídeo como unidad atómica de comprensión, DeepGS-1 toma el evento de interacción como unidad atómica. La motivación declarada es que los modelos actuales, orientados a 2D, describen una interacción pero no comprenden la física subyacente (por qué un agarre o un empujón falla), y esa brecha entre estructura y física es la que provoca fallos al salir del laboratorio.

Es relevante ahora porque el repositorio se publica como marcador de posición: no hay pesos, código ni evaluación completa disponibles todavía. La evaluación del modelo se centra en predicción contrafactual (predecir el resultado de una nueva interacción, un objeto intercambiado o una superficie cambiada), con el benchmark companion PhysInteract-1000.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (se describe como representación 4D tokenizada de secuencias de interacción; no se detalla el backbone) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos no publicados; estado pre-release) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del backbone (transformer, MoE, SSM u híbrida). Lo que sí describe es el enfoque de representación: DeepGS-1 eleva vídeo 2D a una representación estructurada y tokenizada de una secuencia de interacción que transporta geometría, semántica y propiedades de materiales, manteniendo incertidumbre acotada en lugar de precisión falsa. Esos tokens están diseñados para poder almacenarse, buscarse y servir de base de aprendizaje, de modo que un único clip de interacción pueda alimentar aprendizaje robótico, simulación, grounding lingüístico y memoria persistente de escena.

No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El único dataset asociado declarado es `prepneo/PhysInteract-1000`, que actúa como benchmark companion para la evaluación contrafactual. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Procesamiento de vídeo de interacciones humano-objeto como entrada.
- Generación de una representación 4D estructurada y tokenizada con propiedades físicas, geométricas, semánticas y de materiales.
- Codificación de incertidumbre acotada en las propiedades inferidas.
- Predicción contrafactual: predecir el resultado de una nueva interacción, un objeto intercambiado o una superficie modificada.
- Tokens almacenables, buscables y reutilizables por modelos posteriores (robótica, simulación, grounding lingüístico, memoria de escena).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales adicionales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Aprendizaje robótico a partir de demostraciones: un clip de interacción humano-objeto se convierte en tokens con geometría y propiedades de materiales que un policy de manipulación puede consumir como señal de entrenamiento, evitando descartar la evidencia física del vídeo.
- Simulación física de agarres y apilamientos: los tokens de interacción permiten alimentar simuladores con parámetros de material y geometría inferidos, de modo que un agarre que falla o una pila que colapsa se traduzca en información utilizable para ajustar el simulador.
- Predicción contrafactual para planificación: dado un episodio observado, el modelo estima el resultado de sustituir el objeto o cambiar la superficie, lo que sirve para evaluar planes de manipulación antes de ejecutarlos en el robot real.
- Memoria persistente de escena: los tokens almacenables y buscables permiten indexar interacciones pasadas y recuperarlas por similitud, construyendo una memoria de escena reutilizable en tareas de navegación y manipulación.
- Grounding lingüístico de propiedades físicas: la representación semántica y de materiales asociada a cada interacción puede enlazarse con descripciones en lenguaje para tareas de pregunta-respuesta sobre propiedades de objetos.
- Benchmarking de modelos físicos: PhysInteract-1000 y la evaluación contrafactual permiten comparar sistemáticamente la comprensión física de distintos modelos sobre el mismo conjunto de interacciones.
- Análisis de datos de vídeo en investigación: los tokens estructurados hacen posible buscar y filtrar clips por propiedades físicas inferidas, algo que el vídeo bruto no permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los pesos, el código y los detalles completos de evaluación se publicarán cuando estén listos, y que el estado actual es pre-release con una tarjeta de modelo provisional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados ni tamaño de parámetros declarado).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se ha publicado código ni formato de pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world models físicos con representación 4D de interacciones humano-objeto) ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Estado pre-release: no existen pesos, código ni evaluación completa; el repositorio es un marcador de posición y no es utilizable en producción.
- No se documentan sesgos conocidos, pero tampoco se ha publicado información sobre la composición del dataset de entrenamiento que permita evaluarlos.
- Riesgo de alucinación: no evaluado ni documentado; el enfoque declara incertidumbre acotada, pero no hay evidencia publicada que lo respalde.
- Limitaciones de contexto e idioma: no disponibles; el modelo no declara idiomas soportados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos completos antes de integrarlo.
- Al ser un modelo de robótica y física aplicada, cualquier uso en sistemas reales de manipulación requiere validación independiente una vez publicados los pesos.
- La model card contiene erratas ("strucutre") y afirmaciones de motivación sin respaldo experimental publicado; tratarlas como declaraciones del autor, no como resultados verificados.

## Enlaces

- Hugging Face: https://huggingface.co/prepneo/DeepGS-1
- Dataset PhysInteract-1000: https://huggingface.co/datasets/prepneo/PhysInteract-1000
- Organización en Hugging Face: https://huggingface.co/prepneo
- Investigación: https://prepneo.com/research
- Web: https://prepneo.com
- Comunidad: https://prepneo.social
- Empleo: https://prepneo.career
