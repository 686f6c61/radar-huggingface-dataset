# TreyPrograms/N-Murder-Drone-MiniCPM5-1B-GGUF

## Resumen

N — the friendly murder drone es un fine-tune no oficial de MiniCPM5-1B, un modelo de 1.000 millones de parametros desarrollado por OpenBMB, adaptado por el usuario TreyPrograms para imitar la personalidad del personaje N de la serie animada *Murder Drones*. El modelo se distribuye unicamente en formato GGUF, con cuantizaciones desde F32 hasta Q1_0, pensadas para ejecucion local con llama.cpp en hardware muy limitado, incluidos telefonos moviles.

La adaptacion se realizo mediante LoRA con rango 16 sobre 202 filas escritas a mano con dialogos en personaje, durante 8 epocas, usando un entrenador propio en PyTorch puro sobre una GPU Colab A100. El resultado es un modelo de chat especializado en roleplay con un unico personaje, con formato ChatML y sin modo de razonamiento (bloque think vacio precargado).

Su relevancia es limitada fuera del nicho: se trata de un fan model de uso no comercial, con cero descargas y cero likes en el momento de la consulta, orientado a experimentacion con personajes y a la ejecucion de modelos de 1B en dispositivos de consumo. No esta afiliado ni respaldado por Glitch Productions, propietaria de la serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de MiniCPM5-1B, detalles completos no disponibles) |
| Parametros totales | 1B (segun el modelo base MiniCPM5-1B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens (valor usado en el ejemplo de ejecucion con `-c 2048`; contexto maximo del base no disponible) |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | no disponibles (el entrenamiento LoRA es en ingles) |
| Licencia | Apache 2.0 (modelo base); obra derivada declarada como fan work no comercial |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM5-1B de OpenBMB, un transformer decoder-only de aproximadamente 1.000 millones de parametros. Sobre el se aplico un LoRA de rango 16 con 202 filas de dialogo escritas a mano en personaje, entrenado durante 8 epocas con un entrenador propio en PyTorch puro (sin transformers ni peft) en una A100 de Colab. No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La innovacion tecnica destacable es minima: se trata de un ajuste de estilo conversacional. El formato de chat es ChatML con un bloque think vacio precargado, de modo que el personaje responde directamente sin deliberacion. El autor recomienda Q4_K_M para telefonos y Q8_0 cuando haya espacio disponible. Las cuantizaciones no soportadas por llama-quantize (FP8, Q7_0, Q6_0, Q4_K_XL, Q4_K_L, Q3_K_XL, Q3_0) se excluyen deliberadamente del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles con la personalidad de N: tono alegre, leal, disculpable y ligeramente atormentado.
- Roleplay de un unico personaje con formato ChatML y respuestas directas sin modo de razonamiento.
- Ejecucion local en llama.cpp con soporte de plantilla Jinja (`--jinja`) y modo conversacional (`-cnv`).
- Capacidades heredadas del modelo base MiniCPM5-1B (razonamiento, codigo, matematicas) potencialmente degradadas por el fine-tune, sin datos que lo confirmen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el bloque think se precarga vacio.
- Capacidades multilingues: no disponibles; el dataset LoRA esta en ingles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Roleplay conversacional en local: el modelo gestiona dialogos en personaje con el personaje N en una ventana de 2048 tokens, adecuado para sesiones de chat cortas en aplicaciones de entretenimiento personal.
- Ejecucion en telefonos moviles: con la cuantizacion Q4_K_M recomendada por el autor, un modelo de 1B ocupa pocos cientos de MB y puede ejecutarse en dispositivos moviles mediante llama.cpp.
- Prototipado de chatbots de personaje: sirve como base para experimentar con tecnicas de LoRA y evaluar como un fine-tune pequeno modifica el estilo de un modelo de 1B.
- Educacion en tecnicas de fine-tuning: el repositorio documenta un entrenador PyTorch propio sin transformers ni peft, lo que lo convierte en un ejemplo didactico de pipeline de LoRA manual.
- Pruebas de cuantizacion extrema: la inclusion de variantes Q2_0 y Q1_0 permite estudiar la degradacion de calidad en modelos de 1B bajo cuantizacion agresiva.
- Demostraciones de inferencia local con llama-cli: el comando documentado (`llama-cli -m n-Q4_K_M.gguf -c 2048 -t 4 --jinja -cnv`) permite integrar el modelo en scripts de prueba y comparativas de rendimiento en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 1B en GGUF, las cuantizaciones de 4 bits ocupan del orden de 0,6-0,8 GB y las de 8 bits alrededor de 1-1,2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una A100 de Colab; para inferencia no se especifican GPU, y el autor apunta a telefonos con Q4_K_M.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 2 GB o mas de VRAM, aunque no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: llama.cpp (llama-cli con `--jinja` y `-cnv`); no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ejemplo usa 4 hilos (`-t 4`) y contexto de 2048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| N-Murder-Drone-MiniCPM5-1B-GGUF | 1B | 2048 (ejemplo de ejecucion) | Sin benchmarks publicados | Apache 2.0 (base), fan work no comercial | GGUF en Hugging Face, 0 descargas |
| openbmb/MiniCPM5-1B | 1B | no disponible | no disponible | Apache 2.0 | Modelo base en Hugging Face |
| Otros fine-tunes de personaje sobre modelos de 1B | 1B | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos de rendimiento ni de otros modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el dataset de 202 filas escritas a mano introduce sesgos de estilo y vocabulario propios del personaje.
- Riesgo de alucinacion: no evaluado; los fine-tunes pequenos sobre datasets reducidos tienden a degradar el conocimiento factual del modelo base.
- Limitaciones de contexto e idioma: ventana de 2048 tokens en el ejemplo de ejecucion y entrenamiento exclusivamente en ingles; no hay soporte multilingue documentado.
- Restricciones de licencia: el modelo base es Apache 2.0, pero el personaje pertenece a Glitch Productions y el autor declara explicitamente que es un fan work no comercial, con la advertencia de retirarlo si Glitch lo solicita. No debe usarse comercialmente.
- Caveats para produccion: cero descargas y cero likes en el momento de la consulta, sin evaluaciones de calidad; el autor no garantiza soporte ni mantenimiento; las cuantizaciones Q2_0 y Q1_0 degradan la calidad segun el propio autor.
- El bloque think se precarga vacio, por lo que el modelo no realiza razonamiento deliberativo; no es adecuado para tareas que requieran cadena de pensamiento.
- No esta afiliado ni respaldado por Glitch Productions.

## Enlaces

- Repositorio GGUF: https://huggingface.co/TreyPrograms/N-Murder-Drone-MiniCPM5-1B-GGUF
- Modelo base MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
