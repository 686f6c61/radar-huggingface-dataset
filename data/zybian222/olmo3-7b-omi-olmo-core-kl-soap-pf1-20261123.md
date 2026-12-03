# zybian222/olmo3-7b-omi-olmo-core-kl-soap-pf1-20261123

## Resumen

OLMo 3 7B OMI SFT es un ajuste fino supervisado (SFT) del modelo base allenai/Olmo-3-1025-7B, publicado por el usuario zybian222 bajo licencia Apache 2.0. El modelo se ha entrenado con el stack nativo OLMo-core sobre el dataset NVIDIA OpenMathInstruct-2 (CC BY 4.0), un corpus orientado a razonamiento matemático, usando empaquetado de secuencias (packed SFT) con máscaras de respuesta y atención aislada por documento. El resultado es un modelo de 7.298 millones de parámetros (aproximadamente 7,3 mil millones) que hereda la arquitectura transformer decoder-only del OLMo 3 original y añade capacidades conversacionales y de razonamiento matemático.

La relevancia de esta ficha radica en que ilustra el ecosistema de ajustes comunitarios sobre la familia OLMo 3 de AllenAI, modelos totalmente abiertos (pesos, datos y receta de entrenamiento). Este checkpoint concreto aplica una receta de SFT con optimizador SOAP y AdamW (según el nombre del repositorio y la configuración de ejecución referenciada en la model card) sobre datos matemáticos, lo que lo hace útil para evaluar el efecto del ajuste fino matemático sobre un modelo base de propósito general.

No obstante, la información pública disponible es muy limitada: el autor no documenta idiomas soportados, resultados de benchmarks, ni detalles completos de hiperparámetros más allá de la referencia a run_config.json. El repositorio ocupa 160,6 GB, lo que sugiere la presencia de múltiples checkpoints o pesos en precisión completa además de los safetensors del modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo 3, segun modelo base) |
| Parametros totales | 7.298.011.136 (7,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base OLMo-3-1025-7B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del OLMo-3-1025-7B de AllenAI, por lo que hereda la arquitectura transformer decoder-only de la familia OLMo 3. El entrenamiento se realizó con el stack nativo OLMo-core mediante SFT empaquetado (packed SFT) con máscaras de respuesta y atención aislada por documento (document-isolated attention), una técnica que evita la contaminación cruzada entre ejemplos dentro de un mismo batch empaquetado. El dataset utilizado es NVIDIA OpenMathInstruct-2 bajo licencia CC BY 4.0, orientado a instrucciones y razonamiento matemático.

Según la model card, se trata de una ejecución completa ("full run") y se remite a run_config.json para los ajustes del optimizador, la duración del entrenamiento, las fuentes fijadas y las diferencias respecto a la receta original. El nombre del repositorio sugiere el uso de SOAP y AdamW como optimizadores, aunque los detalles exactos de hiperparámetros no están disponibles en la información proporcionada. No se documenta si hubo fases de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation y las etiquetas incluyen conversational.
- Razonamiento matemático: el ajuste se realizó sobre OpenMathInstruct-2, por lo que se espera un refuerzo en resolución de problemas matemáticos y razonamiento paso a paso.
- Instrucciones generales: al ser un SFT sobre un modelo base de propósito general, conserva capacidades de seguimiento de instrucciones heredadas.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el entrenamiento matemático puede favorecer el razonamiento encadenado, pero no hay confirmación.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no documentadas; el modelo base OLMo 3 no incluye visión en esta variante de 7B según la información disponible.

## Casos de uso

- Tutoría matemática automatizada: el modelo puede generar explicaciones paso a paso de problemas aritméticos y algebraicos, aprovechando el ajuste sobre OpenMathInstruct-2 para producir soluciones estructuradas.
- Generación de problemas y soluciones para plataformas educativas: útil para crear bancos de ejercicios con soluciones razonadas, dado el dominio del dataset de entrenamiento.
- Asistente conversacional de propósito general con énfasis en razonamiento: puede integrarse en chatbots que requieran explicaciones detalladas y cadenas de razonamiento, aunque sin garantías de tool calling.
- Evaluación comparativa de recetas de SFT: sirve como checkpoint de referencia para investigadores que estudien el efecto del empaquetado con máscaras de respuesta y atención aislada por documento frente a recetas convencionales.
- Investigación sobre optimizadores (SOAP/AdamW): al documentarse la configuración en run_config.json, es útil para reproducir y comparar dinámicas de entrenamiento en modelos de 7B.
- Fine-tuning posterior en dominios específicos: al ser Apache 2.0 y estar en safetensors compatible con transformers, puede servir como punto de partida para ajustes adicionales en dominios científicos o técnicos.
- Despliegue en entornos de investigación con requisitos de apertura total: al derivar de OLMo 3, encaja en proyectos que exigen modelos completamente abiertos (pesos, datos y receta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para 7,3 mil millones de parámetros, en FP16 se requieren aproximadamente 14,6 GB solo para pesos; en BF16 similar. En cuantización de 8 bits, unos 7,3 GB; en 4 bits, unos 3,7 GB, más overhead de activaciones y KV cache.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para FP16/BF16 sin offloading; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 con contexto limitado, y en GPUs de 12-16 GB mediante cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zybian222/olmo3-7b-omi-olmo-core-kl-soap-pf1-20261123 | 7,3 mil millones | no disponible | Apache 2.0 | Hugging Face (46 descargas) | SFT matemático sobre OLMo 3 |
| allenai/Olmo-3-1025-7B | 7,3 mil millones (aprox.) | no disponible en esta ficha | Apache 2.0 (modelo base) | Hugging Face | Modelo base sin ajuste matemático |
| Mistral-7B-Instruct | 7,2 mil millones | 32k (según versión) | Apache 2.0 | Hugging Face | Referencia de 7B instructivo, ampliamente adoptado |
| Llama-3.1-8B-Instruct | 8 mil millones | 128k | Llama 3.1 Community License | Hugging Face | Referencia de 8B instructivo con contexto largo |

La comparación directa de rendimiento no es posible por falta de benchmarks publicados para este checkpoint. Frente al modelo base OLMo-3-1025-7B, la diferencia principal es el ajuste matemático y conversacional; frente a Mistral-7B-Instruct y Llama-3.1-8B-Instruct, la ventaja de este modelo es su naturaleza completamente abierta (derivado de OLMo 3), aunque carece de la documentación y el soporte de ecosistema de los modelos comerciales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de OLMo 3 y entrenarse sobre OpenMathInstruct-2, puede heredar sesgos del modelo base y del corpus matemático.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el ajuste matemático no elimina errores en razonamientos complejos ni en dominios fuera del entrenamiento.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el uso en producción requiere verificación empírica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset OpenMathInstruct-2 es CC BY 4.0, lo que exige atribución; conviene revisar run_config.json para conocer las fuentes fijadas.
- Caveats para producción: repositorio de 160,6 GB con posible presencia de checkpoints intermedios; solo 46 descargas y 0 likes, lo que indica escasa validación comunitaria. No hay benchmarks ni evaluación independiente. El nombre del repositorio sugiere una receta experimental (SOAP + AdamW, kl, pf1) cuyos detalles no están completamente documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zybian222/olmo3-7b-omi-olmo-core-kl-soap-pf1-20261123
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Dataset OpenMathInstruct-2 (NVIDIA): https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Repositorio OLMo-core (AllenAI): https://github.com/allenai/OLMo-core
- Familia OLMo de AllenAI: https://allenai.org/olmo
