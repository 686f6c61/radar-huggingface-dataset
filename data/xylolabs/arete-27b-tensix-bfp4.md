# Xylolabs/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una distribucion cuantizada del modelo NousResearch/Arete-27B, un ajuste fino supervisado de Qwen/Qwen3.8-27B realizado por Nous Research, adaptada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. El modelo conserva la arquitectura completa del original (27.356.728.560 parametros, con capas de atencion, DeltaNet y MLP) pero sustituye los pesos de esas capas por formatos de coma flotante en bloque (block floating point) bfloat4_b y bfloat8_b, propios del hardware Tensix.

La relevancia de esta ficha no reside en el modelo base, sino en el pipeline de cuantizacion: Xylolabs publica dos carpetas de pesos (bfp4 y bfp8) con tamanos empaquetados de 17,596 GB y 30,963 GB respectivamente, junto con una divergencia KL media frente a BF16 de 0,02909 y 0,00071 medidas sobre 16.240 posiciones de texto en ingles y coreano. Esto permite desplegar un modelo de 27B en NPUs Tenstorrent con una perdida de fidelidad cuantificada y verificable, algo poco habitual en el ecosistema de cuantizacion.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio incluye scripts de empaquetado y verificacion (pack_tensix.py, verify_grid.py) bajo la misma licencia. El modelo esta pensado para inferencia de generacion de texto en hardware Tenstorrent, no para GPU convencional, aunque la model card muestra tambien un ejemplo de carga con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion, DeltaNet y MLP (base Qwen3.8-27B via NousResearch/Arete-27B) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion, DeltaNet y MLP; LM head en bfloat8_b (en BFP4) o bfloat8_b (en BFP8); resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json / quant8.json e indice de shards) |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un ajuste fino supervisado (SFT) de Qwen/Qwen3.8-27B, por lo que hereda la arquitectura de este ultimo: un transformer de 27B parametros que combina capas de atencion con capas DeltaNet (mecanismo de atencion lineal recurrente) y bloques MLP. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion tecnica de esta distribucion es la cuantizacion en coma flotante en bloque para Tensix: cada matriz se empaqueta en un formato bfloat4_b o bfloat8_b con un exponente compartido por bloque, de modo que el hardware Tensix puede operar directamente sobre los pesos sin descompresion a bf16. Xylolabs publica la divergencia KL media frente a BF16 (0,02909 para BFP4 y 0,00071 para BFP8) sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat, lo que permite evaluar el coste de la cuantizacion de forma objetiva. El repositorio incluye ademas scripts para empaquetar una matriz, verificar el round-trip en dispositivo y ejecutar una demo de generacion de texto sobre tt-metal v0.81.1.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat (apply_chat_template).
- Razonamiento y respuesta a instrucciones heredados del ajuste SFT de NousResearch sobre Qwen3.8-27B.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano; el resto de idiomas no esta documentado.
- Ejecucion en NPUs Tenstorrent Tensix mediante ttnn (bfloat4_b / bfloat8_b) y en transformers con dtype bfloat16.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Se descarga la carpeta bfp4 (17,596 GB) o bfp8 (30,963 GB) y se ejecuta la demo text_demo.py sobre tt-metal v0.81.1, aprovechando el formato nativo del hardware sin conversion a bf16.
- Servicio de generacion de texto en ingles y coreano: la evaluacion KL se realizo sobre estos dos idiomas, por lo que son los escenarios con fidelidad medida frente a BF16.
- Chat multi-turno con plantilla: el ejemplo de la model card usa apply_chat_template con mensajes role/content, adecuado para asistentes conversacionales.
- Validacion de pipelines de cuantizacion: los scripts pack_tensix.py y verify_grid.py permiten comprobar el round-trip de una matriz en dispositivo, util para equipos que integren sus propios modelos en Tensix.
- Investigacion sobre coma flotante en bloque: la comparacion BFP4 vs BFP8 con KL medida sirve para estudiar el compromiso entre tamano y fidelidad en hardware de bajo precision.
- Inferencia en entornos con memoria limitada: la variante BFP4 reduce el peso empaquetado a 17,596 GB frente a los 30,963 GB de BFP8, lo que facilita su ajuste en DRAM de dispositivo.

## Benchmarks y rendimiento

La model card proporciona unicamente la divergencia KL media frente a BF16, no resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.).

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Cobertura de la evaluacion |
|---|---|---|---|
| BFP4 | 17,596 | 0,02909 | 16.240 posiciones, ingles y coreano, plano y chat |
| BFP8 | 30,963 | 0,00071 | 16.240 posiciones, ingles y coreano, plano y chat |

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix con el stack tt-metal (probado con v0.81.1) y ttnn.
- VRAM estimada: no aplica en el sentido de GPU; el peso empaquetado es de 17,596 GB (BFP4) y 30,963 GB (BFP8), que deben caber en la DRAM del dispositivo Tensix.
- GPU recomendadas: no disponible; la model card no documenta ejecucion en GPU. El ejemplo con transformers usa device_map="auto" y dtype bfloat16, pero no se especifican GPUs probadas.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: tt-metal/ttnn (demo models/demos/qwen38_27b_qb2/demo/text_demo.py), transformers (carga de pesos), scripts pack_tensix.py y verify_grid.py.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 (esta ficha) | 27,36B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 214 descargas |
| NousResearch/Arete-27B | 27B (heredado) | no disponible | safetensors BF16 | no disponible en esta ficha | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | 27B (heredado) | no disponible | safetensors | no disponible en esta ficha | Hugging Face (modelo original) |

No se dispone de datos de benchmarks de tarea para comparar rendimiento entre estas variantes; la unica metrica publicada es la KL frente a BF16 del propio modelo cuantizado.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,02909 frente a BF16, superior a la de BFP8 (0,00071); para tareas sensibles a la fidelidad conviene usar BFP8.
- La evaluacion de fidelidad solo cubre ingles y coreano; el comportamiento en otros idiomas no esta medido.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto en la informacion proporcionada.
- El modelo esta orientado a hardware Tenstorrent Tensix; no se garantiza su funcionamiento en GPU convencional ni se documentan GPUs probadas.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en NOTICE y citar NousResearch/Arete-27B.
- El repositorio ocupa 106,0 GB en total al incluir ambas carpetas de formatos; la descarga selectiva con --include es necesaria para evitar transferir todo.
- La model card referencia Qwen/Qwen3.8-27B y un demo qwen38_27b_qb2 en tt-metal v0.81.1; cambios de version en tt-metal pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo
