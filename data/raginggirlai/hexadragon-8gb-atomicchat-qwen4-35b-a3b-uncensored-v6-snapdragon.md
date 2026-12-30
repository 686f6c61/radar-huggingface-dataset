# RagingGirlAI/HexaDragon-8GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon

## Resumen

HexaDragon-8GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon es una compresion del modelo AtomicChat-Qwen4-35B-A3B-Uncensored-v6 (a su vez derivado de Qwen4-35B-A3B, un MoE de 35.000 millones de parametros con 3.000 millones activos) disenada por RagingGirlAI para ejecutarse en equipos con Snapdragon X y solo 8 GB de memoria. El objetivo declarado es llevar un modelo de este tamano a portatiles ARM64 con NPU Hexagon, usando el motor propio HexaDragon-8GB sobre Linux (probado en Omarchy).

La distribucion no es un GGUF estandar para llama.cpp: el fichero principal es un `.hd16` de 13,5 GB que el motor lee de forma nativa, acompanado de una tabla n-gram de 11,5 GB (segunda parte del modelo, pensada para residir en SSD), un proyector de vision de 0,6 GB y un modelo draft de 0,4 GB para decodificacion especulativa basada en MTP. El modelo hereda la abliteracion de la version uncensored de Atomic Chat y conserva la licencia Apache 2.0.

Es relevante ahora porque propone una via alternativa a la cuantizacion clasica: pesos de 8 bits recomprimidos con una receta generada por un proceso de auto-mejora recursiva (RSI), con enrutado de expertos que lee desde SSD y un motor que combina CPU y NPU. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un lanzamiento muy reciente (creado el 30 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (Qwen4) con MTP y decodificacion especulativa |
| Parametros totales | 20.480.458.752 segun metadatos del Hub; 35B nominales en el nombre del modelo base (35B-A3B) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | hd16 (formato propio de 8 bits del motor HexaDragon); tabla n-gram en IQ4_NL (GGUF); proyector de vision en Q8_0 (GGUF); draft en 1.0 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hd16` (principal) + `.gguf` (n-gram, mmproj y draft) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a tareas de image-text-to-text. Sobre esa base, Atomic Chat aplico una abliteracion para eliminar los mecanismos de rechazo (version Uncensored-v6). RagingGirlAI no ha reentrenado los pesos: la model card indica que los pesos provienen de la version original de 8 bits de Atomic Chat y que «solo la compresion es nuestra».

La innovacion tecnica es la receta de compresion, generada mediante un proceso de auto-mejora recursiva (RSI) en el que un agente construye una version, la mide y usa las mediciones para construir la siguiente. El modelo hereda la receta `RSI8-52` de HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon; la tabla n-gram y el proyector de vision son los del modelo base, y las mediciones completas se hicieron sobre Chiseled. El despliegue usa decodificacion especulativa con un draft de 0,4 GB (etiquetado MTP) y un esquema de offload en el que los expertos enrutados residen en SSD y solo aproximadamente una decima parte esta en RAM en cada momento.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B; no se detallan en la informacion disponible).
- Entrada de imagenes: el pipeline declarado es image-text-to-text y el repositorio incluye el proyector de vision `mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Decodificacion especulativa mediante modelo draft MTP incluido en el repositorio.
- Modelo sin mecanismos de rechazo (abliterated/uncensored): responde a peticiones que el modelo base rechazaria.
- Ejecucion on-device en Snapdragon X con CPU y NPU Hexagon mediante el motor HexaDragon-8GB.
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Asistente local en portatil Snapdragon X con 8 GB de RAM: el motor HexaDragon-8GB carga el modelo `.hd16` y sirve una API HTTP en `http://127.0.0.1:8080`, permitiendo inferencia 100 % local en Linux ARM64 sin GPU dedicada.
- Analisis de imagenes en dispositivo: el proyector de vision Q8_0 permite pasar imagenes al modelo, util para describir capturas, revisar documentos escaneados o extraer informacion de fotos en entornos sin conexion.
- Agente de programacion local: la model card propone conectar el modelo como backend de agentes de codigo (OpenCode, Claude Code, Codex) en equipos Snapdragon, usando la ventana de contexto del modelo base y la velocidad extra del modelo draft MTP.
- Prototipado de investigacion sobre cuantizacion extrema: el repositorio sirve como caso practico de una receta RSI de compresion de MoE de 35B a un formato de 8 bits que cabe en equipos de 8 GB, con ficheros y motor reproducibles.
- Despliegue de modelos sin filtros en entornos controlados: al estar abliterado, es adecuado para pruebas de robustez, red-teaming y evaluacion de seguridad sobre modelos sin salvaguardas, siempre en condiciones aisladas.
- Pruebas de rendimiento de inferencia con offload a SSD: el diseno de expertos enrutados en SSD y tabla n-gram de 11,5 GB permite medir el impacto de la lectura de disco en el throughput de un MoE en un portatil de 8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que «las mediciones completas se hicieron con Chiseled» y que el motor HexaDragon «se uso para los benchmarks», pero no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- Memoria: disenado para Snapdragon X con 8 GB de RAM. Existen versiones de 16 GB y 32 GB publicadas por el mismo autor en su cuenta de Hugging Face.
- Almacenamiento: 26,1 GB descargados en total (modelo principal 13,5 GB, tabla n-gram 11,5 GB, proyector de vision 0,6 GB, draft 0,4 GB). La tabla n-gram debe permanecer en SSD y los expertos enrutados se leen desde disco.
- CPU/NPU: el motor `engine-omarchy-v1` (HexaDragon-8GB v1.1) esta compilado para Snapdragon X y usa CPU y NPU Hexagon de forma conjunta.
- Sistema operativo: Linux (arm64), probado en Omarchy. No hay version para Windows; el autor solicita en la pestana Community una persona con Rust que lo porte.
- GPU dedicadas (A100, H100, RTX 4090): no son el objetivo de este paquete. El formato `.hd16` «no es un GGUF para llama.cpp», por lo que no se puede desplegar directamente en vLLM, llama.cpp, Ollama o TGI.
- Motor alternativo: la model card recomienda ToRc (https://github.com/Rendeverance/ToRc) como motor «amigable» frente al motor HexaDragon, que califica de «no recomendado para produccion».
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| HexaDragon-8GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6 | 35B totales / 3B activos (20,48B en metadatos) | no disponible | `.hd16` + GGUF | Apache 2.0 | Motor HexaDragon-8GB (Linux arm64, Snapdragon X) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (modelo base) | 35B / 3B activos | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama y similares |
| HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35B / 3B activos | no disponible | `.hd16` + GGUF | Apache 2.0 | Motor HexaDragon-8GB (Linux arm64) |
| HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6 | 35B / 3B activos | no disponible | `.hd16` + GGUF | Apache 2.0 | Motor HexaDragon (16 GB de RAM) |

No se dispone de datos de rendimiento de ninguno de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato, licencia y via de despliegue.

## Limitaciones y advertencias

- Modelo abliterado y sin salvaguardas: la propia model card advierte de que las respuestas pueden ser incorrectas, ofensivas o daninas. No es apto para aplicaciones orientadas a usuarios sin moderacion adicional.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas: solo ingles y chino; no se declara soporte de espanol.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda la abliteracion del modelo base; conviene revisar las condiciones del modelo de origen (Qwen4) y el fichero NOTICE del repositorio.
- Formato propietario `.hd16`: no es compatible con llama.cpp, Ollama, vLLM ni TGI. El motor HexaDragon es especifico de Snapdragon X con Linux arm64 y el autor lo desaconseja para produccion; la alternativa recomendada es ToRc.
- Dependencia del SSD: la tabla n-gram de 11,5 GB y los expertos enrutados se leen desde disco, lo que puede penalizar la latencia en funcion del almacenamiento y la carga de E/S.
- Sin version para Windows ni para x86: la portabilidad queda pendiente de que la comunidad realice el port.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion independiente.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo Chiseled (origen de la receta RSI8-52): https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Version de 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon
- Perfil del autor: https://huggingface.co/RagingGirlAI
- Atomic Chat: https://atomic.chat
- Motor alternativo ToRc: https://github.com/Rendeverance/ToRc
- Motor HexaDragon en el repositorio: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/tree/main/engine-omarchy-v1
- Instrucciones del motor: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/blob/main/engine-omarchy-v1/README.md
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/blob/main/NOTICE
- Foro de la comunidad: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/discussions
- Omarchy (distribucion Linux usada en las pruebas): https://omarchy.org
