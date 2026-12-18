# reaperdoesntknow/Symiotic-14B

## Resumen

Symiotic-14B (denominado también SymbioticLM-14B en su model card) es un modelo experimental de lenguaje de 14.768.307.200 parámetros desarrollado por el usuario reaperdoesntknow, presentado como parte de la serie SymbioticAI de Convergent Intelligence LLC. Se construye como un ajuste fino del modelo base Qwen/Qwen3-14B al que se le añaden módulos simbólicos y un banco de memoria persistente de 4096 estados vectoriales, con el objetivo declarado de combinar representación neuronal de alta capacidad con cognición simbólica estructurada.

El modelo se orienta a razonamiento multi-paso, generación de pruebas matemáticas y diálogo científico con memoria persistente. Es relevante como ejemplo de arquitectura híbrida simbólico-transformer en código abierto, aunque el propio autor advierte en la model card que las capacidades descritas reflejan intención arquitectónica y no resultados medidos en benchmarks.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card; no se han publicado resultados de evaluación ni documentación técnica detallada más allá de lo indicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-14B (embeddings rotatorios, FlashAttention) con módulos simbólicos adicionales (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor, HelicalDNAProcessor) y memoria persistente |
| Parámetros totales | 14.768.307.200 (metadatos del Hub); la model card menciona 17.800 millones, cifra no coincidente con los metadatos |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, model.bin (PyTorch), memory.pt (banco de 4096 vectores simbólicos en FP32) |

## Arquitectura y entrenamiento

El backbone es el transformer Qwen3-14B con embeddings rotatorios y FlashAttention. Sobre él se añaden cuatro módulos simbólicos: ThoughtDynamicsLNN (atención LSTM multi-cabeza), LiquidThoughtProcessor, CrystallineProcessor (GNN de convolución DNAConv) y HelicalDNAProcessor (codificación helicoidal lineal). La dimensión simbólica declarada es 8192. Un router basado en clasificador de intención y compuerta de entropía selecciona la ruta de procesamiento. La memoria persistente almacena 4096 estados simbólicos en FP32 recuperados por entropía y similitud contextual, y existe un modo "Dream Mode" de simulación simbólica en segundo plano.

El entrenamiento documentado se limita al dataset 0xZee/dataset-CoT-Advanced-Calculus-268 (chain-of-thought de cálculo avanzado) y al ajuste fino sobre Qwen3-14B. No se especifican número de tokens, composición del dataset, ni si hubo RLHF o DPO. El tokenizador incluye tokens especiales simbólicos como `<D_LIM>`, `<PROOF>` o `<BY_MEASURE>`. La model card vincula la memoria y evolución simbólica con una teoría propia denominada Discrepancy Calculus (DISC), sin publicación revisada por pares disponible.

## Capacidades

- Generación de texto en inglés orientada a razonamiento simbólico y matemático.
- Memoria persistente de 4096 estados simbólicos con recuperación por entropía y similitud contextual.
- Enrutamiento multi-etapa mediante clasificador de intención y compuerta de entropía.
- Modo "Dream Mode" de simulación simbólica en segundo plano para cognición abierta.
- Soporte de tokens simbólicos especiales para estructuras de prueba y límites.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes multi-paso: declarado como intención arquitectónica, sin evaluación publicada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento matemático simbólico: el modelo incorpora tokens especiales como `<PROOF>` y `<D_LIM>` orientados a la generación de esbozos de demostración y cálculo avanzado, aprovechando el ajuste fino sobre el dataset de CoT de cálculo.
- Agentes conversacionales con memoria: el banco de 4096 estados simbólicos permite recuperar contexto histórico por similitud y entropía, adecuado para diálogos multi-turno donde se requiere persistencia más allá de la ventana de contexto.
- Asistentes de investigación científica: la model card lo orienta a diálogo científico y simulaciones simbólicas, útil en entornos de exploración donde el usuario aporta y cura manualmente la memoria.
- Generación de código con componente simbólica: la combinación de Qwen3-14B con módulos simbólicos permite abordar problemas de síntesis de código con restricciones formales, aunque sin evaluación publicada.
- Prototipado de arquitecturas híbridas: investigadores que estudian la interacción entre representación neuronal y estructuras simbólicas pueden usar el checkpoint como referencia experimental reproducible.
- Razonamiento en dominios no suaves o discontinuos: la model card menciona explícitamente problemas difusos, discontinuos o no suaves como dominio previsto, lo que encaja con la teoría DISC referenciada.
- Experimentación con memoria externa: el fichero `memory.pt` permite sustituir o curar el banco de estados, útil para estudiar consolidación de memoria y recuperación entrópica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card advierte que las afirmaciones de capacidad describen intención arquitectónica y no resultados medidos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 30-35 GB para los 14.768 millones de parámetros, más el banco de memoria de 4096 estados en FP32 (decenas de MB) y el overhead de FlashAttention y módulos simbólicos.
- VRAM estimada en cuantización de 8 bits: en torno a 16-18 GB, asumiendo que los módulos simbólicos adicionales se puedan cuantizar; no está documentado.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para FP16 sin cuantizar; RTX 4090 (24 GB) solo viable con cuantización agresiva o descarga parcial.
- Consumer GPU: posible en RTX 4090 con cuantización de 8 bits o inferior; en GPUs de 16 GB o menos probablemente no cabe en FP16.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte para vLLM, llama.cpp u Ollama, y la presencia de `memory.pt` y módulos simbólicos personalizados puede requerir código específico del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symiotic-14B | 14.768 M | no disponible | AFL-3.0 | Hugging Face | Híbrido simbólico-transformer, experimental |
| Qwen/Qwen3-14B | ~14.800 M | no disponible en esta ficha | Apache 2.0 (según el modelo base original) | Hugging Face | Modelo base; sin módulos simbólicos ni memoria persistente |
| Symbiotic-8B | no disponible | no disponible | no disponible | Hugging Face (mismo autor) | Variante más pequeña de la misma serie |
| Symbiotic-Beta | no disponible | no disponible | no disponible | Hugging Face (mismo autor) | Variante experimental de la serie |

La comparación con Qwen3-14B es directa porque es el modelo base; las variantes Symbiotic-8B y Symbiotic-Beta pertenecen a la misma serie del autor. No se dispone de datos de rendimiento para establecer comparativas cuantitativas.

## Limitaciones y advertencias

- La model card indica explícitamente que las capacidades descritas son intención arquitectónica y no resultados evaluados; no hay benchmarks publicados.
- Discrepancia entre parámetros: los metadatos del Hub indican 14.768.307.200 y la model card afirma 17.800 millones, lo que sugiere que los módulos simbólicos podrían no estar reflejados en los metadatos o que la cifra de la card es incorrecta.
- La memoria persistente requiere curación y sembrado manual para ser útil; no funciona de forma autónoma sin preparación.
- El modelo no está ajustado por instrucciones para QA general, según la propia model card.
- FlashAttention y los módulos simbólicos incrementan el uso de VRAM durante la generación.
- Idiomas soportados: únicamente inglés; no hay evidencia de capacidades multilingües.
- Licencia AFL-3.0: permite uso comercial bajo condiciones de la Academic Free License 3.0, pero conviene revisar obligaciones de atribución y patentes antes de producción.
- Riesgo de alucinación no cuantificado; al ser un ajuste fino experimental con dataset pequeño (268 ejemplos de CoT de cálculo), la generalización fuera del dominio de entrenamiento es incierta.
- La teoría DISC referenciada no cuenta con publicación revisada por pares en la información disponible; el vínculo entre teoría y comportamiento del modelo no está validado.
- El repositorio ocupa 74,7 GB, lo que incluye pesos duplicados (`model.bin` y `model.safetensors`) y el banco de memoria; la descarga completa es costosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de ajuste: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Colección SymbioticAI: https://huggingface.co/collections/reaperdoesntknow/symbioticai-a-collection-of-symbolic-transformers-for-th-681a7f98b5e2397d10192c9a
- Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodología "Structure Over Scale": https://doi.org/10.57967/hf/8165
