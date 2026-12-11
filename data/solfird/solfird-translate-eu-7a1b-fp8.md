# solfird/Solfird-Translate-EU-7A1B-FP8

## Resumen

Solfird-Translate-EU-7A1B-FP8 es la versión cuantizada en FP8 del modelo de traducción Solfird-Translate-EU-7A1B, desarrollado por el usuario solfird y orientado a la traducción entre las 24 lenguas oficiales de la Unión Europea. Se construye sobre la arquitectura Olala-v1.0-mini-7A1B-base de OVH, un diseño híbrido que combina capas Mamba-3 con capas de atención y un esquema de mezcla de expertos (MoE) de 256 expertos con 6 activos, lo que da un total de 6.773.124.144 parámetros.

El modelo resuelve el problema de la traducción multilingüe de alta cobertura dentro del ámbito institucional europeo, cubriendo pares de lenguas como inglés, búlgaro, checo, danés, alemán, griego, español, estonio, finés, francés, irlandés, croata, húngaro, italiano, lituano, letón, maltés, neerlandés, polaco, portugués, rumano, eslovaco, esloveno y sueco. La versión FP8 reduce el peso de los pesos de 13,59 GB en BF16 a 8,38 GB, lo que facilita el despliegue en hardware con memoria limitada.

Esta variante concreta está pensada para servirse con vLLM mediante una imagen específica de OVH y un parche de carga incluido en el repositorio. Es relevante ahora porque permite ejecutar un modelo de traducción MoE de casi 7.000 millones de parámetros en una sola GPU profesional de 32 GB, con un rendimiento medido de 237,1 tokens por segundo en pruebas de un solo flujo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 + atención con mezcla de expertos (MoE); 29 capas Mamba-3 y 7 capas de atención |
| Parámetros totales | 6.773.124.144 |
| Parámetros activos | 6 expertos activos de 256 (MoE) |
| Longitud de contexto | 32.688 tokens (según `--max-model-len` en el ejemplo de servicio) |
| Tipos de cuantización | FP8 (compressed-tensors, `float-quantized`), con 27 tensores mantenidos en BF16 |
| Idiomas soportados | 24 lenguas oficiales de la UE: en, bg, cs, da, de, el, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, FP8), con `quantization_info.json` y parche de carga `olala-quant-loader.patch` |

## Arquitectura y entrenamiento

El modelo se basa en Olala-v1.0-mini-7A1B-base de OVH, una arquitectura híbrida que intercala 29 capas Mamba-3 (modelo de espacio de estados) con 7 capas de atención tradicional, y emplea un esquema de mezcla de expertos con 256 expertos de los cuales 6 permanecen activos por token. Esta combinación busca eficiencia en el procesamiento de secuencias largas manteniendo capacidad de atención selectiva.

La versión FP8 aplica cuantización con compressed-tensors en formato `float-quantized`: los pesos se almacenan en FP8 con una escala por canal de salida y las activaciones se escalan por token en el momento del servicio. De los 945 tensores totales, 232 están cuantizados y 27 se mantienen deliberadamente en BF16 por presentar activaciones de gran magnitud según la documentación de OVH: las proyecciones del mezclador de las capas 1, 7 y 23, y los MLP de las capas 0, 1, 5 y 19. Los 686 tensores restantes se almacenan igual que en el modelo padre. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Traducción entre las 24 lenguas oficiales de la UE, con formato de instrucción de sistema "You are a translator. Reply with the translation only."
- Generación de texto multilingüe en el par de lenguas solicitado.
- Soporte de tool calling y function calling mediante el parser `olala` de vLLM (`--tool-call-parser olala --enable-auto-tool-choice`).
- Soporte de modo de razonamiento configurable mediante `reasoning_effort` (desactivable con `"disabled"`), con parser de razonamiento `olala`.
- Plantilla de chat propia (`chat_template.jinja`) compatible con el endpoint `/v1/chat/completions`.
- Capacidad de servir hasta 256 secuencias concurrentes (`--max-num-seqs 256`).
- No se documentan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Traducción institucional de documentación legal europea: el modelo se entrenó y probó con textos de legislación reciente de la UE, por lo que encaja en flujos de traducción de normativa entre las 24 lenguas oficiales con contexto de hasta 32.688 tokens.
- Localización de informes financieros y memorias anuales: el ejemplo de la model card traduce informes anuales de fondos, un caso típico de documentación corporativa multilingüe que requiere terminología consistente.
- Servicio de traducción por API: el despliegue con vLLM expone un endpoint compatible con OpenAI, lo que permite integrarlo en aplicaciones existentes sin adaptadores propios.
- Traducción de documentación técnica y de producto: la ventana de contexto amplia permite procesar secciones completas manteniendo coherencia terminológica entre párrafos.
- Atención al cliente multilingüe en la UE: el soporte de tool calling y de plantilla de chat permite construir asistentes que traduzcan y consulten sistemas externos en el idioma del usuario.
- Pipelines de publicación multilingüe: la velocidad medida de 237,1 tokens por segundo en un solo flujo y la capacidad de 256 secuencias concurrentes permiten procesar lotes de contenido en paralelo sobre una sola GPU.
- Traducción de correspondencia oficial y comunicados: el modo de razonamiento desactivable reduce latencia cuando solo se requiere traducción directa sin pasos intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (BLEU, COMET, MMLU u otros) en la información disponible. La model card indica explícitamente que la versión FP8 solo pasó pruebas de humo ("smoke-tested only; no quality scores were run for this version").

| Métrica | Resultado |
|---|---|
| Verificación de tensores | 945 tensores comprobados, sin violaciones reportadas |
| Pruebas de humo | 92 peticiones (2 por dirección desde inglés a las 23 lenguas restantes), todas con respuesta en la lengua destino y cierre limpio |
| Velocidad de generación (1 flujo) | 237,1 tokens por segundo (mediana de 5 ejecuciones tras 2 de calentamiento) |
| Hardware de la prueba | 1 NVIDIA RTX PRO 4500 Blackwell (32 GB) |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 8.376.068.856 bytes (unos 8,4 GB); con caché KV, activaciones y overhead de vLLM, la prueba se ejecutó en una GPU de 32 GB.
- GPU recomendadas: NVIDIA RTX PRO 4500 Blackwell (32 GB) validada en la prueba de humo; por tamaño de pesos, cualquier GPU profesional con 24-32 GB o superior debería poder alojarlo, aunque no se documentan otras configuraciones.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; el requisito de vLLM 0.33.0 con imagen específica de OVH y parche de carga limita las opciones.
- Opciones de despliegue: vLLM 0.33.0 mediante la imagen `ovhaillm/olala-vllm:ebbadef53` (digest `sha256:842ca5b0...`), aplicando el parche `olala-quant-loader.patch` y sirviendo con `--trust-remote-code --mamba-ssm-cache-dtype float32 --max-model-len 32688 --max-num-seqs 256`.
- Latencia y throughput: 237,1 tokens por segundo en un solo flujo sobre RTX PRO 4500 Blackwell; no se documenta throughput agregado con 256 secuencias.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros modelos de traducción en la información proporcionada. La siguiente tabla recoge únicamente los datos disponibles del modelo frente a su versión padre.

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Tamaño de pesos |
|---|---|---|---|---|---|
| Solfird-Translate-EU-7A1B-FP8 | 6.773.124.144 | 32.688 tokens | FP8 (compressed-tensors) | Apache-2.0 | 8,38 GB |
| Solfird-Translate-EU-7A1B (padre) | 6.773.124.144 | no disponible | BF16 | Apache-2.0 | 13,59 GB |
| Otros modelos de traducción comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La versión FP8 no cuenta con métricas de calidad: solo se realizaron pruebas de humo, por lo que no hay garantía de que la cuantización preserve la calidad de traducción del modelo padre.
- El despliegue requiere una imagen de vLLM concreta de OVH y un parche de carga específico; no funciona con una instalación estándar de vLLM sin esas modificaciones.
- La cobertura lingüística se limita a las 24 lenguas oficiales de la UE; no se documenta soporte para otras lenguas.
- Riesgo de alucinación y de deriva terminológica inherente a los modelos generativos, no cuantificado en la información disponible.
- No se documentan sesgos conocidos ni evaluación de sesgos en la información proporcionada.
- El uso comercial está permitido por la licencia Apache-2.0, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio por si hubiera condiciones adicionales heredadas del modelo base.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación del repositorio (2026-12-11) y el uso de arquitecturas Mamba-3 y Olala implican que las herramientas de soporte pueden ser recientes y poco probadas fuera del entorno documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solfird/Solfird-Translate-EU-7A1B-FP8
- Modelo base (padre): https://huggingface.co/solfird/Solfird-Translate-EU-7A1B
- Modelo Olala-v1.0-mini-7A1B-base de OVH: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B-base
- Parche de carga incluido en el repositorio: `olala-quant-loader.patch`
- Listado de tensores cuantizados: `quantization_info.json`
