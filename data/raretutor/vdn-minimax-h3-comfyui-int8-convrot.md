# Raretutor/vdn-minimax-h3-comfyui-int8-convrot

## Resumen

`Raretutor/vdn-minimax-h3-comfyui-int8-convrot` es una cuantización INT8 de la rama linear del modelo `OpenVDN/vdn-minimax-h3`, un modelo de generación de vídeo texto-a-vídeo basado en MiniMax H3 y adaptado por OpenVDN bajo la arquitectura Video DeltaNet. El repositorio lo publica el usuario Raretutor y no contiene pesos completos del modelo, sino únicamente el fichero `model_int8.safetensors` que sustituye a la rama linear original en BF16 dentro del pipeline de ComfyUI.

El objetivo es reducir el coste de despliegue del modelo base: el repositorio pasa de unos 4,3 GB a unos 2,10 GB (aproximadamente un 46 % menos) y ahorra alrededor de 4,7 GB de VRAM en el pico de carga. La cuantización utiliza Hadamard Convolutive Rotation con grupos de 256 (ConvRot), una técnica de rotación ortogonal que distribuye los valores antes de cuantizar para minimizar el ruido de cuantización y preservar la precisión visual del modelo original en BF16.

Es relevante para quienes quieran ejecutar el pipeline de generación de vídeo de OpenVDN en ComfyUI con GPUs de menor VRAM, ya que el cuantizado está pensado para integrarse de forma nativa en el nodo `RT Minimax H3 VDN` sin cambios en el flujo de trabajo. No se trata de un modelo independiente: requiere descargar el modelo base y colocar este fichero en el directorio de la rama linear.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Video DeltaNet (base MiniMax H3, rama linear cuantizada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (ConvRot, grupos de 256) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement |
| Formato de pesos | safetensors (`model_int8.safetensors`) |
| Tamaño del repositorio | 2,3 GB (fichero de pesos ~2,10 GB) |
| Modelo base | OpenVDN/vdn-minimax-h3 (checkpoint `stage-dmd-step-250`) |
| Pipeline | text-to-video |
| Librería | minimax-h3 |
| Descargas / likes | 42 / 12 |

## Arquitectura y entrenamiento

El modelo subyacente es `OpenVDN/vdn-minimax-h3`, una adaptación de MiniMax H3 bajo la arquitectura Video DeltaNet, orientada a generación de vídeo a partir de texto. El checkpoint referenciado es `stage-dmd-step-250`, lo que sugiere un proceso de destilación por matching de distribución (DMD) en la etapa 250. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Este repositorio concreto no entrena nada: aplica cuantización post-entrenamiento a la rama linear. La innovación técnica es el uso de Hadamard Convolutive Rotation (ConvRot) con tamaño de grupo 256, que rota los pesos antes de cuantizar a INT8 para evitar valores atípicos que degraden la calidad. Según la model card, el resultado es casi sin pérdida respecto al BF16 original en términos de precisión visual. El resto de componentes del modelo (atención, embeddings, etc.) permanecen en su precisión original.

## Capacidades

- Generación de vídeo a partir de prompts de texto (text-to-video).
- Integración nativa en ComfyUI mediante el nodo `RT Minimax H3 VDN`.
- Ejecución con menor huella de VRAM gracias a la rama linear en INT8.
- Compatibilidad con el pipeline de OpenVDN sin modificar el grafo de ComfyUI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo específico.

## Casos de uso

- Generación de clips de vídeo en local con ComfyUI: se descarga el modelo base y se coloca `model_int8.safetensors` en `ComfyUI/models/VDN_Minimax_H3/stage-dmd-step-250/linear_branch/`, lo que permite generar vídeo con unos 4,7 GB menos de VRAM en carga.
- Prototipado rápido en GPUs de gama alta de consumo: la reducción de tamaño a ~2,10 GB facilita iterar sobre prompts y parámetros sin agotar la memoria.
- Producción de material audiovisual de bajo presupuesto: útil para generar clips cortos a partir de descripciones textuales en estudios pequeños o creadores individuales.
- Investigación en cuantización de modelos de vídeo: sirve como referencia para evaluar el impacto de ConvRot INT8 frente al BF16 en calidad visual.
- Docencia y demostraciones: el menor requisito de VRAM permite ejecutar el pipeline en entornos de laboratorio con una sola GPU.
- Integración en flujos creativos con ComfyUI: al ser compatible de forma nativa, se puede combinar con otros nodos del ecosistema para postprocesado o composición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de eficiencia: reducción de tamaño de ~4,3 GB a ~2,10 GB (≈46 %) y ahorro de ~4,7 GB de VRAM en el pico de carga, con calidad visual descrita como casi sin pérdida respecto al BF16.

## Requisitos de hardware

- VRAM: el ahorro reportado es de ~4,7 GB en el pico de carga respecto al modelo base en BF16; la VRAM total necesaria depende del resto de componentes del pipeline de OpenVDN, no disponibles.
- GPU recomendadas: no especificadas en la información; por el tamaño del pipeline de vídeo se recomienda una GPU con al menos 16-24 GB de VRAM, aunque no hay confirmación oficial.
- GPU de consumo: no se confirma que quepa en tarjetas de 8-12 GB; el ahorro de VRAM facilita el despliegue pero no garantiza que quepa en todas.
- Despliegue: ComfyUI con el nodo `RT Minimax H3 VDN`; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vídeo de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raretutor/vdn-minimax-h3-comfyui-int8-convrot | Cuantización INT8 de rama linear | ~2,10 GB | INT8 ConvRot | MiniMax H3 Community License | Hugging Face |
| OpenVDN/vdn-minimax-h3 | Modelo base text-to-video | ~4,3 GB (rama linear) | BF16 | MiniMax H3 Community License | Hugging Face |
| MiniMaxAI/MiniMax-H3 | Modelo original | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de tamaño y VRAM.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base `OpenVDN/vdn-minimax-h3` y su estructura de directorios en ComfyUI.
- Solo se cuantiza la rama linear; el resto del pipeline mantiene su precisión original, por lo que el ahorro de VRAM es parcial.
- La licencia MiniMax H3 Community License puede imponer restricciones al uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- No hay información sobre sesgos, riesgo de alucinación visual o limitaciones idiomáticas del modelo base.
- El repositorio tiene pocas descargas (42) y likes (12), por lo que su validación por la comunidad es limitada.
- La calidad "casi sin pérdida" es una afirmación del autor; no se aportan métricas objetivas (FVD, CLIP score, etc.) que la respalden.
- No se documentan requisitos mínimos de hardware ni versiones compatibles de ComfyUI o del nodo `RT Minimax H3 VDN`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Raretutor/vdn-minimax-h3-comfyui-int8-convrot
- Modelo base: https://huggingface.co/OpenVDN/vdn-minimax-h3
- Blog del proyecto Video DeltaNet: https://openvdn.github.io/
- Modelo original MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Vídeo tutorial de uso en ComfyUI: https://www.youtube.com/watch?v=zUk6mqruWdA
