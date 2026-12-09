# reaperdoesntknow/Symiotic-14B

## Resumen

Symiotic-14B es un checkpoint experimental publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC, division de investigacion) bajo el identificador `reaperdoesntknow/Symiotic-14B`. Se presenta como un hibrido simbolico-transformer construido sobre el backbone de Qwen/Qwen3-14B, al que anade modulos simbolicos propios (procesadores LSTM multi-cabeza, un procesador "liquido", un procesador GNN tipo DNAConv y un codificador helicoidal) junto con un banco de memoria persistente de 4096 estados simbolicos en FP32. La model card describe un router de intencion con compuerta por entropia y un modo "dream" de simulacion simbolica en segundo plano.

El dato objetivo es que los pesos en safetensors suman 14.768.307.200 parametros, es decir, practicamente los mismos que Qwen3-14B; la cifra de "17.8 mil millones" que aparece en la model card no se corresponde con el recuento real de safetensors y debe tratarse con cautela. El modelo esta pensado, segun el autor, para agentes de razonamiento multietapa, generacion de teoremas y pruebas simbolicas, y sintesis de matematicas y codigo, no para QA general.

Es relevante ahora porque ejemplifica una tendencia de fine-tunes experimentales que envuelven un modelo base solido con capas de memoria y enrutado simbolico, pero conviene subrayar que el propio autor reconoce que las capacidades descritas son "intencion arquitectonica, no resultados medidos en benchmarks". La ficha debe leerse con ese marco: es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3-14B con rotary embeddings y FlashAttention) + modulos simbolicos hibridos (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor DNAConv GNN, HelicalDNAProcessor) |
| Parametros totales | 14.768.307.200 (segun safetensors); la model card declara 17.8 mil millones, discrepancia no resuelta |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la informacion proporcionada; hereda la del backbone Qwen3-14B, pero no se confirma) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en safetensors y model.bin; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en |
| Licencia | afl-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors y model.bin (PyTorch); incluye memory.pt con el banco de 4096 vectores simbolicos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B como backbone transformer con rotary embeddings y FlashAttention, y le superpone una capa de cognicion simbolica. Segun la model card, esa capa consta de cuatro modulos: ThoughtDynamicsLNN (atencion LSTM multi-cabeza), LiquidThoughtProcessor, CrystallineProcessor (GNN basada en DNAConv) y HelicalDNAProcessor (codificacion helicoidal lineal), todos operando sobre una dimension simbolica de 8192. Se anade un banco de memoria de 4096 estados simbolicos en FP32 que se recuperan combinando entropia y similitud contextual, un router de intencion con compuerta por entropia que selecciona la ruta de procesadores, y un "Dream Mode" de simulacion simbolica en segundo plano. El tokenizer incorpora tokens especiales adicionales como etiquetas D_LIM, PROOF y BY_MEASURE.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El unico dataset citado es `0xZee/dataset-CoT-Advanced-Calculus-268`, un conjunto de chain-of-thought de calculo avanzado, lo que sugiere un ajuste orientado a razonamiento matematico simbolico, pero no se detalla el proceso. La model card incluye ademas un apartado teorico sobre "Discrepancy Calculus" (DISC) que sirve como justificacion conceptual de la memoria persistente, sin que se documente como se traduce en entrenamiento concreto. En resumen: la arquitectura esta descrita a nivel de intencion, pero faltan datos verificables de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multietapa, con enfasis declarado en dominios matematicos y simbolicos (teoremas, pruebas, calculo avanzado).
- Memoria persistente: banco de 4096 estados simbolicos recuperables por entropia y similitud contextual, pensado para conversaciones de largo recorrido.
- Enrutado simbolico multi-etapa mediante clasificador de intencion y compuerta por entropia.
- Soporte de tokens especiales para estructuras de prueba y medida (etiquetas D_LIM, PROOF, BY_MEASURE).
- Generacion de codigo y sintesis matematica, segun los usos previstos declarados por el autor.
- "Dream Mode": simulacion simbolica en segundo plano para cognicion abierta (capacidad declarada, sin evidencia medida).
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades multimodales (vision, audio): no disponibles.
- Multilingue: limitado a ingles segun el campo `language`.
- Modo thinking explicito: no confirmado; la model card no lo menciona.

## Casos de uso

- Investigacion en arquitecturas hibridas simbolico-neuronales: el modelo sirve como banco de pruebas para estudiar como interactuan modulos simbolicos (GNN, LSTM, codificacion helicoidal) con un backbone transformer de 14B, comparando activaciones y rutas del router.
- Generacion asistida de pruebas matematicas: usando los tokens especiales de prueba y el dataset de calculo avanzado como referencia, puede emplearse para borradores de demostraciones y planes de prueba, siempre con revision humana dada la ausencia de benchmarks.
- Agentes conversacionales con memoria de largo plazo (prototipos): el banco de 4096 estados permite experimentar con recuperacion contextual en dialogos extensos, aunque requiere curacion y sembrado manual de la memoria.
- Sintesis de codigo en dominios cientificos: para generar fragmentos de codigo de simulacion numerica o calculo simbolico, integrado en notebooks de investigacion mas que en pipelines de produccion.
- Educacion y tutoria en matematicas avanzadas: como generador de explicaciones paso a paso en calculo, apoyandose en el ajuste sobre chain-of-thought de calculo.
- Experimentos de "cognicion abierta" con Dream Mode: para estudiar generacion de hipotesis y exploracion simbolica en entornos de investigacion controlados.
- Evaluacion comparativa de fine-tunes sobre Qwen3-14B: util como punto de referencia en estudios sobre cuanto aporta una capa simbolica frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card advierte que las capacidades descritas reflejan la intencion arquitectonica y no resultados medidos. No se deben asumir cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 30 GB solo para los pesos del transformer (14.77B parametros x 2 bytes), mas el banco de memoria en FP32 (4096 vectores de dimension 8192, aproximadamente 128 MB) y los modulos simbolicos adicionales, que la model card indica que incrementan el uso de VRAM durante la generacion.
- Cuantizacion a 8 bits: aproximadamente 15-16 GB de VRAM para los pesos; a 4 bits, en torno a 8-9 GB, aunque no se publican versiones GGUF ni cuantizadas en el repo.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin compromisos; RTX 4090 (24 GB) solo en cuantizacion 8 bits o inferior, con riesgo de no caber por los modulos extra.
- Consumer GPU: posible en RTX 4090 o RTX 3090 con cuantizacion agresiva; en GPUs de 12-16 GB no es viable sin cuantizacion a 4 bits y aun asi con margen ajustado.
- Opciones de despliegue: transformers (libreria declarada); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face. No se confirma soporte de vLLM, llama.cpp ni Ollama, y al no haber GGUF no hay ruta directa por llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Symiotic-14B | 14.77B (declara 17.8B) | no disponible | afl-3.0 | Hibrido simbolico experimental sobre Qwen3-14B; sin benchmarks publicados |
| Qwen/Qwen3-14B | 14.77B | 32k nativo, ampliable (segun Qwen) | Apache 2.0 | Modelo base; benchmarks publicos y soporte amplio de tooling |
| Symbiotic-8B (mismo autor) | no disponible | no disponible | no disponible | Version menor de la misma familia simbolica |
| Symbiotic-1B (mismo autor) | no disponible | no disponible | no disponible | Version pequena para pruebas en CPU |

La comparacion mas honesta es contra su propio backbone: Qwen3-14B ofrece licencia Apache 2.0 (mas permisiva que AFL-3.0), contexto documentado y resultados medidos, mientras que Symiotic-14B anade capas simbolicas no evaluadas y restringe el uso a investigacion. Frente a otros fine-tunes de Qwen3-14B, la diferencia es la memoria persistente, pero sin datos que cuantifiquen la mejora.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia medida de que las capacidades simbolicas funcionen; el autor lo reconoce explicitamente.
- Discrepancia de parametros: la model card declara 17.8B frente a los 14.77B reales en safetensors, lo que sugiere que los modulos simbolicos podrian no estar incluidos en los pesos publicados o que la cifra es aspiracional.
- La memoria persistente "requiere curacion y sembrado" para ser util, segun el propio autor; no funciona de forma automatica.
- No esta ajustado para instrucciones ni QA general: el autor advierte que la cognicion simbolica no esta instruction-tuned para preguntas generales.
- Solo ingles: el campo `language` limita a `en`, sin soporte multilingue declarado.
- Licencia AFL-3.0: permisiva con condiciones (atribucion y reciprocidad en ciertos casos); conviene revisar los terminos antes de uso comercial, y no es tan laxa como Apache 2.0.
- Riesgo de alucinacion elevado en dominios matematicos y de prueba sin validacion formal; no debe usarse como verificador de teoremas sin comprobacion humana.
- Mayor consumo de VRAM por FlashAttention y los modulos simbolicos, lo que complica el despliegue en hardware consumer.
- Proyecto de un unico autor sin comunidad amplia (12 likes, 2912 descargas): soporte y mantenimiento inciertos.
- El marco teorico DISC y la referencia a una monografia de 2026 no son verificables de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Coleccion SymbioticAI: https://huggingface.co/collections/reaperdoesntknow/symbioticai-a-collection-of-symbolic-transformers-for-th-681a7f98b5e2397d10192c9a
- Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset citado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Metodologia "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
