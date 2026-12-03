# Softsasi/Store-1-Publisher-GGUF

## Resumen

Store-1-Publisher-GGUF es la distribucion cuantizada en formato GGUF del modelo Softsasi/Store-1-Publisher, un ajuste fino mediante LoRA sobre unsloth/Mistral-Small-24B-Instruct-2501, que a su vez deriva de la familia Mistral Small 24B. Lo desarrolla Softsasi, empresa de IA con sede en Bangladesh, y esta especializado en la generacion de textos comerciales para tiendas (listados ASO/SEO) y en la redaccion de politicas de cumplimiento legal en formato Markdown. La version publicada aqui es un merge completo de los pesos con el adaptador y su cuantizacion posterior a Q4_K_M, lista para su uso directo con llama.cpp u Ollama.

El modelo conserva la arquitectura transformer densa de Mistral Small 24B, con aproximadamente 23.570 millones de parametros, y hereda la ventana de contexto de la familia base (no declarada de forma explicita en la informacion disponible). Su relevancia actual radica en que ofrece un modelo de 24B empaquetado en un unico fichero GGUF de unos 14,3 GB, lo que permite desplegarlo en hardware de consumo y en entornos de inferencia local sin infraestructura de GPU dedicada, algo poco habitual en modelos de este tamano orientados a tareas de nicho.

El interes practico esta en su enfoque vertical: en lugar de competir en capacidades generales, el ajuste LoRA se ha entrenado sobre un dataset propio (Store-1-Publisher-Dataset) para producir descripciones de producto, metadatos ASO/SEO y textos legales de cumplimiento. La licencia Apache 2.0 facilita su integracion comercial, aunque el rendimiento declarado se limita a una unica metrica de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 24B Instruct 2501) |
| Parametros totales | 23.572.403.200 (~23,57 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | ingles (en), bengali (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Mistral-Small-24B-Instruct-2501, un transformer denso de 24B parametros con atencion por ventanas deslizantes (sliding window attention) propia de la familia Mistral, al que se le aplico un ajuste fino mediante LoRA. Posteriormente, el adaptador se fusiono con los pesos base (merge) y el modelo resultante se cuantizo a Q4_K_M para su distribucion en GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo referencia el dataset propio Softsasi/Store-1-Publisher-Dataset.

La innovacion principal no es arquitectonica sino de especializacion: el ajuste LoRA se orienta a dos tareas concretas, la generacion de listados de producto con optimizacion ASO/SEO y la redaccion de politicas legales en Markdown. El proceso de merge y cuantizacion a Q4_K_M reduce el peso a 14,3 GB, lo que preserva buena parte de la calidad del modelo original con un coste de memoria notablemente inferior. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y de tipo instructivo, heredada de Mistral Small 24B Instruct.
- Redaccion de listados de producto con optimizacion ASO (App Store Optimization) y SEO.
- Generacion de politicas de cumplimiento legal y textos normativos en formato Markdown.
- Soporte bilingue declarado: ingles y bengali.
- Uso via llama.cpp y Ollama, con compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad de conversacion multi-turno (tag conversational).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de fichas de producto para tiendas online: el modelo produce descripciones y metadatos ASO/SEO de forma consistente, reduciendo el trabajo manual en catalogos grandes; es adecuado por su ajuste especifico sobre este tipo de contenido.
- Creacion de titulos y palabras clave optimizadas para buscadores y tiendas de aplicaciones: permite generar variantes de titulos y tags adaptadas a cada plataforma a partir de una descripcion base del producto.
- Redaccion de politicas de privacidad, terminos de servicio y avisos legales en Markdown: el ajuste sobre textos legales facilita borradores estructurados que luego revisa un jurista, agilizando el punto de partida documental.
- Localizacion de contenido comercial entre ingles y bengali: util para empresas que operan en el mercado de Bangladesh y necesitan adaptar listados y textos legales a ambos idiomas.
- Despliegue local en estaciones de trabajo: al caber en un fichero GGUF de 14,3 GB, puede ejecutarse con Ollama en equipos con GPU de consumo para generar contenido sin enviar datos a servicios externos.
- Automatizacion de pipelines de publicacion en marketplaces: integrado via llama.cpp o la API compatible de Ollama, puede generar lotes de descripciones y metadatos de forma programatica dentro de un flujo de gestion de catalogo.
- Prototipado rapido de asistentes de redaccion comercial: la demo interactiva y la disponibilidad en Ollama permiten evaluar el modelo antes de integrarlo en produccion.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en el model-index son los siguientes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| ASO/SEO Listing & Legal Policy Generation | Store-1-Publisher-Dataset (validation) | Validation Loss (Step 36) | 3,1287 | No |

No se dispone de comparaciones con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 14,3 GB; se recomienda al menos 16 GB de VRAM para cargar el modelo completo en GPU, o bien usar offloading parcial a CPU.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para inferencia totalmente en GPU con margen para contexto largo; RTX 4090 (24 GB) permite cargar el modelo Q4_K_M completo con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con offloading parcial, en GPUs de 12-16 GB como RTX 4080 o RTX 4070 Ti; en 8 GB requeriria offloading sustancial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/Softsasi/Store-1-Publisher-GGUF`), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Store-1-Publisher-GGUF (este) | ~23,57 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste vertical ASO/SEO y legal, bilingue en/bn |
| Mistral-Small-24B-Instruct-2501 | ~24 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base generalista; sin especializacion ASO/SEO |
| Softsasi/Store-1-Publisher | ~23,57 B | no disponible | Apache 2.0 | safetensors (LoRA/merge) | Adaptador LoRA sin cuantizar; requiere runtime transformers |

La comparativa se limita a los modelos directamente relacionados en la informacion disponible; no se dispone de datos de rendimiento comparables con alternativas de la misma categoria.

## Limitaciones y advertencias

- El unico dato de rendimiento es una validation loss de 3,1287 en el paso 36, sin verificacion independiente; no hay evidencia de calidad en benchmarks estandar.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en la generacion de textos legales, que deben ser revisados por profesionales antes de su uso.
- Cobertura linguistica limitada a ingles y bengali; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- La longitud de contexto no se declara en la informacion disponible, lo que dificulta planificar casos de uso con documentos largos.
- Solo se publica la cuantizacion Q4_K_M; no hay variantes de mayor o menor precision en este repositorio.
- Aunque la licencia es Apache 2.0, el modelo base Mistral Small 24B tiene sus propios terminos; conviene verificar la compatibilidad para uso comercial.
- El ajuste es muy especifico (ASO/SEO y legal); su rendimiento en tareas generales puede degradarse respecto al modelo base.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en flujos automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Softsasi/Store-1-Publisher-GGUF
- Modelo base (LoRA/merge): https://huggingface.co/Softsasi/Store-1-Publisher
- Modelo base original: https://huggingface.co/unsloth/Mistral-Small-24B-Instruct-2501
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Store-1-Publisher-Dataset
- Demo interactiva: https://huggingface.co/spaces/Softsasi/Store-1-Publisher-Demo
- Repositorio GitHub: https://github.com/Softsasi/Store-1-Publisher
- Suite unificada en GitHub: https://github.com/Softsasi/-Softsasi-AI-Suite
- Ollama: https://ollama.com/Softsasi/store-1-publisher
- Kaggle (modelo): https://www.kaggle.com/models/shakilanowersamrat/store-1-publisher
- Kaggle (dataset): https://www.kaggle.com/datasets/shakilanowersamrat/store-1-publisher-dataset-aso-and-legal-compliance
- Aplicacion en produccion: https://store.softsasi.com
- Web de Softsasi: https://www.softsasi.com
