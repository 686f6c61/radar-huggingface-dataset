# reaperdoesntknow/Symiotic-14B

## Resumen

Symiotic-14B es un checkpoint experimental publicado por el usuario `reaperdoesntknow` (Convergent Intelligence LLC, Research Division) que parte del modelo base Qwen/Qwen3-14B y le añade una capa de módulos simbólicos con memoria persistente. La model card lo describe como un híbrido "symbolic-transformer" con 14.768.307.200 parámetros reales según los pesos safetensors, aunque el autor afirma en el texto 17.800 millones, cifra que no se corresponde con los tensores publicados. El modelo se presenta como un experimento de investigación, no como un modelo afinado para producción.

El modelo incorpora componentes adicionales sobre el backbone Qwen3-14B: un banco de memoria de 4096 estados simbólicos en FP32, un router de intención con compuerta de entropía y varios procesadores simbólicos (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor y HelicalDNAProcessor). El único dataset declarado es `0xZee/dataset-CoT-Advanced-Calculus-268`, un conjunto pequeño de chain-of-thought de cálculo avanzado, lo que sugiere un ajuste muy acotado y no un entrenamiento generalista.

Su relevancia actual es limitada pero ilustrativa: explora la intersección entre transformers densos y módulos simbólicos con memoria externa, un área de investigación activa. Sin embargo, el propio autor reconoce en la model card que las capacidades descritas son "intención arquitectónica, no resultados medidos en benchmarks", lo que sitúa al modelo en la categoría de artefacto de investigación reproducible más que de herramienta lista para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) + módulos simbólicos híbridos con memoria persistente |
| Parametros totales | 14.768.307.200 (según safetensors); la model card declara 17,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-14B, no confirmada en la información) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors y model.bin; no hay GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, model.bin (PyTorch), memory.pt (banco simbólico) |

## Arquitectura y entrenamiento

El backbone es el transformer denso de Qwen3-14B con rotary embeddings y FlashAttention. Sobre él se superponen varios módulos simbólicos: ThoughtDynamicsLNN (atención LSTM multi-cabeza), LiquidThoughtProcessor, CrystallineProcessor basado en una GNN con convoluciones tipo DNAConv y HelicalDNAProcessor con codificación helicoidal lineal. La dimensión simbólica declarada es 8192 y el sistema de memoria mantiene 4096 estados vectoriales en FP32 que se recuperan mediante una combinación de entropía y similitud contextual. Un router basado en clasificador de intención y compuerta de entropía selecciona qué procesador simbólico se activa en cada paso.

El entrenamiento declarado se apoya en un único dataset de chain-of-thought de cálculo avanzado (`0xZee/dataset-CoT-Advanced-Calculus-268`), lo que indica un ajuste muy específico y de pequeño volumen. No se documentan número de tokens de entrenamiento, composición del corpus, ni fases de RLHF o DPO. La model card menciona un "Dream Mode" de simulación simbólica en segundo plano y una fundamentación matemática en "Discrepancy Calculus" (DISC), pero no aporta métricas de entrenamiento ni curvas de pérdida. En la práctica, se trata de un experimento de arquitectura más que de un modelo con un pipeline de entrenamiento reproducible descrito.

## Capacidades

- Generación de texto en inglés sobre el backbone Qwen3-14B, con la calidad esperable del modelo base subyacente.
- Memoria persistente de 4096 estados simbólicos con recuperación por entropía y similitud contextual, pensada para conversaciones multi-turno con continuidad.
- Enrutado simbólico multi-etapa mediante clasificador de intención y compuerta de entropía.
- Soporte de tokens especiales simbólicos (`<D_LIM>`, `<PROOF>`, `<BY_MEASURE>`, entre otros) para estructurar razonamiento matemático.
- Generación de pruebas y planificación simbólica de teoremas, según la intención declarada por el autor.
- Razonamiento en dominios "no suaves" o discontinuos, según la model card.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en el sentido estándar.
- No se documenta capacidad multimodal (visión, audio) ni modo "thinking" explícito.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en arquitecturas híbridas simbólico-neuronales: el modelo sirve como banco de pruebas para estudiar cómo interactúan módulos simbólicos con un transformer denso y qué efecto tiene la memoria persistente en la coherencia multi-turno.
- Experimentos de memoria a largo plazo en diálogo: los 4096 estados simbólicos en FP32 permiten probar mecanismos de consolidación y recuperación por entropía en conversaciones extendidas, comparando con el Qwen3-14B base sin memoria.
- Generación de chain-of-thought matemático acotado: dado el dataset de cálculo avanzado usado en el ajuste, es adecuado para probar la calidad de razonamiento paso a paso en problemas de cálculo, siempre con validación humana.
- Reproducción de resultados de la serie SymbioticAI: útil para investigadores que quieran replicar o auditar las afirmaciones del autor sobre "cognitive reasoning" y "symbolic evolution".
- Estudio de enrutado por entropía: el router con compuerta de entropía se puede analizar de forma aislada para entender cómo distribuye el cómputo entre procesadores simbólicos.
- Docencia y divulgación: como ejemplo didáctico de cómo se acopla un banco de memoria externa a un transformer preentrenado, con la salvedad de que no es un modelo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las capacidades descritas reflejan "intención arquitectónica, no resultados medidos en benchmarks". No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones simbólicas propias.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 28-30 GB solo para los pesos del transformer, más el banco de memoria (`memory.pt`, 4096 vectores en FP32) y los módulos simbólicos adicionales, que incrementan el consumo según el propio autor.
- GPU recomendadas: A100 40GB, H100 80GB o L40S 48GB para ejecución completa en precisión nativa.
- En GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriría cuantización, que no está publicada en el repositorio (no hay GGUF).
- Opciones de despliegue: transformers con PyTorch (única vía documentada); text-generation-inference aparece como tag, pero no hay confirmación de compatibilidad con los módulos simbólicos. No hay soporte documentado para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El uso de FlashAttention y de módulos simbólicos adicionales se describe como incremento de VRAM durante la generación, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symiotic-14B | 14,77B | No disponible | AFL-3.0 | Hugging Face, solo safetensors/bin | Híbrido simbólico experimental, sin benchmarks |
| Qwen/Qwen3-14B (base) | 14,77B | Contexto documentado por Qwen (no confirmado aquí) | Apache 2.0 (según Qwen) | Hugging Face, múltiples formatos | Modelo denso estándar, ampliamente evaluado |
| Symbiotic-8B (misma serie) | ~8B | No disponible | AFL-3.0 | Hugging Face | Variante menor de la misma familia simbólica |
| Symbiotic-1B (misma serie) | ~1B | No disponible | AFL-3.0 | Hugging Face | Variante pequeña para pruebas en CPU |

La comparación directa con Qwen3-14B es la más informativa: Symiotic-14B hereda el backbone pero añade módulos que no están evaluados y que incrementan los requisitos de memoria. Frente a las otras variantes de la serie SymbioticAI, la diferencia es de escala, no de metodología.

## Limitaciones y advertencias

- El autor reconoce que las capacidades simbólicas no están respaldadas por benchmarks; se describen como intención de diseño.
- El modelo no está ajustado por instrucciones para QA general, según la propia model card.
- Discrepancia entre parámetros declarados (17,8B en el texto) y reales (14,77B en safetensors): conviene tratar las cifras del autor con cautela.
- La memoria persistente requiere curación y sembrado manual para ser útil, lo que limita su uso automatizado.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo de alucinación heredado del backbone Qwen3-14B, sin mitigaciones documentadas específicas.
- Licencia AFL-3.0: permisiva para uso académico y comercial, pero conviene revisar las cláusulas de atribución y las obligaciones de la AFL antes de integrarla en producto.
- El repositorio incluye `model.bin` y `model.safetensors` (74,7 GB en total), lo que duplica el almacenamiento necesario.
- No hay formato GGUF ni cuantizaciones publicadas, lo que impide su uso en hardware de consumo sin trabajo adicional de conversión.
- La fundamentación teórica en "Discrepancy Calculus" no está validada de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Colección SymbioticAI: https://huggingface.co/collections/reaperdoesntknow/symbioticai-a-collection-of-symbolic-transformers-for-th-681a7f98b5e2397d10192c9a
- Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de ajuste: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Metodología "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
