# Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt es un paquete de pesos cuantizados en formato `.basalt` (v2) del modelo Muse-Glimmer-1.5 30B, publicado por el usuario Provider dentro de su serie "Epigon Delphinus Constellation". El modelo base es un fine-tuning de 30.000 millones de parámetros orientado a rol (roleplay), escritura creativa y dirección de partidas de rol de mesa (TTRPG), con soporte nativo de tool calling para Open Game Master y SillyTavern.

Esta variante concreta, etiquetada como "Basalt", no es un fine-tuning adicional sino una cuantización a NVFP4 (tipo 45, `NVFP4_PLANES`) de los pesos BF16 de la versión Beta v3.3, pensada para GPUs NVIDIA Blackwell (`sm_120`/`sm_121`). Incluye la torre de visión sin modificar y un drafter DFlash 2 para decodificación especulativa por bloques de 16 tokens, lo que según el autor multiplica el rendimiento frente a llama.cpp Q8_0.

Su relevancia radica en que demuestra un flujo de cuantización de precisión muy baja (FP4) con decodificación especulativa integrada para modelos de 30B en una sola GPU de estación de trabajo, algo poco habitual en el ecosistema de pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla si denso o MoE; el nombre "30B" y la ausencia de parámetros activos sugieren denso) |
| Parametros totales | 30B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (`E2M1` con escalas `UE4M3` por bloque de 16, `weight_scale_2` FP32 compartido); normas en BF16; torre de visión en MXFP8/NVFP4 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, 17,98 GiB / 19.307.680.000 bytes); existen también BF16, GGUF y LoRA en la serie |
| Libreria | Basalt v0.9.0+ (verificado en v0.10.0) |
| Hardware objetivo | NVIDIA Blackwell (`sm_120`/`sm_121`) |
| Decodificacion especulativa | DFlash 2, bloques de 16 tokens (`--spec 16`), 1,74 GiB |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5 30B, sobre el que se aplicó un fine-tuning "Uncensored Epigon-Delphinus Beta v3.3" orientado a rol, escritura creativa y Game Master de TTRPG, con reducción de rechazos y de "slop" (clichés y sermonización). Las etiquetas de la model card mencionan DPO, "deslopped" y "uncensored" como técnicas de ajuste, así como tool calling y function calling nativos, pero no se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la metodología exacta de DPO.

La innovación técnica de esta variante Basalt está en la cuantización: 262 matrices (embeddings, `lm_head`, atención `q/gate/k/v/o` y MLP `gate/up/down`) convertidas en GPU a códigos `E2M1` con escalas `UE4M3` en bloques de 16 y búsqueda de escalas por mínimo error cuadrático, más un `weight_scale_2` FP32 compartido por matriz apilada. Las normas centradas se conservan en BF16 byte a byte y los escalares estáticos `input_scale` del MLP se preservan de la release NVFP4 de Meta para la ruta W4A4. La torre de visión y el drafter DFlash 2 se toman sin modificar de los repositorios NVFP4 de Meta. El paquete se verificó con 7/7 secciones `sha256 ok` y 1.673 tensores alineados a 2 MiB.

## Capacidades

- Generación de texto creativo y narrativo: rol, escritura de historias y dirección de partidas de TTRPG (D&D y similares).
- Tool calling y function calling nativos, con salida estructurada limpia (por ejemplo, llamadas XML a herramientas como `pc_attack` con parámetros JSON) sin filtrar respuestas falsas de herramientas al texto.
- Soporte de agentes y razonamiento multi-paso para mecánicas de juego: acciones de combate, tiradas de habilidad y generación de imágenes.
- Capacidad de visión (torre de visión incluida, tomada de la release NVFP4 de Meta).
- Modo de razonamiento configurable (`reasoning_effort="low"` en las pruebas del autor).
- Multilingüe: no disponible (no se especifican idiomas).
- Integración específica con Open Game Master y SillyTavern.
- Orientado a "uncensored": menos rechazos en contenido de ficción y rol.

## Casos de uso

- Dirección de partidas de rol de mesa (Game Master): el modelo mantiene el personaje y la coherencia narrativa a lo largo de aventuras multi-turno, emite llamadas estructuradas a herramientas para combate y tiradas de habilidad, y evita sermonizar o repetir clichés, lo que encaja con el flujo de Open Game Master.
- Rol conversacional en SillyTavern: pensado para sesiones largas de roleplay con personajes persistentes, con reducción de rechazos y de "slop" para mantener el tono de ficción.
- Escritura creativa asistida: generación de narrativa, diálogos y descripciones con menor tendencia a fórmulas repetitivas, útil para borradores de novelas o guiones.
- Generación de imágenes dentro de la partida: el tool calling permite invocar herramientas de generación de imágenes desde la propia narración, con llamadas limpias separadas de la prosa.
- Prototipado de agentes con herramientas: su salida XML estructurada y la baja tasa de fugas de respuestas falsas lo hacen adecuado para pipelines de agentes que requieren parsing fiable de llamadas.
- Inferencia de alto rendimiento en una sola GPU Blackwell: con 17,98 GiB de pesos y decodificación especulativa, permite servir el modelo a velocidades de 233-615 tk/s en una RTX PRO 6000, útil para demos interactivas y entornos de investigación.
- Evaluación de cuantización FP4: como referencia reproducible de un pipeline NVFP4 con verificación de integridad, útil para investigadores que comparan precisión y velocidad frente a Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de velocidad en una RTX PRO 6000 Blackwell Workstation Edition (96 GB VRAM, driver 617.42, cuBLAS 13.8.0):

| Prueba | Resultado |
|---|---|
| Integridad de secciones | 7/7 `sha256 ok`, 1.673 tensores, alineación 2 MiB |
| Velocidad vs. llama.cpp Q8_0 (46,5 tk/s) | 233 tk/s en RP (~5,0×) · 368-615 tk/s en tool calls (~7,9-13,2×) |
| The Butler RP (`reasoning_effort="low"`, `--spec 16`) | 233 tk/s (768 tok en 3,296 s; 555/3360 borradores DFlash 2 aceptados = 3,48 tok/ventana) |
| OGM `pc_attack` (`--spec 16`) | 368 tk/s (512 tok en 1,391 s; 421/1350 borradores = 5,68 tok/ventana; pico de 615 tk/s y 10,25 tok/ventana en los primeros 160 tok) |

## Requisitos de hardware

- VRAM estimada: 17,98 GiB de pesos más la torre de visión y el drafter DFlash 2 (1,74 GiB), por lo que se necesita holgadamente más de 20 GB para inferencia con contexto; el autor lo probó en 96 GB.
- GPU recomendadas: NVIDIA Blackwell con `sm_120`/`sm_121` (por ejemplo, RTX PRO 6000 Blackwell Workstation Edition). El formato `.basalt` está ligado a estas arquitecturas.
- ¿Cabe en GPU de consumo? No hay datos sobre RTX 4090/5090; el requisito de Blackwell y el tamaño de 17,98 GiB sugieren que una GPU de consumo Blackwell de 24-32 GB podría ser candidata, pero no está verificado en la información disponible.
- Opciones de despliegue: Basalt v0.9.0+ (verificado en v0.10.0) con `--spec 16` para decodificación especulativa. Existen variantes GGUF y BF16 de la serie para otros runtimes, pero no se detalla su compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 233 tk/s en RP y 368-615 tk/s en tool calls según las pruebas del autor en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt (este) | 30B | No disponible | 233-615 tk/s en RTX PRO 6000 (autor) | Apache 2.0 | Basalt v2 (`.basalt`) |
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster (BF16) | 30B | No disponible | No disponible | Apache 2.0 | BF16 en Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF | 30B | No disponible | 46,5 tk/s en Q8_0 (referencia del autor) | Apache 2.0 | GGUF |
| NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster (Alpha, misma serie) | 95B totales, 7B activos (MoE) | No disponible | No disponible | Apache 2.0 | GGUF MXFP4, Basalt MXFP4+MTP+Vision, LoRA |
| Gemma-4 12B / E4B / E2B Uncensored-Epigon-Delphinus (Gamma, Delta, Epsilon, misma serie) | 12B / 4B / 2B | No disponible | No disponible | Apache 2.0 | BF16, GGUF, LoRA |

La comparativa se limita a las variantes de la propia serie; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero el ajuste "uncensored" implica una reducción deliberada de rechazos que puede aumentar la probabilidad de contenido sensible o inapropiado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; el modelo está optimizado para ficción y rol, no para precisión factual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar un rendimiento multilingüe o de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets asociados de la serie están bajo CC-BY-ND-4.0, lo que puede afectar a la redistribución de datos derivados.
- Dependencia de hardware: el formato `.basalt` requiere Basalt v0.9.0+ y GPUs NVIDIA Blackwell (`sm_120`/`sm_121`); no es portable a otras arquitecturas sin reconvertir.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-22; no hay evidencia de uso comunitario ni de validación independiente.
- Verificación: las pruebas de velocidad e integridad son del propio autor en una única GPU; no hay réplica independiente.
- El nombre incluye "Uncensored" y "RPG-GameMaster": el modelo no está orientado a tareas generales de asistencia ni a entornos donde se requieran salvaguardas estrictas.

## Enlaces

- Hugging Face: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt
- Modelo base BF16: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Variante GGUF: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Variante LoRA: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Open Game Master: https://opengamemaster.com · https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app · https://github.com/SillyTavern/SillyTavern
- Release NVFP4 de Meta (torre de visión): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Release NVFP4 assistant de Meta (DFlash 2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Variantes de la serie Epigon Delphinus (Alpha, Gamma, Delta, Epsilon): enlaces en la tabla de la model card del repositorio principal.
