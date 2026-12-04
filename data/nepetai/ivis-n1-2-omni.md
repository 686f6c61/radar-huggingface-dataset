# nepetai/Ivis-N1.2-Omni

## Resumen

Ivis-N1.2-Omni (identificado en la model card como Ivis-N1.2-Nano) es un modelo multimodal texto-visión desarrollado por la empresa Nepetai, con autores acreditados Hassan Al-Mazhani y Mohamed Al-Azzi. Se presenta como un modelo fundacional orientado principalmente al árabe, con soporte nativo de inglés y japonés, además de código y razonamiento matemático. Su propuesta diferencial es una arquitectura híbrida que combina capas de atención Transformer con capas Mamba (SSM selectivo) y capas de mezcla de expertos dispersa, lo que reduce los parámetros activos por token frente al total.

El modelo declara 2.010 millones de parámetros totales y 1.305 millones activos por token (configuración 2B A1.3B), con 24 capas híbridas y una ventana de contexto de 128.000 tokens. El repositorio en Hugging Face, sin embargo, reporta 2.824 millones de parámetros en los tensores safetensors, una discrepancia respecto a la cifra de la model card que conviene tener en cuenta al planificar el despliegue. El tamaño del repositorio es de 140,1 GB, lo que sugiere la presencia de pesos en varias precisiones o de componentes adicionales (codificador visual, tokenizador, checkpoints).

Es relevante ahora porque ocupa un nicho poco cubierto: modelos pequeños con contexto muy largo, capacidad de visión y enfoque multilingüe árabe bajo licencia Apache-2.0. Para desarrolladores que necesitan procesar documentos largos en árabe o construir agentes con entrada visual sin depender de APIs propietarias, es una alternativa a considerar, aunque la documentación pública disponible es todavía escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Transformer-Mamba-MoE (18 capas GQA + 6 capas Mamba Selective SSM, 4 capas MoE) |
| Parametros totales | 2.010.071.296 según model card; 2.824.627.496 según safetensors del repo |
| Parametros activos | 1.305.370.880 (~1,3B, enrutamiento Top-1 sobre 8 expertos) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Árabe, inglés, japonés (más código y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code, requiere cargar código del repositorio) |

## Arquitectura y entrenamiento

La arquitectura es híbrida y unificada. De las 24 capas totales, 18 son de atención Transformer con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor) y 6 son capas Mamba de espacio de estados selectivo, intercaladas aproximadamente cada cuatro capas. Sobre esta columna se añaden 4 capas de mezcla de expertos dispersa con 8 expertos por capa y enrutamiento Top-1, es decir, solo se activa un experto por token. La dimensión oculta es 2048, la dimensión intermedia del FFN es 5324 y la de los expertos MoE es 4096. El vocabulario es compacto: 13.752 tokens, ajustado a árabe, inglés, japonés, código y notación matemática.

El modelo incorpora un codificador visual para entrada de imágenes, por lo que es multimodal texto-visión. No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por preferencias. Tampoco se detallan innovaciones de inferencia como decodificación especulativa. La combinación de Mamba con atención y MoE busca reducir el coste computacional por token manteniendo capacidad expresiva, un patrón habitual en modelos que priorizan eficiencia en contexto largo.

## Capacidades

- Generación de texto conversacional en árabe, inglés y japonés.
- Razonamiento matemático y resolución de problemas paso a paso (la model card incluye ejemplos de ecuaciones).
- Generación de código, con ejemplos de funciones en Python en la model card.
- Comprensión de imágenes mediante codificador visual (entrada multimodal texto-imagen).
- Procesamiento de contexto largo: hasta 128.000 tokens, adecuado para documentos extensos o historiales de conversación amplios.
- Soporte de etiquetas think para razonamiento explícito, según la model card.
- Orientación a uso como agente conversacional (etiqueta agent en los metadatos).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Análisis de documentos legales o administrativos en árabe: con 128.000 tokens de contexto puede ingerir contratos completos y responder preguntas sobre cláusulas concretas sin fragmentar el texto.
- Atención al cliente multilingüe: cubre árabe, inglés y japonés en un mismo modelo, útil para organizaciones con usuarios en esos mercados y conversaciones multi-turno largas.
- Extracción de información de imágenes y formularios: el codificador visual permite procesar capturas, escaneos o diagramas junto a instrucciones textuales.
- Asistencia a desarrolladores en regiones arabófonas: generación de código y explicaciones en árabe, con vocabulario específico de programación en el tokenizador.
- Tutoría educativa de matemáticas: resolución guiada de problemas con razonamiento paso a paso, útil en plataformas de aprendizaje.
- Procesamiento de corpus largos para resumen: investigación y análisis documental donde la ventana de contexto extensa evita técnicas de recuperación.
- Prototipado de agentes locales: al ser pequeño y con licencia permisiva, sirve para experimentar con pipelines de agentes sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con ~2,8B parámetros en los tensores del repo, en FP16 se necesitan aproximadamente 5,6 GB solo para pesos; en BF16 similar. Con cuantización a 8 bits bajaría a ~2,8 GB y a 4 bits a ~1,4 GB, aunque no se documentan variantes cuantizadas oficiales.
- El repo de 140,1 GB sugiere que puede haber múltiples checkpoints o pesos en precisión completa; conviene revisar los archivos antes de descargar.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) debería bastar para inferencia en FP16 con contexto moderado; el contexto de 128K exige gestión de caché KV y puede necesitar A100 40/80 GB o H100 para secuencias muy largas.
- Cabe en GPU de consumo (RTX 3060 12 GB en cuantización, RTX 4070/4080 en FP16 con contexto corto).
- Opciones de despliegue: al usar custom_code, requiere transformers con confianza remota o el código del repositorio; vLLM y TGI solo si existe soporte para la arquitectura híbrida Mamba-MoE, que no está confirmado. llama.cpp/Ollama dependerían de conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ivis-N1.2-Omni | ~2,0-2,8B (1,3B activos) | 128K | Apache-2.0 | Multimodal, híbrido Mamba-MoE, foco árabe |
| Qwen2.5-3B | 3,1B | 32K (128K en variantes) | Apache-2.0 | Transformer denso, multilingüe amplio, sin visión en la versión base |
| Gemma 2 2B | 2,6B | 8K | Gemma license | Transformer denso, sin visión, licencia restrictiva |
| SmolVLM-2B | ~2B | 8K | Apache-2.0 | Vision-language compacto, contexto corto |

La comparativa es orientativa: no hay benchmarks públicos de Ivis-N1.2-Omni que permitan una comparación de rendimiento rigurosa con estas alternativas.

## Limitaciones y advertencias

- Discrepancia entre los parámetros declarados en la model card (2,01B) y los del repositorio safetensors (2,82B); verificar antes de dimensionar infraestructura.
- Documentación muy limitada: sin datos de entrenamiento, sin benchmarks y sin guía de despliegue, lo que dificulta evaluar calidad y reproducibilidad.
- Riesgo de alucinación inherente a modelos generativos pequeños; no se documentan mitigaciones.
- Cobertura lingüística limitada a árabe, inglés y japonés; el rendimiento en castellano no está garantizado.
- El uso de custom_code implica ejecutar código del autor al cargar el modelo, con el riesgo de seguridad asociado.
- Aunque la licencia es Apache-2.0, la model card reclama derechos de propiedad intelectual sobre el diseño y el entrenamiento; conviene revisar la compatibilidad para uso comercial.
- Sin variantes cuantizadas oficiales publicadas; el despliegue en producción requeriría trabajo adicional de conversión y validación.
- El contexto de 128K no implica que el modelo lo aproveche con la misma calidad en todos los tramos; no hay evaluaciones publicadas de rendimiento por longitud.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.2-Omni
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
