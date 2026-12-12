# sahapoguz/Oguz-KTS-Bilge-9B-Sohbet-heretic

## Resumen

Oguz-KTS-Bilge-9B-Sohbet-heretic es un modelo de lenguaje conversacional en turco obtenido mediante la aplicación de una ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) con la herramienta heretic v2.1.0 sobre el modelo AlperKTS/KTS-Bilge-9B-Sohbet, que a su vez es un ajuste fino supervisado del modelo base BILGEM-AI/Bilge-9B-base desarrollado por TÜBİTAK BİLGEM. El resultado es una variante "abliterated" o sin censura, diseñada para eliminar los mecanismos de rechazo del modelo original manteniendo al máximo el resto de sus capacidades.

El modelo cuenta con 9.031.693.312 parámetros (aproximadamente 9B) y se distribuye en formato safetensors con un tamaño de repositorio de 18,1 GB, lo que sugiere pesos en precisión de 16 bits. La arquitectura se etiqueta como qwen3, lo que indica que el modelo base Bilge-9B deriva de la familia Qwen3, aunque la model card no detalla explícitamente la arquitectura interna ni la longitud de contexto.

La relevancia de este modelo radica en su enfoque: es un ejemplo de aplicación de técnicas de ablación de direcciones de rechazo sobre un modelo entrenado específicamente para turco, un idioma con menos recursos que el inglés. El autor publica métricas concretas del proceso de optimización (reducción de rechazos de 54/100 a 0/100 con una divergencia KL de 0,0480), lo que permite evaluar el compromiso entre eliminación de censura y preservación de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado qwen3; detalles no disponibles) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | Turco (etiqueta turkish); resto no disponible |
| Licencia | Other (Bilge Community License: Apache 2.0 + Bilge Additional Terms) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye en tres etapas. Primero, BILGEM-AI/Bilge-9B-base, el modelo base de TÜBİTAK BİLGEM, cuya arquitectura se etiqueta como qwen3 y que presumiblemente emplea un transformer decoder-only con atención por grupos de consultas, aunque la model card no proporciona detalles sobre número de capas, dimensiones ocultas, cabezas de atención ni composición del dataset de preentrenamiento. Segundo, un ajuste fino supervisado (SFT) para conversación en turco que da lugar a AlperKTS/KTS-Bilge-9B-Sohbet. Tercero, la aplicación de heretic v2.1.0, una herramienta que implementa Arbitrary-Rank Ablation (ARA) para identificar y eliminar direcciones en el espacio de activaciones asociadas a comportamientos de rechazo.

El proceso de optimización se documenta con la prueba (trial) 39 de 50. Sobre el conjunto mlabonne/harmful_behaviors, los rechazos pasan de 54/100 en el modelo original a 0/100 en la variante heretic. Sobre mlabonne/harmless_alpaca, la divergencia KL respecto al modelo original es de 0,0480, lo que cuantifica la degradación de comportamiento en peticiones benignas. No se especifican el número de tokens de entrenamiento, la composición del dataset de SFT ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en turco, heredada del ajuste fino Sohbet.
- Eliminación de rechazos: responde a peticiones que el modelo original rechazaba (0/100 rechazos en harmful_behaviors).
- Razonamiento y conocimiento general: capacidades heredadas del modelo base Bilge-9B, sin cuantificar en la información disponible.
- Generación de código y matemáticas: presumiblemente presente por herencia de Qwen3, pero no documentada en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara turco; el resto de idiomas no está documentado.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente el efecto de la ablación de direcciones de rechazo, comparando su comportamiento con el del modelo original KTS-Bilge-9B-Sohbet y midiendo la divergencia KL (0,0480) como proxy del coste de la eliminación de censura.
- Generación de contenido creativo en turco sin restricciones temáticas: útil para escritura de ficción, guiones o narrativa que aborde temas sensibles y que el modelo original rechazaría, aprovechando la tasa de rechazo nula documentada.
- Evaluación de robustez de filtros de seguridad: al ser un modelo sin censura, sirve como referencia para probar clasificadores de contenido y sistemas de moderación que deban detectar salidas no filtradas.
- Desarrollo de asistentes conversacionales en turco para dominios donde el modelo base ya está ajustado: el SFT Sohbet proporciona un formato de diálogo que puede aprovecharse en prototipos de atención al cliente o asistentes internos, siempre que se añada una capa de moderación externa.
- Fine-tuning posterior sobre dominios específicos en turco: al partir de un modelo de 9B con licencia permisiva con condiciones adicionales, puede adaptarse a sectores como legal, sanitario o educativo mediante SFT adicional, aunque la licencia Bilge impone restricciones que deben revisarse.
- Benchmarking de técnicas de ablación: comparar heretic v2.1.0 con otros métodos de abliteration sobre el mismo modelo base para medir el equilibrio entre eliminación de rechazos y preservación de capacidades en un idioma de recursos medios como el turco.

## Benchmarks y rendimiento

| Metrica | Modelo original | Heretic (trial 39) |
|---|---|---|
| Rechazos en mlabonne/harmful_behaviors | 54/100 | 0/100 |
| Divergencia KL en mlabonne/harmless_alpaca | 0,0000 | 0,0480 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB de pesos, con un mínimo práctico de 16 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 5-6 GB de pesos, con un mínimo práctico de 8-10 GB.
- GPU recomendadas para FP16: NVIDIA A100 (40/80 GB), H100 (80 GB), L40S (48 GB) o RTX 4090 (24 GB, ajustada).
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con contexto moderado; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB requiere cuantización de 8 bits; en GPUs de 8-12 GB requiere cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI y SGLang para safetensors en FP16; llama.cpp y Ollama requieren conversión previa a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Oguz-KTS-Bilge-9B-Sohbet-heretic | ~9B | No disponible | Bilge Community License (Apache 2.0 + términos adicionales) | Chat turco sin censura (abliterated) |
| AlperKTS/KTS-Bilge-9B-Sohbet | ~9B | No disponible | No disponible | Chat turco con SFT (modelo original) |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | No disponible | Modelo base turco (preentrenamiento) |
| Qwen3-8B (referencia de familia) | ~8B | No disponible en esta ficha | Apache 2.0 (según familia Qwen) | Modelo multilingüe generalista |

La comparación con Qwen3-8B se incluye únicamente como referencia de la familia arquitectónica etiquetada; no se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la eliminación de rechazos implica que puede generar contenido dañino, ilegal o éticamente problemático; requiere moderación externa en cualquier despliegue en producción.
- La divergencia KL de 0,0480 sobre harmless_alpaca indica una degradación medible del comportamiento en peticiones benignas respecto al modelo original; puede afectar a la calidad y coherencia de respuestas en usos legítimos.
- Sesgos conocidos: no documentados en la model card; al derivar de un modelo entrenado principalmente en turco, es probable que herede sesgos culturales y lingüísticos del corpus de preentrenamiento, pero no se cuantifican.
- Riesgo de alucinación: no evaluado en la información disponible; es esperable un comportamiento similar al del modelo base, sin datos que lo confirmen.
- Limitaciones de contexto e idioma: solo se declara turco; la longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: la Bilge Community License (Apache 2.0 + Bilge Additional Terms) puede imponer condiciones adicionales para uso comercial que deben revisarse antes de producción; el campo license:other en Hugging Face no detalla los términos completos.
- Fecha de creación del repositorio: 2026-12-11, con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se distribuyen pesos cuantizados (GGUF, GPTQ, AWQ), lo que obliga a realizar la conversión para despliegues en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahapoguz/Oguz-KTS-Bilge-9B-Sohbet-heretic
- Modelo original (SFT): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Herramienta heretic: https://github.com/p-e-w/heretic
- Built with Bilge: https://bilge.gov.tr
