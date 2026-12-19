# TreyPrograms/Cyn-Murder-Drone-MiniCPM5-1B-GGUF

## Resumen

Cyn — Solver host maid drone es un fine-tune no oficial de tipo fan model del modelo base openbmb/MiniCPM5-1B, desarrollado por el usuario TreyPrograms. Se trata de un LoRA (r=16) entrenado para que el modelo base adopte la personalidad, el estilo narrativo y las muletillas del personaje Cyn de la serie animada *Murder Drones* (Glitch Productions), con un tono que combina cortesía infantil con un complejo de divinidad. El resultado se distribuye únicamente en formato GGUF con múltiples niveles de cuantización, pensados para ejecutarse en llama.cpp.

El modelo no busca ser una herramienta generalista, sino un asistente conversacional de rol (roleplay) con un personaje muy definido: Cyn narra sus acciones entre corchetes ([giggle], [head tilt], [smile]) y responde de forma directa sin deliberación, ya que el formato de chat es ChatML con bloque think vacío pre-rellenado. Es relevante ahora como ejemplo de ecosistema de fan models sobre modelos pequeños: demuestra que con 193 filas de datos (115 pares escritos a mano más datos generados de matemáticas y capitales), 8 épocas y un entrenador propio en PyTorch puro sobre una A100 de Colab se puede especializar un modelo de 1B parámetros para un caso de uso muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B; detalles no disponibles) |
| Parametros totales | No disponible (el nombre del modelo base indica 1B, pero el conteo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa -c 2048 |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (modelo base); el personaje pertenece a Glitch Productions y el fan model es no comercial |
| Formato de pesos | GGUF (safetensors no incluido en el repo) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B, un transformer de aproximadamente 1B parámetros según la nomenclatura del modelo base. Sobre él se aplicó un LoRA con rango 16, entrenado durante 8 épocas sobre un conjunto de 193 filas: 115 pares escritos a mano en personaje más datos generados de matemáticas y capitales. El entrenamiento se realizó con un entrenador propio en PyTorch puro (sin transformers ni peft) sobre una GPU A100 de Colab. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica principal es de formato más que de arquitectura: el chat usa ChatML con un bloque think vacío pre-rellenado, de modo que Cyn responde directamente sin deliberación intermedia. El autor recomienda Q4_K_M para dispositivos móviles y Q8_0 si hay espacio. Las cuantizaciones FP8, Q7_0, Q6_0, Q4_K_XL, Q4_K_L, Q3_K_XL y Q3_0 no se incluyen porque llama-quantize no las soporta.

## Capacidades

- Generación de texto conversacional en rol, con estilo narrativo propio: acciones entre corchetes ([giggle], [head tilt], [smile]).
- Respuestas directas sin modo de razonamiento explícito (bloque think vacío pre-rellenado).
- Capacidades heredadas del modelo base MiniCPM5-1B en matemáticas y conocimiento general, aunque el fine-tune está orientado a roleplay.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas del modelo base no indicados).
- Capacidades especiales (visión, audio, thinking mode): no disponibles; el formato de chat es no-think.

## Casos de uso

- Roleplay conversacional con personaje fijo: el modelo está entrenado específicamente para interpretar a Cyn, por lo que encaja en chats de rol, bots de comunidad o demos interactivas donde se busca una personalidad consistente con muletillas y narración entre corchetes.
- Bots de fans en Discord o foros: al ser un GGUF de 1B parámetros ejecutable con llama.cpp, puede desplegarse en servidores modestos o incluso en local para atender conversaciones de fans de *Murder Drones*.
- Prototipado de personajes con LoRA: sirve como referencia de cómo especializar un modelo de 1B con un dataset pequeño (193 filas) y un entrenador propio en PyTorch, útil para investigadores que quieran replicar el flujo.
- Inferencia en dispositivos móviles o CPU: el autor recomienda Q4_K_M para teléfonos, lo que permite ejecutar el modelo sin GPU dedicada usando llama-cli con -c 2048 y --jinja.
- Experimentos educativos sobre cuantización: el repo incluye desde F32 hasta Q1_0, lo que permite estudiar la degradación de calidad frente al tamaño de archivo en un modelo pequeño.
- Generación de diálogos creativos con estética "eerie-cute": adecuado para guiones, fan fiction o narrativa interactiva donde el tono dulce y perturbador del personaje es el objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~1B parámetros, las cuantizaciones Q4_K_M y Q8_0 son las recomendadas por el autor, pero no se indican cifras de VRAM.
- GPU recomendadas: no disponibles; el entrenamiento se hizo en una A100 de Colab, pero para inferencia no se especifican GPU.
- Compatibilidad con GPU de consumo: el autor indica que Q4_K_M es apto para teléfonos, lo que sugiere que cabe en hardware de consumo y móvil, aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (llama-cli con -m, -c 2048, -t 4, --jinja). El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyn-Murder-Drone-MiniCPM5-1B-GGUF | No disponible (~1B según base) | No disponible (ejemplo con 2048) | Sin benchmarks | Apache 2.0 (base); fan model no comercial | GGUF en Hugging Face |
| openbmb/MiniCPM5-1B (base) | ~1B según nomenclatura | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |
| Otros fan models de rol sobre modelos pequeños | No disponible | No disponible | No disponible | Variable | No disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia claro es el modelo base openbmb/MiniCPM5-1B, del que este fine-tune hereda arquitectura y licencia.

## Limitaciones y advertencias

- Es un fan model no oficial: no está hecho, respaldado ni afiliado a Glitch Productions; *Murder Drones* y sus personajes pertenecen a Glitch Productions.
- Restricción de uso comercial: el autor declara que el fan model es no comercial, aunque la licencia del modelo base sea Apache 2.0. Si Glitch Productions solicita su retirada, el modelo se elimina.
- Riesgo de alucinación: no se han publicado evaluaciones; al ser un fine-tune de rol con datos limitados (193 filas), la fidelidad factual fuera del personaje no está garantizada.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la model card no especifica longitud de contexto ni idiomas soportados; el ejemplo de ejecución usa 2048 tokens.
- Calidad en cuantizaciones extremas: el propio autor advierte que Q2_0 y Q1_0 son "tiny, quality suffers, for science", por lo que no son aptas para producción.
- Conteo de parámetros sin verificar: el tamaño de 1B proviene del nombre del modelo base, no de un conteo verificado; no debe inferirse VRAM a partir de él.
- Repo de 16.0 GB: incluye cuantizaciones de alta precisión (F32, F16, BF16) que pueden resultar excesivas para despliegues ligeros.

## Enlaces

- Hugging Face: https://huggingface.co/TreyPrograms/Cyn-Murder-Drone-MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
