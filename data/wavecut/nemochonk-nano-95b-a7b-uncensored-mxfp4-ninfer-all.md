# WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all es una conversión al formato propietario NInfer v4 del modelo multimodal NemoChonk Nano 95B-A7B Uncensored, una variante "abliterada" (sin mecanismos de rechazo) del Mistral 5 Nano Preview. El modelo original, desarrollado por Mistral AI, es un transformer de mezcla de expertos (MoE) con 95.200 millones de parámetros totales y 6.700 millones activos por token, con capacidad de procesamiento de imagen y texto. La versión publicada por WaveCut cuantiza los expertos enrutados a MXFP4 y empaqueta los pesos en un único fichero `.ninfer` de 57,79 GiB.

La relevancia de esta ficha radica en que el modelo solo puede ejecutarse con el motor NInfer-all (2026-12-18.7 o superior), una runtime propia del autor del repositorio, lo que limita su portabilidad frente a formatos estándar como GGUF o safetensors. La modificación "uncensored" de OpenUncensored altera 72 tensores densos (escritores de residuo en los bloques 8 a 35) para reducir negativas, manteniendo intactos los expertos enrutados, el codificador de visión, el drafter MTP y el router respecto a los pesos de Mistral.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal con codificador de visión Pixtral y drafter MTP |
| Parámetros totales | 95.200 millones (95,2B) |
| Parámetros activos | 6.700 millones (6,7B) por token |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `--max-context 512`) |
| Tipos de cuantización | MXFP4 en expertos enrutados; BF16 y FP32 en tensores densos; Q4_0 en la matriz de salida del drafter MTP |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | Fichero propietario `.ninfer` (NInfer v4), 57,79 GiB en un único archivo |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B de parámetros totales y 6,7B activos por token, diseñado para procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`). Incluye un codificador de visión Pixtral, un drafter MTP (multi-token prediction) con una copia Q4_0 de la matriz de salida, el tokenizador Tekken v15 y una plantilla de chat compatible con las llamadas a herramientas y formatos de respuesta de mistral-common v15.

La conversión a NInfer v4 preserva los expertos enrutados originales en MXFP4 (32 códigos de cuatro bits por bloque con su escala E8M0), reordenando únicamente los nibbles empaquetados para el motor. Los tensores BF16 y FP32 mantienen su precisión original: una matriz densa BF16 cuyos bloques de 256 valores caben ocupa 12 bits por valor. La variante Uncensored de OpenUncensored (revisión `ebe0214`, 2026-12-17) modifica 72 tensores densos —28 proyecciones de salida de atención, 22 proyecciones descendentes de expertos compartidos y 22 proyecciones ascendentes de expertos enrutados— más 27 escalas FP32 asociadas, todos ellos escritores del flujo residual en los bloques 8 a 35. El resto de objetos (1.433 de 1.532) son idénticos byte a byte a los del Preview de Mistral. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Modo de razonamiento configurable mediante `--reasoning-effort` (el ejemplo de la model card usa `low`).
- Decodificación especulativa mediante el drafter MTP incluido en el fichero.
- Llamadas a herramientas y formato de respuesta según mistral-common v15.
- Capacidad de razonamiento multi-paso y uso en agentes (soportada por la plantilla de chat con tool calls).
- Comportamiento "uncensored": el ajuste de los tensores residuales reduce las negativas del modelo.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Soporte de visión: sí, mediante el codificador Pixtral.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con entrada de imagen (por ejemplo, capturas de productos o documentos) y puede integrarse en un backend con NInfer-all; la ventana de contexto real debe validarse porque no está documentada.
- Generación de código asistida con contexto visual: al aceptar imagen y texto, puede describir diagramas de arquitectura o capturas de errores y generar código asociado, con llamadas a herramientas para ejecutar comandos o consultar APIs.
- Análisis de documentos escaneados: el codificador Pixtral permite extraer información de facturas, formularios o capturas y devolver texto estructurado mediante el formato de respuesta de mistral-common v15.
- Agentes autónomos con decodificación especulativa: el drafter MTP reduce la latencia en tareas de razonamiento multi-paso donde el modelo encadena llamadas a herramientas.
- Investigación sobre alineación y seguridad: la variante abliterada permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando sus respuestas con las del Preview original de Mistral.
- Evaluación de cuantización MXFP4: comparar el rendimiento de los expertos enrutados en MXFP4 frente a los pesos originales en BF16 para medir el impacto de la cuantización en tareas de visión y texto.
- Despliegue en una sola GPU NVIDIA: el formato NInfer v4 con residencia de expertos en host (`--expert-residency host`) permite ejecutar el modelo en un único acelerador, útil para prototipado con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero `.ninfer` ocupa 57,79 GiB; con residencia de expertos en host (`--expert-residency host`) la VRAM necesaria se reduce, pero no se especifica la cifra exacta.
- GPU recomendadas: no disponible (la model card solo indica que se ejecuta en una GPU NVIDIA).
- Cabe en GPU de consumo: no disponible; el tamaño del fichero (57,79 GiB) supera la VRAM de las RTX 4090 (24 GB) en modo completo, aunque la residencia de expertos en host podría reducir el requisito.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-18.7 o superior (binarios para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all (este) | 95,2B totales / 6,7B activos | No disponible | mistral-5-ecosystem-open-weight-license | `.ninfer` (NInfer v4) | Solo NInfer-all |
| NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all | 95,2B totales / 6,7B activos | No disponible | mistral-5-ecosystem-open-weight-license | `.ninfer` (NInfer v4) | Solo NInfer-all |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B totales / 6,7B activos | No disponible | mistral-5-ecosystem-open-weight-license | MXFP4 (checkpoint fuente) | Hugging Face |
| Mistral 5 Nano Preview | 95,2B totales / 6,7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Pesos originales | Hugging Face |

## Limitaciones y advertencias

- La variante "uncensored" puede producir respuestas inseguras o inexactas; la propia model card lo advierte explícitamente.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que cuantifiquen el riesgo.
- Dependencia total de NInfer-all: el formato `.ninfer` no es compatible con motores estándar (vLLM, llama.cpp, Ollama, TGI), lo que impide desplegarlo en infraestructuras convencionales.
- Licencia `mistral-5-ecosystem-open-weight-license`: las condiciones de uso comercial deben consultarse en el fichero LICENSE.md del repositorio; no se detallan en la información disponible.
- Longitud de contexto no documentada: el ejemplo de la model card limita `--max-context 512`, por lo que el contexto real máximo debe verificarse antes de usarlo en producción.
- Idiomas soportados no especificados: no hay garantía de rendimiento multilingüe fuera del inglés.
- La modificación de 72 tensores densos puede degradar la calidad en tareas sensibles a la alineación original; no hay comparativas publicadas frente al Preview de Mistral.
- El repositorio ocupa 62,0 GB y el fichero principal 57,79 GiB, lo que exige almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Checkpoint fuente (revisión `ebe0214`): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/ebe02149e9b716be26b00563031bbeed35c69ba2
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fichero NInfer v4: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all/blob/main/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-ninferall-v4.ninfer
- Modelo original en NInfer v4: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-18.7
- Guía de configuración para texto, imágenes, MTP y colocación de expertos: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html
