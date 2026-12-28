# nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit

## Resumen
Qwen4-35B-A3B-Unbound-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen4-35B-A3B-Unbound v2.0, publicada por nokeepai (nokeep labs). Se trata de una variante de tipo árbol de mezcla de expertos (MoE) de la familia Qwen4, derivada del checkpoint BF16 verificado de 35.000 millones de parámetros totales y 3.000 millones de parámetros activos según la nomenclatura A3B. El pipeline declarado es `image-text-to-text`, es decir, un modelo multimodal de imagen y texto con soporte para conversación.

El modelo base pertenece a la línea "Unbound" de nokeep, que se describe en la model card como un ajuste "uncensored" que responde directamente a peticiones sensibles o dañinas sin rechazos de seguridad por capas. Esta versión MLX-6bit ocupa 43,56 GiB en disco y está pensada para ejecutarse en máquinas Apple Silicon con 64 GB o más de memoria unificada mediante `mlx-vlm`, con el procesador multimodal `Qwen4Processor` intacto.

La relevancia de esta ficha radica en que ofrece un espacio de pesos de 6 bits verificado (26 archivos con checksums SHA-256) para Macs de memoria unificada alta, lo que permite ejecutar localmente un MoE multimodal de 35B totales/3B activos. Su licencia Apache 2.0 con NOTICE permite uso comercial, aunque el propio autor advierte de que el modelo no aplica salvaguardas y exige moderación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) de la familia Qwen4, multimodal de imagen y texto (`qwen4_moe`); número de capas, cabezas de atención y configuración de expertos no disponibles |
| Parametros totales | 35B según nomenclatura del nombre del modelo (recuento sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | 3B según nomenclatura A3B (recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX de 6 bits (unica variante en este repositorio) |
| Idiomas soportados | en, zh, multilingual (según etiquetas; comprobación en directo con probes en inglés, alemán y ruso) |
| Licencia | Apache-2.0 (con obligación de conservar NOTICE) |
| Formato de pesos | safetensors cuantizados para MLX (9 shards `model-0000X-of-00009.safetensors`, más `model-mtp.safetensors`); 43,56 GiB totales |

## Arquitectura y entrenamiento
El modelo base es un Qwen4 de arquitectura MoE con enrutamiento a expertos, identificado en las etiquetas como `qwen4_moe`. El nombre indica 35B parámetros totales y 3B activos por token, patrón típico de los MoE dispersos de la familia Qwen. Dado que el pipeline es `image-text-to-text`, incorpora un *encoder* visual o procesador multimodal (`Qwen4Processor`, `preprocessor_config.json`, `video_preprocessor_config.json`) que aporta capacidades de visión y vídeo además del procesamiento de texto.

El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. La model card sí indica que el modelo base "Unbound v2.0" procede de un ajuste con fines de eliminar las capas de rechazo de seguridad, y que esta versión MLX se ha convertido directamente desde los pesos BF16 verificados. Se incluye un archivo `model-mtp.safetensors`, que corresponde a un *multi-token prediction head*, componente empleado en decodificación especulativa para acelerar la generación; no se detalla su configuración en la información disponible.

## Capacidades
- Generación de texto conversacional en formato multi-turno (pipeline `conversational`).
- Procesamiento multimodal de imagen y texto (tipo `image-text-to-text`, con soporte de preprocesado de vídeo declarado).
- Razonamiento y generación de código y matemáticas: capacidades atribuibles a la familia Qwen4, aunque los benchmarks concretos solo se documentan en la ficha del modelo BF16 base.
- Multilingüe: etiquetas en inglés, chino y categoría multilingüe; pruebas en directo con inglés, alemán y ruso.
- Modo "uncensored": responde sin filtros de seguridad ante peticiones sensibles o dañinas (comportamiento declarado por el autor, no una ventaja para producción sin moderación).
- Decodificación especulativa mediante la cabeza MTP incluida (`model-mtp.safetensors`).
- Integración con `mlx-vlm` para inferencia en Apple Silicon.
- Soporte de *tool calling* / *function calling*: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.

## Casos de uso
- Asistente local en Mac de 64 GB o más: el modelo cabe en memoria unificada en formato MLX-6bit (43,56 GiB) y puede ejecutarse con `mlx-vlm`, permitiendo conversaciones privadas sin salida a la nube. Es adecuado por el equilibrio entre tamaño y requisitos de hardware en entornos Apple Silicon.
- Análisis de imágenes en local: al mantener el procesador multimodal `Qwen4Processor`, se puede usar para describir imágenes, extraer texto o responder preguntas sobre capturas en un flujo de trabajo offline. Apropiado cuando la confidencialidad impide enviar datos a APIs externas.
- Experimentación con MoE disperso para investigadores: con 35B totales y 3B activos, sirve como banco de pruebas para estudiar enrutamiento de expertos, latencia por token activo y comportamiento de cuantización de 6 bits en MLX.
- Generación de texto creativo sin filtros: la naturaleza "uncensored" lo hace útil en investigación de seguridad, estudios de red-teaming y evaluación de robustez de filtros, siempre con moderación independiente. No es adecuado como servicio abierto a usuarios finales sin controles.
- Evaluación de cuantización: al estar verificado con SHA-256 y con `mlx-vlm` 3/3 en directo, resulta útil para comparar pérdidas de calidad de 6 bits frente a los pesos BF16 de referencia.
- Prototipado de asistentes multilingües (inglés, chino, alemán, ruso) en Mac locales para equipos de desarrollo que quieren integrar un modelo de 35B en herramientas internas sin depender de infraestructura GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio enlaza a la ficha del modelo BF16 base (`nokeepai/Qwen4-35B-A3B-Unbound`) donde, según la propia model card, se publican 16 benchmarks BF16, tablas de chat de 10 idiomas y el desglose de `unboundBench v3`, pero los números concretos no se han incluido en la información disponible de esta ficha. Tampoco se reporta throughput ni latencia en tokens por segundo.

## Requisitos de hardware
- **VRAM / memoria unificada estimada:** 43,56 GiB solo de pesos en MLX-6bit. El autor recomienda Macs con **64 GB o más de memoria unificada**, dejando margen para el contexto KV, el procesador de imagen y el sistema operativo.
- **GPU recomendadas:** solo Apple Silicon (MLX); no se declara compatibilidad con A100, H100 ni RTX 4090 en esta variante. Para esas GPUs habría que recurrir al checkpoint BF16 original u otras cuantizaciones, no disponibles en este repositorio.
- **¿Cabe en GPU de consumo?** En Apple Silicon sí cabe en Mac con 64 GB (M2/M3/M4 Max o Ultra). No es compatible con GPUs NVIDIA/AMD de consumo en este formato MLX.
- **Opciones de despliegue:** `mlx-vlm` (verificado en directo, 3/3); vLLM, llama.cpp, Ollama y TGI no están soportados para pesos MLX en este formato.
- **Latencia y throughput:** no disponibles. No se proporcionan cifras de tokens por segundo ni tiempos de primera token en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-6bit | 35B totales / 3B activos (sin verificar) | no disponible | MLX-6bit (safetensors) | Apache-2.0 + NOTICE | Hugging Face, 3.504 descargas, 6 likes |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos (sin verificar) | no disponible | BF16 safetensors | Apache-2.0 + NOTICE | Hugging Face (modelo base oficial) |

En la información disponible no se describen otros modelos comparables de la misma categoría con datos verificables. Los benchmarks de la ficha BF16 base no se han incluido en esta consulta, por lo que no se puede establecer comparación numérica con otras alternativas de MoE multimodal.

## Limitaciones y advertencias
- **Política de seguridad desactivada:** el autor advierte explícitamente de que el modelo sigue instrucciones dañinas y no aplica rechazos por capas. Es imprescindible añadir moderación y comprobaciones de aprobación antes de exponerlo a usuarios finales o conectar tools.
- **Riesgo de alucinación:** no se documenta en la model card; habitual en modelos generativos. Cualquier uso en producción debe acompañarse de citación y validación.
- **Licencia:** Apache-2.0 permite uso comercial y redistribución, pero obliga a conservar `NOTICE` conforme a Apache-2.0 §4(d). El autor "aprecia" la atribución en APIs hospedadas, aunque no la impone contractualmente.
- **Contexto y configuración de entrenamiento desconocidos:** no se publica la longitud de contexto máxima ni el dataset de entrenamiento; no hay garantía interpretable sobre ataques de prompt injection multi-turno de contexto largo.
- **Cuantización de 6 bits:** puede introducir degradaciones de calidad frente al BF16 original, especialmente en razonamiento matemático y código; requiere comparación contra el checkpoint base.
- **Compatibilidad de hardware restringida:** solo Apple Silicon; no sirve para servidores NVIDIA/AMD estándar.
- **Idiomas:** las etiquetas declaran en/zh/multilingual, pero las pruebas de la card solo mencionan inglés, alemán y ruso; el comportamiento en español y otras lenguas no está verificado.
- **Recuento de parámetros:** los tamaños 35B/3B provienen del nombre del modelo y no están verificados; no se debe inferir VRAM a partir de ese dato, sino de los 43,56 GiB de pesos del repositorio.

## Enlaces
- [Repositorio Hugging Face (MLX-6bit)](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit)
- [Modelo base BF16](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- [Perfil de nokeepai en Hugging Face](https://huggingface.co/nokeepai)
- [Sitio de nokeep labs](https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2)
- [API de nokeep (hosted)](https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4)
- [X @nokeepai](https://x.com/nokeepai)
- [X @nikshepsvn](https://x.com/nikshepsvn)
- [X @mad3man0](https://x.com/mad3man0)
- [Discord de nokeep](https://discord.gg/DPyCnbFE6b)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [SHA256SUMS.txt del repositorio](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit/blob/main/SHA256SUMS.txt)
