# WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all es una conversión cuantizada del modelo multimodal NemoChonk Nano 95B-A7B Uncensored, publicado por WaveCut a partir del checkpoint de OpenUncensored, que a su vez deriva de Mistral 5 Nano Preview de Mistral AI. Se trata de un modelo MoE de 95.200 millones de parámetros totales con 6.700 millones activos por token, capaz de procesar texto e imágenes como entrada (pipeline image-text-to-text) y de generar texto.

La relevancia de esta ficha concreta no está en el modelo base sino en el formato: es un archivo único de NInfer v4 (56,91 GiB) que empaqueta los pesos MXFP4, el codificador visual Pixtral, el drafter MTP y la plantilla de chat Tekken v15 en un solo fichero ejecutable únicamente con el runtime NInfer-all. La variante "Uncensored" aplica una edición abliterada sobre 72 matrices densas que escriben en el flujo residual de 28 capas, reduciendo rechazos a costa de posible deriva y respuestas parciales.

El modelo ha acumulado 90.136 descargas en pocos días, lo que sugiere interés en despliegues de MoE multimodal de gran tamaño con cuantización de 4 bits y decodificación especulativa, aunque su licencia y su dependencia de un runtime propietario limitan su adopción industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral 5 Nano Preview), con codificador visual Pixtral, drafter MTP y router con expertos compartidos y enrutados |
| Parametros totales | 95,2 mil millones (95B) |
| Parametros activos | 6,7 mil millones (6,7B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (32 códigos de 4 bits con escala E8M0), MXFP8 (E4M3) en 112 matrices con escala cada 32 valores, BF16/FP32 en el resto; copia Q4_0 de la matriz de salida del drafter MTP |
| Idiomas soportados | no disponible (Tekken v15 como tokenizador) |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | `.ninfer` v4 (fichero único de 56,91 GiB); no se distribuye en safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE multimodal de Mistral 5 Nano Preview: un transformer con mezcla de expertos donde cada token activa 6,7B de los 95,2B parámetros, combinando expertos enrutados con expertos compartidos. Incluye un codificador visual Pixtral para entrada de imágenes y un drafter MTP (multi-token prediction) que actúa como mecanismo de decodificación especulativa. El repositorio no documenta el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La edición de OpenUncensored (versión v2, revisión `ebe0214` del 17 de diciembre de 2026) modifica 72 matrices que escriben en el flujo residual en 28 capas: 28 proyecciones de salida de atención, 22 proyecciones down de expertos compartidos y 22 proyecciones up de expertos enrutados. Los expertos enrutados, el codificador visual, el drafter MTP y el router permanecen idénticos a los archivos de Mistral. La conversión de WaveCut no altera los pesos: reorganiza los nibbles empaquetados para el motor, mantiene los expertos en MXFP4 originales y almacena en MXFP8 las 112 matrices que el checkpoint escala cada 32 valores, además de colocar las segundas matrices de los expertos en "column tiles" que permiten saltar entradas nulas durante la decodificación. También se incluye Tekken v15 y la plantilla de chat con los formatos de tool calling de mistral-common v15.

## Capacidades

- Generación de texto y razonamiento multi-step con 6,7B parámetros activos por token.
- Comprensión de imágenes (image-text-to-text) mediante el codificador visual Pixtral.
- Decodificación especulativa mediante drafter MTP integrado en el fichero.
- Tool calling y function calling con los formatos de mistral-common v15.
- Uso en agentes y flujos multi-turno gracias a la plantilla de chat integrada.
- Capacidad de seguir instrucciones sin rechazos frecuentes por la edición abliterada (con caveats de precisión).
- Capacidades multilingües: el tokenizador Tekken v15 cubre múltiples idiomas, pero el repositorio no declara la lista.

## Casos de uso

- Atención al cliente con imágenes: el modelo puede analizar capturas, fotos de productos o documentos escaneados y responder en conversaciones multi-turno, combinando el codificador Pixtral con el MoE de 6,7B activos para mantener coste por token bajo.
- Análisis de documentos con contenido visual: extracción de datos de facturas, tickets o formularios en pipelines internos donde la latencia importa y se dispone de GPU con al menos 64 GB de VRAM.
- Generación de código asistida por contexto visual: el modelo puede recibir capturas de interfaces o diagramas y producir código, aprovechando el tool calling para invocar funciones del entorno.
- Investigación sobre alineación y seguridad: al ser una variante abliterada con pesos y edición documentados, sirve para estudiar el efecto de modificar matrices residuales sobre la tasa de rechazo y la calidad de respuestas.
- Evaluación de cuantización MXFP4 en modelos MoE: el repositorio permite comparar el fichero MXFP4 de 56,91 GiB frente al BF16 nativo para medir degradación en tareas concretas.
- Prototipado de agentes multimodales con decodificación especulativa: el drafter MTP integrado reduce la latencia en generaciones largas, útil para asistentes que iteran sobre imágenes y texto.
- Despliegue en estaciones de trabajo Linux o Windows con una sola GPU de gran memoria, siempre que se use NInfer-all, como laboratorio de pruebas para modelos MoE de 95B sin infraestructura de clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.ninfer` ocupa 56,91 GiB en disco; se necesita al menos algo más de esa cifra en memoria de GPU para cargar los pesos MXFP4/MXFP8 más las cachés de atención y el codificador visual.
- GPU recomendadas: GPUs de centro de datos con 80 GB o más (H100, A100 80GB) para carga completa; no se documentan requisitos oficiales en el repositorio.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB sin estrategias de offload no documentadas.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-24.3 o posterior (builds para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). El fichero no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el modelo usa decodificación especulativa con drafter MTP, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Uncensored MXFP4 (este) | 95,2B totales / 6,7B activos | no disponible | `.ninfer` v4 | mistral-5-ecosystem-open-weight-license | solo NInfer-all |
| NemoChonk Nano Preview MXFP4 NInfer-all (WaveCut) | 95,2B / 6,7B | no disponible | `.ninfer` v4 | mistral-5-ecosystem-open-weight-license | solo NInfer-all |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (checkpoint fuente) | 95,2B / 6,7B | no disponible | MXFP4, BF16/FP32, configuración y tokenizer | no disponible en la información | no disponible |
| Mistral 5 Nano Preview (modelo original) | 95,2B / 6,7B | no disponible | safetensors (original) | mistral-5-ecosystem-open-weight-license | bibliotecas estándar de Mistral |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La edición abliterated puede producir respuestas inseguras o inexactas; la propia model card lo advierte.
- La cuantización MXFP4 en expertos y MXFP8 en 112 matrices introduce pérdida de precisión frente al checkpoint BF16, no cuantificada por el autor.
- Riesgo de alucinación presente como en cualquier modelo de lenguaje; no hay benchmarks publicados que lo cuantifiquen.
- No se declara la longitud de contexto soportada ni los idiomas cubiertos.
- El fichero solo funciona con NInfer-all 2026-12-24.3 o posterior; versiones anteriores rechazan este archivo y leen el fichero previo (`NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-ninferall-v4.ninfer`, 57,79 GiB).
- En releases hasta 2026-12-24.5 hay que escribir `OWNER/REPO:FILE` al referenciar el repositorio, porque contiene dos ficheros.
- La licencia `mistral-5-ecosystem-open-weight-license` (campo `other`) impone condiciones que deben revisarse en `LICENSE.md` antes de uso comercial; no se detallan en la información disponible.
- La dependencia de un runtime propietario y de un único mantenedor (que solicita patrocinadores para cubrir alquileres de GPU) supone un riesgo de continuidad para producción.
- El repositorio pesa 123,2 GB en total por contener dos ficheros, lo que aumenta el coste de descarga y almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all
- Fichero principal: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all/blob/main/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-r2-ninferall-v4.ninfer
- Checkpoint fuente OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/ebe02149e9b716be26b00563031bbeed35c69ba2
- Modelo original Mistral 5 Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Preview en NInfer v4: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- LoRA Uncensored en GGUF para NInfer-all: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guía de despliegue para texto, imágenes, MTP y colocación de expertos: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html
- Documentación sobre columnas de expertos: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html#expert-columns
