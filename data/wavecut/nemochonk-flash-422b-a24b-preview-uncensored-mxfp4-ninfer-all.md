# WaveCut/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MXFP4-NInfer-all

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MXFP4-NInfer-all es una conversión a formato NInfer v4 del modelo multimodal abliterated de mrfakename (NemoChonk Flash 422B-A24B-Preview-abliterated), que a su vez deriva de Mistral 5 Flash Preview de Mistral AI. Es un transformer MoE multimodal con 422.000 millones de parámetros totales y 24.000 millones activos por token, capaz de procesar texto e imágenes, publicado por WaveCut el 18 de diciembre de 2026 en estado de trabajo en curso.

El archivo empaquetado pesa 236,0 GiB y redistribuye los expertos enrutados en MXFP4 (códigos de 4 bits con escalas E8M0, 32 códigos por bloque), mientras el resto de tensores BF16 y FP32 conserva su precisión original (las matrices densas BF16 en bloques de 256 valores ocupan 12 bits por valor). La motivación del repositorio es triple: permitir la ejecución de un modelo de este tamaño en una plataforma de inferencia concreta (NInfer-all), preservar el formato de cuantización MXFP4 original de Mistral y empaquetar junto a los pesos la plantilla de chat de mistral-common v15, el tokenizador Tekken v15, el codificador de imagen Pixtral y un drafter MTP.

Su relevancia ahora es acotada pero nítida: es una conversión de ingeniería de una versión temprana de un modelo frontier abierto, con un alcance muy específico (solo NInfer-all, build 2026-12-18.17 o posterior) y avisos explícitos de inestabilidad. Sirve como referencia del estado del tooling de inferencia para geometrías MoE de gran escala, no como un despliegue listo para producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal híbrido: 92 capas (40 mixers GDP, 12 capas de atención dispersa, 36 capas MoE, 4 capas FFN densas) |
| Parámetros totales | 422.000 millones |
| Parámetros activos | 24.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 en expertos enrutados; BF16/FP32 en el resto; matrices densas BF16 a 12 bits/valor en bloques de 256 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | NInfer v4 (`.ninfer`), 236,0 GiB |

Datos adicionales de configuración: hidden size 5632, 512 expertos enrutados de anchura 7168 con 10 activos por token, 32 cabezas de consulta y anchura latente de experto 1536.

## Arquitectura y entrenamiento

La arquitectura combina 92 capas con cuatro tipos de bloque: 40 mixers GDP, 12 capas de atención dispersa, 36 capas de mezcla de expertos y 4 capas FFN densas. El componente MoE usa 512 expertos enrutados de anchura 7168, de los que se activan 10 por token, sobre un hidden size de 5632 y 32 cabezas de consulta. Para comparar, el hermano pequeño de la serie (NemoChonk Nano) comparte los mismos bloques con dimensiones menores: 3072 de hidden size y 768 de anchura latente de experto frente a los 5632 y 1536 de Flash.

La variante abliterated de mrfakename elimina una dirección de rechazo de las escrituras del residual stream en los bloques 0 a 37 (escrituras FFN, con una edición más ligera en los mixers de los bloques 19 a 26), dejando intactos los expertos enrutados, embeddings, normas, routers, cabecera MTP y codificador de visión respecto a los ficheros originales de Mistral. Según las cifras del autor, la tasa de rechazo frente a peticiones dañinas de un conjunto de 100 de retención baja de 99/100 a 94/100 en modo chat y 95/100 en modo think, con una divergencia KL de 0,015 sobre peticiones inocuas. La conversión a NInfer v4 preserva los 32 códigos de 4 bits y la escala E8M0 de cada bloque de expertos MXFP4, y solo cambia el orden de los nibbles empaquetados para adaptarlo al motor; los 64 tensores editados por la abliteración permanecen en BF16.

## Capacidades

- Generación de texto en un modelo multimodal de 422B/24B activos, con procesamiento de imagen a través del codificador Pixtral.
- Razonamiento con modo think: la model card menciona etiquetas think y compara tasas de rechazo en modo chat y en modo think.
- Llamadas a herramientas: incluye la plantilla de chat con los formatos de tool calls y de respuesta de mistral-common v15.
- Decodificación especulativa mediante una cabecera/drafter MTP incluida en el fichero.
- Capacidad de conversación multi-turno (pipeline `image-text-to-text`).
- Cuantización MXFP4 nativa de los expertos para reducir huella de memoria manteniendo el resto de pesos en precisión completa.
- Comportamiento "uncensored" por eliminación de una dirección de rechazo (efecto parcial: solo 6/100 y 5/100 de rechazos según el autor).
- No dispone de capacidades de audio ni de ejecución en CPU según la documentación disponible; el motor es CUDA.

## Casos de uso

- Análisis de documentos con imágenes en entornos de investigación: el modelo combina entrada de imagen con razonamiento textual en la misma llamada, útil para extracción estructurada de tablas o figuras cuando se dispone de hardware con memoria suficiente para 236,0 GiB de pesos.
- Evaluación de robustez y vectores de ataque: la disponibilidad de una versión abliterated con métricas de rechazo y divergencia KL permite estudiar cómo la edición de direcciones en el residual stream afecta al comportamiento de seguridad, comparando contra las cifras publicadas.
- Banchmarking de motores de inferencia: al ser una conversión NInfer v4 con MXFP4, sirve para medir viabilidad y estabilidad de motores alternativos sobre una geometría MoE nueva (92 capas, 512 expertos, 10 activos) antes de invertir en infraestructura.
- Prototipado de agentes con tool calling: la plantilla de chat con formatos de mistral-common v15 y la cabecera MTP permiten experimentar con bucles de agente y decodificación especulativa en modo think.
- Investigación sobre expertos MoE y layout de memoria: la preservación de códigos de 4 bits, escalas E8M0 y orden de nibbles permite validar conversores de cuantización contra los pesos de origen.
- Estudio de linaje de modelos: al documentarse explícitamente la relación con Mistral 5 Flash Preview y la versión de NemoChonk Nano, es útil como caso de trazabilidad de derivados (abliterated → cuantizado → formato propietario).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de seguridad del proceso de abliteración (rechazos sobre 100 peticiones dañinas: 6/100 en chat y 5/100 en think, frente a 99/100 y 99/100 antes; KL de 0,015 en peticiones inocuas).

## Requisitos de hardware

- VRAM estimada: en torno a 236,0 GiB para cargar el archivo NInfer v4 completo; no se documenta el presupuesto de memoria adicional para KV cache ni activaciones.
- GPU recomendadas: no se especifican modelos concretos; la build usa CUDA 13.4, con una build CUDA 12.9 para Pascal y Volta. Por tamaño, el archivo no entra en GPUs de consumo; requiere GPUs de centro de datos con memoria agregada del orden de varios cientos de GB.
- Cabe en GPU de consumo: no, con 236,0 GiB de fichero y 422B parámetros totales.
- Opciones de despliegue: exclusivamente NInfer-all (release 2026-12-18.17 o posterior), en binario Linux/Windows o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No hay soporte anunciado en vLLM, llama.cpp, Ollama ni TGI para este fichero.
- Latencia y throughput: no disponibles. El autor señala que solo ha hecho las comprobaciones cortas descritas en la sección "Tested setup".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Flash 422B-A24B Preview Uncensored MXFP4 (NInfer-all) | 422B totales / 24B activos | No disponible | mistral-5-ecosystem-open-weight-license | Fichero NInfer v4, solo NInfer-all, work in progress |
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated | 422B / 24B | No disponible | no disponible en la información dada | Pesos, configuración y tokenizador de origen |
| WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all | Aproximadamente 95B totales / 7B activos (según su nombre) | No disponible | no disponible en la información dada | MXFP4 en NInfer-all, mismas capas a menores dimensiones |
| Mistral 5 Flash Preview (mistralai) | 422B / 24B | No disponible | no disponible en la información dada | Checkpoint original de Mistral; no hay versión unmodified para NInfer |

## Limitaciones y advertencias

- Estado "work in progress": el soporte del motor para la geometría de Flash es nuevo, el archivo y la model card pueden cambiar y solo se han realizado las comprobaciones cortas del apartado "Tested setup".
- La abliteración no elimina los rechazos por completo (6/100 en modo chat, 5/100 en modo think según mrfakename); el modelo puede producir respuestas inseguras o inexactas y no debe desplegarse sin guardrails adicionales.
- Dependencia de una única plataforma de inferencia (NInfer-all 2026-12-18.17 o superior); no hay soporte documentado para otros runtimes, lo que complica la portabilidad y el uso en producción estándar.
- Licencia "mistral-5-ecosystem-open-weight-license" (etiqueta `license: other`), con el archivo LICENSE.md asociado: es obligatorio revisar sus términos antes de cualquier uso comercial.
- No se documentan idiomas soportados ni longitud de contexto, por lo que no se puede garantizar el comportamiento multilingüe ni el manejo de conversaciones largas sin pruebas propias.
- No hay benchmarks públicos en la información disponible; no es posible comparar su rendimiento con cifras verificables frente a alternativas.
- Cambios de seguridad del linaje: la edición de 64 tensores en bloques 0 a 37 se relata con métricas agregadas, sin análisis por dominio ni evaluación versionada de riesgos concretos.
- El tokenizador (Tekken v15), la plantilla de chat y los formatos de tool call dependen de mistral-common v15; incoherencias de versión pueden degradar la calidad de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MXFP4-NInfer-all
- Modelo base (abliterated): https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
- Checkpoint de origen de mrfakename: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated/tree/a15acae23211a041e8084b8cfbb49a59a8e3b33c
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Fichero NInfer v4: https://huggingface.co/WaveCut/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MXFP4-NInfer-all/blob/main/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MXFP4-ninferall-v4.ninfer
- Hermano pequeño (Nano): https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Build usada en el ejemplo de ejecución: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-18.17
- Guía de configuración Mistral 5: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html
