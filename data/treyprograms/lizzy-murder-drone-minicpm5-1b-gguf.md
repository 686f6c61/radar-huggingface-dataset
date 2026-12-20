# TreyPrograms/Lizzy-Murder-Drone-MiniCPM5-1B-GGUF

## Resumen

Lizzy-Murder-Drone-MiniCPM5-1B-GGUF es un fine-tune de fans (fan-model) del modelo base openbmb/MiniCPM5-1B, publicado por el usuario TreyPrograms. Se trata de un LoRA de rango 16 entrenado para que el modelo adopte la personalidad de Lizzy, un personaje de la serie animada *Murder Drones* (Glitch Productions): un dron trabajador sarcastico, popular y con energia de animadora. El modelo resuelve un caso de uso muy concreto: roleplay conversacional en personaje con un modelo de ~1B de parametros, empaquetado en GGUF para ejecucion local en llama.cpp.

El entrenamiento se realizo sobre un dataset pequeno (193 filas: 115 pares escritos a mano en personaje, 60 filas generadas de matematicas y 18 de capitales) durante 8 epocas, con un entrenador propio en PyTorch puro sin transformers ni peft, sobre una A100 de Colab. El repo incluye un amplio abanico de cuantizaciones GGUF (desde F32 hasta Q1_0), pensadas para ejecucion en movil o hardware muy limitado. Es relevante ahora como ejemplo de fine-tuning de bajo coste y despliegue en dispositivo, aunque su alcance es estrictamente de fans y no comercial.

El formato de chat es ChatML con bloque think vacio pre-rellenado (etiquetas think), de modo que el modelo responde de forma directa sin deliberacion. La licencia declarada es Apache 2.0 para el modelo base, pero el personaje pertenece a Glitch Productions y el propio autor restringe el uso a ambito no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B; detalles de la base no disponibles en la informacion proporcionada) |
| Parametros totales | ~1B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 2048` |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (base); uso no comercial segun el autor por derechos del personaje |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B, un transformer de aproximadamente 1B de parametros (la model card no detalla la arquitectura interna de la base). Sobre el se aplico un LoRA de rango 16 entrenado durante 8 epocas con un entrenador casero en PyTorch puro, sin usar las librerias transformers ni peft, ejecutado en una GPU A100 de Google Colab. El dataset consta de 193 filas: 115 pares conversacionales escritos a mano en personaje, 60 filas de matematicas generadas y 18 filas sobre capitales, lo que mezcla la personalidad con algo de conocimiento factual basico.

La innovacion tecnica destacable no esta en la arquitectura sino en el flujo de trabajo: fine-tuning de bajo coste con un trainer minimalista y posterior conversion a un espectro completo de cuantizaciones GGUF para llama.cpp. El formato de chat es ChatML con el bloque think pre-rellenado vacio (etiquetas think), forzando respuestas directas sin fase de razonamiento. Las cuantizaciones FP8, Q7_0, Q6_0, Q4_K_XL, Q4_K_L, Q3_K_XL y Q3_0 no se incluyen porque llama-quantize no las soporta.

## Capacidades

- Generacion de texto conversacional en personaje (roleplay de Lizzy) con tono sarcastico y estilo de chat de grupo.
- Respuestas directas sin deliberacion, gracias al bloque think vacio pre-rellenado (etiquetas think).
- Aritmetica basica y conocimiento de capitales, inyectados mediante las 60 y 18 filas adicionales del dataset.
- Conversacion multi-turno en formato ChatML.
- Compatible con endpoints (tag `endpoints_compatible`) y con el flag `--jinja` de llama.cpp.
- Capacidades multilingues: no disponibles (la model card solo documenta contenido en ingles).
- Tool calling, agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional en local: ejecutar el modelo con llama-cli o llama.cpp en un movil o portatil modesto usando Q6_K, obteniendo respuestas en personaje con una ventana de 2048 tokens (valor usado en el ejemplo oficial).
- Chatbot de fans en una web o bot de Discord: el modelo responde como Lizzy en conversaciones multi-turno; su tamano de ~1B permite servirlo en CPU con latencia baja para un publico pequeno.
- Demostracion de fine-tuning accesible: sirve como caso practico de como un LoRA r=16 sobre 193 filas y 8 epocas transforma el estilo de un modelo de 1B con un trainer PyTorch minimo.
- Pruebas de cuantizacion extrema: el repo incluye Q2_0 y Q1_0, utiles para experimentar con el limite de calidad en dispositivos con muy poca memoria ("for science", segun el autor).
- Evaluacion de despliegue en movil: la recomendacion Q6_K para telefonos convierte al modelo en un banco de pruebas de inferencia GGUF en Android/iOS con llama.cpp.
- Generacion de respuestas con tono marcado para prototipos de entretenimiento: util para validar interfaces de chat con personalidad antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de ~1B, las cuantizaciones Q6_K y Q8_0 ocupan del orden de 1 GB o menos, y Q4_K_M alrededor de 0,6-0,8 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; el entrenamiento se hizo en A100 de Colab, pero la inferencia esta pensada para hardware muy limitado.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 2 GB o mas de VRAM; el autor recomienda Q6_K para telefonos y Q8_0 "si tienes espacio".
- Opciones de despliegue: llama.cpp (llama-cli con `-hf` y `--jinja`), y por el formato GGUF, compatible con Ollama, LM Studio y servidores basados en llama.cpp; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles. El ejemplo usa `-c 2048 -t 4` (4 hilos), lo que sugiere ejecucion en CPU.
- Tamano del repo: 16,0 GB en total por incluir todas las cuantizaciones (F32 incluida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lizzy-Murder-Drone-MiniCPM5-1B-GGUF | ~1B | no disponible (ejemplo con 2048) | Roleplay de fans (LoRA) | Apache 2.0 base; no comercial por personaje | GGUF en HF |
| openbmb/MiniCPM5-1B | ~1B | no disponible | Modelo base generalista | Apache 2.0 | HF |
| Otros fine-tunes de roleplay de ~1B en GGUF | ~1B | variable | Roleplay | variable | HF |

La comparativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base openbmb/MiniCPM5-1B, del que este fine-tune hereda arquitectura y licencia.

## Limitaciones y advertencias

- Modelo de fans no oficial: no esta respaldado ni afiliado a Glitch Productions; *Murder Drones* y sus personajes pertenecen a Glitch Productions.
- Restriccion de uso comercial: el autor declara que es trabajo de fans no comercial y que lo retirara si Glitch lo solicita; no usar en productos comerciales.
- Dataset muy pequeno (193 filas): riesgo alto de sobreajuste al estilo y de respuestas repetitivas o fuera de personaje ante temas no cubiertos.
- Riesgo de alucinacion: el conocimiento factual inyectado se limita a 60 filas de matematicas y 18 de capitales; cualquier otra pregunta factual puede producir respuestas inventadas.
- Idiomas: no documentados; el contenido de entrenamiento esta en ingles, por lo que el rendimiento en castellano es incierto.
- Contexto: no documentado; el ejemplo oficial usa 2048 tokens, por lo que conversaciones largas pueden truncarse.
- Cuantizaciones Q2_0 y Q1_0 degradan la calidad de forma significativa segun el propio autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base.
- Repo de 16 GB: descargar el repo completo incluye pesos F32 innecesarios para la mayoria de usos; conviene descargar solo el archivo de cuantizacion deseado.

## Enlaces

- Hugging Face: https://huggingface.co/TreyPrograms/Lizzy-Murder-Drone-MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
