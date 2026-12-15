# reaperdoesntknow/Symiotic-14B

## Resumen

Symiotic-14B (también referido como SymbioticLM-14B en la model card) es un checkpoint experimental de tipo híbrido simbólico-transformer construido sobre el modelo base Qwen/Qwen3-14B, publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC: Research Division. El autor lo presenta como un modelo de razonamiento cognitivo con memoria simbólica persistente, enrutado simbólico multi-etapa y evolución simbólica generativa, orientado a agentes de razonamiento, asistentes de investigación y generación simbólica de matemáticas y código.

Según los metadatos del Hub, el modelo tiene 14.768.307.200 parámetros de pesos completos (la model card menciona 17.800 millones de parámetros totales al incluir los módulos simbólicos), un tamaño de repositorio de 74,7 GB y está etiquetado como text-generation en inglés, con licencia AFL-3.0. El checkpoint se creó el 6 de mayo de 2025 y se actualizó el 14 de diciembre de 2026, acumulando unas 2900 descargas y 12 likes.

Es relevante ahora como ejemplo de la corriente de modelos híbridos que combinan un backbone transformer con módulos simbólicos y memoria externa, pero conviene tratarlo con cautela: la propia model card advierte explícitamente que las capacidades descritas reflejan la intención arquitectónica y no resultados medidos con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-14B (rotary embeddings + FlashAttention) con módulos simbólicos adicionales |
| Parametros totales | 14.768.307.200 (metadatos del Hub); la model card declara 17.800 millones incluyendo módulos simbólicos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors y model.bin en precisión completa) |
| Idiomas soportados | inglés (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, model.bin (PyTorch/LFS), memory.pt (banco de 4096 vectores simbólicos en FP32) |

## Arquitectura y entrenamiento

El backbone es el transformer Qwen3-14B con rotary embeddings y FlashAttention. Sobre él se añaden módulos simbólicos con dimensión simbólica de 8192: ThoughtDynamicsLNN (atención LSTM multi-cabeza), LiquidThoughtProcessor, CrystallineProcessor (GNN con DNAConv) y HelicalDNAProcessor (codificación helicoidal lineal). La memoria consiste en 4096 estados simbólicos en FP32 que se recuperan mediante entropía y similitud contextual, gestionados por un router que combina un clasificador de intención con compuertas de entropía para seleccionar la ruta del procesador. La model card menciona además un modo "Dream Mode" de simulación simbólica en segundo plano.

El tokenizer incluye tokens especiales adicionales como etiquetas D_LIM, PROOF y BY_MEASURE para marcar operaciones simbólicas. No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el único dataset citado en los metadatos es 0xZee/dataset-CoT-Advanced-Calculus-268, un conjunto de chain-of-thought de cálculo avanzado. La model card enlaza la arquitectura con una teoría propia denominada Discrepancy Calculus (DISC), con un operador de discrepancia y una energía de discrepancia propuesta como criterio de estabilidad de la memoria, pero no se aportan detalles de entrenamiento reproducibles.

## Capacidades

- Generación de texto en inglés con soporte de conversación multi-turno.
- Razonamiento simbólico y matemático orientado a generación de teoremas y planificación de demostraciones.
- Memoria simbólica persistente de 4096 estados, con recuperación por entropía y similitud contextual.
- Enrutado simbólico multi-etapa mediante clasificador de intención y compuertas de entropía.
- Generación simbólica de código y matemáticas según la intención declarada del autor.
- Tokens especiales para marcar operaciones simbólicas (D_LIM, PROOF, BY_MEASURE).
- Modo "Dream Mode" de simulación simbólica en segundo plano.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de visión, audio o thinking mode: no disponible.

## Casos de uso

- Agentes de razonamiento multi-paso con memoria: el banco de 4096 estados simbólicos permite recuperar contexto relevante entre turnos, útil en asistentes de investigación que necesitan mantener hipótesis y resultados parciales a lo largo de una sesión.
- Planificación de demostraciones matemáticas: los tokens simbólicos PROOF y D_LIM permiten estructurar la salida en pasos de demostración y marcar cotas o límites, adecuado para prototipos de asistentes de matemáticas formales.
- Síntesis de código con anotaciones simbólicas: el modelo puede generar código acompañado de etiquetas simbólicas que describan precondiciones o invariantes, útil en pipelines de verificación experimental.
- Investigación sobre híbridos simbólico-neurales: como checkpoint experimental, sirve de base para estudiar cómo interactúan los módulos simbólicos con el backbone transformer en tareas de razonamiento.
- Simulaciones científicas simbólicas: el modo Dream Mode y los procesadores helicoidales permiten experimentar con generación de trayectorias o estructuras simbólicas en dominios no suaves.
- Prototipos de diálogo científico en inglés: aunque no está ajustado para QA general, puede emplearse en conversaciones técnicas acotadas donde el contexto simbólico aporte estructura.
- Evaluación de la teoría DISC: el modelo implementa el operador de discrepancia como criterio de consolidación de memoria, por lo que puede usarse para validar experimentalmente esa propuesta teórica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que las afirmaciones de capacidad describen la intención arquitectónica y no resultados medidos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 30 GB solo para los pesos del backbone de 14,8B, más los módulos simbólicos y el banco de memoria en FP32 (4096 vectores de dimensión 8192, unos 134 MB adicionales).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o H200 para inferencia en precisión completa; una RTX 4090 de 24 GB no permite cargar el modelo sin cuantización, y no se distribuyen pesos cuantizados.
- Cabe en GPU de consumo: no en precisión completa; requeriría cuantización propia (no disponible en el repo).
- Opciones de despliegue: transformers con PyTorch es la vía documentada; text-generation-inference aparece como tag del Hub; vLLM, llama.cpp y Ollama no están confirmados para los módulos simbólicos personalizados.
- Latencia y throughput estimados: no disponible. La model card señala que FlashAttention y los módulos simbólicos incrementan el uso de VRAM durante la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Symiotic-14B | 14,8B (17,8B con módulos simbólicos) | no disponible | AFL-3.0 | Híbrido simbólico-transformer experimental, solo inglés |
| Qwen/Qwen3-14B | 14,8B | no disponible en esta ficha | Apache 2.0 (según el modelo base) | Modelo base denso, sin módulos simbólicos |
| Symbiotic-8B | no disponible | no disponible | no disponible | Variante menor de la misma serie SymbioticAI |
| Symbiotic-1B | no disponible | no disponible | no disponible | Variante pequeña de la misma serie SymbioticAI |

La comparación directa con Qwen3-14B es la más informativa: comparten backbone y tamaño de pesos, pero Symiotic-14B añade módulos simbólicos y memoria persistente a costa de un repositorio de 74,7 GB y de una licencia más restrictiva (AFL-3.0 frente a la del modelo base). No hay datos de rendimiento que permitan afirmar mejoras sobre el base.

## Limitaciones y advertencias

- La model card declara que es un checkpoint experimental de investigación y que las capacidades descritas son intención arquitectónica, no resultados verificados.
- No está ajustado por instrucciones para QA general; el razonamiento simbólico puede degradar respuestas conversacionales estándar.
- La memoria simbólica requiere curación y sembrado manual para ser útil; sin ello, su aporte es limitado.
- Solo soporta inglés según los metadatos.
- Riesgo de alucinación no evaluado; al no haber benchmarks publicados, no hay evidencia de fiabilidad en producción.
- La licencia AFL-3.0 impone obligaciones de atribución y condiciones específicas para uso comercial; conviene revisar sus términos antes de desplegar.
- El repositorio de 74,7 GB y la ausencia de pesos cuantizados dificultan el despliegue en hardware de consumo.
- Los módulos simbólicos personalizados pueden no ser compatibles con servidores de inferencia estándar como vLLM o llama.cpp.
- La documentación mezcla afirmaciones técnicas con material teórico propio (Discrepancy Calculus) sin validación externa, lo que exige escepticismo sobre las garantías de estabilidad de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Colección SymbioticAI: https://huggingface.co/collections/reaperdoesntknow/symbioticai-a-collection-of-symbolic-transformers-for-th-681a7f98b5e2397d10192c9a
- Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Metodología "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Modelo base Qwen/Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset citado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
