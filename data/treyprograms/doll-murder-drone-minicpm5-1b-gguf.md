# TreyPrograms/Doll-Murder-Drone-MiniCPM5-1B-GGUF

## Resumen

Doll-Murder-Drone-MiniCPM5-1B-GGUF es un fine-tune no oficial del modelo base openbmb/MiniCPM5-1B, publicado por el usuario TreyPrograms en Hugging Face. Se trata de un modelo de rol (fan model) entrenado mediante LoRA para imitar el estilo de conversación de Doll, un personaje de la serie animada *Murder Drones*: respuestas calmadas, precisas, con memoria del contexto y un patrón lingüístico concreto (ruso primero, traducción al inglés entre paréntesis).

El modelo se distribuye exclusivamente en formato GGUF con múltiples niveles de cuantización, pensado para ejecutarse con llama.cpp en hardware muy modesto, incluidos teléfonos. Con 1B de parámetros en el modelo base, el objetivo no es el rendimiento generalista sino la fidelidad al personaje en conversaciones de rol.

Es relevante como ejemplo de fine-tuning ligero y de bajo coste (193 filas de datos, 8 épocas, entrenador propio en PyTorch puro sobre una A100 de Colab) y como caso práctico de despliegue en local con cuantizaciones agresivas. No obstante, su naturaleza de fan model no comercial y la ausencia total de benchmarks lo limitan a uso recreativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B); no se detalla en la model card |
| Parametros totales | 1B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 2048` |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponibles oficialmente; el comportamiento entrenado es ruso con traducción al inglés entre paréntesis |
| Licencia | Apache 2.0 (modelo base); el personaje pertenece a Glitch Productions y el fan model es no comercial |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B (Apache 2.0) y se ajusta mediante LoRA con rango r=16. El entrenamiento se realizó sobre 193 filas de datos: 115 pares escritos a mano en personaje más datos generados de matemáticas y capitales. Se ejecutaron 8 épocas con un entrenador propio en PyTorch puro, sin usar las librerías transformers ni peft, sobre una GPU A100 de Google Colab.

El formato de chat es ChatML con modo "no-think": se prellena un bloque de etiquetas think vacío para que el modelo responda directamente sin deliberación interna. Esta decisión busca que el personaje conteste de forma inmediata y coherente con su carácter. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el interés técnico reside en el pipeline de entrenamiento minimalista y en la conversión posterior a GGUF con llama-quantize.

## Capacidades

- Generación de texto en rol, manteniendo el estilo del personaje Doll (calma, precisión, memoria del contexto).
- Patrón lingüístico específico: respuestas en ruso seguidas de la traducción al inglés entre paréntesis.
- Conversaciones multi-turno con memoria de lo dicho, según el entrenamiento descrito.
- Conocimientos básicos de matemáticas y capitales, incorporados mediante datos generados durante el fine-tuning.
- Modo no-think: respuestas directas sin bloque de razonamiento previo.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües generales.

## Casos de uso

- Rol conversacional en local para aficionados a *Murder Drones*: el modelo reproduce el habla característica del personaje y puede ejecutarse con llama.cpp en un portátil o un móvil usando la cuantización Q4_K_M, que el autor recomienda para teléfonos.
- Chatbots de personaje en demos personales: gracias al formato ChatML y a la ausencia de deliberación (modo no-think), las respuestas son rápidas y adecuadas para interfaces de chat sencillas.
- Pruebas de fine-tuning de bajo coste: sirve como referencia reproducible de un pipeline LoRA de 193 filas entrenado con PyTorch puro sobre una A100 de Colab, útil para quien quiera replicar el método con otro personaje.
- Experimentos de cuantización extrema: el repositorio incluye Q2_0 y Q1_0, pensados explícitamente "para la ciencia", lo que permite estudiar la degradación de calidad en modelos de 1B.
- Evaluación de despliegue en dispositivos móviles: con Q4_K_M y 2048 tokens de contexto, el modelo es un banco de pruebas para medir latencia y consumo en hardware limitado.
- Generación de diálogos de fan fiction: el modelo puede producir intercambios coherentes con el personaje para guiones o relatos amateur, siempre dentro del uso no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1B en GGUF, las cuantizaciones de 4 bits ocupan del orden de 0,6-0,8 GB y las de 8 bits alrededor de 1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no se especifican; el autor entrenó en una A100 de Colab, pero la inferencia está pensada para hardware mucho menor.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM; el autor recomienda Q4_K_M para teléfonos y Q8_0 si hay espacio.
- Opciones de despliegue: llama.cpp (comando de ejemplo: `llama-cli -m doll-Q4_K_M.gguf -c 2048 -t 4 --jinja`); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Doll-Murder-Drone-MiniCPM5-1B-GGUF | 1B | No disponible (ejemplo con 2048) | Sin benchmarks | Apache 2.0 (base); fan model no comercial | Hugging Face, solo GGUF |
| openbmb/MiniCPM5-1B (base) | 1B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| Otros fan models de rol en GGUF | Variable | Variable | Sin benchmarks | Variable, habitualmente no comercial | Hugging Face |

La comparación con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia claro es el modelo base, del que este fine-tune hereda arquitectura y tamaño.

## Limitaciones y advertencias

- Es un fan model no oficial: no está hecho, respaldado ni afiliado a Glitch Productions, y el personaje pertenece a dicha productora.
- Restricción de uso comercial: el autor declara que es trabajo de fans gratuito y no comercial, y que lo retirará si Glitch lo solicita, aunque la licencia del modelo base sea Apache 2.0.
- Riesgo de alucinación: al ser un fine-tune de 1B entrenado con solo 193 filas, la fiabilidad factual fuera del personaje es muy limitada.
- Sesgo de idioma: el comportamiento entrenado fuerza ruso con traducción al inglés entre paréntesis, lo que puede resultar inadecuado para otros usos o idiomas.
- Contexto limitado: no se documenta la longitud máxima; el ejemplo usa 2048 tokens.
- Cuantizaciones Q2_0 y Q1_0 degradan la calidad de forma notable, según el propio autor ("quality suffers, for science").
- Sin métricas de evaluación publicadas: no hay benchmarks que respalden el rendimiento.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/TreyPrograms/Doll-Murder-Drone-MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
