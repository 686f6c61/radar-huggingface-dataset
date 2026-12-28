# reaperdoesntknow/Symiotic-14B

## Resumen

Symiotic-14B (presentado en su model card como SymbioticLM-14B) es un checkpoint experimental de tipo híbrido simbólico-transformer construido sobre el modelo base Qwen3-14B y desarrollado por el usuario reaperdoesntknow en el marco del portfolio Convergent Intelligence / SymbioticAI. Su propuesta consiste en acoplar a la red neuronal un conjunto de módulos simbólicos adicionales (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor con GNN de convolución DNA, HelicalDNAProcessor), un banco de memoria persistente de 4096 estados simbólicos en FP32 con recuperación por entropía, un modo "dream" de simulación en segundo plano y un router de intenciones que selecciona la ruta de procesado.

El modelo se publica para generación de texto en inglés, con 14.768.307.200 parámetros registrados en los metadatos del Hub (la model card declara 17,8 mil millones, lo que incluye presumiblemente los módulos simbólicos y la memoria), pesos en safetensors y licencia AFL-3.0. El tamaño del repositorio es de 74,7 GB y acumula 2.948 descargas y 12 likes en el repositorio.

Es relevante como ejercicio de arquitectura de recuperación aumentada por memoria simbólica sobre un transformer denso moderno, pero debe considerarse un checkpoint de investigación sin resultados de benchmarks publicados: la propia model card advierte que las capacidades descritas reflejan intención arquitectónica y no mediciones. El modelo base Qwen3-14B aporta un backbone transformer con rotary embeddings, FlashAttention y decodificación especulativa heredada del ecosistema Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido simbólico-transformer: backbone Qwen3-14B con rotary embeddings y FlashAttention más módulos simbólicos (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor/DNAConv GNN, HelicalDNAProcessor), router de intenciones con gating por entropía y banco de memoria persistente |
| Parametros totales | 14.768.307.200 según metadatos del Hub; la model card declara 17,8 mil millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en safetensors; sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | AFL-3.0 |
| Formato de pesos | safetensors y model.bin; archivos adicionales memory.pt (banco de 4096 vectores simbólicos en FP32), config.json, generation_config.json, tokenizer.json, added_tokens.json, special_tokens_map.json |

## Arquitectura y entrenamiento

El backbone es el transformer denso de Qwen3-14B, con rotary embeddings y FlashAttention, sobre el que se añaden módulos simbólicos de dimensión simbólica 8192: ThoughtDynamicsLNN (atención LSTM multi-cabeza), LiquidThoughtProcessor, CrystallineProcessor basado en una GNN DNAConv y HelicalDNAProcessor con codificación helicoidal lineal. Un router formado por clasificador de intención y gating por entropía decide qué procesador activar en cada paso. La memoria persistente consiste en 4096 estados simbólicos almacenados en FP32 y recuperados combinando entropía y similitud contextual, con un modo "dream" de simulación simbólica en segundo plano. El tokenizador incorpora tokens especiales simbólicos como las etiquetas de límite, prueba y medición añadidas en added_tokens.json.

No se documenta en la información disponible el proceso de entrenamiento: número de tokens, composición del dataset, si hubo RLHF, DPO o SFT, ni la estrategia de ajuste sobre Qwen3-14B. El único dataset declarado es 0xZee/dataset-CoT-Advanced-Calculus-268, vinculado al entrenamiento de cadena de pensamiento en cálculo avanzado. La model card menciona como fundamento teórico el "Discrepancy Calculus" (DISC), con un operador de discrepancia y una energía de discrepancia propuesta como criterio de estabilidad para la consolidación de memoria, sin datos empíricos asociados en el repositorio.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, compatible con text-generation-inference y endpoints compatibles del Hub).
- Razonamiento simbólico experimental orientado a matemáticas, con tokens especiales para delimitación y estructura de pruebas (por ejemplo, etiquetas de límite, prueba y medición declaradas en added_tokens.json).
- Memorización persistente de hasta 4096 estados simbólicos con recuperación por entropía y similitud contextual.
- Enrutado multi-etapa entre procesadores simbólicos mediante clasificador de intención y gating por entropía.
- Simulación simbólica en segundo plano ("Dream Mode") para cognición abierta.
- Aplicaciones declaradas por el autor: agentes conversacionales multi-paso, planificación de pruebas simbólicas y diálogo científico, código y cálculo simbólico.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento tipo thinking en la información proporcionada.

## Casos de uso

- Agentes conversacionales multi-paso con estado entre turnos: la memoria de 4096 estados simbólicos recuperados por similitud contextual permitiría mantener contexto estructurado más allá de la ventana del backbone, siempre que el banco se cure y se inicialice manualmente.
- Planificación de pruebas matemáticas: los tokens simbólicos de delimitación y prueba añadidos al tokenizador facilitan la generación de esqueletos de demostración en dominios de cálculo avanzado, dados los datos de cadena de pensamiento declarados.
- Diálogo científico experimental: integrable mediante endpoints compatibles con Hugging Face TGI para generar explicaciones técnicas en inglés, con la salvedad de la falta de evaluación.
- Investigación sobre memoria externa en transformers: el acoplamiento de un banco de memoria FP32 con gating por entropía sirve como banco de pruebas académico para estudios de recuperación aumentada y consolidación de memoria.
- Prototipado de híbridos simbólico-neurales: los módulos LNN, GNN y de codificación helicoidal son reutilizables como componentes en experimentos de arquitectura sobre un backbone Qwen3-14B.
- Generación de código en dominios no suaves o con discontinuidades: la model card apunta a razonamiento en dominios fuzzys o no suaves, donde el enrutado simbólico seleccionaría procesadores específicos.
- Evaluación de teorías formales: la model card vincula el modelo al marco "Discrepancy Calculus", por lo que puede emplearse en prototipos educativos que ilustren la relación entre memoria simbólica y criterios de energía de discrepancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica explícitamente que las capacidades descritas reflejan intención arquitectónica y no resultados medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. En términos orientativos, un backbone denso de 14,8 mil millones de parámetros requiere aproximadamente 28 GB en FP16/BF16 solo en pesos, a lo que se suman el banco de memoria FP32 (4096 vectores de dimensión 8192, unos 128 MB en FP32) y los módulos simbólicos.
- La model card advierte de que FlashAttention y los módulos simbólicos incrementan el uso de VRAM durante la generación; no ofrece cifras.
- GPU recomendadas: no disponibles en la información; por tamaño, el formato BF16 exigiría aceleradoras de 40 GB o más (A100 40/80GB, H100, L40S) o cuantización a 8/4 bits para GPUs de 24 GB.
- Cabe en GPU de consumo solo con cuantización (por ejemplo, una RTX 4090 de 24 GB a 4 bits), pero no se han publicado cuantizaciones GGUF ni pesos AWQ/GPTQ en el repositorio, por lo que requeriría cuantización propia.
- Opciones de despliegue: Hugging Face Transformers (librería declarada), text-generation-inference y endpoints compatibles del Hub. No se documenta compatibilidad con llama.cpp, Ollama o vLLM.
- Latencia y rendimiento estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Symiotic-14B (este modelo) | 14,77 B (17,8 B declarados) | No disponible | AFL-3.0 | safetensors, bin, memory.pt | Híbrido simbólico-transformer con memoria persistente, experimental; sin benchmarks |
| Qwen3-14B (base) | 14,77 B | No disponible en esta ficha | Apache-2.0 | safetensors, GGUF (comunidad) | Backbone oficial, ampliamente evaluado y desplegable en TGI, vLLM, llama.cpp y Ollama |
| Symbiotic-8B | No disponible | No disponible | No disponible | No disponible | Miembro de la misma serie SymbioticAI con los mismos módulos simbólicos en menor escala |
| Symbiotic-1B | No disponible | No disponible | No disponible | No disponible | Miembro de la serie orientado a ejecución ligera |

La comparativa directa con alternativas de código abierto equivalentes no está respaldada por datos: la única referencia sólida es el modelo base Qwen3-14B, cuya evaluación y descentralización de cuantizaciones superan con holgura a las de este fine-tune experimental.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay mediciones de MMLU, HumanEval, GSM8K ni de ninguna otra métrica, y la model card aclara que las afirmaciones de capacidad son intención arquitectónica.
- La memoria persistente requiere curación y sembrado manual para ser útil; sin esa curación, el banco de 4096 estados simbólicos puede degradar la generación.
- El componente simbólico no está ajustado por instrucciones para preguntas y respuestas generales, por lo que el comportamiento en QA conversacional puede ser errático.
- El modelo solo soporta inglés según los metadatos, y no se documenta la longitud de contexto del backbone, lo que impide planificar ventanas largas.
- Riesgo de alucinación propio de un transformer denso de 14B sin evaluaciones de fidelidad; los datos de cadena de pensamiento son de un único dominio (cálculo avanzado) y proceden de un dataset pequeño (268 ejemplos).
- Licencia AFL-3.0 (Academic Free License 3.0): permite uso comercial, pero impone condiciones sobre atribución y redistribución, y conviene revisar si sobre ella pivotan las obligaciones de la licencia del modelo base Qwen3-14B (Apache-2.0); el copyright de Qwen debe conservarse.
- Discrepancia entre el recuento de parámetros del Hub (14,77 B) y el declarado en la model card (17,8 B), lo que sugiere que los módulos simbólicos pueden no estar incluidos en los safetensors estándar o no cargarse con Transformers sin código personalizado.
- El origen y la metodología de entrenamiento no están documentados, lo que impide reproducir el proceso y auditar su calidad.
- El modelo se autodeclara checkpoint de investigación experimental: no es recomendable para producción sin evaluación independiente.
- Aunque la model card menciona tokens simbólicos especiales, no se detallan sus usos ni su semántica exacta, lo que complica la integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-14B
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Colección SymbioticAI: https://huggingface.co/collections/reaperdoesntknow/symbioticai-a-collection-of-symbolic-transformers-for-th-681a7f98b5e2397d10192c9a
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento metodológico enlazado: https://doi.org/10.57967/hf/8165
- Monografía "On the Formal Analysis of Discrepancy Calculus" (CIx, 2026): referencia citada en la model card, sin URL disponible
