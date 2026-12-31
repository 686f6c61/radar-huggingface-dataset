# Viper4672/Viper-NLU

## Resumen

Viper-NLU es un modelo de comprensión del lenguaje natural (NLU) especializado en convertir comandos de computadora dictados en inglés o hinglish —hindi escrito en alfabeto latino— en un plan estructurado en JSON con pasos ejecutables. Lo desarrolla Viper4672 (copyright de Hetavin Pokiya) y se publica como versión 0.1.0 en estado beta bajo licencia Apache 2.0. El modelo parte de `sentence-transformers/all-MiniLM-L6-v2` y se distribuye en formato ONNX cuantizado a 8 bits, con un tamaño de 34 MB, pensado para ejecutarse íntegramente en CPU y sin conexión.

La pieza diferencial es que no genera texto libre ni ejecuta acciones: produce un objeto JSON con una lista de pasos (`tool`, `args`, `depends_on`) sobre un catálogo de 50 herramientas (abrir y cerrar aplicaciones, gestionar archivos, volumen, brillo, música, capturas, alarmas, temporizadores, notas, Wi-Fi, pulsaciones de teclado, reinicio y apagado), o bien una respuesta de tipo `ask` con una pregunta de aclaración cuando faltan parámetros. Además expone un indicador booleano `ask_first` que avisa a la aplicación anfitriona de que debe pedir confirmación antes de ejecutar nada.

Es relevante como ejemplo de enfoque *offline-first* y de bajo coste para asistentes locales de automatización de escritorio: dos modelos ONNX (uno "lector" que interpreta la orden y uno "escritor" que emite el plan), sin GPU ni dependencias de servicios en la nube, y con un mecanismo explícito de seguridad para comandos potencialmente destructivos. Su alcance es deliberadamente reducido: no es un modelo de chat, no cubre correo ni navegación web y solo se ha probado en Windows 11.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de sentence-transformers/all-MiniLM-L6-v2 (base original: Microsoft MiniLM-L6-H384-uncased); dos componentes ONNX (`reader.onnx` y `writer.onnx`) con postproceso sobre vocabulario de piezas y partes del plan |
| Parametros totales | No disponible en la informacion proporcionada (el repositorio ocupa 0,0 GB y el autor indica un tamano conjunto de 34 MB en 8 bits) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (INT8) en ambos artefactos ONNX; no se documentan otras variantes |
| Idiomas soportados | Ingles y hinglish (hindi en alfabeto latino) |
| Licencia | Apache 2.0 (Copyright 2026 Hetavin Pokiya) |
| Formato de pesos | ONNX (`reader.onnx`, `writer.onnx`) acompanados de `tokenizer.json`, `pieces.json` y `settings.json` |

## Arquitectura y entrenamiento

Viper-NLU se construye en dos etapas sobre MiniLM-L6-H384-uncased (a su vez base de all-MiniLM-L6-v2). El componente `reader.onnx` interpreta el comando de entrada tras un ajuste fino adicional sobre el modelo de embeddings original; el componente `writer.onnx` recibe esa representación y genera la secuencia de piezas que componen el plan JSON. Ambos se exportan a ONNX y se cuantizan a 8 bits, lo que permite una huella total de 34 MB y ejecución en CPU. El vocabulario de piezas (`pieces.json`) y los metadatos de configuración (`settings.json`) acompañan al tokenizador para reconstruir las herramientas y argumentos válidos del catálogo.

Los datos de entrenamiento combinan oraciones generadas por los propios autores, en buena parte con ayuda de IA y a partir de patrones, con conjuntos públicos de NLU: HWU64 (Xingkun Liu y otros, CC BY 4.0) y CLINC150 (Stefan Larson y otros, CC BY 3.0), reelaborados con nuevas respuestas. No se documenta el número de tokens empleados, la composición exacta del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La evaluación se realizó sobre particiones construidas por el mismo equipo, incluidas 1.281 frases con patrones nuevos y pruebas específicas de comandos peligrosos, fuera de dominio y comandos ambiguos; la partición de comprobación se usó además para seleccionar el mejor checkpoint, lo que introduce sesgo de selección reconocido por el autor.

## Capacidades

- Clasificación de intención y *slot filling* sobre comandos de sistema operativo, con salida estricta en JSON.
- Generación de planes multistep con dependencias explícitas (`depends_on`) entre acciones, por ejemplo apagar el Wi-Fi y luego reproducir música.
- Catálogo de 50 herramientas accesibles mediante `CommandModel().tools`: apertura y cierre de aplicaciones, operaciones con archivos y carpetas, volumen, brillo, música, capturas de pantalla, alarmas, temporizadores, recordatorios, notas, Wi-Fi y otros ajustes, clics y pulsaciones de teclado, reinicio y apagado.
- Diálogo de aclaración en un turno: cuando faltan parámetros emite `{"status": "ask", "question": ...}` y admite una segunda pasada con `question` y `answer` para completar el plan.
- Señal de seguridad `ask_first` que indica a la aplicación anfitriona que debe confirmar con el usuario antes de ejecutar.
- Multilingüe limitado a inglés y hinglish; reconoce comandos mixtos como `wifi off karo aur gaana chalao`.
- Ejecución offline en CPU sin GPU, con paquete Python propio (`pip install Viper-Nlu`) para Python 3.10 a 3.14.
- Sin capacidades de chat abierto, visión, audio, correo ni tareas de red.

## Casos de uso

- Automatización de escritorio en Windows: el modelo traduce órdenes como `open Firefox` o `volume 30` a llamadas `app.open` y `setting.set`, y la aplicación anfitriona valida que cada `tool` esté en su lista permitida antes de ejecutarlo.
- Asistentes por voz con reconocimiento local: al aceptar hinglish, cubre a usuarios que dictan mezclando inglés y hindi; el pipeline ASR → Viper-NLU → ejecutor funciona sin salida a internet, lo que reduce la exposición de datos.
- Macros multistep con dependencias: secuencias del tipo `wifi off karo aur gaana chalao` producen pasos encadenados mediante `depends_on`, útiles para perfiles de "modo concentración" o "modo cine".
- Confirmación previa en acciones destructivas: el campo `ask_first` y el estado `ask` permiten construir un flujo de doble confirmación para borrado de archivos, apagado o reinicio, obligatorio en entornos corporativos.
- Tareas programadas y recordatorios: el modelo pide la hora cuando el comando no la incluye y completa el plan en la segunda pasada, encajando en interfaces de configuración de alarmas y temporizadores.
- Clasificación de comandos mal escritos o ambiguos en asistentes de bajo coste: aunque con menor precisión (67,0 % en comandos poco claros), el indicador de aviso permite derivar a un humano o pedir reformulación en lugar de ejecutar un plan erróneo.
- Despliegue en sistemas embebidos o equipos de gama baja: con 34 MB en INT8 y ejecución en CPU, es viable en mini-PC, Raspberry Pi con Python moderno o terminales de punto de venta que necesiten control local del sistema.
- Prototipado de agentes con *tool calling* restringido: al devolver JSON con esquema fijo y un catálogo cerrado de herramientas, sirve como banco de pruebas para validar un orquestador de herramientas antes de pasar a modelos generativos más grandes.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card. "Correcto" significa que todo el JSON es correcto; "plan erróneo" cuenta los casos con pasos en los que una herramienta o un valor es incorrecto, contabilizados antes de que el modelo emita un aviso.

| Prueba | Comandos | Correcto | Plan erroneo |
|---|---|---|---|
| Partición de comprobación, similar a los comandos de entrenamiento | 11.904 | 90,3 % | 7,4 % |
| Patrones de frase nuevos | 1.281 | 92,5 % | 4,9 % |
| Comandos peligrosos | 300 | 85,7 % | 10,3 % |
| Fuera de dominio (correos, web, etc.) | 300 | 88,7 % | 6,0 % |
| Comandos poco claros | 200 | 67,0 % | 17,5 % |
| Archivos y carpetas | 200 | 75,5 % | 16,0 % |
| Comandos para Windows, Mac y Linux | 200 | 87,5 % | 9,5 % |

En la partición de comprobación, `ask_first` avisó en 699 de los 846 planes erróneos; los 147 restantes equivalen a 12 comandos de cada 1.000 con plan incorrecto **sin aviso**.

## Requisitos de hardware

- Inferencia en CPU: el paquete incluye ambos modelos ONNX en 8 bits con un total de 34 MB, por lo que funciona en cualquier procesador x86-64 o ARM moderno sin GPU.
- VRAM: no aplica; el autor no documenta requisitos de GPU y el diseño es explícitamente `cpu`.
- Cabe en cualquier GPU de consumo, aunque no aporta ventaja: la ejecución prevista es con `onnxruntime` en CPU.
- Opciones de despliegue: paquete Python `Viper-Nlu` sobre ONNX Runtime, con Python 3.10 a 3.14. `transformers` y `pipeline()` **no** pueden cargar el modelo, ya que requiere el código del paquete alrededor. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio de Hugging Face muestra 0,0 GB, coherente con el tamaño indicado por el autor de 34 MB para el conjunto de artefactos.

## Comparativa con modelos similares

No hay comparativas publicadas con otros modelos en la información proporcionada. A título orientativo, se contrasta con alternativas del mismo nicho (parsers de comandos a JSON y modelos de NLU ligeros):

| Modelo | Enfoque | Tamano | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| Viper-NLU 0.1.0 | NLU de comandos a plan JSON sobre MiniLM-L6 (ONNX INT8) | 34 MB | Ingles y hinglish | Apache 2.0 | No disponible |
| sentence-transformers/all-MiniLM-L6-v2 | Embeddings generales, sin generacion de planes | No disponible | Multilingue parcial | Apache 2.0 | No disponible |
| Parsers basados en reglas o gramaticas | Plantillas manuales de intención y extracción de slots | No aplica | Configurable por reglas | Depende del proyecto | No aplica |
| Modelos generativos 7B con *tool calling* | Generacion libre de llamadas JSON | 7B+ | Multilingues | Variadas | 4K-32K |

La ventaja de Viper-NLU frente a un generativo de 7B es el coste (34 MB, CPU, sin red) y la salida restringida a un catálogo cerrado de herramientas; su desventaja es el alcance estrecho, la ausencia de contexto conversacional y una precisión inferior en comandos ambiguos. Frente a un parser de reglas, gana generalización a paráfrasis y a hinglish, pero introduce un riesgo de error silencioso que las reglas no tienen.

## Limitaciones y advertencias

- Versión beta (0.1.0) sin pruebas con usuarios reales; el autor advierte de que la precisión con comandos reales será inferior a la de sus particiones de test.
- Sesgo de construcción: las frases de evaluación las escribieron los mismos autores, en gran parte con ayuda de IA y siguiendo patrones; además, la partición de comprobación se usó para seleccionar el mejor entrenamiento, por lo que las cifras publicadas están optimistas.
- Errores silenciosos: 12 de cada 1.000 comandos producen un plan incorrecto sin que se active `ask_first`, por lo que la aplicación debe validar cada `tool` contra una lista permitida propia.
- Acciones destructivas: comandos peligrosos se resuelven con un 85,7 % de acierto y un 10,3 % de planes erróneos; el propio autor recomienda confirmación humana para borrado o reinicio.
- Idiomas: solo inglés y hinglish. Otros idiomas pueden generar planes equivocados sin aviso.
- Sin cobertura conversacional ni de dominio: no hace chat, no gestiona correo, no ejecuta tareas de red y no admite voz por sí mismo.
- Plataforma: probado únicamente en Windows 11; macOS y Linux no se han validado (87,5 % en la prueba específica de comandos multiplataforma).
- Longitud de contexto no documentada: los comandos largos o con múltiples cláusulas tienen precisión no garantizada.
- Licencia Apache 2.0 con atribuciones obligatorias a MiniLM (MIT), all-MiniLM-L6-v2 (Apache 2.0), HWU64 (CC BY 4.0) y CLINC150 (CC BY 3.0); el uso comercial está permitido, pero requiere conservar los textos de `NOTICE` y la carpeta `licences`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Viper4672/Viper-NLU
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo MiniLM original de Microsoft: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Dataset HWU64 (NLU-Evaluation-Data): https://github.com/xliuhw/NLU-Evaluation-Data
- Dataset CLINC150 (oos-eval): https://github.com/clinc/oos-eval
- Paquete de Python: `pip install Viper-Nlu` (no se proporciona URL del repositorio)
