# reaperdoesntknow/Symiotic-14B

## Resumen

Symiotic-14B es un checkpoint experimental publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division) que parte del modelo base Qwen/Qwen3-14B y le añade una capa de módulos simbólicos y memoria persistente. La model card lo describe como un híbrido simbólico-transformer con "memoria persistente", "recuperación entrópica" y "evolución simbólica generativa", aunque el propio autor advierte que las capacidades descritas reflejan la intención arquitectónica y no resultados medidos en benchmarks. El checkpoint tiene 14.768.307.200 parámetros reales según los pesos en safetensors, aunque la model card menciona 17.800 millones de parámetros, cifra que no se corresponde con los ficheros publicados.

El modelo se distribuye bajo licencia AFL-3.0, está etiquetado únicamente para inglés y su pipeline es text-generation. El repositorio ocupa 74,7 GB e incluye, además de los pesos del transformer, un banco de memoria (`memory.pt`) con 4096 estados simbólicos en FP32 y tokens especiales adicionales como `<D_LIM>`, `<PROOF>` o `<BY_MEASURE>`. Es relevante ahora como ejemplo de experimentación abierta en arquitecturas híbridas neuro-simbólicas sobre un backbone Qwen3, más que como modelo listo para producción.

La información disponible es limitada: no hay resultados de benchmarks publicados, no se detalla el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) y la única referencia a datos de entrenamiento es el dataset `0xZee/dataset-CoT-Advanced-Calculus-268`. Cualquier evaluación de rendimiento debe hacerse por cuenta del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido simbólico-transformer sobre backbone Qwen3-14B (rotary embeddings + FlashAttention) con módulos simbólicos adicionales |
| Parametros totales | 14.768.307.200 (según safetensors); la model card declara 17,8 mil millones, dato no coincidente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors y `model.bin`; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en |
| Licencia | afl-3.0 |
| Formato de pesos | safetensors, `model.bin` (PyTorch), `memory.pt` (banco de memoria en FP32) |

## Arquitectura y entrenamiento

La arquitectura parte del transformer Qwen3-14B con rotary embeddings y FlashAttention, al que se añaden módulos simbólicos con dimensión simbólica de 8192: ThoughtDynamicsLNN (atención LSTM multi-cabeza), LiquidThoughtProcessor, CrystallineProcessor (GNN con convoluciones tipo DNAConv) y HelicalDNAProcessor (codificación helicoidal lineal). Incorpora además un banco de memoria de 4096 estados simbólicos en FP32 recuperados mediante entropía y similitud contextual, un router basado en clasificador de intención con compuerta entrópica para seleccionar la ruta de procesadores, y un modo "dream" de simulación simbólica en segundo plano.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset (más allá de la referencia a `0xZee/dataset-CoT-Advanced-Calculus-268`), ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La model card indica explícitamente que el modelo no está ajustado por instrucciones para QA general, y que el componente simbólico está pensado para razonamiento matemático y generación de pruebas. La sección teórica de la model card relaciona la memoria persistente con un marco matemático propio denominado "Discrepancy Calculus" (DISC), que no está validado de forma independiente en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre el backbone Qwen3-14B.
- Generación simbólica de teoremas y planificación de pruebas matemáticas (según la model card).
- Diálogo científico y simulación simbólica.
- Síntesis de matemáticas y código, con soporte de tokens especiales como `<PROOF>`, `<D_LIM>` o `<BY_MEASURE>`.
- Memoria persistente entre turnos mediante el banco de 4096 estados simbólicos.
- Razonamiento en dominios "difusos, discontinuos o no suaves" (afirmación del autor, no verificada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Multilingüismo: limitado a inglés según la metadata.

## Casos de uso

- Asistentes de razonamiento de múltiples turnos con memoria: el banco de 4096 estados simbólicos permite mantener contexto estructurado entre interacciones, útil en prototipos de agentes de investigación que necesitan recordar hechos y definiciones a lo largo de una sesión.
- Generación y planificación de pruebas matemáticas: los tokens especiales `<PROOF>` y `<D_LIM>` y el ajuste sobre un dataset de cálculo avanzado lo orientan a la generación de bocetos de demostración y descomposición de problemas.
- Diálogo científico exploratorio: para investigación interna donde se acepta un modelo experimental y se busca explorar razonamiento neuro-simbólico, no para atención al cliente ni producción.
- Experimentación académica en arquitecturas híbridas: sirve como punto de partida para estudiar la interacción entre memoria simbólica y representaciones neuronales, comparándolo con el Qwen3-14B base.
- Síntesis de código matemático (scripts de cálculo numérico, simbólico) en entornos de investigación, siempre con revisión humana.
- Prototipos de "modo dream" o simulación simbólica en segundo plano para generar hipótesis o estructuras de conocimiento, dentro de proyectos de I+D.
- Fine-tuning posterior sobre dominios matemáticos específicos, aprovechando que el checkpoint está publicado en safetensors y es compatible con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente que las capacidades descritas son intención arquitectónica y no resultados medidos. No se deben asumir cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 30 GB solo para los pesos del transformer (14,77 mil millones de parámetros), más el banco de memoria en FP32 y los módulos simbólicos adicionales, lo que en la práctica exige GPUs de 40-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con A6000 (48 GB) si se usa cuantización.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriría cuantización a 8 bits o 4 bits, no publicada oficialmente, y aun así los módulos simbólicos y la memoria añaden sobrecarga.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No hay GGUF ni Ollama publicados; llama.cpp y vLLM no están confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles. La model card advierte que FlashAttention y los módulos simbólicos incrementan el uso de VRAM durante la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symiotic-14B | 14,77 mil millones (declara 17,8 mil millones) | no disponible | AFL-3.0 | Hugging Face (transformers) | Híbrido simbólico-transformer experimental, sin benchmarks |
| Qwen/Qwen3-14B | 14,8 mil millones | 32 768 tokens (ampliable) | Apache 2.0 | Hugging Face, vLLM, Ollama, GGUF | Modelo base; benchmarks públicos y amplio ecosistema |
| Symbiotic-8B (mismo autor) | ~8 mil millones | no disponible | AFL-3.0 | Hugging Face | Variante menor de la misma familia simbólica |
| Symbiotic-1B (mismo autor) | ~1 mil millones | no disponible | AFL-3.0 | Hugging Face | Variante pequeña para experimentación en CPU |

La comparación directa con Qwen3-14B es la más informativa: comparten backbone, pero el modelo base tiene licencia Apache 2.0, benchmarks publicados y soporte amplio en herramientas de inferencia, mientras que Symiotic-14B añade módulos simbólicos no validados y una licencia más restrictiva.

## Limitaciones y advertencias

- Las capacidades simbólicas descritas en la model card no están respaldadas por benchmarks; el propio autor lo reconoce.
- La memoria persistente requiere curación y "seeding" manual para ser útil, según la model card.
- El modelo no está ajustado por instrucciones para QA general, por lo que su comportamiento conversacional puede ser deficiente.
- Solo soporta inglés según la metadata; no hay evidencia de capacidades multilingües.
- Licencia AFL-3.0: permite uso comercial con obligaciones de atribución y copyleft sobre modificaciones; conviene revisar los términos antes de integrarlo en productos.
- Riesgo de alucinación elevado en dominios matemáticos y científicos, especialmente al no haber validación empírica.
- La discrepancia entre los parámetros declarados (17,8 mil millones) y los reales en safetensors (14,77 mil millones) sugiere inconsistencias en la documentación.
- El marco teórico "Discrepancy Calculus" citado no tiene validación independiente en la información disponible.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- Uso en producción no recomendado sin evaluación propia y sin un plan de mitigación de sesgos y errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Colección SymbioticAI: https://huggingface.co/collections/reaperdoesntknow/symbioticai-a-collection-of-symbolic-transformers-for-th-681a7f98b5e2397d10192c9a
- Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset citado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Metodología "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
