# RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon

## Resumen

HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon es una cuantizacion GGUF del modelo Spellbreak-Qwen4-35B-A3B-uncensored-v2, publicada por RagingGirlAI, disenada para ejecutar un modelo MoE de gran tamano en equipos con 16 GB de memoria, principalmente portatiles con SoC Qualcomm Snapdragon X y Linux ARM64. El modelo base es una variante "abliterated" y sin censura de Qwen4-35B-A3B, con arquitectura MoE (35B parametros totales, 3B activos segun la nomenclatura del nombre) y capacidad multimodal de imagen y texto.

La propuesta tecnica es relevante porque combina tres elementos poco habituales: una cuantizacion agresiva IQ2_S con una tabla n-gram de 11,5 GB que se mantiene en SSD en lugar de RAM, un motor propio (HexaDragon) que reparte la inferencia entre CPU y NPU del Snapdragon, y un proceso de cuantizacion guiado por un agente de auto-mejora recursiva (RSI). El resultado es un paquete de 24,0 GB en repositorio que, con `--lazy-mode on`, fija solo 3,1 GB de RAM y permite servir el modelo con llama.cpp en hardware de consumo ARM.

El modelo se publica bajo licencia Apache 2.0, unicamente en ingles, y esta orientado a inferencia local y on-device, no a despliegues en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), multimodal imagen-texto |
| Parametros totales | 55.518.065.792 (metadatos del Hub; nomenclatura comercial 35B) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de la model card) |
| Tipos de cuantizacion | IQ2_S (modelo principal) y Q8_0 (proyector de vision) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior), mas fichero `.hd16` para el motor propio y `mmproj` para vision |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, en su variante v2 "uncensored" y "abliterated" publicada por el usuario spellbreak. La cuantizacion realizada por RagingGirlAI reduce el modelo a IQ2_S y lo divide en dos ficheros GGUF: el modelo principal (11,6 GB) y una tabla n-gram (11,5 GB) que el propio llama.cpp localiza automaticamente en la misma carpeta y que, con `--lazy-mode on`, permanece en SSD en lugar de cargarse en RAM. Se incluye ademas un proyector de vision `mmproj` en Q8_0 (0,6 GB) y un modelo draft de 0,2 GB para decodificacion especulativa en el motor HexaDragon.

La receta de cuantizacion proviene de un proceso de auto-mejora recursiva (RSI): un agente construye una version, la mide y genera la siguiente. La receta aplicada es la del build `RSI16-486` del modelo hermano Qwen4-35B-A3B Chiseled; segun la model card, este modelo no tuvo RSI propio porque tecnicamente es el mismo modelo y solo se verifico brevemente. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El motor HexaDragon (v1 y v2) es un runtime propio escrito en Rust que usa CPU y NPU del Snapdragon X de forma conjunta bajo Linux (Omarchy). La version v2 lee los GGUF; la v1 usa un formato propio. La version para Windows (`engine-windows`) esta vacia y el autor solicita colaboracion para portarla.

## Capacidades

- Generacion de texto conversacional en ingles con ventana de contexto de 32.768 tokens.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B.
- Capacidad multimodal imagen-texto mediante el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Modo sin censura (abliterated/uncensored): el modelo no aplica salvaguardas de contenido.
- Decodificacion especulativa mediante modelo draft en el motor HexaDragon.
- Ejecucion on-device en Snapdragon X con reparto CPU/NPU y gestion de memoria por capas (SSD/RAM).
- Compatibilidad con llama.cpp b13489 o superior como runtime generico.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de programacion local en portatil Snapdragon: el modelo se sirve con `llama-server` y un agente de codigo (OpenCode, Claude Code, Codex) se conecta a la API local, aprovechando los 32.768 tokens de contexto para mantener el contexto del repositorio.
- Analisis de imagenes en dispositivo: con el proyector `mmproj` se pueden enviar capturas de pantalla o documentos escaneados al modelo sin salir del equipo, util en entornos con requisitos de privacidad.
- Prototipado de agentes autonomos en ARM64: el modelo puede actuar como cerebro de un agente local en Linux ARM64, con la ventaja de no depender de API externas.
- Investigacion sobre cuantizacion extrema: el paquete IQ2_S con tabla n-gram en SSD sirve como caso de estudio reproducible para medir el impacto de cuantizaciones de 2 bits en modelos MoE.
- Desarrollo de motores de inferencia hibridos CPU/NPU: el codigo fuente de HexaDragon v2 se distribuye junto al modelo y sirve como referencia para implementar reparto de carga entre CPU y NPU en Snapdragon.
- Evaluacion de modelos sin censura en entornos controlados: para pruebas de robustez, red-teaming o generacion de contenido que los modelos alineados rechazan, siempre en un entorno aislado y con supervision.
- Despliegue en equipos de 16 GB de RAM: como alternativa a modelos densos de 7-8B cuando se necesita mayor capacidad de razonamiento a costa de velocidad, gracias a los 3B parametros activos del MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las mediciones completas se realizaron con el modelo hermano Chiseled y que este modelo solo se verifico brevemente, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- RAM fija: 3,1 GB medidos bajo Linux con `--lazy-mode on`.
- RAM recomendada: 16 GB para el paquete de 16 GB; existe una variante de 32 GB publicada por el mismo autor.
- Almacenamiento: 24,0 GB de repositorio; la tabla n-gram (11,5 GB) permanece en SSD y el modelo principal (11,6 GB) se carga en RAM en la medida en que haya espacio.
- GPU/NPU: disenado para SoC Qualcomm Snapdragon X (CPU + NPU). No se documenta soporte para GPU NVIDIA o AMD en el motor propio; llama.cpp generico puede usar GPU si esta disponible, pero no hay datos de rendimiento.
- No cabe en GPU de consumo convencionales de 8-12 GB en su configuracion completa; con cuantizacion IQ2_S y descarga parcial a SSD podria ejecutarse en equipos x86 con 16 GB de RAM, aunque el autor no lo garantiza.
- Opciones de despliegue: llama.cpp (b13489 o superior) via `llama-server`; motor HexaDragon v2 (Linux/Omarchy, ARM64); motor ToRc recomendado por el autor para uso amigable; motor HexaDragon v1 con formato propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon | 55,5B totales / 3B activos | 32.768 | Apache 2.0 | GGUF en HF, motor propio Linux ARM64 | Cuantizacion IQ2_S, multimodal, sin censura |
| spellbreak/Qwen4-35B-A3B-uncensored | 35B / 3B activos | no disponible | no disponible | HF | Modelo base sin cuantizar |
| RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35B / 3B activos | no disponible | Apache 2.0 | GGUF en HF | Modelo hermano con RSI completo y mediciones |
| RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon | 35B / 3B activos | no disponible | Apache 2.0 | GGUF en HF | Variante para equipos de 32 GB |

No se dispone de datos de benchmarks para comparar rendimiento numerico con alternativas como Qwen2.5-32B, Mixtral 8x7B o Llama 3.3 70B en cuantizaciones equivalentes.

## Limitaciones y advertencias

- Modelo sin censura y abliterated: no aplica salvaguardas; las respuestas pueden ser incorrectas, ofensivas o daninas. No apto para produccion orientada al publico sin filtros adicionales.
- Solo soporta ingles; no hay datos de calidad en castellano.
- La cuantizacion IQ2_S es extremadamente agresiva (2 bits) y degrada la calidad respecto al modelo base; no se han publicado mediciones de esa degradacion para este modelo concreto.
- La tabla n-gram de 11,5 GB debe permanecer en SSD; si se fuerza a RAM, el consumo de memoria se dispara y puede impedir la ejecucion en equipos de 16 GB.
- El motor HexaDragon v1 usa un formato propio incompatible con los GGUF; hay que leer la guia correspondiente para no mezclar ficheros.
- El motor para Windows no existe todavia; el soporte se limita a Linux ARM64 con Omarchy.
- El proceso RSI no se ejecuto para este modelo; solo se reutilizo la receta de Chiseled y se verifico brevemente, por lo que la calidad de la cuantizacion no esta medida de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin salvaguardas puede tener implicaciones legales y eticas que el usuario debe evaluar.
- Riesgo de alucinacion propio de modelos de 3B parametros activos en tareas de razonamiento complejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon
- Modelo base: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Modelo hermano Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Variante 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon
- Motor ToRc (recomendado por el autor): https://github.com/Rendeverance/ToRc
- Motor HexaDragon v2 (Linux/Omarchy): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/tree/main/engine-omarchy-v2
- Motor HexaDragon v1: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/tree/main/engine-omarchy-v1
- Directorio Windows (vacio): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/tree/main/engine-windows
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/blob/main/LICENSE
- Creditos: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/blob/main/NOTICE
- Foro de discusion: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/discussions
- Omarchy (Linux): https://omarchy.org
