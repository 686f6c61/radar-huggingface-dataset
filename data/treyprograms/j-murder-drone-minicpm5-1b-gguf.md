# TreyPrograms/J-Murder-Drone-MiniCPM5-1B-GGUF

## Resumen
J-Murder-Drone-MiniCPM5-1B-GGUF es un ajuste fino (LoRA, r=16) del modelo base openbmb/MiniCPM5-1B, publicado por el usuario TreyPrograms en Hugging Face. Se trata de un "fan model" de rol basado en el personaje J de la serie animada *Murder Drones*, cuyo objetivo es que el modelo converse imitando la personalidad del personaje: corporativa, obsequiosa con la jerarquia y desdenosa con sus compañeros. El modelo se distribuye unicamente en formato GGUF, pensado para ejecutarse con llama.cpp, y esta etiquetado como no comercial por el propio autor, pese a que la licencia declarada del repositorio es Apache 2.0.

El entrenamiento se realizo con un dataset muy reducido (193 filas: 115 pares escritos a mano en personaje mas ejemplos generados de matematicas y capitales), durante 8 epocas, con un entrenador propio en PyTorch puro (sin transformers ni peft) sobre una A100 de Colab. No hay informacion sobre parametros totales, longitud de contexto nativa ni idiomas soportados del modelo base en la informacion proporcionada, mas alla de lo que el autor indica: formato de chat ChatML sin modo de razonamiento (bloque think vacio prellenado) y una ventana de contexto sugerida de 2048 tokens en el ejemplo de ejecucion.

Su relevancia es limitada fuera del ambito de la experimentacion con personajes: es un ejemplo de ajuste fino extremadamente ligero sobre un modelo de 1B de parametros, util para estudiar el efecto de LoRA con datasets diminutos y para despliegue en dispositivos muy restringidos, pero no apto para tareas generales de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B; detalles no disponibles) |
| Parametros totales | 1B (segun el identificador del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 2048` |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (repositorio); el autor declara uso no comercial del personaje |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de openbmb/MiniCPM5-1B, un transformer de aproximadamente 1.000 millones de parametros. Sobre el se aplico un LoRA de rango 16 entrenado durante 8 epocas con un dataset de 193 filas: 115 pares conversacionales escritos a mano en el personaje de J, mas ejemplos generados de matematicas y capitales. El entrenamiento se llevo a cabo con un entrenador implementado a mano en PyTorch puro, sin usar las librerias transformers ni peft, sobre una GPU A100 en Google Colab.

El formato de conversacion es ChatML y el modelo funciona en modo "no-think": se prellena un bloque think vacio para que el modelo responda directamente sin deliberacion intermedia. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset original ni si hubo fases de RLHF o DPO. La innovacion tecnica del ajuste es minima: se trata de un LoRA de rango bajo con un dataset muy pequeño, orientado exclusivamente a modificar el estilo de respuesta, no las capacidades del modelo base.

## Capacidades
- Generacion de texto en el registro y personalidad del personaje J (tono corporativo, sycophantic, con referencias a revisiones de rendimiento y terminologia empresarial).
- Conversacion de rol multi-turno en formato ChatML.
- Respuestas directas sin modo de razonamiento (bloque think vacio prellenado).
- Capacidades heredadas del modelo base MiniCPM5-1B (razonamiento, codigo, matematicas) potencialmente degradadas por el ajuste fino de estilo; no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el autor indica explicitamente modo no-think.

## Casos de uso
- **Chatbots de personaje en aplicaciones de entretenimiento**: el modelo esta entrenado especificamente para mantener la personalidad de J en conversaciones multi-turno con formato ChatML, por lo que puede integrarse en demos de rol o fan games sobre *Murder Drones*.
- **Prototipado de personajes con LoRA de bajo coste**: sirve como referencia para investigadores que quieran reproducir el pipeline de ajuste fino con un dataset de ~200 filas y un entrenador PyTorch minimo sobre una A100 de Colab.
- **Despliegue en dispositivos muy restringidos**: al ser un modelo de 1B en GGUF con cuantizaciones Q4_K_M (recomendada para moviles segun el autor) y hasta Q1_0, puede ejecutarse en telefonos o equipos sin GPU dedicada mediante llama.cpp.
- **Pruebas de evaluacion de deriva de estilo**: permite estudiar cuanto cambia el comportamiento de un modelo base de 1B tras un LoRA de rango 16 con pocos datos, comparando respuestas con y sin el adaptador.
- **Generacion de dialogos con estetica corporativa satirica**: el registro "synergistic, quarterly-reviewed" puede usarse para guiones o contenido creativo que parodie la jerga empresarial.
- **Investigacion sobre riesgos de sobreajuste**: con solo 193 filas y 8 epocas, el modelo es un caso de estudio util para medir memorizacion y perdida de capacidades generales en ajustes finos diminutos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,7-1 GB en Q4_K_M para un modelo de 1B; alrededor de 1,1 GB en Q8_0; y 2-4 GB en F16/BF16/F32 (estimaciones basadas en el tamano del modelo, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; el autor menciona ejecucion en telefonos con Q4_K_M.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -m j-Q4_K_M.gguf -c 2048 -t 4 --jinja`), y por extension otros runtimes compatibles con GGUF como Ollama o llama-cpp-python (no mencionados por el autor).
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J-Murder-Drone-MiniCPM5-1B-GGUF | ~1B | No disponible (ejemplo con 2048) | Rol / personaje (LoRA sobre MiniCPM5-1B) | Apache 2.0 (autor declara no comercial) | GGUF en Hugging Face |
| openbmb/MiniCPM5-1B | ~1B | No disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Otros modelos de rol de ~1B en GGUF | No disponible | No disponible | Rol | Variable | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de otros fan models equivalentes en la informacion proporcionada. Frente a MiniCPM5-1B, este ajuste sacrifica generalidad a cambio de un estilo de personaje concreto y anade la distribucion en GGUF con 14 cuantizaciones.

## Limitaciones y advertencias
- **Sesgos**: el personaje esta disenado para ser obsequioso con la jerarquia y desdenoso con companeros, lo que puede producir respuestas con tono condescendiente o servil fuera de contexto.
- **Riesgo de alucinacion**: al ser un ajuste fino con solo 193 filas y 8 epocas sobre un modelo de 1B, es probable la memorizacion de los ejemplos de entrenamiento y la degradacion de capacidades generales (matematicas, codigo, conocimiento factual); no hay evaluaciones publicadas que lo cuantifiquen.
- **Limitaciones de contexto e idioma**: no se especifica la longitud de contexto nativa ni los idiomas soportados; el ejemplo de ejecucion usa 2048 tokens, lo que sugiere un contexto efectivo corto.
- **Restricciones de licencia**: aunque el repositorio declara Apache 2.0, el autor indica explicitamente que el modelo es un fan work no comercial y que el personaje pertenece a Glitch Productions; el uso comercial es dudoso y el autor afirma que lo retirara si Glitch lo solicita.
- **Caveats para produccion**: dataset diminuto y entrenador casero sin transformers ni peft; sin benchmarks ni evaluaciones de calidad; descargas y likes a cero en el momento de la consulta; no apto para tareas generales de produccion.
- **Cuantizaciones extremas**: Q2_0 y Q1_0 degradan la calidad segun el propio autor ("for science").

## Enlaces
- Hugging Face: https://huggingface.co/TreyPrograms/J-Murder-Drone-MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
