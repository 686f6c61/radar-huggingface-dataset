# reaperdoesntknow/Symiotic-14B

## Resumen

Symiotic-14B (denominado en su model card como SymbioticLM-14B) es un checkpoint experimental de ajuste fino sobre Qwen/Qwen3-14B publicado por el usuario de Hugging Face reaperdoesntknow, asociado a Convergent Intelligence LLC. Propone una arquitectura que el autor describe como hibrida simbolico-transformer con memoria persistente: sobre el backbone Qwen3-14B se acoplan modulos simbolicos (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor con GNN, HelicalDNAProcessor) y un banco de 4096 estados simbolicos en FP32 con recuperacion por entropia y similitud contextual.

El objetivo declarado es un modelo de razonamiento cognitivo con memoria auto-organizada y evolucion simbolica generativa, orientado a agentes conversacionales multi-paso, generacion de pruebas matematicas y dialogo cientifico. La model card es explicita al indicar que las capacidades descritas representan la intencion arquitectonica y no resultados de benchmarks.

Es relevante ahora, sobre todo, como artefacto de investigacion: combina una base solida de 14.768.307.200 parametros con extensiones simbolicas novedosas y se distribuye con licencia AFL-3.0, pero no acompanian evaluaciones publicadas ni detalles completos de entrenamiento, por lo que su evaluacion practica requiere pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-14B (RoPE + FlashAttention) con modulos simbolicos acoplados (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor GNN, HelicalDNAProcessor) y memoria simbolica persistente |
| Parametros totales | 14.768.307.200 (metadatos del Hub). La model card declara 17.8 mil millones, cifra no coherente con los metadatos |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada de la base Qwen3-14B, no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye pesos en safetensors y bin de PyTorch) |
| Idiomas soportados | ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, model.bin (PyTorch), memory.pt (banco de memoria simbolica), config.json, generation_config.json, tokenizer.json, added_tokens.json, special_tokens_map.json |

Otros datos: dimension simbolica 8192; memoria de 4096 estados simbolicos en FP32 recuperados por entropia y similitud contextual; router basado en clasificador de intencion y compuerta de entropia; tamano del repositorio 74,7 GB; descargas 2490 y 12 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El backbone es Qwen3-14B, un transformer con embeddings rotatorios y FlashAttention. Sobre el se anaden varios modulos simbolicos que el autor llama "simbolicos": ThoughtDynamicsLNN (atencion LSTM multicabeza), LiquidThoughtProcessor, CrystallineProcessor (GNN tipo DNAConv) y HelicalDNAProcessor (codificacion helicoidal lineal). Un router compuesto por clasificador de intencion y compuerta de entropia decide que ruta de procesadores se activa en cada generacion. Ademas, el modelo mantiene un banco de 4096 vectores simbolicos en FP32 con recuperacion guiada por entropia y similitud contextual, y una "Dream Mode" para simulacion simbolica en segundo plano.

En cuanto al entrenamiento, la ficha solo cita un dataset, 0xZee/dataset-CoT-Advanced-Calculus-268, y el modelo base Qwen/Qwen3-14B. No se indica numero de tokens, composicion del corpus, ni si hubo RLHF, DPO u otras etapas de alineamiento. La model card enlaza la memoria persistente con un marco teorico propio, "Discrepancy Calculus" (DISC), y su operador de discrepancia como criterio de estabilidad en la consolidacion de memoria, pero no aporta evidencia empirica de que dicho criterio se aplique durante el entrenamiento. Tampoco se detalla el proceso de ajuste fino de los modulos simbolicos.

## Capacidades

- Generacion de texto conversacional y de formato largo, en teoria con memoria persistente entre turnos.
- Planificacion y generacion de teoremas y pruebas de forma simbolica (segun la intencion declarada por el autor).
- Razonamiento matematico y sintesis de codigo, apoyado en el dataset de Chain-of-Thought de calculo avanzado y en el backbone Qwen3-14B.
- Soporte de tokens especiales simbolicos, como etiquetas de tipo `<D_LIM>`, `<PROOF>` o `<BY_MEASURE>`, integrados en el tokenizador.
- Modo de simulacion simbolica en segundo plano ("Dream Mode") para exploracion abierta.
- Razonamiento en dominios difusos, discontinuos o no suaves, segun la model card.
- Soporte de tool calling y function calling: heredado potencialmente de Qwen3-14B, pero no declarado de forma explicita en la ficha.
- Capacidades de agente y razonamiento multi-paso: declaradas como uso previsto, sin validacion publicada.
- Multilingue: limitado al ingles segun los metadatos.

## Casos de uso

- Agentes conversacionales multi-turno con memoria: el banco de 4096 estados simbolicos permitiria recuperar contexto historico por entropia y similitud, util para asistentes que deben recordar hechos entre sesiones. En la practica exige curar y sembrar esa memoria a mano, segun la propia ficha.
- Generacion y planificacion de pruebas matematicas: los tokens simbolicos y los modulos liquidos orientados a calculo encajan en pipelines que producen esquemas de demostracion paso a paso. Adecuado como prototipo de investigacion, no como sistema de produccion sin evaluacion previa.
- Dialogo cientifico y simulacion simbolica: un investigador puede usar el checkpoint para explorar tecnicas de routing simbolico y comparar el comportamiento frente a Qwen3-14B sin modulos.
- Razonamiento en dominios no suaves o discontinuos: la ficha enfatiza problemas donde el modelo base suele degradar la coherencia formal; sirve para experimentar con tareas de optimizacion no lineal o funciones discontinuas.
- Generacion de codigo asistida por memoria: en pipelines de desarrollo interno, el modelo puede combinarse con un banco de fragmentos simbolicos para sugerir funciones en contextos repetitivos; requiere calibracion manual de la recuperacion.
- Prototipado de asistentes de analisis de datos: el modelo puede mantener el estado de un analisis en memoria simbolica entre iteraciones, util para cuadernos interactivos de investigacion.
- Evaluacion comparativa de arquitecturas: como checkpoint de referencia en estudios sobre hibridos simbolico-neuronales, con la ventaja de ser reproducible sobre Qwen3-14B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte de forma explicita que las afirmaciones de capacidad describen intencion arquitectonica y no resultados medidos. Tampoco se han publicado metricas propias del servidor de Hugging Face (latencia, throughput) ni evaluaciones en MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 30 GB para los 14.768.307.200 parametros del backbone, mas el banco de memoria simbolica en FP32 (4096 vectores de dimension simbolica 8192, aproximadamente 512 MB), mas la sobrecarga de FlashAttention y de los modulos simbolicos adicionales.
- En cuantizacion de 8 bits: aproximadamente 15-16 GB; en 4 bits, aproximadamente 8-10 GB. La model card no publica cuantizaciones, por lo que estas cifras son estimaciones teoricas basadas en el tamano de parametros y requieren validacion.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para BF16 sin apreturas; A10G 24 GB o RTX 4090 24 GB en cuantizaciones de 8 bits; RTX 3090/4090 en 4 bits.
- Cabe en GPU de consumo con cuantizacion (RTX 4090/3090 a 4 bits, con margen limitado por los modulos simbolicos).
- Opciones de despliegue: transformers (libreria principal), text-generation-inference y endpoints compatibles (segun los tags del Hub). No hay soporte declarado para vLLM, llama.cpp ni Ollama; la integracion con estos runners requeriria portar los modulos simbolicos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Symiotic-14B (reaperdoesntknow) | 14.768.307.200 | no disponible | en | AFL-3.0 | no disponible |
| Qwen/Qwen3-14B (base) | 14.768.307.200 | 32.768 tokens y ampliable hasta 131.072 (segun la ficha oficial de Qwen3) | multilingue | Apache-2.0 | disponible en la ficha oficial de Qwen3 |
| Mistral-NeMo-Instruct-2407 | 12.200.000.000 | 128.000 tokens | multilingue | Apache-2.0 | disponible |
| Gemma 2 9B | 9.240.000.000 | 8192 tokens | en y otros | Gemma Terms | disponible |

El modelo se compara naturalmente con su base Qwen3-14B: comparte backbone, pero anade capas simbolicas, memoria persistente y una licencia mas restrictiva, y carece de las evaluaciones publicadas de la base.

## Limitaciones y advertencias

- La model card reconoce que las afirmaciones sobre cognicion simbolica describen diseno, no comportamiento medido; no hay benchmarks propios.
- La memoria requiere curacion y siembra manual para ser util, por lo que sin trabajo previo puede no aportar valor frente al modelo base.
- El modelo no esta ajustado para preguntas y respuestas generales (la ficha indica que la cognicion simbolica no esta alineada por instrucciones).
- FlashAttention y los modulos simbolicos incrementan el uso de VRAM durante la generacion, lo que reduce el margen frente al base.
- El ingles es el unico idioma soportado explicitamente; el uso en castellano no esta garantizado.
- La licencia AFL-3.0 no es una licencia permisiva tipo MIT/Apache: exige atribucion y puede imponer condiciones adicionales a la redistribucion y a la explotacion comercial. Debe revisarse antes de integrarlo en productos.
- Los metadatos del Hub otorgan 14.768.307.200 parametros mientras la ficha habla de 17,8 mil millones; conviene verificar el conteo antes de dimensionar infraestructura.
- El repositorio pesa 74,7 GB debido a archivos duplicados (model.bin y model.safetensors) y a la memoria en FP32; prever el espacio en disco.
- Riesgo de alucinacion inherente y acentuado por ser un checkpoint experimental sin alineamiento documentado.
- No hay informacion sobre sesgos, ya que no se describen datos de entrenamiento ni procesos de mitigacion.

## Enlaces

- [Hugging Face: reaperdoesntknow/Symiotic-14B](https://huggingface.co/reaperdoesntknow/Symiotic-14B)
- [Perfil del autor en Hugging Face](https://huggingface.co/reaperdoesntknow)
- [Coleccion SymbioticAI](https://huggingface.co/collections/reaperdoesntknow/symbioticai-a-collection-of-symbolic-transformers-for-th-681a7f98b5e2397d10192c9a)
- [Symbiotic-1B](https://huggingface.co/reaperdoesntknow/Symbiotic-1B)
- [Symbiotic-8B](https://huggingface.co/reaperdoesntknow/Symbiotic-8B)
- [Symbiotic-Beta](https://huggingface.co/reaperdoesntknow/Symbiotic-Beta)
- [Coleccion DistilQwen](https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c)
- [Qwen3-1.7B-Coder-Distilled-SFT](https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT)
- [Structure Over Scale (DOI: 10.57967/hf/8165)](https://doi.org/10.57967/hf/8165)
- Dataset citado: 0xZee/dataset-CoT-Advanced-Calculus-268 (referencia en la ficha, sin enlace directo verificado)
- Modelo base: [Qwen/Qwen3-14B](https://huggingface.co/Qwen/Qwen3-14B)
- Paper "On the Formal Analysis of Discrepancy Calculus" (CIx, 2026, Convergent Intelligence LLC): citado en la ficha sin enlace directo disponible
