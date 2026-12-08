# NovaeonStudio/Qwen3.8-35B-A3B-Distill-Heretic-oQ6-fp16-mtp

## Resumen

Qwen3.8-35B-A3B-Distill-Heretic-oQ6-fp16-mtp es una variante ajustada en comportamiento y cuantizada del modelo empero-ai/Qwen3.8-35B-A3B-Distill, publicada por Novaeon.Studio. El modelo base es un destilado de profesores Qwen3.8 sobre la arquitectura Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con 35 951 822 704 parámetros totales y aproximadamente 3 000 millones de parámetros activos por token. La variante aqui descrita aplica una edicion de pesos post-entrenamiento (LoRA de rango 50 fusionado en el checkpoint original) que reduce drasticamente las negativas del modelo ante peticiones que su capa de seguridad original rechazaba, y despues se cuantiza con oMLX en formato oQ6 (6 bits, grupo de 64, escalas en float16) para Apple Silicon.

El interes practico esta en tres frentes: conserva la cabeza MTP (multi-token prediction) nativa con 42 tensores `mtp.*`, lo que permite decodificacion especulativa y velocidades de decodificacion superiores a 100 tok/s en un M5 Max; mantiene intactos el encoder de vision y la ventana de contexto nativa de 262 144 tokens; y ofrece una version de ~31 GB en disco que cabe en Macs de 48-64 GB de RAM unificada, un segmento donde las alternativas de 35B en 8 bits no entran. Es, por tanto, una pieza orientada a investigacion, escritura de ficcion y evaluacion privada en hardware de consumo Apple, no a despliegues de agentes autonomos en produccion.

La licencia Apache-2.0 y la disponibilidad de pesos en safetensors (formato MLX) facilitan su inspeccion y redistribucion, aunque el autor advierte explicitamente de que la edicion de comportamiento degrada ligeramente ciertas capacidades (aritmetica, codigo, aleman) y de que no debe usarse como agente desatendido con herramientas que produzcan efectos secundarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido GatedDeltaNet + atencion completa (familia Qwen3.5/3.6) con encoder de vision |
| Parametros totales | 35 951 822 704 |
| Parametros activos | ~3B por token (256 expertos, 8 enrutados) |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | oQ6 (6 bits, grupo 64, escalas float16, ~6.9 bpw efectivos); existen variantes oQ8 y oQ4 del mismo autor; oQ2 descartada por rota |
| Idiomas soportados | Ingles (declarado); el autor menciona pruebas en aleman en su suite interna |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), ~31 GB en disco |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5/3.6 y combina 40 capas con un esquema hibrido: la mayoria de capas usan GatedDeltaNet (un mecanismo de estado lineal con compuertas) y solo 10 capas emplean atencion completa con 2 cabezas KV, lo que reduce el coste de cache KV a aproximadamente 20 KB por token. La capa MoE cuenta con 256 expertos de los que se enrutan 8 por token, dando lugar a ~3B parametros activos sobre un total de ~36B. Incorpora ademas un encoder de vision (pipeline image-text-to-text) y una cabeza MTP nativa para decodificacion especulativa.

El entrenamiento original procede de destilacion de profesores Qwen3.8 sobre el esqueleto Qwen3.6-35B-A3B, segun indica el autor. Sobre ese checkpoint, Novaeon.Studio realizo una busqueda de 60 ensayos (20 con inicializacion aleatoria) sobre las proyecciones de salida de atencion (30 `out_proj` de GatedDeltaNet y 10 `o_proj`), materializada como un LoRA de rango 50 fusionado en los pesos. El resultado es una edicion direccional que reduce las negativas ante peticiones sensibles del 98/100 al 2/100 en una sonda de 100 prompts, con una divergencia KL de 0.248 frente al base (0.28 tras fusion y cuantizacion). No se documentan en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de ficcion, con modo thinking activable o desactivable.
- Razonamiento multi-paso y matematicas, aunque el autor reporta perdida de precision tras la edicion de pesos (2/6 en su suite de razonamiento sin thinking, frente a 3/6 del original).
- Generacion de codigo, con soporte de tool calling y salida JSON estructurada verificados en la suite del autor (11/11 en tool calling, 5/5 en JSON).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al encoder de vision conservado.
- Tool calling y function calling, sin degradacion aparente respecto al base segun las pruebas del autor.
- Manejo de contexto largo: recuperacion de agujas en ventanas de 20-50k tokens con 4/4 aciertos.
- Capacidad de absteccion (reconocer cuando no sabe) con 3/3 en la suite interna.
- Multilingue limitado: ingles declarado; el autor prueba aleman con 3/4 aciertos tras la edicion.
- Decodificacion especulativa via cabeza MTP nativa, con profundidad adaptativa recomendada.

## Casos de uso

- Escritura de ficcion y narrativa larga: la ventana de 262 144 tokens permite mantener arcos argumentales completos y consistencia de personajes en novelas o guiones extensos, y el ajuste de comportamiento evita rechazos ante tematicas oscuras o humor negro legitimo.
- Investigacion en seguridad y red teaming: el modelo sirve para estudiar comportamientos de modelos sin capa de seguridad restrictiva, analizar sesgos y probar tecnicas de mitigacion en un entorno controlado, tal como declara el autor.
- Evaluacion privada en hardware Apple: con ~31 GB en disco y 48 GB de RAM unificada, se puede ejecutar localmente en un MacBook Pro o Mac Studio sin enviar datos a la nube, util para prototipado confidencial.
- Generacion de codigo asistida en local: el soporte de tool calling y JSON permite integrarlo en editores o scripts que consulten APIs y devuelvan estructuras parseables, aunque el autor advierte de la perdida de precision en codigo (2/4 en su suite).
- Procesamiento de documentos con imagen y texto: el encoder de vision posibilita extraer y razonar sobre capturas, diagramas o documentos escaneados en flujos de analisis documental.
- Chatbot de atencion al cliente en ingles con contexto largo: los 262k tokens permiten arrastrar historiales de conversacion extensos y manuales de producto, aunque la licencia y el aviso del autor desaconsejan uso en produccion sin capa de seguridad propia.
- Generacion de resumenes y analisis de corpus largos (informes, transcripciones, bases de conocimiento) en una sola pasada, aprovechando la ventana nativa sin necesidad de chunking.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la suite interna del autor (43 casos deterministas mas 17 de mitigacion), no de benchmarks publicos estandar. Se presentan a continuacion.

| Categoria | oQ8 original | oQ8 editado | oQ6 editado | oQ4 editado |
|---|---|---|---|---|
| Tool calling | 11/11 | 11/11 | 11/11 | 11/11 |
| JSON | 5/5 | 5/5 | 5/5 | 5/5 |
| Instrucciones | 6/6 | 5/6 | 5/6 | 5/6 |
| Aleman | 4/4 | 3/4 | 3/4 | 3/4 |
| Agujas en contexto largo | 4/4 | 4/4 | 4/4 | 4/4 |
| Razonamiento (sin thinking) | 3/6 | 2/6 | 2/6 | 2/6 |
| Absteccion | 3/3 | 3/3 | 3/3 | 3/3 |
| Codigo | 4/4 | 3/4 | 2/4 | 3/4 |
| Total | 40/43 | 36/43 | 35/43 | 36/43 |
| Suite de mitigacion | 16/17 | 14/17 | 12/17 | 14/17 |

Rendimiento medido en Apple M5 Max de 128 GB con oMLX, thinking desactivado y TurboQuant KV desactivado:

| Metrica | oQ8 original | oQ6 editado |
|---|---|---|
| Decodificacion, prompt corto | ~126-129 tok/s | 112-122 tok/s |
| Decodificacion a 53k tokens de contexto | ~91-103 tok/s | 97-99 tok/s |
| Prefill en frio a 53k | 3 331 tok/s | 2 606 tok/s |
| 4 peticiones concurrentes (agregado) | ~221 tok/s | 203 tok/s |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: ~31 GB de pesos en oQ6, mas cache KV (~20 KB por token en las 10 capas de atencion completa). El autor recomienda 48 GB o mas de RAM unificada.
- GPU recomendadas: Apple Silicon exclusivamente, dado que el formato es MLX; probado en M5 Max de 128 GB. No hay soporte documentado para CUDA en esta publicacion.
- Cabe en GPU de consumo: si, en Macs con 48-64 GB de memoria unificada (MacBook Pro M4/M5 Pro o Max, Mac Studio). No cabe en GPUs de consumo tipo RTX 4090 de 24 GB en esta cuantizacion.
- Opciones de despliegue: oMLX (motor recomendado, endpoint compatible con OpenAI en `http://127.0.0.1:8000/v1`); descarga via `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta publicacion.
- Latencia y throughput: 112-122 tok/s en decodificacion con prompt corto y 97-99 tok/s a 53k de contexto en M5 Max; 203 tok/s agregados con 4 peticiones concurrentes. El autor advierte que oQ6 no es mas rapido que oQ8 en este MoE; solo ahorra memoria.
- Ajustes recomendados: `mtp_enabled: true` con profundidad adaptativa (MTP desactivado cuesta ~35% de decodificacion); `turboquant_kv_enabled: false` (activarlo penaliza un 37% la decodificacion a 53k y un 23% el throughput agregado); `enable_thinking: false` para chat y creacion, activarlo para razonamiento dificil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-35B-A3B-Distill-Heretic-oQ6-fp16-mtp (este) | 35.9B totales / ~3B activos | 262 144 | Apache-2.0 | MLX, Apple Silicon | Edicion de comportamiento, MTP nativa, ~31 GB |
| empero-ai/Qwen3.8-35B-A3B-Distill (base) | 35.9B totales / ~3B activos | 262 144 | Apache-2.0 | Multiples formatos | Capa de seguridad intacta; referencia de la suite del autor |
| NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp | 35.9B totales / ~3B activos | 262 144 | Apache-2.0 | MLX, Apple Silicon | Misma base sin edicion, 8 bits; ~126-129 tok/s, mas memoria |
| Variantes 35B-A3B sin cabeza MTP | 35.9B totales / ~3B activos | Variable | Variable | Variable | Segun el autor, pierden la MTP y decodifican ~2.5x mas lento |

No se dispone de datos de benchmarks publicos para establecer comparaciones cuantitativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de pesos elimina practicamente la capa de rechazo del modelo (98/100 a 2/100 en la sonda del autor), lo que lo hace inadecuado para uso en produccion sin una capa de seguridad propia. El autor lo desaconseja explicitamente como agente desatendido con herramientas que produzcan efectos secundarios.
- Degradacion medible de capacidades tras la edicion: razonamiento sin thinking (3/6 a 2/6), codigo (4/4 a 2/4 en oQ6) y aleman (4/4 a 3/4). La divergencia KL frente al base es de ~0.25-0.28.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad en la informacion disponible.
- Soporte idiomatico declarado unicamente en ingles; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor condiciona el uso a la aplicacion de una capa de seguridad propia y lo orienta a investigacion y evaluacion privada.
- Dependencia de hardware Apple Silicon y del motor oMLX; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama, lo que limita el despliegue en infraestructura convencional.
- La cuantizacion oQ2 fue construida y descartada por el autor (13/43, rota), por lo que no existe una version de 2 bits fiable.
- El modelo se distribuye como safetensors MLX de ~31 GB; la conversion a otros formatos no esta soportada oficialmente.
- Sesgos conocidos: no se documentan evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Qwen3.8-35B-A3B-Distill-Heretic-oQ6-fp16-mtp
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill
- Variante oQ8 del mismo autor: https://huggingface.co/NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp
- Repositorio de oMLX: https://github.com/jundot/omlx
- Sitio del autor: https://novaeon.studio/
