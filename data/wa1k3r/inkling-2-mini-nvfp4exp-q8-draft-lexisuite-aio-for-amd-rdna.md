# Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA

## Resumen

Inkling-2-Mini NVFP4exp Q8 draft con LexiSuite para AMD RDNA es un paquete de distribucion todo-en-uno preparado por el usuario Wa1k3r que empaqueta una cuantizacion GGUF de 8 bits del modelo base thinkingmachines/Inkling-2-Mini dentro de una imagen de arranque USB de la plataforma LexiSuite. El modelo base es un transformer con mezcla de expertos (MoE) y arquitectura de tipo looped transformer desarrollado por Thinking Machines Lab, con aproximadamente 26.700 millones de parametros totales y una ventana de contexto declarada de 524.288 tokens. La relevancia de este repositorio no reside en el modelo en si, sino en el formato de entrega: un sistema operativo completo (LexiOS), un kernel orientado a inferencia (LexiKernel), un motor de inferencia propio en Rust (LexiEngine) y un panel de control (LexiPanel) que arrancan desde un solo dispositivo USB en GPUs AMD Radeon de la familia RDNA.

El archivo de pesos incluido es una cuantizacion Q8_0 con cabecera de borrador (draft head) para decodificacion especulativa y, en su variante mayor, una torre de vision que permite entrada de imagenes. La build referenciada es `ad31b74` del 6 de diciembre de 2026 y se distribuye en dos imagenes: una con el modelo ya incorporado (24,7 GB tras descompresion) y otra sin modelo (4,2 GB). El objetivo declarado es ofrecer inferencia local de contexto largo en hardware de consumo Radeon, en concreto una RX 7900 XTX de 24 GB.

La licencia es propietaria (`lexisuite-license`, distinta de la Apache-2.0 del modelo base), el unico idioma declarado es el ingles y el estado del proyecto es de desarrollo: la propia model card indica que ninguna maquina fisica ha arrancado esta version y que las nueve comprobaciones de arranque se ejecutaron en una maquina virtual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y looped transformer (modelo base); cuantizacion GGUF Q8_0 con draft head |
| Parametros totales | 26.706.544.272 (26,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (declarado en la model card) |
| Tipos de cuantizacion | Q8_0 (8 bits); etiqueta NVFP4exp en el nombre del archivo; no se detallan otras variantes |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | `lexisuite-license` (propietaria); el modelo base es Apache-2.0 |
| Formato de pesos | GGUF (dos variantes: con torre de vision y solo texto) |
| Tamano del repositorio | 151,4 GB |
| Tamano del archivo de pesos | 18.900.312.800 bytes (con vision) / 18.263.767.488 bytes (solo texto) |
| Version de la build | `ad31b74` (6 de diciembre de 2026) |
| Plataforma objetivo | AMD Radeon RDNA (Vulkan); probado en RX 7900 XTX de 24 GB |
| Kernel incluido | Linux 7.4-rc4 (LexiKernel) |
| Descargas | 5.150 |
| Likes | 4 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de Thinking Machines Lab, se describe en las etiquetas del repositorio como un mixture-of-experts con arquitectura de looped transformer y soporte de contexto largo. Un looped transformer reutiliza bloques de capas en varias pasadas, lo que reduce el numero de parametros unicos necesarios para una profundidad efectiva dada; la model card no detalla el numero de expertos, el ratio de activacion ni la composicion del dataset de entrenamiento. Tampoco se especifica si hubo fases de RLHF, DPO u otro ajuste por preferencias, ni el volumen de tokens de preentrenamiento.

La aportacion tecnica del repositorio es la cadena de cuantizacion y despliegue: los pesos se convierten a GGUF Q8_0 (8 bits por peso) e incorporan una cabecera de borrador (draft head) que habilita decodificacion especulativa, es decir, un modelo pequeno propone tokens que el modelo grande verifica en paralelo, con el objetivo de aumentar el throughput sin degradar la calidad. La variante con vision anade una torre de imagen que, segun la model card, se ejecuta en el procesador y no ocupa VRAM de la tarjeta grafica. El motor de inferencia, LexiEngine, esta escrito en Rust y se ejecuta sobre Vulkan, lo que permite usar GPUs AMD sin depender de ROCm. La build incluye ademas cifrado reforzado con doble firma (una familia de matematicas reticuladas o basada en hash junto a otra independiente, ambas obligatorias) y una cadena de arranque que exige una firma solo de hash.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno gracias a la ventana de contexto de 524.288 tokens.
- Razonamiento de varios pasos y contexto largo: la model card menciona soporte de agentes y multi-step reasoning en las etiquetas del modelo base.
- Entrada de imagenes en la variante con torre de vision (`Inkling-2-Mini-NVFP4exp-Q8-draft-vision.gguf`), procesada en CPU.
- Decodificacion especulativa mediante draft head integrada en el archivo de pesos.
- LexiAgent: agente propio de LexiSuite (55 crates, unas 81.000 lineas, 989 tests) que opera con el modelo local y se supervisa desde LexiPanel.
- Sintesis de voz y reconocimiento de voz en la imagen todo-en-uno mediante Kokoro (texto a voz) y Moonshine (reconocimiento de voz en streaming).
- Interfaz de panel disponible en 45 idiomas (la capacidad linguistica del modelo sigue limitada al ingles).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Inferencia local de contexto largo en hardware de consumo: un usuario con una RX 7900 XTX de 24 GB puede arrancar desde un USB y trabajar con documentos de cientos de miles de tokens sin depender de la nube, gracias a la ventana de 524.288 tokens y a la cuantizacion Q8_0.
- Analisis de documentacion tecnica extensa: resumen y consulta sobre manuales, normativas o bases de codigo completas en una sola sesion, aprovechando el contexto largo y el motor Vulkan sobre Radeon.
- Asistente conversacional local con agente: LexiAgent, supervisado desde LexiPanel, permite encadenar tareas de varios pasos sobre el modelo sin salir del equipo.
- Procesamiento de imagenes en local: la variante con torre de vision permite describir o extraer informacion de capturas y documentos escaneados, con la torre ejecutandose en CPU y sin consumir VRAM adicional.
- Evaluacion de plataformas de inferencia alternativas: investigadores que comparan LexiEngine/Vulkan frente a llama.cpp o vLLM en GPUs AMD pueden usar la imagen como entorno reproducible con checksums publicados.
- Despliegue en entornos aislados o sin conectividad: el caracter todo-en-uno (sistema, kernel, motor y modelo en un solo medio) encaja en laboratorios o instalaciones con red restringida, siempre que se acepte el estado de desarrollo del proyecto.
- Transcripcion y locucion local: la imagen incluye Kokoro y Moonshine, lo que permite montar un pipeline de voz a texto y texto a voz sin servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta mediciones de despliegue realizadas en una Radeon RX 7900 XTX de 24 GB con la version `ad31b74`, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 18,26 GB (solo texto) y 18,90 GB (con vision); la model card indica que el contexto de 524.288 tokens cabe en 24 GB, por lo que se requiere una GPU con al menos 24 GB para la configuracion completa.
- GPU recomendadas: AMD Radeon RX 7900 XTX (24 GB) es la unica verificada; cualquier GPU RDNA con soporte Vulkan y VRAM suficiente deberia poder ejecutar el motor, aunque no se documentan pruebas en otros modelos.
- GPU de consumo: si, en tarjetas Radeon de gama alta con 24 GB; no se indica compatibilidad con GPUs NVIDIA ni con ROCm.
- Opciones de despliegue: LexiEngine sobre Vulkan dentro de LexiOS (imagen USB arrancable); no se menciona soporte de llama.cpp, Ollama, vLLM ni TGI para este archivo.
- Almacenamiento: stick USB de 32 GB o mayor para la imagen todo-en-uno (24,7 GB tras descompresion); la imagen sola ocupa 4,2 GB.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini (este paquete, Q8_0) | 26,7 mil millones | 524.288 | `lexisuite-license` (base Apache-2.0) | GGUF + imagen USB para RDNA; 5.150 descargas |
| thinkingmachines/Inkling-2-Mini (base) | 26,7 mil millones | 524.288 (segun etiquetas) | Apache-2.0 | Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de desarrollo: la model card indica explicitamente que ninguna maquina fisica ha arrancado la version `ad31b74`; las nueve comprobaciones de arranque se ejecutaron en una maquina virtual, por lo que la estabilidad en hardware real no esta confirmada.
- Licencia propietaria: el paquete se distribuye bajo `lexisuite-license`, no bajo la Apache-2.0 del modelo base; es imprescindible revisar los terminos antes de cualquier uso comercial.
- Idioma: solo se declara ingles, sin garantias de calidad en castellano u otros idiomas.
- Ecosistema cerrado: el archivo esta pensado para LexiEngine sobre Vulkan; no se documenta su uso con llama.cpp, Ollama u otros runners, lo que limita la portabilidad.
- Hardware restringido: la configuracion verificada exige una GPU AMD RDNA con 24 GB de VRAM; no hay datos para NVIDIA, ROCm ni GPUs de menor capacidad.
- Vision en CPU: la torre de imagen se ejecuta en el procesador, lo que puede anadir latencia en equipos con CPU modestas.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion para el modelo base ni para esta cuantizacion.
- Firma de arranque: la imagen usa un certificado de desarrollo para Secure Boot; su instalacion requiere enrolar dicho certificado en la maquina, con las implicaciones de seguridad que ello conlleva.
- Parametros activos y detalles de entrenamiento no disponibles, lo que impide estimar con precision el coste computacional por token.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite en Hugging Face: https://huggingface.co/Wa1k3r/LexiSuite
- Licencia LexiSuite: https://huggingface.co/Wa1k3r/LexiSuite/blob/main/LICENSE
