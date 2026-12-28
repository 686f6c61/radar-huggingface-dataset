# Omiii0/Kimi-K3

## Resumen

Kimi K3 es un modelo multimodal nativo de pesos abiertos orientado a tareas agénticas, publicado por Moonshot AI. Se trata de un Mixture-of-Experts (MoE) de 2,8 billones de parámetros totales con 104B parámetros activos, lo que lo convierte en el primer modelo abierto de clase 3T según sus desarrolladores. La arquitectura combina Kimi Delta Attention (KDA) y Attention Residuals (AttnRes) sobre un framework Stable LatentMoE que activa 16 de 896 expertos.

El modelo integra comprensión de texto, imágenes y vídeo en un único modelo y soporta una ventana de contexto de 1 millón de tokens. Está diseñado para sesiones largas de ingeniería (código de larga duración, repositorios grandes, orquestación de herramientas de terminal) y para trabajo de conocimiento agéntico (investigación profunda, visualizaciones, edición de vídeo).

La model card enlaza una versión posterior, `moonshotai/Kimi-K3.1-Pro`, y el repositorio aparece bajo el usuario `Omiii0` con 0 descargas y 0 likes en el momento de la consulta. Toda la información técnica proviene de la model card del autor; el recuento de parámetros del repositorio no está verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Kimi Delta Attention (KDA) y Attention Residuals (AttnRes) |
| Parámetros totales | 2,8T (2,8 billones) |
| Parámetros activos | 104B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | 8-bit (etiqueta del repositorio); no disponible más detalle |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3 License (license: other, license_name: kimi-k3) |
| Formato de pesos | safetensors, compressed-tensors |

## Arquitectura y entrenamiento

Kimi K3 es un transformer MoE de 93 capas (1 capa densa) con 69 capas de atención KDA y 24 capas de Gated MLA. La dimensión oculta de atención es 7168 con 96 cabezas de atención; la dimensión latente del MoE es 3584 y cada experto tiene dimensión oculta 3072. El framework Stable LatentMoE escala la dispersión del MoE activando 16 de 896 expertos, lo que según la model card supone una mejora aproximada de 2,5× en eficiencia de escalado respecto a Kimi K2.

La model card destaca también la combinación de KDA con Attention Residuals como base arquitectónica, junto con capacidades de visión nativa (texto, imagen y vídeo en el mismo modelo). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y trabajo de conocimiento agéntico.
- Codificación de larga duración: sesiones de ingeniería extensas, navegación de repositorios grandes y orquestación de herramientas de terminal (optimización de kernels GPU, desarrollo de compiladores, desarrollo de juegos con visión en el bucle, CAD y diseño de chips, según la model card).
- Trabajo de conocimiento de extremo a extremo: investigación profunda con visualizaciones interactivas, widgets, dashboards y diseño de movimiento y edición de vídeo.
- Multimodalidad nativa: comprensión de texto, imágenes y vídeo en el mismo modelo.
- Contexto largo de hasta 1 millón de tokens.
- Capacidad conversacional (etiqueta `conversational`) y pipeline `image-text-to-text`.
- Soporte de `custom_code` en transformers.
- No se detalla en la información disponible si hay tool calling, function calling o etiquetas think; si el modelo las soporta, la model card no lo especifica.

## Casos de uso

- Agentes de ingeniería de software de larga duración: el modelo puede mantener sesiones extensas sobre repositorios grandes y orquestar herramientas de terminal, gracias a su ventana de 1M tokens y a los 104B parámetros activos que permiten razonamiento de alta capacidad con coste de inferencia acotado por el MoE.
- Revisión de código y auditoría de repositorios completos: la ventana de 1M tokens permite cargar ficheros y contexto de repositorio extensos sin troceado agresivo, útil para revisiones de seguridad y deuda técnica.
- Investigación profunda automatizada: generación de informes con visualizaciones interactivas y dashboards a partir de fuentes documentales y datos estructurados.
- Asistentes multimodales de soporte técnico: el pipeline `image-text-to-text` permite analizar capturas, diagramas e imágenes junto con instrucciones de texto en un mismo turno.
- Análisis de vídeo y edición asistida: la comprensión nativa de vídeo habilita tareas de resumen, anotación y diseño de movimiento.
- Diseño asistido por computador y CAD: la model card menciona explícitamente CAD y diseño de chips entre las aplicaciones de codificación de larga duración.
- Procesamiento de documentos extensos con contexto largo: contratos, expedientes o normativa de cientos de miles de tokens en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye la etiqueta `eval-results`, pero la model card no proporciona cifras de MMLU, HumanEval, GSM8K ni de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2,8T parámetros totales y pesos en safetensors/compressed-tensors, el despliegue requiere infraestructura multi-GPU de gran escala; no se dan cifras concretas de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del modelo (repositorio de 1561,0 GB) no es viable en GPU de consumo con la información disponible.
- Opciones de despliegue: la model card indica `transformers` como librería y `custom_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3 | 2,8T totales / 104B activos | 1M | Sí (texto, imagen, vídeo) | Kimi K3 License | Pesos abiertos en Hugging Face |
| Kimi K2 | no disponible en la información | no disponible | no disponible | no disponible | Mencionado como referencia en la model card |
| Kimi K3.1-Pro | no disponible | no disponible | no disponible | no disponible | Enlazado como `new_version` en la model card |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de los modelos alternativos, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado según la información de Hugging Face; las cifras de 2,8T y 104B provienen de la model card del autor.
- El repositorio aparece bajo el usuario `Omiii0` con 0 descargas y 0 likes; no hay evidencia en la información disponible de que sea el repositorio oficial de Moonshot AI, aunque la model card enlaza recursos de Moonshot AI.
- Licencia `other` con nombre `kimi-k3`: las condiciones de uso comercial no están detalladas en la información disponible; es necesario consultar el fichero LICENSE del repositorio antes de un uso en producción.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada.
- La model card indica que existe una versión posterior (`moonshotai/Kimi-K3.1-Pro`), por lo que esta ficha puede quedar obsoleta.
- El tamaño del repositorio (1561,0 GB) implica requisitos de almacenamiento y despliegue muy elevados.

## Enlaces

- Hugging Face: https://huggingface.co/Omiii0/Kimi-K3
- Organización en Hugging Face: https://huggingface.co/moonshotai
- Versión posterior: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia: https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE
- Blog técnico: https://www.kimi.com/blog/kimi-k3
- Informe técnico: https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf
- Web oficial: https://www.moonshot.ai
- Chat: https://www.kimi.com
- Twitter: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
