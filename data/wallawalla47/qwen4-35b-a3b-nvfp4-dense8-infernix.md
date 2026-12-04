# wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Dense8-Infernix es un artefacto de inferencia empaquetado por wallawalla47 (cuenta no oficial) a partir de la cuantizacion NVFP4 de RadixArk sobre el modelo Qwen4-35B-A3B de Qwen. Se trata de una arquitectura MoE (mixture of experts) multimodal con aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token, disenada para ejecutarse en una unica GPU de consumo RTX 5090 (Blackwell, sm_120a, 32 GB) mediante el motor C++/CUDA propietario Infernix, que mantiene todos los expertos enrutados residentes en VRAM.

El paquete integra en un solo archivo el modelo de texto, su drafter MTP, el drafter DFlash2 de RadixArk, la torre de vision, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas. La tabla n-gram de embeddings por capa (PLE) se distribuye como volumen separado en FP8 (20,5 GB), que debe residir en un SSD NVMe. La relevancia actual radica en que demuestra la viabilidad de servir un MoE multimodal de 35B con decodificacion especulativa a velocidades superiores a 270 tok/s en hardware de consumo, algo impensable hace pocos anos.

El autor advierte explicitamente que se trata de trabajo hobby generado en gran parte con asistencia de IA (Claude Opus 5.5) y que puede contener inexactitudes. El modelo base Qwen4-35B-A3B y la cuantizacion NVFP4 de RadixArk no han sido publicados en la informacion disponible con sus especificaciones completas, por lo que muchos campos tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer multimodal, con drafter MTP y DFlash2 para decodificacion especulativa |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 799.552 tokens con `--max-context auto` y `--kv-dtype int8` en RTX 5090 (8,3 GiB de KV cache) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, bit-exact de RadixArk), FP8 (proyecciones densas y tabla n-gram), 2 bits (cabezas), INT8 KV cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix) + volumen `.ngram` separado |
| Tamano del artefacto | 24.018.005.248 bytes (24,0 GB) |
| Tamano del volumen n-gram FP8 | 20.480.462.848 bytes (20,5 GB) |
| Tamano del repo | 44,5 GB |
| VRAM de pesos | 19,4 GiB con todos los expertos residentes |
| RAM para tabla n-gram | 19,1 GiB (FP8) o 32,1 GiB (BF16 P12) |
| GPU objetivo | NVIDIA RTX 5090 (Blackwell, sm_120a, 32 GB) |
| Motor de inferencia | Infernix (C++/CUDA), commit `00d2f6052` o posterior de GitHub `main` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE multimodal con PLE (per-layer embeddings) que leen de una tabla n-gram de 160.003.584 filas. El modelo base Qwen4-35B-A3B activa 3B parametros por token sobre 35B totales, lo que reduce drasticamente el coste computacional en inferencia. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal de este artefacto es el empaquetado para el motor Infernix, que combina en un unico archivo el modelo de texto, dos drafters (MTP y DFlash2 de RadixArk) para decodificacion especulativa, la torre de vision y cabezas comprimidas a 2 bits. Las proyecciones densas que el checkpoint mantiene en BF16 se almacenan en 8 bits (de ahi "Dense8"), mientras que los expertos NVFP4 y la tabla n-gram FP8 se conservan bit-exact respecto a RadixArk. Esto permite ejecutar el modelo completo en una sola RTX 5090 manteniendo los 19,4 GiB de pesos en VRAM y reservando el resto para KV cache y drafters.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 799.552 tokens en la configuracion medida.
- Razonamiento y generacion de codigo (heredados del modelo base Qwen4-35B-A3B, sin benchmarks publicados en la informacion disponible).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), con torre de vision integrada en el artefacto.
- Decodificacion especulativa mediante drafter MTP y drafter DFlash2, con velocidades sostenidas de 977-1.000 tok/s en modo drafted.
- Soporte de decodificacion con propuesta de cabeza LM (`--lm-head-draft`).
- Embeddings por capa (PLE) con tabla n-gram de 160 millones de filas para mejorar la representacion de tokens raros.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo en estacion de trabajo: con 799.552 tokens de ventana, el modelo puede mantener conversaciones sobre corpus documentales extensos (manuales, expedientes, bases de codigo) sin truncar, aprovechando la KV cache INT8 de 8,3 GiB que cabe junto a los pesos en una RTX 5090.
- Generacion de codigo asistida en local: el modelo base Qwen4 tiene tradicion en tareas de codigo; este artefacto permite ejecutarlo en una GPU de consumo con throughput drafted de casi 1.000 tok/s, adecuado para autocompletado y refactorizacion en IDE.
- Procesamiento de documentos con imagenes: al ser multimodal (image-text-to-text), puede extraer informacion de capturas, diagramas y formularios escaneados, combinando la torre de vision con el contexto largo para tareas de digitalizacion y extraccion estructurada.
- Prototipado e investigacion de decodificacion especulativa: el artefacto incluye dos drafters y una cabeza de propuesta, lo que lo convierte en una plataforma para medir tasas de aceptacion y comparar estrategias de drafting en hardware Blackwell.
- Servicio de inferencia personal o de equipo pequeno: con `infernix-serve` y un plan JSON, se puede desplegar un endpoint local con throughput alto para uso interno, sin depender de APIs externas ni de GPUs de datacenter.
- Analisis de repositorios y bases de codigo: la ventana de 799K tokens permite cargar arboles de proyecto completos y hacer preguntas transversales (dependencias, patrones, refactorizaciones) manteniendo el contexto en una sola sesion.
- Evaluacion de cuantizacion NVFP4 en produccion: util para equipos que quieran medir el impacto de NVFP4 frente a BF16 en calidad (perplejidad 4,72 reportada) y velocidad antes de adoptar el formato en pipelines propios.

## Benchmarks y rendimiento

La model card reporta mediciones de velocidad y perplejidad del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles:

| Metrica | Este artefacto (Dense8) | Alternativa bit-exact |
|---|---|---|
| Decodificacion plana (tok/s) | 272 | 213 |
| Drafted, problema de palabras (tok/s) | 977-979 | 835-853 |
| Drafted, prompt 2 (tok/s) | 800-804 | no disponible |
| Drafted, prompt 3 (tok/s) | 998-1.000 | no disponible |
| Perplejidad (KV INT8, tabla FP8) | 4,7207 | 4,7195 (BF16 KV) |
| Perplejidad (KV INT8, tabla BF16 P12) | 4,7186 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 19,4 GiB para pesos con todos los expertos residentes; 8,3 GiB adicionales para KV cache INT8 con 799.552 tokens de contexto; espacio adicional para los drafters.
- GPU recomendada: NVIDIA RTX 5090 (Blackwell, sm_120a, 32 GB). Otras tarjetas no han sido probadas segun el autor.
- Cabe en GPU de consumo: si, en RTX 5090. No hay datos de otras GPU de consumo (RTX 4090, 4080, etc.) en la informacion disponible.
- RAM: 19,1 GiB para la tabla n-gram FP8 residente, o 32,1 GiB para BF16 P12; con `--ngram-residency volume` se puede reducir leyendo desde disco a traves de cache.
- Disco: 24,0 GB para el artefacto mas 20,5 GB para el volumen n-gram FP8, ambos en SSD NVMe (lectura en bloques aleatorios de 4 KiB).
- Despliegue: exclusivamente mediante el motor Infernix (`infernix-serve`, `infernix` o el launcher), compilado desde GitHub `main` en commit `00d2f6052` o posterior. No hay release de Windows que lo ejecute aun; el motor compila en Linux pero el autor no lo ha probado alli con este modelo.
- Latencia y throughput: 272 tok/s en decodificacion plana y 977-1.000 tok/s en decodificacion drafted sobre RTX 5090, segun mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (este) | 35B totales / 3B activos | 799.552 tokens (RTX 5090, KV INT8) | 272 tok/s plana; 977-1.000 tok/s drafted | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVFP4-Infernix (bit-exact) | 35B totales / 3B activos | no disponible | 213 tok/s plana; 835-853 tok/s drafted | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (Qwen) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (RadixArk) |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes con los que contrastar parametros, contexto o rendimiento de forma fiable.

## Limitaciones y advertencias

- Artefacto no oficial: el autor advierte que es trabajo hobby generado en gran parte con asistencia de IA y que puede ser incompleto o inexacto.
- Dependencia estricta de Infernix: solo funciona con el motor en commit `00d2f6052` o posterior; versiones anteriores lo rechazan al no reconocer `Qwen4MoeForCausalLM`.
- Sin release de Windows: aunque el autor ejecuta en Windows, no hay binario publicado que lo soporte; hay que compilar desde GitHub.
- Hardware muy especifico: probado unicamente en RTX 5090 (Blackwell, sm_120a); otras GPU no han sido validadas.
- Requiere NVMe: la tabla n-gram se lee en bloques aleatorios de 4 KiB; sin SSD NVMe el rendimiento se degrada.
- RAM elevada: 19,1 GiB (FP8) o 32,1 GiB (BF16 P12) para mantener la tabla n-gram residente, ademas de la cache de prefijos.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- Sin benchmarks estandar: no hay datos de MMLU, HumanEval, GSM8K ni similares, lo que impide comparar calidad con otros modelos de forma objetiva.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a cualquier LLM; la perplejidad de 4,72 no sustituye una evaluacion de sesgos.
- Licencia Apache 2.0: permite uso comercial, pero el NOTICE debe conservarse; el autor incluye un archivo NOTICE con los cambios realizados en la conversion.
- Dos tablas n-gram publicadas con ligeras diferencias en texto greedy: la eleccion de tabla afecta a la aceptacion del drafter segun el prompt.
- El modelo base y la cuantizacion NVFP4 de RadixArk no han sido verificados de forma independiente en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Alternativa bit-exact: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
