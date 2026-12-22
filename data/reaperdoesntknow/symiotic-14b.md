# reaperdoesntknow/Symiotic-14B

## Resumen

Symiotic-14B (denominado "SymbioticLM-14B" en su model card) es un checkpoint experimental de investigación desarrollado por el usuario reaperdoesntknow, vinculado a Convergent Intelligence LLC. Se construye como un ajuste fino de Qwen/Qwen3-14B al que se le añaden módulos simbólicos y un banco de memoria persistente de 4096 estados vectoriales en FP32. La propuesta es un híbrido simbólico-transformer orientado a razonamiento cognitivo y generación simbólica de matemáticas y código.

El modelo declara 14.768.307.200 parámetros según los metadatos del Hub (la model card menciona 17,8 mil millones, cifra que no coincide con los pesos publicados). El contexto, la cuantización y el resto de especificaciones estándar de Qwen3-14B no se detallan en la información disponible. Es relevante ahora como ejemplo de línea de investigación en memoria persistente y enrutado simbólico sobre un backbone transformer, aunque el propio autor advierte que las capacidades descritas son intención arquitectónica y no resultados medidos con benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-14B (rotary embeddings, FlashAttention) con módulos simbólicos adicionales (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor, HelicalDNAProcessor) |
| Parámetros totales | 14.768.307.200 (metadatos del Hub); la model card indica 17,8 B, dato no coincidente |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y bin; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | inglés (en) |
| Licencia | AFL-3.0 |
| Formato de pesos | safetensors y model.bin; memoria en memory.pt (FP32) |

## Arquitectura y entrenamiento

El backbone es el transformer Qwen3-14B con rotary embeddings y FlashAttention. Sobre él se añaden módulos simbólicos con dimensión simbólica de 8192: ThoughtDynamicsLNN (atención LSTM multi-cabeza), LiquidThoughtProcessor, CrystallineProcessor (GNN con convolución DNA) y HelicalDNAProcessor (codificación helicoidal lineal). Incorpora un banco de memoria de 4096 estados simbólicos en FP32 recuperados mediante entropía y similitud contextual, un router basado en clasificador de intención con compuerta de entropía para seleccionar el procesador, y un "Dream Mode" de simulación simbólica en segundo plano. El tokenizador incluye etiquetas simbólicas especiales como `<D_LIM>`, `<PROOF>` y `<BY_MEASURE>`.

No se informa del número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El único dataset referenciado en los metadatos es 0xZee/dataset-CoT-Advanced-Calculus-268, orientado a cadenas de pensamiento de cálculo avanzado. La model card enlaza la memoria persistente con una teoría propia, el "Discrepancy Calculus" (DISC), que propone la energía de discrepancia como criterio de estabilidad de la consolidación de memoria; se trata de material teórico del autor, no de resultados experimentales verificados.

## Capacidades

- Generación de texto en inglés con soporte conversacional.
- Razonamiento simbólico y multi-etapa mediante enrutado entre procesadores simbólicos.
- Memoria persistente de 4096 estados simbólicos con recuperación por entropía y similitud contextual.
- Generación de teoremas y planificación de demostraciones simbólicas (uso previsto declarado).
- Síntesis de matemáticas y código en dominios no suaves o discontinuos (uso previsto declarado).
- Soporte de etiquetas simbólicas especiales en el tokenizador (`<D_LIM>`, `<PROOF>`, `<BY_MEASURE>`).
- Modo "Dream Mode" de simulación simbólica en segundo plano.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales multi-paso con memoria: el banco de 4096 estados simbólicos permite recuperar contexto estructurado entre turnos, útil en diálogos largos donde se requiere recordar hechos o pasos previos.
- Planificación de demostraciones matemáticas: el modelo está orientado a generar y estructurar pruebas simbólicas, aprovechando las etiquetas especiales de prueba y medida.
- Investigación en razonamiento simbólico-neural: sirve como banco de pruebas para estudiar cómo interactúan módulos simbólicos (LNN, GNN, codificación helicoidal) con un transformer de 14B.
- Generación de código en dominios matemáticos: el ajuste sobre cadenas de pensamiento de cálculo avanzado lo hace adecuado para tareas de síntesis de código numérico o simbólico.
- Simulaciones científicas simbólicas: el "Dream Mode" y los procesadores simbólicos permiten explorar hipótesis en dominios no suaves o discontinuos.
- Experimentación con memoria persistente: investigadores pueden sembrar y curar el banco de memoria para evaluar mecanismos de consolidación y recuperación por entropía.
- Evaluación de teorías propias (DISC): el modelo se presenta como implementación de referencia para validar criterios de energía de discrepancia en consolidación de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card advierte que las capacidades descritas reflejan intención arquitectónica y no resultados medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 14,77 B parámetros, en FP16 se estiman aproximadamente 30 GB de pesos; en cuantizaciones de 8 bits o 4 bits el rango bajaría a unos 15 GB y 8-9 GB respectivamente, pero no se publican cuantizaciones oficiales.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encajaría en A100 40/80 GB, H100 o configuraciones multi-GPU; en consumer GPU solo con cuantización agresiva no oficial.
- Cabe en consumer GPU: no de forma directa en FP16; posible en RTX 4090 (24 GB) solo con cuantización de 8 bits o inferior, no publicada.
- Opciones de despliegue: transformers (librería declarada) y text-generation-inference (tag de endpoints compatibles). No se listan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. La model card advierte que FlashAttention y los módulos simbólicos incrementan el uso de VRAM durante la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Symiotic-14B | 14,77 B | no disponible | AFL-3.0 | Híbrido simbólico-transformer con memoria persistente; checkpoint experimental |
| Qwen/Qwen3-14B (base) | 14 B | no disponible en esta ficha | Apache-2.0 (según el modelo base) | Transformer estándar, sin módulos simbólicos ni memoria persistente |
| Symbiotic-8B (misma serie) | no disponible | no disponible | no disponible | Versión menor de la misma familia simbólica del autor |
| Symbiotic-1B (misma serie) | no disponible | no disponible | no disponible | Versión reducida de la misma familia simbólica del autor |

La comparación directa con el modelo base Qwen3-14B es la más relevante: Symiotic-14B añade módulos simbólicos y memoria, pero no publica mejoras cuantificadas frente al base.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: las capacidades descritas son intención arquitectónica, no resultados medidos con benchmarks.
- No está ajustado por instrucciones para QA general; la cognición simbólica no está optimizada para preguntas y respuestas abiertas.
- La memoria persistente requiere curación y sembrado manual para ser útil.
- Discrepancia entre el número de parámetros de los metadatos (14,77 B) y la model card (17,8 B).
- FlashAttention y los módulos simbólicos aumentan el consumo de VRAM durante la generación.
- Solo soporta inglés según los metadatos; no se documenta multilingüismo.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Licencia AFL-3.0: permite uso comercial con obligaciones de atribución y reciprocidad; conviene revisar los términos antes de producción.
- El material teórico asociado (Discrepancy Calculus) es una propuesta del autor sin validación externa publicada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Colección SymbioticAI: https://huggingface.co/collections/reaperdoesntknow/symbioticai-a-collection-of-symbolic-transformers-for-th-681a7f98b5e2397d10192c9a
- Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Metodología "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset referenciado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
