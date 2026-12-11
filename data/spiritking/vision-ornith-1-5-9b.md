# SpiritKing/VISION-Ornith-1.5-9B

## Resumen

VISION-Ornith-1.5-9B es un adaptador LoRA (PEFT) publicado por SpiritKing (SPIRIT ORG) sobre el modelo base ornith-ai/Ornith-1.5-9B, un transformer decoder-only de 9.000 millones de parámetros. Su propósito es convertir un modelo de lenguaje generalista en el motor de un asistente de escritorio local para Windows, enseñándole a invocar 27 herramientas del sistema (clima, bolsa, criptomonedas, gestión de archivos, búsqueda de código, control de ventanas y portapapeles, temporizadores, estado del sistema), a escribir y reparar código, a razonar paso a paso y a responder en formato hablado para el modo de voz de la aplicación.

El adaptador se entrena de forma continua: la versión publicada corresponde a la generación 20, es decir, el vigésimo pase secuencial de fine-tuning sobre el modelo base, cada uno con un presupuesto fijo de 4,2 horas de cómputo en la capa gratuita de Kaggle con dos Tesla T4. El repositorio contiene únicamente los pesos del adaptador (2,3 GB en safetensors); existe una build GGUF cuantizada publicada por separado.

Su relevancia radica en el enfoque de ingeniería: un ciclo de reentrenamiento diario automatizado con una puerta de evaluación fija que solo reemplaza el adaptador si no empeora el resultado del incumbente, todo autofinanciado con cómputo gratuito. Es un caso práctico de continual learning de bajo coste orientado a un producto concreto, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (modelo base) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | 9B (modelo base); tamano del adaptador no especificado, repo de 2,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (usado en evaluacion); build GGUF publicada en repo aparte |
| Idiomas soportados | Ingles |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre ornith-ai/Ornith-1.5-9B, un transformer decoder-only causal de 9B parámetros. El fine-tuning se realiza con LoRA/QLoRA en modo continual: cada generación parte del adaptador anterior, no del modelo base. El presupuesto es exactamente de 4 horas de reloj por día, impuesto por un temporizador, sobre dos Tesla T4 en la capa gratuita de Kaggle. No se trata de preentrenamiento ni de una actualización de conocimiento: es un ajuste de comportamiento sobre habilidades concretas.

Los datos se mezclan a diario a partir de cuatro fuentes: un currículo de codificación y razonamiento de unas 690 filas (Evol-Instruct, Magicoder, GSM8K, MATH-500), unas 89 filas de voz para dar forma a respuestas habladas y robustez ante errores tipográficos de ASR, unas 61 filas de llamadas a herramientas y forma de código que cubren explícitamente las 27 herramientas, y 200 filas de replay del dataset publicado para resistir el olvido catastrófico. La telemetría de usuario está a cero hasta que la aplicación se distribuya. Cada candidato se verifica antes de entrar al pool: el código Python se parsea con `ast`, se descartan prompts por debajo de un umbral de longitud y las llamadas a herramientas deben nombrar una herramienta real con argumentos de tipo objeto; la tasa de aceptación actual ronda el 98 %.

El modelo base emite razonamiento envuelto en etiquetas think antes de la respuesta y produce llamadas a herramientas en formato XML con etiquetas function y parameter, aunque también genera ocasionalmente llamadas en estilo JSON; ambas formas se aceptan. El adaptador se reemplaza solo si la nueva generación no empeora la puntuación del incumbente en una puerta de evaluación fija.

## Capacidades

- Llamada a funciones sobre 27 herramientas de escritorio: clima, bolsa, criptomonedas, archivos, búsqueda de código, renderizado de UI, control de ventanas y portapapeles, temporizadores y estado del sistema.
- Generación y reparación de código en Python y otros lenguajes.
- Razonamiento paso a paso en matemáticas y problemas de lógica (entrenado con GSM8K y MATH-500).
- Modo de voz: respuestas cortas, sin markdown y con números escritos como se pronuncian, pensadas para síntesis de voz.
- Robustez ante errores tipográficos procedentes de reconocimiento automático del habla.
- Llamadas multi-función y composición de varias herramientas en una misma respuesta.
- Razonamiento multi-paso con etiquetas think antes de la respuesta final.
- Capacidades multilingües: limitadas al inglés; el resto de idiomas queda fuera del alcance declarado.

## Casos de uso

- Asistente de escritorio local: el adaptador invoca herramientas del sistema (clima, estado del sistema, temporizadores) desde una app Windows que se ejecuta íntegramente en la máquina del usuario, sin enviar datos a la nube.
- Automatización de consultas de mercado: peticiones como el precio de una acción o una criptomoneda se traducen en llamadas a las herramientas correspondientes con argumentos tipados, lo que permite integrarlas en un panel de escritorio.
- Modo de voz manos libres: las respuestas en formato hablado, sin markdown y con números pronunciables, se envían directamente a un motor TTS sin postprocesado adicional.
- Búsqueda y navegación de código en el escritorio: la herramienta de búsqueda de código junto con la capacidad de generación permite localizar fragmentos y proponer reparaciones dentro del editor del usuario.
- Gestión de archivos y portapapeles asistida: el modelo propone la operación y explica el resultado, mientras la aplicación aplica los permisos; útil para flujos de organización de documentos con revisión humana.
- Corrección de errores de dictado: la robustez ante erratas de ASR permite usar el modelo como capa de interpretación de intenciones cuando la transcripción de voz llega con errores.
- Prototipado de agentes con tool calling: sirve como banco de pruebas para pipelines de function calling con 27 herramientas reales y un formato de llamada XML documentado.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Referencia |
|---|---|---|
| Held out (formulacion distinta al entrenamiento) | 19/19 (100,0 %) | generalizacion |
| Visto en entrenamiento | 19/19 (100,0 %) | memorizacion |
| Total | 38/38 (100,0 %) | base: 68,4 % (+31,6 pts) |
| Velocidad en 2 x Tesla T4, 4-bit | 5,8 tokens/s; 9,62 s por tarea | no disponible |

El propio autor advierte que la evaluacion es una prueba de humo sobre un conjunto fijo y pequeno, no una encuesta representativa: la puntuacion perfecta en filas vistas en entrenamiento mide memorizacion y no demuestra capacidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se evaluó en 4-bit sobre 2 x Tesla T4 (16 GB cada una); el modelo base de 9B en 4-bit requiere aproximadamente 6-7 GB de VRAM, aunque este dato no está confirmado en la información disponible.
- GPU recomendadas: Tesla T4 (configuración de referencia), A100 y H100 para mayor throughput; RTX 4090 viable para el modelo base cuantizado.
- Cabe en GPU de consumo: sí, en principio con cuantización de 4 bits en tarjetas de 8 GB o más, aunque no hay cifras oficiales publicadas.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), llama.cpp/Ollama mediante la build GGUF publicada en repositorio separado, y vLLM/TGI para el modelo base con el adaptador fusionado.
- Latencia y throughput: 5,8 tokens/s y 9,62 s por tarea en 2 x T4 con cuantización de 4 bits, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISION-Ornith-1.5-9B | 9B (base) + LoRA | no disponible | Asistente de escritorio con 27 herramientas | MIT | Hugging Face (adaptador + GGUF) |
| ornith-ai/Ornith-1.5-9B | 9B | no disponible | Modelo base generalista | MIT | Hugging Face |
| Alternativas de 9B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre unas pocas horas diarias de cómputo en 2 x T4: es una actualización continua pequeña, no preentrenamiento, y no añade conocimiento nuevo al modelo.
- El pool de entrenamiento está dominado por currículos públicos de código y matemáticas; el comportamiento específico de la app VISION es una minoría de la mezcla.
- La evaluación de 38/38 es una prueba de humo sobre un conjunto fijo pequeño; una puntuación alta no garantiza calidad general y una puntuación baja por categoría sí indica una carencia real.
- Solo inglés: cualquier otro idioma queda fuera del alcance declarado.
- El comportamiento de seguridad es instruction-following, no una garantía; la aplicación debe imponer permisos de forma independiente y nunca tratar el juicio del modelo como frontera de seguridad.
- Uso fuera de alcance: consejo médico, legal o financiero; cualquier tarea que exija corrección garantizada sin revisión humana; control autónomo del ordenador (el modelo propone y explica, no hace clic, escribe ni borra por sí solo); sistemas críticos de seguridad.
- Riesgo de alucinación inherente a un modelo de 9B ajustado con LoRA; las llamadas a herramientas pueden referenciar argumentos incorrectos y deben validarse en la aplicación.
- Sin paper ni demo alojada: la única demo es la aplicación de escritorio local de Windows.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B
- Build GGUF: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/SpiritKing/VISION-v2-Agent-Dataset
- Repositorio GitHub: https://github.com/Akilesh8950/VISION
