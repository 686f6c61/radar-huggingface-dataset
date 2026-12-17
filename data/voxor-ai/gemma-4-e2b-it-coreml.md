# voxor-ai/gemma-4-e2b-it-coreml

## Resumen

`voxor-ai/gemma-4-e2b-it-coreml` es una conversion a Core ML de `google/gemma-4-E2B-it`, el modelo instructivo de 2.000 millones de parametros efectivos de la familia Gemma 4 de Google. La conversion la publica el usuario `voxor-ai` y su objetivo es ejecutar el modelo en el Neural Engine de Apple (iPhone, iPad y Mac con Apple Silicon) bajo iOS 18 o macOS 15 en adelante, sin depender de frameworks de terceros como llama.cpp.

El paquete se distribuye como cuatro modelos `.mlmodelc` encadenados (`chunk1` a `chunk4`) con pesos en int8 y computo en fp16, tablas de embeddings tambien en int8 con escalas fp16, tablas RoPE y el tokenizador. Incluye funciones especificas para decodificacion especulativa: `verify_qK` verifica 256 tokens y `verify_qS` verifica 8 tokens, con el argmax del token final calculado dentro de `chunk4`.

Su relevancia es practica: permite inferencia local de un LLM instructivo de ~2B en hardware de consumo Apple con una ventana de 4096 tokens y un sliding window de 512, algo util para aplicaciones on-device con requisitos de privacidad. El repositorio ocupa 4,4 GB y los ficheros de mas de 1 MB estan comprimidos con zstd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 4 E2B), empaquetado como Core ML |
| Parametros totales | 2.000 millones efectivos (E2B, segun nomenclatura del modelo base); numero exacto no disponible |
| Parametros activos | no disponible (el modelo base es de tipo E2B, no se detalla si es MoE) |
| Longitud de contexto | 4096 tokens, con sliding window de 512 |
| Tipos de cuantizacion | int8 para pesos y embeddings (escalas fp16), computo fp16 |
| Idiomas soportados | no disponibles en la model card; la evaluacion de precision cubre ingles y aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), con ficheros comprimidos en `.zst` |
| Libreria | coreml |
| Tamano del repositorio | 4,4 GB |
| Requisito de sistema | iOS 18 / macOS 15 o posterior |
| Dimensiones internas | `hidden_states` [1, 1, 1536]; entrada por capa [1, 1, 8960] |
| Embeddings | [262144, 1536] y [262144, 8960], int8 por fila con escalas fp16 |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B-it`, un transformer decoder-only instructivo de la familia Gemma 4. La model card de esta conversion no documenta la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO; toda esa informacion corresponde al modelo base de Google y no se reproduce aqui.

La innovacion tecnica de este paquete es el empaquetado para el Neural Engine: cuatro `.mlmodelc` que se ejecutan en orden, con funciones `decode_q1` (1 token) en los cuatro chunks y `verify_qK` (256 tokens) / `verify_qS` (8 tokens) en los chunks 1 y 2, y `verify_qS` en los chunks 3 y 4. El chunk 4 termina en el argmax del token id por posicion, lo que habilita decodificacion especulativa verificando 8 tokens por paso. La precision reportada frente a una cuantizacion Q4_0 del mismo modelo es del 98,3 % de acuerdo greedy en siguiente token (2568 de 2612 tokens) sobre 11 prompts de 27 a 1500 palabras en ingles y aleman; la verificacion de 8 tokens produce el mismo texto que `decode_q1` en 40 de 41 prompts.

## Capacidades

- Generacion de texto autoregresiva en modo instructivo (variante `-it`).
- Decodificacion especulativa integrada mediante las funciones `verify_qS` (8 tokens) y `verify_qK` (256 tokens).
- Ejecucion en el Neural Engine de Apple con pesos int8 y computo fp16.
- Contexto de 4096 tokens con sliding window de 512, adecuado para conversaciones multi-turno moderadas.
- Capacidades multilingues: la model card no las enumera; la evaluacion cubre ingles y aleman.
- Tool calling, function calling, modo thinking, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes on-device en iOS: integrar los cuatro `.mlmodelc` en una app Swift para generar respuestas locales sin salida a red, aprovechando el Neural Engine y el contexto de 4096 tokens.
- Procesamiento de texto privado en macOS: resumen y reescritura de documentos confidenciales en equipos Apple Silicon, con los datos sin abandonar el dispositivo.
- Autocompletado y generacion en editores nativos: usar `decode_q1` para continuaciones token a token con latencia baja en el Neural Engine.
- Decodificacion especulativa en produccion: emplear `verify_qS` para verificar 8 tokens por paso y reducir el numero de invocaciones al modelo, manteniendo la misma salida que `decode_q1` en 40 de 41 prompts evaluados.
- Prototipado de apps de chat multilingue (ingles y aleman como minimo): conversaciones multi-turno dentro del sliding window de 512 tokens por capa.
- Evaluacion comparativa de cuantizaciones: usar la referencia de acuerdo del 98,3 % frente a Q4_0 para validar conversiones propias a Core ML.
- Clasificacion y extraccion de informacion en pipelines locales: prompts cortos con salida determinista (greedy) para tareas de etiquetado o extraccion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son los de fidelidad de la conversion:

| Metrica | Resultado |
|---|---|
| Acuerdo greedy con Q4_0 del mismo modelo | 98,3 % (2568 / 2612 tokens) |
| Prompts evaluados | 11 (27 a 1500 palabras, ingles y aleman) |
| Equivalencia `verify_qS` vs `decode_q1` | 40 de 41 prompts con texto identico; 1 diferencia en un empate cercano |

## Requisitos de hardware

- VRAM/almacenamiento: repositorio de 4,4 GB; los pesos se cargan en int8 con computo fp16, por lo que la huella en memoria es del orden de los 2-3 GB mas overhead de Core ML (estimacion, no dato publicado).
- GPU/accelerator recomendado: Neural Engine de Apple con iOS 18 o macOS 15 o posterior; no se especifica el chip minimo.
- Cabe en hardware de consumo Apple (iPhone, iPad y Mac con Apple Silicon); no aplica a GPU NVIDIA/AMD.
- Opciones de despliegue: Core ML directamente; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles. La decodificacion especulativa con `verify_qS` (8 tokens) esta disenada para reducir el numero de pasos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `voxor-ai/gemma-4-e2b-it-coreml` | 2B efectivos | 4096 (sliding 512) | Core ML int8 | Apache 2.0 | Conversion para Neural Engine, decodificacion especulativa |
| `google/gemma-4-E2B-it` | 2B efectivos | no disponible | safetensors (presumible) | Apache 2.0 | Modelo base original de Google |
| Cuantizacion Q4_0 del mismo modelo | 2B efectivos | no disponible | GGUF (Q4_0) | Apache 2.0 | Referencia de precision usada por el autor (98,3 % de acuerdo) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma del modelo base; deben consultarse en la ficha de `google/gemma-4-E2B-it`.
- El contexto efectivo esta acotado a 4096 tokens con sliding window de 512; tareas que requieran memoria de largo alcance por capa no son adecuadas.
- Solo se ha evaluado la fidelidad en ingles y aleman; el comportamiento en castellano no esta verificado en esta conversion.
- Los ficheros de mas de 1 MB estan comprimidos con zstd y deben descomprimirse antes de usarse; un empaquetado incorrecto rompe la carga.
- Requiere iOS 18 / macOS 15 o posterior; no funciona en versiones anteriores ni fuera del ecosistema Apple.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE` incluidos en el repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La fecha de creacion (2026-11-09) y actualizacion (2026-12-02) son las registradas en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/voxor-ai/gemma-4-e2b-it-coreml
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
