# SmallAICreator/TT01-100B-A10B-GGUF

## Resumen

TT01-100B-A10B es un modelo de lenguaje conversacional de tipo mixture-of-experts (MoE) desarrollado por UltraLabs (bajo el perfil de Hugging Face SmallAICreator). Se construye a partir de Qwen3.5-122B-A10B mediante GRAFT, un metodo propietario de seleccion de expertos que reduce el modelo original de 256 a 208 expertos por capa, y posteriormente se "sana" frente al original y se somete a un ajuste fino conversacional breve. El resultado conserva la mayor parte del conocimiento del modelo base con aproximadamente un 18 % menos de parametros totales, manteniendo unos 10B de parametros activos por token.

El modelo se distribuye exclusivamente en formato GGUF (dividido en shards) para su uso con llama.cpp, con cuantizaciones desde Q4_K_M (63,1 GB) hasta IQ2_XXS (28,5 GB), lo que permite ejecutarlo en configuraciones de hardware muy diversas, incluidas dos GPU T4 de 16 GB. Su relevancia actual radica en que demuestra que la poda selectiva de expertos en modelos MoE de gran tamano puede reducir el coste de inferencia sin degradar significativamente la calidad, y que las cuantizaciones agresivas de 2 bits son viables cuando se protegen las capas de atencion, router y expertos compartidos a mayor precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) derivada de Qwen3.5-122B-A10B, con 208 de 256 expertos por capa |
| Parametros totales | 100.361.177.088 (~100B) |
| Parametros activos | ~10B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M, IQ2_XXS (GGUF dividido en shards) |
| Idiomas soportados | Ingles (etiqueta `en`); el autor advierte de debilidad en idiomas menos comunes en los ficheros de 2 bits |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split GGUFs para llama.cpp) |

## Arquitectura y entrenamiento

TT01 parte del modelo Qwen3.5-122B-A10B (Apache-2.0) y aplica GRAFT, el metodo de seleccion de expertos de UltraLabs, que elimina 48 de los 256 expertos por capa (208 restantes). Tras la poda, el modelo se "sana" (healing) contra el modelo original para recuperar capacidades perdidas y se le aplica un ajuste fino conversacional corto. Las cuantizaciones de los expertos se basan en los quants imatrix de mradermacher del modelo base, y en todos los ficheros las capas de atencion, router y expertos compartidos se mantienen a mayor precision (Q8_0, o Q5_0 en los dos ficheros de 2 bits).

Los datos de healing y del ajuste conversacional incluyen conjuntos abiertos como NVIDIA Nemotron-Post-Training-Dataset-v1, Nemotron-Agentic-v1, Nemotron-SWE-v1, Nemotron-Instruction-Following-Chat-v1 y OpenCodeInstruct (CC-BY-4.0), ademas de FineWeb-Edu, FineWeb-2, FineMath, SmolTalk, Wikipedia, Common Pile, Stack-Edu, Toucan-1.5M, NuminaMath-CoT, OpenAssistant oasst2, CodeFeedback y chats propios de UltraLabs. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO. El modelo es solo texto (sin proyector de vision) y requiere una compilacion de llama.cpp con soporte para Qwen3.5 MoE (`qwen35moe`).

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento (thinking) hibrido: piensa por defecto y puede desactivarse mediante `enable_thinking: false` en los kwargs de la plantilla de chat.
- Razonamiento multi-paso y respuestas directas cuando se desactiva el modo thinking.
- Soporte de tool calling / function calling con el mismo formato que Qwen3.5.
- Capacidades de codigo y matematicas heredadas del modelo base (los datasets de entrenamiento incluyen Stack-Edu, NuminaMath-CoT, CodeFeedback y OpenCodeInstruct).
- Capacidades de agente y seguimiento de instrucciones (datos Nemotron-Agentic-v1 y Nemotron-Instruction-Following-Chat-v1).
- Multilingue limitado: etiqueta oficial `en`; el autor senala debilidad notable en idiomas poco frecuentes con cuantizaciones de 2 bits.
- Identidad configurada mediante la plantilla de chat (linea de sistema "You are TT01, an AI assistant made by UltraLabs"), no aprendida en entrenamiento.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles con modo thinking desactivable para respuestas directas de baja latencia, y su ventana de contexto configurable (el ejemplo usa 16K) permite mantener historial de sesion.
- Generacion de codigo en produccion: soporta tool calling con el formato de Qwen3.5 y puede integrarse en pipelines de CI/CD o asistentes de IDE; los datos de entrenamiento incluyen CodeFeedback y OpenCodeInstruct.
- Agentes autonomos y razonamiento multi-paso: los datasets Nemotron-Agentic-v1 y Nemotron-Instruction-Following-Chat-v1 respaldan flujos de agente con llamadas a herramientas encadenadas.
- Despliegue en hardware modesto: la cuantizacion IQ2_XXS (28,5 GB) cabe en 2x16 GB de GPU (por ejemplo, 2x Tesla T4 a ~21,5 tok/s), lo que permite servir un modelo de ~100B en infraestructura de bajo coste o entornos tipo Kaggle.
- Prototipado e investigacion en local: las cuantizaciones Q3_K_M e IQ3_XXS (41,9-50,9 GB) permiten ejecutar el modelo en estaciones de trabajo de 48-64 GB de RAM/VRAM con llama.cpp.
- Evaluacion de tecnicas de poda de MoE: el modelo sirve como caso de estudio reproducible de GRAFT, con comparativas publicadas frente al Qwen3.5-122B-A10B sin podar en la misma cuantizacion.
- Asistentes de chat en ingles con razonamiento opcional: el interruptor de thinking permite alternar entre respuestas razonadas y directas segun el caso de uso sin cambiar de modelo.

## Benchmarks y rendimiento

MMLU-285 (primeras 5 preguntas de cada una de las 57 asignaturas de MMLU, zero-shot, thinking off):

| Modelo | MMLU-285 |
|---|---|
| Qwen3.5-122B-A10B (original, precision completa) | 89,1 |
| TT01-100B-A10B (configuracion de entrenamiento: expertos 4 bits, resto 16 bits) | 88,1 |
| TT01-100B-A10B IQ2_XXS (este repositorio) | 88,1 |
| Qwen3.5-122B-A10B i1-IQ2_XXS (misma cuantizacion 2 bits, sin podar) | 82,5 |

El autor advierte de que 285 preguntas implican aproximadamente ±2 puntos de ruido por puntuacion, por lo que las dos filas de 88,1 son un empate estadistico. La diferencia frente al modelo sin podar se sostiene en una prueba emparejada sobre las mismas 285 preguntas: TT01 IQ2_XXS acerto 24 preguntas que el modelo sin podar fallo, frente a 8 en sentido contrario (McNemar exacto, p = 0,007). Parte de esa ventaja procede de la mayor precision de las capas de atencion, router y expertos compartidos en TT01.

Rendimiento en Kaggle con 2x Tesla T4 gratuitas (IQ2_XXS, modelo completo en GPU): ~21,5 tokens/s de generacion.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion (totales por quant, sumando todos los shards): Q4_K_M 63,1 GB; IQ4_XS 56,1 GB; Q3_K_M 50,9 GB; IQ3_XXS 41,9 GB; IQ2_M 34,5 GB; IQ2_XXS 28,5 GB.
- GPU recomendadas: el autor cita 2x Tesla T4 (16 GB cada una) para IQ2_XXS (~21,5 tok/s); para cuantizaciones mayores se necesitan equipos de 48-64 GB o mas, ya sea en VRAM o RAM.
- Cabe en consumer GPU: no en una unica GPU de consumo; IQ2_XXS cabe en 2x16 GB y IQ2_M en 2x24 GB (por ejemplo, 2x RTX 3090/4090).
- Opciones de despliegue: llama.cpp (llama-server) con soporte `qwen35moe`; el repositorio esta etiquetado como `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ~21,5 tokens/s en 2x Tesla T4 con IQ2_XXS; no se proporcionan mas datos.
- Nota de descarga: los ficheros son GGUFs divididos en shards; hay que descargar la carpeta completa de cada quant y apuntar llama.cpp al fichero `-00001-of-0000N.gguf`. El estimador de hardware de Hugging Face lee cada shard por separado y muestra tamanos erroneos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | MMLU-285 (IQ2_XXS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TT01-100B-A10B (este) | ~100B | ~10B | 88,1 | Apache-2.0 | GGUF en HF |
| Qwen3.5-122B-A10B (base, sin podar) | ~122B | ~10B | 82,5 (i1-IQ2_XXS) | Apache-2.0 | HF (full precision y GGUF de mradermacher) |
| Qwen3.5-122B-A10B (base, precision completa) | ~122B | ~10B | 89,1 | Apache-2.0 | HF |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La comparativa relevante es frente al modelo base: TT01 reduce parametros totales (~18 %) y mantiene calidad equivalente en precision completa (88,1 frente a 89,1, dentro del ruido de ±2 puntos) y superior en cuantizacion de 2 bits (88,1 frente a 82,5).

## Limitaciones y advertencias

- La identidad "TT01" proviene de la plantilla de chat, no del entrenamiento; si se reemplaza la plantilla, el modelo puede presentarse como su modelo base.
- Los ficheros de 2 bits son notablemente mas debiles en idiomas menos comunes (el autor cita el hebreo como ejemplo); para esos casos recomienda Q3_K_M o superior.
- Con el modo thinking desactivado, las respuestas comienzan con un bloque think vacio, igual que en Qwen3.5; la mayoria de aplicaciones de chat lo ocultan.
- El modelo es solo texto: no incluye proyector de vision.
- Idioma oficial: solo ingles; el soporte multilingue no esta garantizado.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.
- Los benchmarks publicados (MMLU-285) tienen ±2 puntos de ruido y se limitan a una prueba zero-shot con thinking off; no hay datos de HumanEval, GSM8K ni otras tareas.
- Requiere una compilacion de llama.cpp con soporte `qwen35moe`; las versiones sin ese soporte no cargaran el modelo.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion del modelo base Qwen3.5-122B-A10B y de los datasets CC-BY-4.0 citados en los creditos.
- El repositorio ocupa 275 GB en total; descargar todos los quants no es necesario, pero hay que descargar todos los shards del quant elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SmallAICreator/TT01-100B-A10B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Quants imatrix del base (mradermacher): https://huggingface.co/mradermacher/Qwen3.5-122B-A10B-i1-GGUF
- Perfil del autor: https://huggingface.co/SmallAICreator
- Perfil de mradermacher: https://huggingface.co/mradermacher
