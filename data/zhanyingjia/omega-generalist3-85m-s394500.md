# Zhanyingjia/omega-generalist3-85m-s394500

## Resumen
Omega Generalist3 85M s394500 es un modelo de generacion de texto de 85,5 millones de parametros desarrollado por Zhanyingjia, presentado como un transformer con compuertas duales (dual-gated transformer) de dos ramas y una arquitectura de 1.024 dimensiones, 4 bloques y 16 cabezas de atencion (8 KV heads). Se entrena desde cero sobre un corpus de clasicos chinos de dominio publico, codigo, dialogo, conocimiento general, razonamiento y un corpus de "mundo persistente". El checkpoint corresponde al paso 394.500 y se distribuye como parte del juego Omega World.

Su relevancia radica en tres factores: es un modelo pequeno con licencia Apache 2.0 y pesos en formato NumPy (no requiere entorno PyTorch), usa un vocabulario a nivel de caracter de 4.619 simbolos y una ventana de contexto corta de 256 tokens. Esta disenado como un "generalista amplio pero superficial" para integrarse en el bucle deterministico del juego Omega World, donde el kernel proporciona el estado.

El repo ocupa 0,3 GB y el modelo no esta pensado para competir en conocimiento con modelos grandes, sino para tareas acotadas dentro de un sistema con estado externo. Las mediciones publicadas por el autor son especificas (bucle de mundo de 12 pasos, sonda solstice/ganzhi, prueba Q3) y no incluyen benchmarks estandar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con compuertas duales (dual-branch gated transformer), d1024, 4 bloques, 16 heads / 8 KV heads |
| Parametros totales | 85,5 M |
| Parametros activos | no disponible (no es MoE, segun la informacion proporcionada) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy (.npz con metadatos embebidos) |

## Arquitectura y entrenamiento
El modelo es un transformer con compuertas duales y dos ramas, configurado con dimension 1.024, 4 bloques y atencion agrupada (16 cabezas de atencion, 8 KV heads). Utiliza un vocabulario a nivel de caracter de 4.619 entradas y un limite de secuencia de 256 tokens. El autor lo describe como un small-model de la familia "omega-world" y lo entrena desde cero sin partir de un modelo base preentrenado.

Los datos de entrenamiento segun la model card incluyen clasicos chinos de dominio publico o con licencia abierta, codigo, dialogo, conocimiento general, razonamiento y un corpus de "mundo persistente". No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se mencionan innovaciones como decodificacion especulativa o atencion lineal. El checkpoint publicado corresponde al paso 394.500 y se integra dentro del juego Omega World.

## Capacidades
- Generacion de texto en chino a nivel de caracter con vocabulario de 4.619 simbolos.
- Razonamiento acotado y resolucion de tareas cortas: el autor reporta sondas especificas (solstice/ganzhi, prueba Q3) en lugar de benchmarks estandar.
- Seguimiento de bucle de mundo de 12 pasos (12/12 medido por el autor), orientado a entornos con estado persistente suministrado por un kernel.
- Procesamiento de secuencias de hasta 256 tokens, suficiente para prompts y estados cortos de juego.
- **No** se reporta soporte de tool calling, function calling ni uso como agente multi-paso fuera del bucle del juego.
- **No** se reportan capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Idiomas: unicamente chino segun los metadatos (`language: zh` y tag `chinese`).

## Casos de uso
- **Motor de texto dentro del juego Omega World**: el checkpoint se disena para el bucle de mundo del juego, con el kernel aportando el estado determinista; sus 256 tokens de contexto casan con descripciones y respuestas cortas.
- **Generacion de descripciones y dialogo en chino clasico o moderno**: el entrenamiento sobre clasicos chinos y corpus de dialogo permite producir lineas de personaje y descripciones de escenario en un juego o narrativa interactiva.
- **Prototipado de transformers de compuerta dual**: al ser 85,5 M con pesos NumPy y Apache 2.0, sirve como base editable o comparativa para investigacion en arquitecturas gated de bajo coste.
- **Inferencia en entornos sin PyTorch**: el formato `.npz` permite cargar y ejecutar el modelo en pipelines NumPy puros, util en sistemas embebidos o entornos con restricciones de dependencias.
- **Generacion asistida de codigo en pequenos casos**: el corpus de entrenamiento incluye codigo; puede servir para autocompletar fragmentos muy cortos, siempre dentro del limite de 256 tokens.
- **Sistema de ensenanza y reproduccion**: el proyecto "Furnace" del autor permite reentrenar el modelo, por lo que puede usarse como material docente para comprender un transformer gated de escala pequena con entrenamiento desde cero.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta tres mediciones internas, sin referencia a modelos comparables:

| Prueba | Resultado |
|---|---|
| Bucle de mundo de 12 pasos | 12/12 |
| Sonda solstice/ganzhi | 16/16 |
| Prueba Q3 | 32/32 |

## Requisitos de hardware
- **VRAM estimada**: con 85,5 M de parametros en precision completa (fp32) serian aproximadamente 0,34 GB solo de pesos; en fp16/bf16 unos 0,17 GB; en int8 unos 0,09 GB. La informacion proporcionada no indica cuantizaciones oficiales.
- **GPU recomendadas**: no se especifican. Por tamano cabe en practicamente cualquier GPU consumer (GTX 1060 6 GB, RTX 3050, RTX 4090) e incluso en CPU.
- **Cabe en consumer GPU**: si, con holgura; los pesos (`generalist3_s394500.npz`) se cargan con NumPy, sin necesidad de GPU.
- **Opciones de despliegue**: la libreria declarada es `numpy`; el autor no reporta integracion con vLLM, llama.cpp, Ollama o TGI. El despliegue tipico es cargando el `.npz` con NumPy dentro del bucle del juego Omega World.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares
La informacion proporcionada no incluye modelos comparables ni datos de referencia. Se indica "no disponible" por no contar con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Omega Generalist3 85M s394500 | 85,5 M | 256 | Apache 2.0 | Hugging Face (NumPy) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- **Generalista amplio pero superficial**: el propio autor advierte de que no compite en conocimiento con modelos grandes; no debe usarse como base fiable de conocimiento factual.
- **Contexto muy corto**: 256 tokens limitan conversaciones multi-turno y documentos extensos.
- **Idioma**: solo chino; no hay soporte declarado de castellano ni otros idiomas.
- **Riesgo de alucinacion**: previsible en un modelo de 85,5 M entrenado desde cero con vocabulario a nivel de caracter; no se han publicado evaluaciones de factualidad.
- **Sesgos**: no se documentan analisis de sesgos; el corpus incluye clasicos chinos y dialogos, con los posibles sesgos inherentes a esas fuentes.
- **Licencia**: Apache 2.0 permite uso comercial con atribucion, pero conviene verificar los terminos del juego Omega World y del software Furnace asociados.
- **Integracion**: el modelo esta disenado para funcionar dentro del bucle del juego; fuera de ese entorno, sus resultados no estan validados.
- **Formato**: los pesos en `.npz` no son directamente compatibles con frameworks de inferencia estandar; habria que convertirlos para usar vLLM, llama.cpp u Ollama.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Zhanyingjia/omega-generalist3-85m-s394500
- Juego Omega World: https://howlwind56411.gumroad.com/l/omega-world
- Furnace (entrenamiento propio): https://howlwind56411.gumroad.com/l/liandanlu
