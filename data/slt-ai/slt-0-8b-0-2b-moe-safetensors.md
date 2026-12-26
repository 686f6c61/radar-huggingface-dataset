# SLT-AI/SLT-0.8B-0.2B-MOE-safetensors

## Resumen

SLT-0.8B-A0.2B-MOE (SafeTensors) es un modelo de generación de texto de tipo Mixture of Experts (MoE) desarrollado por SLT-AI, publicado en Hugging Face el 20 de diciembre de 2026. Se construye sobre la arquitectura `PhimoeForCausalLM` (`phimoe`) e incluye 802.577.728 parámetros totales según los metadatos del Hub, de los cuales se activan aproximadamente 0.2B por token (2 de 8 expertos), lo que reduce el coste computacional en inferencia y fine-tuning.

El modelo resuelve la necesidad de un generador de texto pequeño y rápido, con licencia Apache 2.0 y pesos en `bfloat16` (`safetensors`), orientado a generación conversacional y despliegue en entornos con recursos limitados. Admite ruso e inglés, y su formato nativo de Transformers permite integrarlo en pipelines existentes sin conversión adicional.

Su relevancia actual radica en la combinación de una arquitectura MoE agresivamente dispersa (4 capas, hidden size 2048, GQA 16/4) con un tamaño de repositorio de 6,4 GB y una licencia permisiva, lo que facilita pruebas de concepto, fine-tuning ligero y experimentación en investigación sobre modelos dispersos de menos de 1B de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PhimoeForCausalLM (`phimoe`), Mixture of Experts |
| Parámetros totales | 802.577.728 (metadatos del Hub) |
| Parámetros activos | ~0.2B por token (top-2 de 8 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos originales en `bfloat16`) |
| Idiomas soportados | inglés (`en`), ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bfloat16`) |

Datos adicionales de arquitectura presentes en la model card: `num_hidden_layers` = 4, hidden size = 2048, intermediate size = 3200, 16 cabezas de atención y 4 cabezas KV (GQA), `num_local_experts` = 8, `top-k` = 2, `vocab_size` = 32064.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Mixture of Experts denominada `phimoe` (variante PhiMoE dentro de la familia Phi de Microsoft), con 4 capas, `hidden_size` de 2048 e `intermediate_size` de 3200. Cada capa MoE contiene 8 expertos locales de los que se activan 2 (`top-k` = 2) por token, de modo que la inferencia solo ejecuta una fracción de los parámetros totales (~0.2B de 0.8B). La atención usa Grouped Query Attention con 16 cabezas de consulta y 4 de clave/valor, lo que reduce el coste de la caché KV. El vocabulario tiene 32.064 entradas.

No se han publicado en la información disponible detalles sobre el corpus de entrenamiento (número de tokens, composición del dataset), ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se describe ninguna innovación técnica adicional más allá de la propia dispersión MoE. El modelo deriva del checkpoint `SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF`, según los metadatos del Hub.

## Capacidades

- Generación de texto y conversación multi-turno con formato de plantilla (`<|user|>` / `<|assistant|>` / `<|end|>`).
- Arquitectura MoE con activación de 2 de 8 expertos, que reduce el FLOPs por token respecto a un modelo denso de 0.8B.
- Soporte de fine-tuning: los pesos en `bfloat16` con licencia Apache 2.0 permiten adaptación a tareas concretas.
- Capacidades multilingües limitadas a ruso e inglés.
- Compatible con `transformers` y con `endpoints_compatible` según las etiquetas del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito. No disponible.

## Casos de uso

- Generación conversacional en ruso e inglés para asistentes de chat ligeros: el modelo puede atender diálogos multi-turno usando la plantilla de chat documentada y el formato `transformers` estándar, con requisitos de memoria muy bajos gracias a los ~0.2B parámetros activos.
- Fine-tuning específico en dominios reducidos: los pesos en `bfloat16` y la licencia Apache 2.0 permiten adaptar el modelo a clasificación de intenciones, resúmenes o reescritura con una GPU de gama media.
- Prototipado educativo e investigación sobre MoE: su configuración de 4 capas, 8 expertos y `top-k` = 2 lo convierte en un banco de pruebas controlado para estudiar enrutamiento de expertos, balanceo de carga y efectos de la dispersión.
- Clasificación o etiquetado de texto en producción con requisitos de latencia bajos: al activar solo 0.2B de parámetros, la inferencia por token es más económica que en un denso equivalente de 0.8B.
- Generación de texto en entornos con presupuesto de memoria ajustado: el repositorio ocupa 6,4 GB en `bfloat16`, pero la cuantización a 8 o 4 bits (no documentada por el autor) podría reducirlo a rangos de 1-2 GB, viable en GPU de consumo.
- Experimentación con la variante `phimoe` en `transformers`: sirve para validar integraciones de código personalizado (`trust_remote_code=True`) en pipelines de evaluación y benchmarking.
- Generación de contenido en bilingüe ruso-inglés para herramientas internas de documentación o soporte, siempre que se valide la calidad empíricamente antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada en `bfloat16` sin cuantizar: ~1,6 GB solo para pesos (802,6 M × 2 bytes) más caché KV y overhead de activación; en la práctica, entre 2 y 4 GB según longitud de contexto (no disponible).
- Con cuantización a 8 bits (no publicada oficialmente): ~0,8-1 GB de pesos; con 4 bits: ~0,4-0,5 GB. El formato GGUF del modelo base (`SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF`) sugiere que existen versiones cuantizadas reutilizables, aunque no se detallan en esta ficha.
- Cabe con holgura en GPU de consumo: RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) y GPUs integradas con 8 GB como límite superior. También es viable en CPU para prototipado.
- GPU de datacenter (A100, H100) no son necesarias salvo para fine-tuning a mayor batch o batched inference de alto throughput.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True` (documentado en la model card). Dado el modelo base en GGUF, es razonable esperar soporte vía `llama.cpp`/`Ollama` para esa variante, pero la ficha no documenta despliegue en vLLM, TGI ni Ollama para este checkpoint SafeTensors concreto.
- Latencia y throughput estimados: no disponible. No se publican cifras de tokens/s ni tamaño de batch.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SLT-0.8B-A0.2B-MOE | ~0.8B | ~0.2B (top-2/8) | no disponible | Apache 2.0 | MoE `phimoe`, ruso e inglés |
| Phi-3.5-MoE-instruct (Microsoft) | ~41,9B | ~6,6B | 128k | MIT | Referencia MoE de la misma familia arquitectónica |
| Phi-3.5-mini-instruct | ~3,8B | denso | 128k | MIT | Denso, same familia, más parámetros activos |
| Modelos SLT-AI GGUF base | ~0.8B | ~0.2B | no disponible | no disponible | Variante GGUF del mismo modelo base |

La comparativa con modelos de tamaño exactamente equivalente (MoE <1B con `top-k` = 2) no está disponible en la información proporcionada. Las alternativas de la familia Phi incluidas arriba comparten apellido arquitectónico pero difieren mucho en escala (activos de 6,6B frente a 0,2B).

## Limitaciones y advertencias

- Modelo de muy pequeño tamaño (~0.8B totales, ~0.2B activos): es esperable una calidad de generación inferior a modelos de varios miles de millones de parámetros, con mayor riesgo de alucinación y coherencia limitada en textos largos.
- Longitud de contexto no documentada: no se puede asumir ventana extendida; la plantilla de chat y la arquitectura de 4 capas sugieren contextos cortos, a validar empíricamente.
- Solo inglés y ruso: no hay soporte declarado para castellano ni otros idiomas; no debe usarse en producción multilingüe sin validación.
- Sin datos de entrenamiento ni de alineación (RLHF/DPO no documentados): el comportamiento en temas sensibles y la adherencia a instrucciones no están garantizados.
- Requiere `trust_remote_code=True` en `transformers`: esto implica ejecutar código del autor, lo que debe revisarse en entornos de producción por motivos de seguridad.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no impone restricciones de uso, pero conviene verificar el aviso de copyright del autor en distribuciones.
- Repositorio de 6,4 GB para un modelo de ~0,8B parámetros: el tamaño sugiere ficheros duplicados o no óptimos; la descarga y el almacenamiento en caché tienen un coste superior al esperado para los pesos reales.
- Actividad limitada en el Hub: 396 descargas, 0 likes, creado el 20/12/2026 y actualizado el 24/12/2026. No hay ecosistema de la comunidad ni evidencia pública de validación externa.
- No se documentan ni benchmarks ni guías de cuantización ni tarjetas de evaluación; cualquier uso en producción debe ir precedido de evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-safetensors
- Modelo base (GGUF): https://huggingface.co/SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales.
