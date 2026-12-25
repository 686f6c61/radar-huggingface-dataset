# reaperdoesntknow/Symiotic-14B

## Resumen

Symiotic-14B (tambien publicado en la model card como SymbioticLM-14B) es un checkpoint experimental de tipo hibrido simbolico-transformer desarrollado por el usuario reaperdoesntknow, dentro de la serie Symbiotic AI de Convergent Intelligence LLC. Parte del modelo base Qwen/Qwen3-14B y le anade modulos simbolicos propios (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor, HelicalDNAProcessor) junto con un banco de memoria persistente de 4096 estados simbolicos en FP32, gestionado mediante recuperacion por entropia y similitud contextual.

El objetivo declarado es la cognicion simbolica estructurada: razonamiento multi-etapa, generacion de planes de prueba, sintesis matematica y de codigo, y dialogos cientificos con memoria que persiste entre turnos. La model card es explicita al senalar que las capacidades descritas reflejan intencion arquitectonica y no resultados medidos con benchmarks, por lo que debe tratarse como un checkpoint de investigacion y no como un modelo listo para produccion.

Su relevancia actual es limitada pero concreta: muestra una aproximacion poco comun (hibridacion de un transformer denso de 14B con memoria simbolica externa y enrutado por entropia) y esta disponible bajo licencia AFL-3.0 con pesos safetensors cargables desde transformers. El repo ocupa 74,7 GB, muy por encima de los ~29,5 GB que ocuparian los pesos BF16 de un Qwen3-14B estandar, lo que sugiere pesos almacenados en mayor precision junto con el banco de memoria y artefactos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-14B (embeddings rotatorios + FlashAttention) con modulos simbolicos adicionales y memoria persistente |
| Parametros totales | 14.768.307.200 (metadatos del Hub); la model card declara 17,8 mil millones, discrepancia no aclarada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-14B, pero no se declara en la ficha) |
| Tipos de cuantizacion | No disponible (no se publican repositorios GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Ingles (unicamente, segun la metadata) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors y model.bin; memoria en memory.pt; config.json, generation_config.json, tokenizer.json, added_tokens.json |

## Arquitectura y entrenamiento

El backbone es el transformer denso de Qwen3-14B, con embeddings rotatorios y FlashAttention. Sobre el se montan cuatro modulos simbolicos de dimension simbolica 8192: ThoughtDynamicsLNN (atención multi-cabeza con LSTM), LiquidThoughtProcessor, CrystallineProcessor (basado en GNN de convolucion DNAConv) y HelicalDNAProcessor (codificacion helicoidal lineal). Un router —clasificador de intencion con compuerta por entropia— selecciona la ruta de procesador a seguir. La memoria consiste en un banco de 4096 vectores simbolicos en FP32 que se recupera combinando entropia y similitud contextual, y existe un modo "Dream Mode" de simulacion simbolica en segundo plano. El tokenizador incorpora etiquetas simbolicas adicionales como `<D_LIM>`, `<PROOF>` o `<BY_MEASURE>`.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre si se aplico RLHF, DPO o SFT. El unico dataset referenciado en la metadata es 0xZee/dataset-CoT-Advanced-Calculus-268, un conjunto de cadena de pensamiento de calculo avanzado. El autor enlaza ademas una base matematica propia, el "Discrepancy Calculus" (DISC), que se presenta como justificacion teorica de la memoria persistente y se cita una monografia de 2026 de Convergent Intelligence. No hay evidencia publicada de que los modulos simbolicos se hayan entrenado de forma que superen al backbone; la propia model card advierte que las afirmaciones describen intencion arquitectonica.

## Capacidades

- Generacion de texto y conversacion multi-turno, con memoria simbolica persistente entre turnos.
- Razonamiento simbolico multi-etapa y planificacion de pruebas (proof planning).
- Generacion de codigo y sintesis matematica, orientada a dominios no suaves o discontinuos segun el autor.
- Razonamiento con cadena de pensamiento; el modelo base Qwen3 incorpora modo de pensamiento, aunque la ficha no lo documenta explicitamente para este checkpoint.
- Enrutado de intencion mediante clasificador y compuerta de entropia para elegir procesador simbolico.
- Modo "Dream Mode" de simulacion simbolica en segundo plano (capacidad declarada, sin evaluacion publica).
- Recuperacion de memoria por similitud contextual y entropia sobre un banco de 4096 estados.
- No se declaran capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Asistentes de investigacion matematica: el banco de memoria simbolica permite mantener hipotesis y lemas entre sesiones, y las etiquetas `<PROOF>` y `<BY_MEASURE>` permiten estructurar la salida; adecuado porque la memoria esta separada de los pesos y puede curarse manualmente.
- Generacion y planificacion de pruebas formales: util como borrador de planes de demostracion que despues se verifican con un asistente de pruebas externo; el modo de razonamiento multi-etapa encaja con este flujo, aunque la salida debe validarse.
- Dialogo cientifico de larga duracion: con 4096 estados simbolicos recuperables por similitud, es posible retomar lineas de razonamiento abiertas sin reinyectar todo el historial de texto.
- Sintesis de codigo sobre dominios matematicos (calculo numerico, simulaciones): el autor lo orienta a math/code synthesis, y el dataset de CoT de calculo avanzado sugiere un sesgo hacia ese tipo de problemas.
- Prototipos de arquitecturas hibridas simbolico-neuronales: el repo expone los modulos (LNN, GNN, procesadores helicoidales) y la memoria en archivos separados, lo que facilita estudiar el router y ablaciones de cada componente.
- Simulacion de lo que el autor denomina "cognicion abierta" mediante Dream Mode: experimentos de generacion simbolica en segundo plano, con la advertencia de que no existe evaluacion de calidad.
- Base para comparativas de investigacion sobre memoria persistente: al estar imitando/inspirando el formato de la familia SymbioticAI (1B, 8B, Beta), sirve para estudios de escalado interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones comparativas, y advierte explicitamente que las capacidades descritas son intencion arquitectonica y no resultados medidos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 28-30 GB solo para los ~14,8B parametros del transformer, mas el overhead de FlashAttention y de los modulos simbolicos. Con el banco de memoria en FP32 (4096 x 8192 floats, ~134 MB) el incremento de memoria es pequeno frente a los pesos.
- En cuantizacion de 8 bits se estima ~15-16 GB; en 4 bits ~8-10 GB. No hay GGUF ni AWQ publicados, por lo que estas cifras son estimaciones y requeririan cuantizar el checkpoint uno mismo.
- GPU de datacenter recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; una A100 40 GB cubre BF16 con margen.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en BF16; si cabria en cuantizacion 8 bits (16 GB) o 4 bits en RTX 4090 y, con margen justo, en GPU de 12-16 GB en 4 bits.
- Opciones de despliegue: transformers (declarado como libreria), text-generation-inference y endpoints compatibles (etiquetas del Hub); llama.cpp y Ollama no son directamente aplicables sin convertir y cuantizar.
- El repo de 74,7 GB obliga a disponer de espacio en disco y ancho de banda de descarga considerables antes de cargar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Symiotic-14B (este) | 14.768.307.200 (card: 17,8B) | No disponible | No publicado | AFL-3.0 | Hugging Face, safetensors, transformers |
| Qwen3-14B (base) | ~14,8B | No disponible en esta ficha | Documentados por Qwen | Apache 2.0 | Hugging Face, amplio ecosistema |
| Symbiotic-8B (misma serie) | No disponible | No disponible | No publicado | No disponible | Hugging Face, coleccion SymbioticAI |
| Symbiotic-1B (misma serie) | No disponible | No disponible | No publicado | No disponible | Hugging Face, coleccion SymbioticAI |

La unica comparacion minimamente fiable es frente a su propio backbone: Symiotic-14B anade modulos simbolicos y memoria persistente al mismo transformer Qwen3-14B, con un repo mucho mas pesado (74,7 GB) y sin benchmarks que justifiquen el coste adicional frente al modelo base.

## Limitaciones y advertencias

- La model card reconoce explicitamente que las capacidades descritas son intencion de diseno, no resultados verificados. No debe presentarse a la ligera como modelo superior al backbone.
- Discrepancia de parametros: los metadatos del Hub indican 14.768.307.200 y la card declara 17,8 mil millones; no se aclara de donde salen los parametros adicionales ni si estan activos en inferencia.
- La memoria requiere curacion y sembrado manual para ser util; sin ese trabajo, el banco de 4096 estados puede introducir ruido irrelevante en la generacion.
- No esta ajustado a instrucciones para QA general, segun la propia card; el comportamiento fuera de tareas simbolicas puede ser pobre o incoherente respecto al Qwen3-14B original.
- Solo ingles documentado; no hay declaracion de soporte multilengua.
- Riesgo de alucinacion: no hay evaluacion de factualidad ni de tasas de alucinacion publicadas; los modulos simbolicos no garantizan verificabilidad de sus etiquetas `<PROOF>` o `<BY_MEASURE>`.
- Licencia AFL-3.0: es una licencia permisiva derivada de Apache, pero conviene revisar las obligaciones de atribucion por tratarse de un modelo derivado de Qwen3 (Apache 2.0) y de un corpus interno.
- Uso de FlashAttention y modulos simbolicos incrementa la VRAM durante la generacion frente a un Qwen3-14B estandar.
- Checkpoint experimental con fecha de actualizacion posterior a la de creacion (2026-12-24) y sin changelog publico: no hay garantia de estabilidad de la interfaz ni de los artefactos.
- El marco teorico DISC citado no tiene evaluacion independiente conocida; no debe tomarse como evidencia empirica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Coleccion SymbioticAI: https://huggingface.co/collections/reaperdoesntknow/symbioticai-a-collection-of-symbolic-transformers-for-th-681a7f98b5e2397d10192c9a
- Modelo hermano Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Modelo hermano Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Modelo hermano Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset referenciado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Coleccion DistilQwen (mismo autor): https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Modelo destacado del autor: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
