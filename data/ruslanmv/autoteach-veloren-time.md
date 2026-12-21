# ruslanmv/autoteach-veloren-time

## Resumen

AutoTeach Veloren Time es un clasificador de imágenes basado en PyTorch que determina la hora del día (amanecer, mediodía, atardecer o noche) a partir de una captura de pantalla del videojuego de rol voxel open world Veloren. Lo desarrolla ruslanmv como parte de su proyecto BOT-MMORPG-AI, una iniciativa de investigación orientada a construir bots para MMORPG mediante aprendizaje automático.

El modelo resuelve un problema concreto de percepción visual para agentes de juego: dado un fotograma del juego, inferir el estado temporal del mundo sin necesidad de acceso a la memoria del cliente ni a la API del servidor. Se entrenó con el sistema AutoTeach Premium del proyecto, utilizando imágenes capturadas con cámara libre en mundos de un jugador donde la hora se fijaba mediante el comando `/time` del propio juego, lo que permite generar etiquetas automáticamente sin anotación humana.

Es relevante como ejemplo de pipeline de etiquetado auto-supervisado en entornos de juego y como componente de percepción para agentes autónomos en Veloren. El repositorio ocupa 0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imágenes en PyTorch; backbone no especificado) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (salida en cuatro clases: dawn, noon, dusk, night) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (librería `pytorch`; formato exacto de checkpoint no disponible) |

## Arquitectura y entrenamiento

No se especifica la arquitectura concreta del backbone de clasificación de imágenes; la model card solo indica que es un modelo de `image-classification` implementado en PyTorch. El entrenamiento se realizó con el sistema AutoTeach Premium de BOT-MMORPG-AI sobre 562 imágenes procedentes de 3 mundos distintos de Veloren, capturadas con cámara libre y etiquetadas automáticamente mediante el comando `/time` del juego. El conjunto de evaluación procede de un cuarto mundo nunca visto durante el entrenamiento, con 227 imágenes.

Una versión previa entrenada con un solo mundo alcanzó una puntuación de 0,30 y nunca reconocía el atardecer, por lo que no se publicó. La versión actual incorpora diversidad de mundos para mejorar la generalización.

## Capacidades

- Clasificación de imágenes en cuatro clases temporales: `dawn`, `noon`, `dusk` y `night`.
- Inferencia sobre capturas de pantalla de Veloren, incluyendo escenas con cielo, nubes, nieve y distintos biomas.
- Etiquetado automático de datos de entrenamiento mediante el comando `/time` del juego (capacidad del pipeline, no del modelo en inferencia).
- Integración con el Model Store de BOT-MMORPG-AI para descarga y prueba directa sobre capturas del usuario.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes multi-paso, capacidades multilingües ni visión general fuera del dominio del juego.

## Casos de uso

- Percepción temporal para bots en Veloren: un agente autónomo puede consultar el modelo en cada fotograma para saber si es de día o de noche y activar comportamientos dependientes del ciclo diurno (por ejemplo, encender antorchas o refugiarse).
- Automatización de tareas dependientes de la hora: scripts que esperan al amanecer o al atardecer para ejecutar acciones dentro del juego sin consultar la API del servidor.
- Generación de datasets etiquetados: usar el modelo como preetiquetador aproximado de capturas para acelerar la curación de nuevos conjuntos de datos en proyectos de investigación sobre agentes de juego.
- Investigación en etiquetado auto-supervisado: el pipeline AutoTeach sirve como referencia reproducible para entrenar clasificadores visuales en videojuegos usando comandos internos como fuente de verdad.
- Integración en el ecosistema BOT-MMORPG-AI: el modelo se distribuye en el Model Store del proyecto y se puede probar sobre capturas propias desde la interfaz ModelHub.
- Análisis offline de grabaciones: clasificar fotogramas de vídeos de partidas para reconstruir la línea temporal del ciclo día-noche en sesiones registradas.
- Prototipado de percepción para otros juegos: el enfoque de captura con cámara libre y etiquetado por comando `/time` es extrapolable a otros títulos con ciclos diurnos controlables.

## Benchmarks y rendimiento

Evaluación sobre un mundo nuevo (227 imágenes, nunca vistas en entrenamiento):

| Clase | F1 |
|---|---|
| Noon | 0.94 |
| Dusk | 0.47 |
| Dawn | 0.31 |
| Night | 0.29 |
| Global | 102 / 227 aciertos (45 %), macro-F1 0.50 |

Referencia de azar: 0.12. El autor señala que el mediodía es fácil, que amanecer y atardecer se confunden por compartir cielos rojizos, y que escenas nocturnas con nieve se clasifican a menudo como amanecer. Algunas imágenes de mediodía contienen nubes porque la cámara vuela. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un clasificador de imágenes de tamaño de repositorio 0 GB, es previsible que quepa en cualquier GPU consumer, pero no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada explícitamente; por el tamaño del repositorio (0 GB) es esperable que sí, pero no hay datos.
- Opciones de despliegue: PyTorch; integración con BOT-MMORPG-AI (ModelHub → Download models → Try it). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo es específico de Veloren y de la tarea de clasificación temporal; no hay alternativas documentadas en la model card ni en los metadatos de Hugging Face.

## Limitaciones y advertencias

- Rendimiento moderado: 45 % de aciertos globales y macro-F1 de 0.50, con F1 por debajo de 0.32 en amanecer y noche.
- Confusión entre amanecer y atardecer por cielos rojizos similares.
- Escenas nocturnas con nieve se clasifican frecuentemente como amanecer.
- Las imágenes de mediodía con nubes pueden degradar la precisión.
- Entrenado solo con 562 imágenes de 3 mundos; la generalización a otros mapas, mods o configuraciones gráficas no está garantizada.
- Licencia GPL-3.0: cualquier redistribución o uso derivado debe respetar las obligaciones copyleft de la GPL, lo que puede ser restrictivo en productos propietarios.
- El juego Veloren no se incluye en el repositorio; debe obtenerse por separado (también GPL-3.0).
- No hay datos sobre sesgos, idiomas ni comportamiento fuera del dominio de Veloren; el modelo no debe usarse como clasificador de imágenes general.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-veloren-time
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Veloren (juego): https://veloren.net/
- Vídeo de evidencia: evidence.mp4 (referenciado en la model card dentro del repositorio)
- Imagen de ejemplo: example.jpg (referenciada en la model card dentro del repositorio)
