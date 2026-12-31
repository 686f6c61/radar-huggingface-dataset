# prabanta-dev/ZAYA1.5-8B-Diffusion-JNS

## Resumen

ZAYA1.5-8B-Diffusion-JNS es una conversion al formato JNS de los pesos cuantizados de Zyphra/ZAYA1.5-8B-Diffusion, realizada por el proyecto Janas-LLM (autor prabanta-dev) para su motor de inferencia en C, orientado a equipos convencionales con o sin GPU. El modelo subyacente es un transformer con mezcla de expertos (MoE) de aproximadamente 8.000 millones de parametros, con capacidad de llamada a herramientas, razonamiento y decodificacion por difusion mediante cabezas de borrador (draft heads) que proponen y verifican varios tokens por pasada.

La relevancia inmediata es practica: el autor publica verificaciones numericas frente a llama.cpp sobre el mismo archivo GGUF, con coincidencia del token mas probable en 296 de 300 posiciones en CPU, y datos de aceptacion de borradores del 63% en decodificacion greedy (5,2 tokens por pasada frente a 1). No obstante, se trata de una conversion reciente (30 de diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, y con una incompatibilidad declarada con las versiones actuales de Janas y Brebus: requiere compilar la rama `develop` hasta la siguiente release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y decodificacion por difusion con cabezas de borrador |
| Parametros totales | No disponible (denominacion comercial de 8B; el archivo Q4_K_M pesa 5,62 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen), reescrito a JNS; cabezas de borrador en bfloat16 con proyeccion a vocabulario y un lado de la tabla de bajo rango en Q8_0 y el otro en media precision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propietario de Janas-LLM, solo lectura con ese motor); GGUF de origen disponible en Zyphra/ZAYA1.5-8B-Diffusion-GGUF |

## Arquitectura y entrenamiento

El modelo base es de arquitectura transformer con mezcla de expertos: la model card de la conversion menciona explicitamente que "la eleccion de su unico experto por capa se decide en el ultimo bit de una suma", lo que confirma un enrutado sensible por capa con un experto seleccionado. Sobre esa base, Zyphra incorpora un mecanismo de decodificacion por difusion: cabezas de borrador que proponen siete tokens y los verifican en la misma pasada, segun se describe en la ficha de la conversion. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF, DPO u otro metodo de alineamiento.

El trabajo de esta ficha no es un reentrenamiento ni una poda: los pesos son el GGUF Q4_K_M cuantizado por Zyphra, reescrito con la herramienta `gguf2jns` de Janas-LLM en el orden que lee el motor (expertos de cada capa consecutivos, matrices gate y up fusionadas como dos matrices) y con los metadatos transferidos. Las cabezas de borrador originales en bfloat16 se convirtieron con `hf2jns_zaya`, recortando el vocabulario a las 262.147 filas del tokenizador frente a las 262.272 del checkpoint.

## Capacidades

- Generacion de texto autoregresiva y por difusion con borrador de tokens.
- Llamada a herramientas (tool calling) y razonamiento en formato conversacional propio; el autor afirma que "llama herramientas y razona".
- Conversaciones multi-turno gestionadas por su plantilla de chat propia.
- Decodificacion especulativa mediante el archivo opcional de cabezas de borrador (`janas-chat --mtp`).
- Inferencia en CPU, GPU (Arc) y NPU (AI Boost) a traves de Janas-LLM.
- No hay informacion disponible sobre capacidades de vision, audio o multilingues especificas.

## Casos de uso

- Inferencia local en portatiles y equipos sin GPU dedicada: el modelo se distribuye precisamente para "ordinary computers, with or without a GPU", con verificacion en CPU sobre un Intel Core Ultra 9 185H, lo que lo hace adecuado para prototipos y uso personal en hardware de consumo.
- Asistentes conversacionales con llamada a herramientas: el modelo invoca herramientas y razona dentro de su plantilla de chat, por lo que puede integrarse en flujos de agentes sencillos que ejecuten funciones del sistema o APIs locales.
- Aceleracion de generacion en CPU mediante decodificacion especulativa: con `--mtp` y el archivo de cabezas de borrador se midieron 31 pasadas para 160 tokens greedy, frente a 160 pasadas sin borradores, una ventaja directa en tareas de generacion larga en entornos sin acelerador.
- Evaluacion de motores de inferencia alternativos a llama.cpp: el repositorio incluye `llm_eval` y comparaciones de logits con llama.cpp sobre el mismo GGUF, util para equipos que validen la fidelidad numerica de un motor propio antes de adoptarlo en produccion.
- Investigacion sobre decodificacion por difusion y aceptacion de borradores: los datos publicados (63% de aceptacion en greedy, 58% con temperatura 0,8) permiten reproducir y comparar tecnicas de speculative decoding sobre arquitecturas MoE.
- Despliegue en entornos heterogeneos CPU/GPU/NPU: al soportar los tres backends con verificacion de coincidencia de token en cada uno, encaja en portatiles con NPU donde no se quiere depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion publicados son verificaciones de fidelidad frente a llama.cpp y metricas de aceptacion de borradores:

| Prueba | Resultado |
|---|---|
| CPU, token a token, coincidencia del token mas probable con llama.cpp | 296 de 300 |
| CPU, bloques de 64 | 252 de 256 |
| GPU (Arc), bloques de 64 | 251 de 256 |
| NPU (AI Boost), bloques de 64 | 252 de 256 |
| GPU, pasada completa | 296 de 300 (logits identicos bit a bit a los de CPU) |
| Perplejidad de la respuesta (conversacion de 300 tokens) | 1,90, igual que llama.cpp |
| Perplejidad fuera de conversacion (texto crudo, medida con llama.cpp) | 2.600 |
| Aceptacion de borradores, greedy | 132 de 210 (63%), 5,2 tokens por pasada, 31 pasadas para 160 tokens |
| Aceptacion de borradores, muestreo (temperatura 0,8) | 129 de 224 (58%) |

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M en JNS ocupa 5,62 GB; el archivo de borradores, 0,79 GB. Al ejecutarse en CPU el requisito es memoria del sistema, no VRAM.
- GPU recomendadas: no hay datos especificos; el autor verifico sobre una GPU integrada Intel Arc (Core Ultra 9 185H), lo que sugiere que cabe en GPUs de gama media y alta sin problema.
- Cabe en GPU de consumo: si, dado el tamano de 5,62 GB en Q4_K_M, cabe en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: Janas-LLM (formato JNS, requiere build de la rama `develop`); para GGUF, llama.cpp con el archivo de Zyphra/ZAYA1.5-8B-Diffusion-GGUF.
- Latencia y throughput: no se han medido cifras de velocidad para este modelo; el autor lo indica explicitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-JNS | ~8B (MoE) | No disponible | JNS | Apache 2.0 | Conversion nueva, 0 descargas |
| Zyphra/ZAYA1.5-8B-Diffusion-GGUF | ~8B (MoE) | No disponible | GGUF | Apache 2.0 | Original cuantizado de Zyphra |
| Zyphra/ZAYA1.5-8B-Diffusion | ~8B (MoE) | No disponible | safetensors (bfloat16) | Apache 2.0 | Checkpoint original con draft-heads |

No se dispone de informacion sobre modelos alternativos de terceros en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de version: el modelo no funciona con la release actual de Janas y Brebus (2026-12-28) ni anteriores; requiere compilar la rama `develop`.
- Solo lectura con Janas-LLM en su version posterior a 0.2 que entienda la arquitectura `zaya1`.
- Perplejidad muy elevada fuera de conversacion (2.600 segun llama.cpp): el modelo esta pensado para su plantilla de chat, no para texto crudo.
- El enrutado del experto por capa es extremadamente sensible al redondeo ("se decide en el ultimo bit de una suma"), lo que puede afectar a la reproducibilidad entre implementaciones y cuantizaciones.
- No se ha medido la velocidad: el beneficio de los borradores depende de la maquina, ya que cada pasada con borradores procesa dieciseis filas mas.
- Sin datos de sesgo, alucinacion ni idiomas soportados publicados por el autor.
- Licencia Apache 2.0: uso comercial permitido con atribucion; el repositorio original no incluye archivo LICENSE y el texto se ha anadido en esta conversion. La licencia GPL-3.0-or-later de Janas no se aplica a los archivos de pesos.
- El archivo de borradores recorta el vocabulario a 262.147 filas frente a las 262.272 del checkpoint, lo que puede afectar a tokens fuera de ese rango.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabanta-dev/ZAYA1.5-8B-Diffusion-JNS
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- GGUF de origen: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion-GGUF
- Repositorio del motor Janas-LLM: https://github.com/prabanta-dev/janas
- Rama de desarrollo requerida: https://github.com/prabanta-dev/janas/tree/develop
