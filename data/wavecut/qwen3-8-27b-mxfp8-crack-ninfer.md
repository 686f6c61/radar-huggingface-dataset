# WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer

## Resumen
`WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer` es un artefacto cuantizado en formato propietario NInfer v3 del fine-tune comunitario `dealignai/Qwen3.8-27B-MXFP8-CRACK`, a su vez derivado del modelo base Qwen3.8-27B. El artefacto empaqueta los componentes de texto, visión y MTP (multi-token prediction) en un único fichero binario de 18.210.749.936 bytes (unos 18,2 GB) con 1.118 tensores y 1.422 bindings, pensado para ejecutarse mediante NInfer-all, un fork del motor de inferencia NInfer.

Su relevancia radica en que permite ejecutar un modelo multimodal de 27.000 millones de parámetros en GPUs de consumo (RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell) gracias a la cuantización groupwise de 8 bits del checkpoint original, que combina pesos MXFP8 (FP8-E4M3 empaquetados cuatro por palabra U32 con escala UE8M0 por grupo de 32 elementos) y una capa de borrador MTP en int8 afín con escalas y sesgos F16 por grupo de 128. El contexto operativo recomendado en los ejemplos de la model card es de 32.768 tokens.

El proyecto tiene un alcance de nicho: no es un lanzamiento oficial de Qwen, sino un artefacto de la comunidad con una única descarga verificada en RTX 5090 (respuestas coherentes en modo greedy, con y sin especulación MTP, y descripción correcta de una imagen de gráfico con `--vision`). El autor pide patrocinadores para costear el alquiler de GPUs con el que mantiene NInfer-all.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con capa de borrador MTP para decodificación especulativa; arquitectura interna detallada no disponible |
| Parámetros totales | 27B (según el nombre del modelo; desglose no disponible) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en los ejemplos de ejecución del servidor; 16.384 en el ejemplo de CLI; límite máximo no especificado |
| Tipos de cuantización | Groupwise int8: MXFP8 (FP8-E4M3, 4 valores por palabra U32, escala UE8M0 por grupo de 32) en texto y visión; MLX affine int8 (códigos uint8, escala y sesgo F16 por grupo de 128) en la capa MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`, contenedor binario propio de 18,2 GB); no compatible con safetensors ni GGUF |
| Librería / runtime | NInfer-all (fork de NInfer, rama `master`), build compatible 2026-12-17.4 |
| Tamaño del repositorio | 36,4 GB |
| Pipeline | image-text-to-text |
| SHA-256 del artefacto | 3d1f5c434946696a004634a12276a0b48bebc92ba637408fdb4b372d255b4659 |

## Arquitectura y entrenamiento
El artefacto se construye a partir de `dealignai/Qwen3.8-27B-MXFP8-CRACK`, un fine-tune comunitario del Qwen3.8-27B. El proceso de conversión descrito por el autor consta de tres pasos: primero se des-cuantiza el checkpoint fuente a BF16, después se renombran los tensores al layout oficial de Qwen3.8-27B y finalmente se aplica el conversor estándar de NInfer sin modificaciones. Los 582 tensores de texto y visión venían en MXFP8 (cuatro FP8-E4M3 empaquetados por palabra U32, con una escala UE8M0 `2^(b-127)` por grupo de 32 elementos); los 8 tensores de la capa de borrador MTP venían en MLX affine int8 (`w = q*scale + bias`, con escala y sesgo F16 por grupo de 128). La fórmula de des-cuantización se validó contra los pesos MTP oficiales de `Qwen/Qwen3.8-27B` con similitud coseno ≈ 1,0 y desviación estándar coincidente hasta el quinto decimal.

Como innovaciones técnicas destacables, el artefacto incluye los componentes de texto, visión y MTP, además de una cabeza de propuesta de 131.072 filas para `--lm-head-draft`, que habilita la decodificación especulativa con borradores generados por la propia capa MTP (3 borradores en la configuración verificada). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si el fine-tune empleó RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`); verificado con `--vision` sobre una imagen de gráfico descrita correctamente.
- Decodificación especulativa mediante capa MTP y `--lm-head-draft`, con 3 borradores por paso en la configuración probada.
- Servidor compatible con las APIs de OpenAI y Anthropic (`/v1`), lo que facilita la integración con clientes existentes.
- Capacidad de visión y de texto en un único artefacto, sin adaptador DFlash2.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información).
- Capacidades multilingües: no disponible.

## Casos de uso
- **Asistente de chat multimodal en local**: desplegar el servidor NInfer-all en una RTX 5090 o RTX PRO 6000 y atender conversaciones con imágenes y texto a través de la API compatible con OpenAI, con 32.768 tokens de contexto para mantener historiales largos.
- **Análisis de gráficos y documentos en estación de trabajo**: usar `--vision` para describir gráficas, tablas o capturas en un flujo de trabajo de escritorio, tal como se validó con la imagen de gráfico de la model card.
- **Prototipado de agentes con decodificación especulativa**: aprovechar la capa MTP y `--lm-head-draft` para reducir la latencia de generación en bucles de razonamiento multi-paso, con la ventaja de que el borrador viaja dentro del mismo artefacto.
- **Sustitución local de APIs en entornos con requisitos de privacidad**: al ejecutarse íntegramente en GPU local con un servidor compatible con OpenAI/Anthropic, permite procesar datos sensibles sin salida a la nube, siempre que se acepte la licencia Apache-2.0 del artefacto.
- **Evaluación de cuantización MXFP8 en GPUs de consumo**: el artefacto sirve como banco de pruebas para medir la calidad de la cuantización groupwise de 8 bits frente al checkpoint BF16 en tareas de texto y visión sobre tarjetas de 24 GB.
- **Investigación sobre fine-tunes comunitarios**: útil para comparar el comportamiento del fine-tune `MXFP8-CRACK` frente al Qwen3.8-27B oficial en tareas de generación y visión, usando el mismo motor y configuración de contexto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: el fichero pesa 18,2 GB; según la model card, en tarjetas de 24 GB cabe junto con una caché KV larga en configuración `rk4v4` o `rk8v4`. La VRAM total dependerá de la longitud de contexto y de la caché KV elegida.
- **GPUs soportadas por NInfer-all**: RTX 3090 (arquitectura 86), RTX 4090 (89), RTX 5090 (120a) y RTX PRO 6000 Blackwell. El NInfer original solo compila para RTX 5090.
- **Cabe en GPU de consumo**: sí, en RTX 3090, RTX 4090 y RTX 5090, siempre que se use NInfer-all en lugar del NInfer upstream.
- **Requisitos de software**: driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit para la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Al compilar, fijar `CMAKE_CUDA_ARCHITECTURES` a `86`, `89` o `120a`.
- **Opciones de despliegue**: NInfer-all (CLI `ninfer` y servidor `ninfer-serve`), imagen Docker con API compatible con OpenAI/Anthropic en `http://localhost:8080/v1`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- **Latencia y throughput**: no disponibles; la model card solo indica que la especulación MTP con 3 borradores produce respuestas coherentes, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer | 27B | 32.768 tokens (ejemplos) | NInfer v3 / NInfer-all | Apache-2.0 | Hugging Face, 1.125 descargas |
| dealignai/Qwen3.8-27B-MXFP8-CRACK (modelo base) | 27B | no disponible | Checkpoint cuantizado MXFP8 + MTP int8 | no disponible en la información | Hugging Face |
| Qwen/Qwen3.8-27B (modelo oficial) | 27B | no disponible | Pesos oficiales (incluye MTP) | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de contexto de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias
- **Dependencia de un fork**: el artefacto solo funciona en NInfer-all (rama `master` de `iamwavecut/ninfer-all`); el NInfer upstream no lo soporta. Esto implica un riesgo de mantenimiento si el fork deja de actualizarse.
- **Formato propietario**: no es convertible directamente a GGUF ni ejecutable en vLLM, llama.cpp, Ollama o TGI, lo que limita su integración en infraestructuras estándar.
- **Verificación limitada**: la única validación publicada es un smoke test greedy en RTX 5090 (respuestas coherentes sin especulación y con MTP de 3 borradores, y descripción correcta de una imagen de gráfico). No hay evaluación sistemática de calidad, sesgos ni alucinación.
- **Procedencia del fine-tune**: el modelo base es un fine-tune comunitario (`MXFP8-CRACK`) cuyos datos de entrenamiento, composición del dataset y método de alineación no se detallan; no se puede asumir el mismo comportamiento que el Qwen3.8-27B oficial.
- **Idiomas no especificados**: no se declara la cobertura lingüística, por lo que el rendimiento en castellano u otros idiomas distintos del inglés no está garantizado.
- **Licencia**: el artefacto declara Apache-2.0, pero la licencia del modelo base y del fine-tune intermedio no se detalla en la información disponible; conviene verificarla antes de un uso comercial.
- **Sostenibilidad del proyecto**: el autor solicita patrocinadores para costear el alquiler de GPUs con el que mantiene NInfer-all, lo que supone un riesgo de continuidad.
- **Contexto**: los ejemplos usan 32.768 tokens como configuración de servidor; no se especifica el máximo real soportado ni el impacto en VRAM de contextos mayores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer
- Modelo base (fine-tune comunitario): https://huggingface.co/dealignai/Qwen3.8-27B-MXFP8-CRACK
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Instrucciones Docker de NInfer-all: https://github.com/iamwavecut/ninfer-all#docker
- Instrucciones de compilación de NInfer-all: https://github.com/iamwavecut/ninfer-all#building
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor (patrocinio): https://selit.ski/#contact
