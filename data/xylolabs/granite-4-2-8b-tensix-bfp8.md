# Xylolabs/granite-4.2-8b-Tensix-BFP8

## Resumen

Granite-4.2-8b-Tensix-BFP8 es una versión cuantizada del modelo base ibm-granite/granite-4.2-8b, publicada por Xylolabs y optimizada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent (tt-metal, ttNN y tt-forge). El modelo conserva la arquitectura y los pesos del Granite 4.2 de IBM en 8.791.592.960 parámetros, pero sustituye parcialmente los tensores de atención y MLP por formatos de coma flotante por bloques (block-floating-point) bfloat8_b y bfloat4_b, que son los formatos nativos que el hardware Tensix procesa con mayor eficiencia.

La relevancia de esta ficha radica en que permite desplegar un modelo de 8B sobre aceleradores Tensix (como los disponibles en las tarjetas Grayskull, Wormhole o el ecosistema Tenstorrent) reduciendo el espacio de almacenamiento de 17,58 GB en BF16 a 10,112 GB en BFP8 o 6,127 GB en BFP4, con una degradación de calidad medible en términos de divergencia KL respecto al modelo original. El repositorio incluye ambas variantes (bfp4 y bfp8) junto con scripts de empaquetado y verificación (pack_tensix.py y verify_grid.py) para validar la conversión a tensores ttNN.

El modelo está pensado para generación de texto multilingüe (12 idiomas: en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. No obstante, al tratarse de una cuantización específica de hardware, su utilidad práctica queda restringida a entornos con NPU Tensix; para GPUs convencionales conviene recurrir a las variantes GGUF o al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura del modelo base Granite 4.2 de IBM) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) en atención y MLP; resto en bf16; también existe variante Q4_K_M para llama.cpp |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e índice safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Granite 4.2 de IBM, un transformer decoder-only de aproximadamente 8,8 mil millones de parámetros. La contribución de Xylolabs no es un reentrenamiento, sino una cuantización post-entrenamiento (PTQ) mediante un esquema de coma flotante por bloques (block-floating-point) compatible con ttNN. Concretamente, las capas de atención y MLP se convierten a bfloat8_b o bfloat4_b, mientras que el resto de tensores permanecen en bf16. El repositorio incluye un fichero quant4.json que especifica, capa por capa, el formato aplicado a cada matriz (por ejemplo, "model.layers.0.mlp.down_proj.weight" con formato bfp8 o bfp4).

La calidad de la cuantización se evalúa mediante divergencia KL frente al modelo BF16, calculada sobre 16.216 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. Los resultados son 0,00487 para BFP8 y 0,13995 para BFP4, lo que sitúa a BFP8 muy cerca del original y a BFP4 en un rango comparable a Q4_K_M de llama.cpp (0,14751). No se especifica en la información disponible si hubo entrenamiento adicional, RLHF o DPO; se trata, por tanto, de una conversión de pesos sin fine-tuning declarado.

## Capacidades

- Generación de texto multilingüe en 12 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino).
- Razonamiento y respuesta conversacional multi-turno, al conservar la plantilla de chat del modelo base.
- Ejecución sobre hardware Tensix mediante ttNN, con tensores en TILE_LAYOUT y memoria DRAM del dispositivo.
- Compatibilidad con transformers para inspección y ejecución en CPU/GPU (cargando el checkpoint bfp8 o bfp4 con dtype bfloat16).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada, aunque el modelo base Granite 4.2 suele incluir estas capacidades; conviene verificar en la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidad de visión o audio: no disponible (el pipeline declarado es text-generation).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en NPU Tensix para inferencia de bajo consumo: el modelo se empaqueta con ttnn.as_tensor en formato bfloat8_b y se ejecuta sobre dispositivos Tenstorrent, lo que permite servir generación de texto en entornos donde no hay GPU convencional y se busca eficiencia energética por vatio.
- Prototipado de asistentes conversacionales multilingües: al soportar 12 idiomas y conservar la plantilla de chat del modelo base, puede utilizarse para construir bots de atención al cliente en español, alemán, francés o japonés, validando primero la calidad con la métrica KL frente a BF16.
- Validación de pipelines de cuantización: los scripts pack_tensix.py y verify_grid.py permiten comprobar que los pesos empaquetados en bfp8/bfp4 se reconstruyen correctamente (round-trip con --device), lo que resulta útil para equipos que desarrollan sus propias toolchains de cuantización.
- Investigación en eficiencia de hardware: comparar la divergencia KL de BFP8 (0,00487) frente a Q4_K_M (0,14751) permite estudiar el compromiso entre precisión y formato en aceleradores Tensix.
- Generación de texto en inglés y coreano con contexto controlado: la evaluación KL se realizó sobre WikiText-2 y Wikipedia coreana, por lo que es un buen banco de pruebas para tareas de modelado de lenguaje en esos idiomas.
- Integración en pipelines de CI para verificar checkpoints cuantizados: el script verify_grid.py puede ejecutarse en integración continua para detectar regresiones en el empaquetado de matrices antes de desplegar en producción.
- Evaluación comparativa de formatos: al incluir bfp4 y bfp8 en el mismo repositorio, permite a un equipo medir el impacto de bajar de 10,112 GB a 6,127 GB en su caso de uso concreto antes de decidir el formato de despliegue.

## Benchmarks y rendimiento

| Modelo / formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BF16 (ibm-granite/granite-4.2-8b) | 17,58 | 0 |
| BFP8 (este repo, bfp8/) | 10,112 | 0,00487 |
| BFP4 (este repo, bfp4/) | 6,127 | 0,13995 |
| Q4_K_M (llama.cpp) | 5,348 | 0,14751 |

La KL se calcula sobre 16.216 posiciones de inglés y coreano (WikiText-2 test y Wikipedia coreana), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio estimado: BFP8 ocupa 10,112 GB empaquetados y BFP4 6,127 GB; el checkpoint BF16 de referencia ocupa 17,58 GB. El repositorio completo pesa 33,5 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (tt-metal, ttNN, tt-forge). El código de ejemplo usa ttnn.open_device y ttnn.as_tensor con DRAM_MEMORY_CONFIG.
- GPU convencionales: el modelo puede cargarse con transformers en bfloat16 (device_map="auto"), por lo que cabría en GPUs con al menos ~18 GB de VRAM para BF16, o menos si se usa la variante bfp8 empaquetada con conversión. No se especifican requisitos oficiales para GPU.
- Cabe en GPU de consumo: no confirmado para las variantes Tensix; la variante Q4_K_M (5,348 GB) sí podría caber en GPUs de 8 GB mediante llama.cpp, aunque esa variante no forma parte de este repositorio.
- Opciones de despliegue: transformers (carga del checkpoint), ttNN/tt-metal (ejecución en Tensix), llama.cpp (solo para la variante Q4_K_M de referencia). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Tensix-BFP8 | 8,79B | No disponible | Apache 2.0 | Hugging Face (181 descargas) | Cuantizado para NPU Tensix; KL 0,00487 (BFP8) |
| ibm-granite/granite-4.2-8b (base) | 8,79B | No disponible | Apache 2.0 | Hugging Face | Modelo original en BF16; referencia de calidad |
| Variante Q4_K_M (llama.cpp) | 8,79B | No disponible | Apache 2.0 | Referenciada en la model card | 5,348 GB; KL 0,14751; orientada a CPU/GPU |

No se dispone de datos de benchmarks estándar para comparar rendimiento cualitativo con alternativas de la misma categoría; la comparación disponible se limita a tamano y divergencia KL.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,13995 frente a BF16, superior a la de BFP8 (0,00487); para tareas sensibles a la precisión conviene usar BFP8 o el modelo base.
- El modelo está optimizado para hardware Tensix; fuera de ese ecosistema su ventaja práctica desaparece y conviene usar el modelo base o variantes GGUF.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinación en la información disponible; se heredan los sesgos del modelo base Granite 4.2 de IBM.
- La longitud de contexto no se especifica en la información proporcionada; debe consultarse la model card del modelo base.
- El soporte de tool calling y de agentes no está confirmado explícitamente para esta variante cuantizada.
- Aunque la licencia es Apache 2.0, deben respetarse las obligaciones de atribución indicadas en el fichero NOTICE del repositorio.
- El repositorio tiene pocas descargas (181) y cero likes, lo que sugiere una validación comunitaria limitada; conviene ejecutar verify_grid.py antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Assets del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
