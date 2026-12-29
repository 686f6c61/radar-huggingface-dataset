# TobiasLogic/drosophila-memoria-source

## Resumen

Drosophila Memoria es un experimento de neurociencia computacional publicado por TobiasLogic (Flytalk Lab) que simula el conectoma del sistema nervioso central de una mosca de la fruta macho con 166.700 neuronas y lo utiliza como sustrato de un agente conversacional acotado. El modelo no es un transformer ni un LLM: es una red neuronal de impulsos (spiking neural network) construida sobre el conectoma biológico, en la que distintos grupos de sinapsis almacenan de forma separada las respuestas aprendidas y las transiciones de palabras.

El proyecto resuelve un problema muy concreto: demostrar que un modelo guiado por conectoma puede aprender y recuperar memoria de manera interpretable, con inspección directa de los spikes asociados a cada palabra o decisión. El repositorio incluye una interfaz web local (Flytalk Lab), lecciones supervisadas en inglés y un conjunto reducido de ejemplos en chino simplificado, y un adaptador opcional llamado Cagliostro que aporta generación de lenguaje abierta a partir del estado interno simulado de la mosca.

Es relevante ahora por su enfoque híbrido entre IA basada en conectoma e interfaces conversacionales, y porque publica el informe de benchmark held-out junto con un paquete Docker listo para desplegar. El tamaño del repositorio es de 0.0 GB, sin descargas registradas y con un like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (spiking neural network) sobre conectoma de Drosophila; incluye circuitos de diálogo acotado y circuito nativo de predicción de siguiente palabra |
| Parametros totales | 166.700 neuronas simuladas (conectoma MaleCNS) |
| Parametros activos | no disponible |
| Longitud de contexto | Contexto corto basado en el tema y las dos palabras previas generadas (ventana exacta no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (principal) y chino simplificado (conjunto reducido de ejemplos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador `vocabulary/fly_adapter.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una simulación sobre el conectoma MaleCNS de Drosophila con 166.700 neuronas, ejecutada como red de impulsos. El modelo mantiene el conectoma original sin modificar y almacena información aprendida en grupos distintos de sinapsis: por un lado las respuestas de diálogo acotadas, por otro el estado de drives (impulsos simulados) y por otro las transiciones de palabras. La interfaz expone dos rutas: Talk, con circuitos de diálogo y respuesta que se comportan como matching de estímulo y respuesta, y Compose, un circuito nativo de siguiente palabra condicionado por un tema y las dos palabras previas.

El entrenamiento es supervisado mediante lecciones enseñadas a través de la interfaz (Teach), incluyendo la capacidad de corregir una respuesta repitiendo la lección con una contestación distinta. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El adaptador opcional Cagliostro (`bench-labs/cagliostro-v3.5-chat`) se ejecuta en un worker persistente y aporta redacción abierta en inglés a partir del estado y la memoria de la mosca; sus pesos quedan fuera de los checkpoints de Drosophila. El puente de lenguaje es unidireccional: el modelo no presenta las frases generadas por Cagliostro como producción neuronal propia.

## Capacidades

- Generación de respuestas de diálogo acotadas mediante circuitos de pregunta y respuesta.
- Composición de frases mediante un circuito nativo de siguiente palabra que puede recombinar transiciones aprendidas en frases no vistas literalmente.
- Almacenamiento de hecho y memoria de episodios en grupos distintos de sinapsis, con inspección de los spikes asociados a cada palabra.
- Simulación de estado corporal (drives) con influencia en las respuestas, incluyendo decaimiento temporal de la alarma.
- Enseñanza interactiva de respuestas y corrección de lecciones previas.
- Aprendizaje de ejemplos multilingües reducidos (inglés y chino simplificado, p. ej. "purple" y "紫").
- Inspección de circuitos (Circuit test) para comparar respuestas con pesos reiniciados o con neuronas de salida silenciadas.
- Reconocimiento de tema y generación condicionada por el tema seleccionado.
- No incluye conocimiento conversacional general, razonamiento matemático ni tool calling.

## Casos de uso

- Investigación educativa sobre conectomas: la interfaz permite visualizar los spikes por palabra y por tema, útil para docencia y divulgación sobre neurociencia computacional.
- Experimentos de memoria y aprendizaje supervisado: Teach permite grabar respuestas, repetir lecciones con corrección y comprobar la recuperación, lo que sirve para estudios reproducibles sobre plasticidad en redes de impulsos.
- Análisis de estado interno y emoción simulada: la respuesta "How do you feel?" antes y después de acciones como "Offer fruit" o "Show shadow" permite cuantificar cómo los drives influyen en la salida.
- Pruebas de ablación de circuitos: Circuit test compara el mismo estímulo con pesos reiniciados o con las 16 neuronas de salida silenciadas, útil para validar si un comportamiento depende realmente de lo aprendido.
- Evaluación de composición limitada: Compose puede recombinar transiciones para generar frases no vistas, con vocabulario fijo, útil como entorno controlado para medir generalización de bajo nivel.
- Integración híbrida con modelos de lenguaje: usando el adaptador Cagliostro, la mosca actúa como controlador de estado y memoria mientras el modelo verbaliza las respuestas, útil para prototipos de agentes con estado persistente.
- Demostración local de despliegue: el paquete Docker Space y los scripts (`space_server.py`, `fly.py`) permiten ejecutar la interfaz en localhost sin infraestructura externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye una referencia al informe held-out (`reports/held-out-final.json` y `REPORT.md`), pero sus cifras no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio es de 0.0 GB y la red es una simulación de impulsos de 166.700 neuronas ejecutada en CPU local.
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecutarse en local ("runs locally") con el entorno Python del proyecto.
- Compatibilidad con GPU de consumo: no disponible; no se especifica requisito de GPU.
- Opciones de despliegue: paquete Docker Space (`drosophila-memoria-space.zip`), servidor `space_server.py` en localhost:7860 (con `--port` configurable), cliente de terminal `fly.py`, y el adaptador opcional Cagliostro en worker persistente o mediante endpoint OpenAI-compatible (`FRUITFLY_CAGLIOSTRO_URL`).
- Latencia y throughput estimados: no disponibles; la interfaz menciona esperas configurables (p. ej. "Wait 8s" para decaimiento de alarma) pero no mide rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drosophila Memoria | 166.700 neuronas simuladas (conectoma) | Contexto corto (tema + 2 palabras) | Sin benchmarks publicados | Apache-2.0 | Hugging Face + Docker Space |
| bench-labs/cagliostro-v3.5-chat | no disponible | no disponible | no disponible | no disponible | Hugging Face (adaptador opcional) |
| LLM generalistas comparables para chat | no disponible para comparación directa | no disponible | no disponible | no disponible | no disponible |

No hay multimedia de sistemas comparables de conectoma conversacional en la información disponible; la única comparación directa documentada es con `bench-labs/cagliostro-v3.5-chat`, utilizado como generador de lenguaje en el modo híbrido.

## Limitaciones y advertencias

- No es un LLM: tiene vocabulario fijo, contexto corto y no dispone de conocimiento conversacional general.
- El creador declara explícitamente que no hay evidencia de consciencia ni de emociones subjetivas; las respuestas sobre "How do you feel?" reflejan estado simulado.
- El modo Talk puede comportarse como matching de prompt y respuesta, con menor flexibilidad que Compose.
- El modo híbrido Cagliostro es unidireccional en lenguaje: las frases generadas no se presentan como producción neuronal de la mosca.
- La memoria y las lecciones se almacenan en grupos de sinapsis y pueden necesitar reinicio ("Restore starter") para reproducir el estado inicial.
- Riesgo de sesgo y de alucinación no evaluado en la información disponible; el dataset de entrenamiento es supervisado y acotado, lo que reduce la cobertura de dominios.
- Las restricciones de terceros (datos, código, modelos y fuentes) permanecen en el fichero NOTICE; la licencia Apache-2.0 aplica al código fuente y al adaptador del proyecto.
- En el momento de la consulta el repositorio tiene 0 descargas y tamaño 0.0 GB, por lo que la reproducibilidad depende de los artefactos adjuntos (Docker bundle, adaptador, informes).

## Enlaces

- Hugging Face: https://huggingface.co/TobiasLogic/drosophila-memoria-source
- Modelo híbrido relacionado: https://huggingface.co/bench-labs/cagliostro-v3.5-chat
- Repositorio con artefactos: `drosophila-memoria-space.zip`, `space/README.md`, `vocabulary/fly_adapter.safetensors`, `reports/held-out-final.json`, `REPORT.md`, `NOTICE` (todos en la pestaña Files del repositorio de Hugging Face).
