# Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantización del modelo de texto de nvidia/Cosmos3-Nano, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer de 8.190.735.360 parámetros (~8,2 mil millones) orientado a generación de texto; esta versión descarta deliberadamente la torre generativa original, el codificador visual, el VAE de vídeo y el tokenizador de audio del modelo multimodal de NVIDIA, conservando únicamente la parte de lenguaje.

La contribución de Xylolabs no es un modelo nuevo, sino un pipeline de cuantización de punto flotante en bloque (block floating point, BFP) implementado con su herramienta tensix-bfp-gptq, que produce pesos en formatos bfloat4_b y bfloat8_b compatibles con las tiles de Tensix y con las librerías tt-metal, ttnn y tt-forge. El repositorio ofrece cuatro carpetas: BFP4 y BFP8, cada una en versión desempaquetada y empaquetada en tiles de Tensix.

La relevancia es doble: por un lado, demuestra que un modelo de ~8B puede cuantizarse a 4 bits efectivos en atención y MLP con una divergencia KL media de solo 0,03028 respecto a BF16; por otro, es uno de los pocos artefactos públicos que permiten ejecutar un LLM de este tamaño sobre hardware Tenstorrent, una alternativa a las GPU de NVIDIA en el segmento de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base nvidia/Cosmos3-Nano, torre de texto); detalles de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atención y MLP, resto bf16; bfloat8_b (BFP8) en atención y MLP, resto bf16; también disponibles variantes empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible en la model card; el conjunto de calibración KL incluye inglés y coreano |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (con metadatos de cuantización quant4.json e índice safetensors); variantes empaquetadas en bytes de tiles Tensix |
| Tamano del repositorio | 42,8 GB |
| Tamano de pesos BFP4 (empaquetado) | 6,397 GB |
| Tamano de pesos BFP8 (empaquetado) | 9,870 GB |
| Divergencia KL media a BF16 (BFP4) | 0,03028 |
| Divergencia KL media a BF16 (BFP8) | 0,00078 |
| Hardware objetivo | Tenstorrent Tensix (tt-metal v0.81.1, ttnn, tt-forge) |

## Arquitectura y entrenamiento

El modelo base Cosmos3-Nano es un transformer de ~8,2 mil millones de parámetros desarrollado por NVIDIA, del que esta ficha solo cubre la torre de texto tras la cuantización. La model card no detalla el número de capas, la configuración de atención, el vocabulario ni la composición del dataset de entrenamiento original; esa información debe consultarse en la model card de nvidia/Cosmos3-Nano. Tampoco se documenta si el modelo base recibió RLHF, DPO u otras fases de alineamiento.

La innovación técnica de esta publicación es el pipeline de cuantización BFP de Xylolabs. Los pesos de atención y MLP se almacenan en formato de punto flotante en bloque (bfloat4_b o bfloat8_b), donde un exponente compartido por bloque de valores se combina con mantisas de 4 u 8 bits. La herramienta tensix-bfp-gptq permite empaquetar los tensores como tiles de Tensix mediante pack_tensix.py y verificar la integridad con verify_grid.py, incluyendo un round-trip opcional contra el dispositivo. Las variantes empaquetadas se validaron tensor a tensor contra las desempaquetadas y son idénticas salvo el signo del cero (-0.0 se carga como +0.0), por lo que heredan las métricas de precisión de las carpetas desempaquetadas.

## Capacidades

- Generación de texto autoregresiva mediante transformers con AutoModelForCausalLM y plantilla de chat (apply_chat_template).
- Conversación multi-turno con formato de mensajes role/content.
- Cuantización selectiva: atención y MLP en BFP4 o BFP8, resto de capas en bf16, lo que permite elegir el equilibrio precisión/tamaño.
- Ejecución sobre Tenstorrent Tensix mediante tt-metal v0.81.1 con la opción --use_hf_rope, y sobre tt-forge a través del plugin PJRT (pjrt-plugin-tt 1.4.0).
- Compatibilidad con el ecosistema Hugging Face (safetensors, transformers, índice de pesos estándar).
- Capacidades multimodales (visión, vídeo, audio) del modelo base: no disponibles en esta versión, que excluye explícitamente el codificador visual, el VAE de vídeo y el tokenizador de audio.
- Tool calling, function calling, modo de razonamiento explícito y otras capacidades avanzadas: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: desplegar un LLM de ~8B en NPUs Tensix usando las carpetas empaquetadas y tensix-runner, como alternativa a GPU en centros de datos con aceleradores Tenstorrent.
- Servicio de chat con plantilla de conversación: el modelo acepta el formato de mensajes de Hugging Face y puede integrarse en un endpoint de generación de texto para asistentes conversacionales, con el coste de memoria reducido que aporta BFP4.
- Evaluación de precisión de cuantización: usar las métricas KL publicadas (0,03028 para BFP4 y 0,00078 para BFP8) como referencia para decidir qué formato emplear en producción según la tolerancia a la degradación.
- Investigación en cuantización BFP: el repositorio y la herramienta tensix-bfp-gptq sirven de base para replicar el pipeline sobre otros modelos y comparar el impacto de bfloat4_b frente a bfloat8_b en atención y MLP.
- Prototipado en tt-forge: ejecutar el modelo a través del plugin PJRT de Tenstorrent para validar flujos de compilación y despliegue en el stack de software de la plataforma.
- Generación de texto en inglés y coreano: el conjunto de calibración KL cubre WikiText-2 y Wikipedia en coreano, lo que sugiere utilidad práctica en ambos idiomas, aunque la model card no declara la lista completa de idiomas soportados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). El único dato cuantitativo disponible es la divergencia KL frente a BF16, calculada sobre 16.272 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| text-bfp4 | 6,397 | 0,03028 |
| text-bfp4-packed | 6,409 | 0,03028 |
| text-bfp8 | 9,870 | 0,00078 |
| text-bfp8-packed | 9,881 | 0,00078 |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: los pesos BFP4 empaquetados ocupan 6,397 GB y los BFP8, 9,870 GB; a ello hay que sumar caché KV (bfp8 en la configuración de ejemplo) y activaciones, cuyo tamaño exacto no se detalla.
- Hardware objetivo principal: NPUs Tenstorrent Tensix, con tt-metal v0.81.1 y la opción --use_hf_rope para tt-transformers.
- Alternativa de ejecución: tt-forge mediante pjrt-plugin-tt 1.4.0 y torch_xla con set_device_type("TT").
- Ejecución en GPU/CPU: la model card muestra un ejemplo con transformers y device_map="auto" en bfloat16, pero no se especifican requisitos de VRAM para ese camino ni garantías de que la cuantización BFP se aplique fuera de Tensix.
- GPU consumer: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: tensix-runner (commit 1cd8d64 o posterior) para las carpetas empaquetadas; tt-metal/tt-transformers para demos de texto; tt-forge para el flujo PJRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card invoca el test simple_text_demo con -k "performance and batch-1" pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 (esta ficha) | 8,19B | no disponible | BFP4/BFP8 para Tensix; safetensors | openmdw-1.1 | Hugging Face, 214 descargas |
| nvidia/Cosmos3-Nano (base) | 8,19B (torre de texto) | no disponible | BF16 original, multimodal completo | openmdw-1.1 (según el modelo base) | Hugging Face (NVIDIA) |
| Cosmos3-Nano-Text-Tensix-BFP8 (variante del mismo autor) | 8,19B | no disponible | BFP8 para Tensix; 9,870 GB | openmdw-1.1 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros fabricantes; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos, el conocimiento y las limitaciones del modelo base nvidia/Cosmos3-Nano, que no se documentan en esta model card.
- Riesgo de alucinación: no evaluado en la información disponible; la degradación por cuantización BFP4 (KL 0,03028) puede amplificar errores en tareas sensibles a la precisión.
- Pérdida de capacidades multimodales: la torre generativa, el codificador visual, el VAE de vídeo y el tokenizador de audio se han eliminado; el modelo solo genera texto.
- Idiomas: la model card no declara la lista de idiomas soportados; la calibración KL solo cubre inglés y coreano, por lo que el comportamiento en castellano no está verificado.
- Contexto: la longitud máxima de contexto no se especifica, lo que impide planificar despliegues con ventanas largas.
- Licencia openmdw-1.1: deben revisarse sus términos para uso comercial; la model card enlaza a un archivo LICENSE en el repositorio, pero no se detallan aquí las restricciones.
- Dependencia de hardware y software muy específicos: Tensix con tt-metal v0.81.1, tensix-runner en un commit concreto y pjrt-plugin-tt 1.4.0; la compatibilidad futura no está garantizada.
- El ejemplo de ejecución con transformers no aclara si la cuantización BFP se aprovecha fuera de Tensix; podría cargarse en bf16 y perder la ventaja de tamaño.
- Repositorio de gran tamaño (42,8 GB) con cuatro variantes de pesos; conviene descargar solo la carpeta necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit referenciado): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- tt-metal v0.81.1: https://github.com/tenstorrent/tt-metal
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia OpenMDW-1.1 (referenciada en la model card): https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmarks del autor (BENCHMARKS.md, referenciado en la model card): no disponible como URL directa en la información proporcionada
