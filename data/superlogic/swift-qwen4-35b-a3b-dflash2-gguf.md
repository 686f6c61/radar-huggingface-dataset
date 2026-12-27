# SuperLogic/Swift-Qwen4-35B-A3B-Dflash2-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Dflash2-GGUF es un empaquetado en formato GGUF del modelo Swift-Qwen4-35B-A3B (desarrollado por UkisAI), una variante de Qwen4-35B-A3B optimizada para razonamiento con menor consumo de tokens de pensamiento. El repositorio, publicado por SuperLogic, no aporta pesos nuevos: reorganiza los pesos cuantizados GSQ-RCO IQ3_XXS en una disposicion "trunk-40" y anade una cabeza borrador DFlash2 y un perfil de enrutamiento de expertos para el motor de inferencia Flash2.

El modelo es un MoE de 35.037.607.040 parametros totales con aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B), diseniado para ejecutarse en GPU de portatil con 8 GB de VRAM mediante decodificacion especulativa y una cache de expertos por capas. Su relevancia actual reside en la combinacion de un modelo de 35B en un entorno de 8 GB con contexto de 262.144 tokens, algo poco habitual en ese rango de memoria.

La licencia es Apache 2.0 y los idiomas declarados son ingles y chino. Las velocidades publicadas (~110 tok/s en chat, ~200 tok/s en edicion de codigo) solo se alcanzan con el motor propietario Flash2; en llama.cpp, Ollama o LM Studio los pesos se cargan pero rinden a velocidad estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), variante de Qwen4-35B-A3B |
| Parametros totales | 35.037.607.040 (35B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 262.144 tokens (entrenado); 300K declarados en el build Dflash2 |
| Tipos de cuantizacion | IQ3_XXS (pesos troncales, GSQ-RCO), IQ4_NL (tabla PLE / n-gram), q4_0 (cabeza borradora DFlash2), BF16 (proyector de vision) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout trunk-40 + packs), mas .pack y .bin para el motor Flash2 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de arquitectura MoE con 35B parametros totales y ~3B activos por token. Swift es un derivado de UkisAI entrenado para eficiencia de razonamiento: segun la model card original, reduce un 54,2% los tokens de pensamiento (mediana en Terminal-Bench 2.1) y fue entrenado para un esfuerzo de razonamiento `xhigh`. Se reportan mejoras frente al modelo base de +7,0 pp en Terminal-Bench, +7,1 pp en LiveCodeBench y +1,3 pp en AIME 2026.

Sobre esa base, SuperLogic empaqueta los pesos en un layout trunk-40 que el motor Flash2 lee de forma nativa, anadiendo una cabeza borradora DFlash2 (cuantizada a q4_0, seleccion sel4), un perfil de enrutamiento de expertos por capas (40x256) y un drafter de copia de 24 gramos con ventana WIN 16. La decodificacion especulativa por sufijos (suffix-drafter) es la innovacion clave: acelera la generacion cuando el modelo edita codigo o texto que ya ha visto en el contexto. La cache K/V usa fp16 con 4096 celdas residentes.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el motor de atencion ni innovaciones del tronco Qwen4 mas alla de lo mencionado.

## Capacidades

- Generacion de texto conversacional multirrespo en ingles y chino.
- Razonamiento con modo pensamiento (etiquetas think) y esfuerzo configurable `xhigh`.
- Razonamiento eficiente: menos tokens de pensamiento que el modelo base con mayor puntuacion en benchmarks de codigo, matematicas y agentes.
- Generacion y edicion de codigo, con aceleracion especifica en edicion por copia-pega.
- Razonamiento matematico (referencias a AIME 2026).
- Soporte de agentes y tareas multi-paso (referencias a Terminal-Bench y LiveCodeBench).
- Capacidades de vision mediante el proyector mmproj-BF16 heredado del modelo base.
- Compatibilidad con API OpenAI (chat), Anthropic (messages) y endpoint Responses a traves del servidor del motor Flash2.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistente de programacion en portatil con GPU de 8 GB: el motor Flash2 con DFlash2 permite ~200 tok/s en ediciones de codigo sobre contexto ya visto, adecuado para editar archivos grandes en un portatil RTX 4060 sin depender de la nube.
- Edicion de codigo sobre repositorios extensos: con 262.144 tokens de contexto y 247K tokens vivos ejecutandose a ~111 tok/s, permite mantener un proyecto completo en el contexto y aplicar cambios por copia-pega acelerada.
- Agente de terminal automatizado: entrenado para `xhigh` y evaluado en Terminal-Bench 2.1, encaja en tareas de shell multi-paso con reduccion de tokens de pensamiento.
- Razonamiento matematico asistido: referencia a AIME 2026 lo situa como candidato para resolver problemas de competicion con el modo pensamiento en local.
- Despliegue de API compatible con clientes existentes: el servidor expone rutas OpenAI, Anthropic y Responses, por lo que se integra en clientes que ya hablan con esas APIs sin reescribir codigo.
- Procesamiento de documentos e imagenes: el proyector mmproj-BF16 heredado permite entrada multimodal en ingles y chino, por ejemplo extraccion de datos de capturas o PDFs renderizados.
- Experimentacion con decodificacion especulativa: el layout trunk-40, los packs y la cabeza DFlash2 sirven para estudiar el efecto de suffix-drafters en modelos MoE cuantizados a IQ3_XXS.

## Benchmarks y rendimiento

La informacion disponible incluye cifras de rendimiento del modelo base Qwen4 Dflash2 y del modelo Swift en relacion al base, pero no resultados de benchmarks estandar de Swift-Qwen4-Dflash2-GGUF como MMLU o HumanEval. Las cifras disponibles son:

| Metrica | Valor |
|---|---|
| Terminal-Bench (Swift vs base) | +7,0 pp |
| LiveCodeBench (Swift vs base) | +7,1 pp |
| AIME 2026 (Swift vs base) | +1,3 pp |
| Tokens de pensamiento (Swift vs base, mediana Terminal-Bench 2.1) | -54,2% |
| Velocidad chat/prosa (RTX 4060 Laptop 8 GB, motor Flash2) | ~110 tok/s |
| Velocidad edicion de codigo (copia-pega) | ~200 tok/s |
| Velocidad generacion no-thinking (real session, segun cabecera) | 153,1 tok/s medio, 217,7 tok/s pico a 3 s |
| Acierto de cache de expertos | 94,8% |
| Velocidad con contexto de 300K (247K tokens vivos) | ~111 tok/s |

El autor advierte explicitamente que las cifras de velocidad son el envelope del base Dflash2 y no un benchmark independiente de Swift; ademas, requieren el motor Flash2 y sus flags concretos, no llama.cpp ni Ollama.

## Requisitos de hardware

- VRAM: diseniado para 8 GB de VRAM en GPU de portatil. Los pesos IQ3_XXS de 35B se distribuyen entre RAM/VRAM con cache de expertos por capas; el autor reporta carga y respuesta correcta en una RTX 4060 Laptop de 8 GB.
- GPU de referencia: RTX 4060 Laptop (8 GB, sm_89). No se publican resultados en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: el caso principal documentado es el de una GPU de portatil de 8 GB; en tarjetas de escritorio con mas VRAM cabra con mayor margen, aunque no se reportan cifras.
- Motores de despliegue: el motor Flash2 (repositorio zgsndzq/qwen4-35b-flash2, con binarios Windows `strata.exe`/`strata-vision.exe`, DLLs CUDA y servidor Python) es la unica via documentada para las velocidades publicadas. El fichero `standard/` se carga en llama.cpp, Ollama, LM Studio, Unsloth, Strata o cualquier runtime con soporte Qwen4, pero a velocidad estandar.
- Contexto: configuracion de 262.144 tokens con K/V en fp16 y 4096 celdas residentes; se reporta ejecucion a 247K tokens vivos a ~111 tok/s.
- Latencia y throughput: ~110 tok/s en chat, ~200 tok/s en edicion de codigo, ~300 tok/s en ediciones sobre contexto ya visto, segun el autor. Sin motor Flash2 no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Dflash2-GGUF | 35B / ~3B | 262.144 | ~110 tok/s chat, ~200 tok/s codigo en RTX 4060 8 GB (solo motor Flash2) | Apache 2.0 | Hugging Face + motor externo (Flash2) |
| Swift-Qwen4-35B-A3B (UkisAI, base) | 35B / ~3B | 262.144 | -54,2% tokens de pensamiento, +7,0 pp Terminal-Bench frente a Qwen4-35B-A3B | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B / ~3B | no disponible | referencia de los incrementos de Swift | no disponible | runtime Qwen4 |

No se dispone de comparativas con otros modelos MoE de tamano similar (por ejemplo, Mistral o DeepSeek en el rango 30-40B) en la informacion proporcionada, por lo que la tabla se limita a la familia Qwen4/Swift.

## Limitaciones y advertencias

- Las velocidades de 110/200 tok/s no se obtienen con llama.cpp, Ollama, LM Studio, Unsloth ni Strata: requieren el motor Flash2 y sus flags concretos. En runtimes estandar el modelo rinde a velocidad normal.
- Los ficheros de la raiz (`trunk40`, `packs/`, `dflash2/`, `expert-profile`) no son intercambiables con los shards `standard/`: mezclarlos impide el uso con el motor Flash2 o rompe la carga.
- El fichero `standard/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00002-of-00002.gguf` necesita el shard 1 del repositorio de UkisAI para funcionar.
- Los benchmarks de Swift se refieren al modelo de UkisAI; el autor indica que solo ejecuto pruebas de aplicacion (carga, rutas OpenAI/Anthropic/Responses y respuestas correctas), no un benchmark completo de Swift.
- La cuantizacion IQ3_XXS de un modelo de 35B implica perdida de calidad frente a un BF16; no se publican evaluaciones de degradacion.
- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de razonamiento de 35B; no se reportan tasas medidas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el motor Flash2, su configuracion y los binarios son software externo con su propia licencia no detallada en la ficha.
- El repositorio ocupa 27,7 GB y el proceso de despliegue depende de binarios Windows y DLLs CUDA; el soporte en Linux no se documenta.
- El contexto real utilizable se reporta en 247.000 tokens vivos dentro de una ventana configurada de 262.144, no como contexto completo reservado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperLogic/Swift-Qwen4-35B-A3B-Dflash2-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Motor Flash2: https://github.com/zgsndzq/qwen4-35b-flash2
- Captura de rendimiento no-thinking: https://raw.githubusercontent.com/zgsndzq/qwen4-35b-flash2/main/docs/copydrafter/nonthink-153toks-peak218.png
