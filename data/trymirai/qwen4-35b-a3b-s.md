# trymirai/Qwen4-35B-A3B-S

## Resumen

Qwen4-35B-A3B-S es una cuantización de baja precisión de `Qwen/Qwen4-35B-A3B`, el modelo multimodal de arquitectura Mixture-of-Experts (MoE) desarrollado por el equipo Qwen de Alibaba. La prepara Mirai Labs (usuario `trymirai`), un laboratorio centrado en inferencia local sobre Apple silicon, y se distribuye bajo la etiqueta `S` (Small), orientada a reducir el tamaño del checkpoint manteniendo la fidelidad respecto al original en peso BF16.

El checkpoint aplica cuantización de 2 bits con trellis tail-biting (estilo QTIP) y destila con cuantización consciente (QAD) tras un proceso de cuantización post-entrenamiento. Según el autor, logra 0,1086 de divergencia KL y un 90,5 % de acuerdo top-1 frente a BF16 Qwen4-35B-A3B en la evaluación `romakl` de 20 conversaciones, con unas ganancias de velocidad de decodificación (~21 %) y prefill (~8 %) sobre un M5 Pro respecto a la release anterior de Mirai S.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B parámetros nominales (15,0B en el repositorio) en un portátil con Apple silicon a través de la librería propietaria `uzu` y la CLI `mirai`, algo impracticable con los pesos BF16 originales. Incluye además un directorio `speculator/` con un draft model de 2 bits para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal derivada de Qwen4-35B-A3B; cuantización trellis-coded (QTIP-style) con rotaciones Hadamard |
| Parametros totales | 35B nominales (según nombre del modelo base); 15.018.297.735 parámetros en los metadatos del Hub |
| Parametros activos | No disponible (no se detalla el número de expertos activos en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2 bits (pesos principales, trellis tail-biting) y 4 bits en la tabla de embeddings n-gram; speculator en 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `uzu`); tamaño del repositorio 166,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal (pipeline `image-text-to-text`) del equipo Qwen. La versión de Mirai no modifica la topología, sino que cuantiza los pesos: emplea una cuantización trellis-coded de tipo QTIP con estados de inicio y fin coincidentes (tail-biting), de modo que no se gastan bits en codificar el estado inicial. La asignación de bits por experto se decide midiendo el impacto en KL dentro del modelo completamente cuantizado. Para mitigar valores atípicos en los pesos se aplican rotaciones Hadamard aleatorias sobre bloques de 128x128. La tabla de embeddings n-gram se almacena como filas de enteros de 4 bits.

El proceso combina cuantización post-entrenamiento (PTQ) y destilación con cuantización consciente (QAD). El directorio `speculator/` contiene una versión cuantizada a 2 bits del speculator DFlash2 de Red Hat AI para Qwen4-35B-A3B, refinado también con QAD, que se usa como modelo borrador en decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multirramo, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`): descripción de imágenes, preguntas visuales y documentos con figuras.
- Capacidades de agente y razonamiento multi-paso: el autor reporta resultados en AppWorld, DABstep y Terminal-Bench 2.1, tareas típicas de agentes con uso de herramientas.
- Uso de herramientas y ejecución en terminal, evaluadas mediante Terminal-Bench 2.1.
- Decodificación especulativa soportada mediante el draft model incluido en `speculator/`.
- Idiomas y soporte explícito de function calling: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles Apple silicon: el checkpoint está pensado para ejecutarse con la CLI `mirai` y la librería `uzu` en macOS 27 o posterior, permitiendo usar un MoE de 35B nominales sin GPU dedicada ni servidores.
- Asistentes sobre documentos e imágenes: al soportar `image-text-to-text`, se puede usar para extraer y resumir información de capturas, diagramas o páginas escaneadas en flujos de trabajo personales o de oficina.
- Automatización de tareas de agente en local: el rendimiento reportado en AppWorld (~52 %) permite prototipar agentes que llaman a APIs o manipulan aplicaciones sin enviar datos a terceros.
- Agentes de terminal y scripting: los resultados en Terminal-Bench 2.1 (~71 % en Mirai S, 79 % en el original) indican que puede asistir en tareas de línea de comandos, generación de scripts y operaciones de ficheros con revisión humana.
- Asistente de análisis de datos tabulares: su rendimiento en DABstep (~71 %) lo hace adecuado para interpretar tablas y responder preguntas numéricas sobre CSV o hojas de cálculo.
- Pruebas de cuantización e investigación en compresión de LLM: el checkpoint sirve como referencia reproducible para estudiar el impacto de cuantizaciones sub-4 bits con QAD y comparar métricas KL frente al BF16 original.
- Decodificación especulativa en producción local: el speculator de 2 bits incluido permite acelerar la generación sin salir del entorno `uzu`, útil en aplicaciones interactivas con requisitos de baja latencia.

## Benchmarks y rendimiento

El autor reporta los siguientes datos comparativos, tomados de la model card:

| Evaluacion | Mirai S (release anterior) | Qwen4-35B-A3B (BF16) |
|---|---|---|
| AppWorld | 52 % | 52 % |
| DABstep | 71 % | 74 % |
| Terminal-Bench 2.1 | 71 % | 79 % |
| romakl (KL vs BF16) | 0,1086 KL / 90,5 % top-1 | referencia |
| Velocidad vs anterior Mirai S (M5 Pro) | ~21 % más rápida en decode, ~8 % más rápida en prefill | no disponible |

No se han publicado resultados de benchmarks en la información disponible para el checkpoint `Qwen4-35B-A3B-S` en concreto; las cifras anteriores corresponden a la release previa de Mirai S y al modelo base.

## Requisitos de hardware

- Objetivo declarado: Apple silicon con macOS 27 o posterior, usando la librería `uzu` y la cask `mirai` de Homebrew.
- Tamaño del repositorio: 166,4 GB (incluye el `speculator/` y pesos en safetensors). Se requiere almacenamiento libre equivalente más margen para caché de ejecución y sistema operativo.
- VRAM unificada: no disponible de forma exacta, pero el volumen del repo sugiere un consumo en el orden de decenas de gigabytes (tensores de 2 bits con tabla de embeddings de 4 bits) que encaja en configuraciones M-series con memoria unificada de 64 GB o superior; el autor no especifica el mínimo.
- GPU recomendadas: el autor no publica requisitos para GPU dedicadas (A100, H100, RTX 4090). El checkpoint está empaquetado para `uzu` sobre Apple silicon; su uso en CUDA requeriría exportación a safetensors/GGUF compatible, algo no documentado.
- Opciones de despliegue: CLI `mirai` (Homebrew cask) o compilación desde el repositorio `uzu`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo ganancias relativas (21 % decode, 8 % prefill) sobre un M5 Pro frente a la versión anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B nominales (MoE) | no disponible | referencia (AppWorld 52 %, DABstep 74 %, Terminal-Bench 79 %) | Apache 2.0 | Hugging Face (`Qwen/Qwen4-35B-A3B`) |
| Qwen4-35B-A3B-S (Mirai S 2.0) | 15,0B en repo (MoE cuantizado 2-bit) | no disponible | DABstep 71 %, Terminal-Bench 71 %, 0,1086 KL vs BF16 | Apache 2.0 | Hugging Face (`trymirai/Qwen4-35B-A3B-S`), vía `uzu` |
| Mirai S (release anterior) | 2 bits | no disponible | referencia de velocidad (-21 % decode respecto a 2.0) | Apache 2.0 | No disponible |
| Qwen4-35B-A3B-speculator.dflash2 (Red Hat AI) | draft model | no disponible | no disponible | Apache 2.0 | Hugging Face (`RedHatAI/Qwen4-35B-A3B-speculator.dflash2`) |

## Limitaciones y advertencias

- Degradación medible frente al BF16: ligera pérdida de rendimiento en DABstep (-3 puntos) y Terminal-Bench 2.1 (-8 puntos), perdiendo 10 puntos frente al original en este último benchmark, según el propio autor.
- Divergencia de distribución: 0,1086 KL sobre 20 conversaciones es una evaluación pequeña; no hay datos sobre idiomas distintos del inglés ni sobre contextos largos en la información proporcionada.
- Dependencia de tooling propietario: el checkpoint usa la librería `uzu` y la CLI `mirai`, distribuidas solo para Apple silicon; no se documenta exportabilidad a otras plataformas.
- Requisitos de sistema elevados en macOS: la model card cita macOS 27 o posterior y el tamaño del repositorio (166,4 GB) lo hace inviable en equipos con almacenamiento o memoria unificada limitados.
- Riesgo de alucinación: inherente al modelo base; no se publican evaluaciones de fidelidad para este checkpoint específico.
- Licencia: Apache 2.0 (compatible con uso comercial), pero el speculator reutiliza un draft model de Red Hat AI bajo Apache 2.0; conviene revisar su aviso de atribución (`NOTICE`) antes de redistribuir.
- La cuantización a 2 bits con trellis QTIP puede reducir de forma no uniforme el comportamiento en expertos poco activos; no se publican curvas por capa o por expertos.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/trymirai/Qwen4-35B-A3B-S
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README.md
- Repositorio `uzu` (librería y CLI): https://github.com/trymirai/uzu
- Blog de Mirai sobre cuantización: https://trymirai.com/blog/quantization
- Speculator DFlash2 de Red Hat AI: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2
- Aviso de atribución del speculator: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2/blob/49ab9ca915c9e1feb7df30313b1c6b3fb42eba4a/NOTICE
