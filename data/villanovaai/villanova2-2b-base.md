# VillanovaAI/Villanova2-2B-Base

## Resumen
Villanova2-2B-Base es un modelo de fundacion denso de tipo decoder-only desarrollado por VillanovaAI, un proyecto europeo con enfasis en apertura de pesos y datos. Se entrenó desde cero sobre 4,7 billones de tokens en cinco idiomas (ingles, italiano, aleman, espanol y frances) y sigue una arquitectura Qwen3-style con 2.411 millones de parametros totales. Su principal atractivo es la combinacion de licencia Apache 2.0, ventana de contexto de 131.072 tokens y un tamano lo bastante contenido como para ejecutarse en GPU de consumo.

El modelo es la version 2 de la familia Villanova y sustituye a Villanova-2B-Base-2603. Frente a su predecesor, amplia la ventana de contexto de 32.768 a 131.072 tokens, cambia el tokenizador de Salamandra (256k) a uno propio de 131k entradas y mejora la media de 39 benchmarks 5-shot de 52,28 a 61,56. En tareas de contexto largo (RULER) sube de 73,3 a 83,0 en 4k, de 52,8 a 70,0 en 16k y de 47,0 a 60,1 en 32k.

Es un modelo de tipo base, es decir, pretrained y no instruido. Su proposito es servir de punto de partida para fine-tuning, adaptacion de dominio y alineamiento, no como asistente conversacional listo para produccion. Forma parte de una familia que incluye variantes instruidas (Villanova2-2B), vision-lenguaje (Villanova2-2B-VL) y un MoE de mayor escala (Villanova2-15B-A3B).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, estilo Qwen3 |
| Parametros totales | 2.411.190.272 (2,411 B); no-embedding: 2.076.301.312 (2,076 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (131k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, italiano, aleman, espanol, frances (soporte parcial fuera de esos cinco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Capas | 22 |
| Dimension oculta | 2.560 |
| Atencion | GQA, 20 cabezas Q / 4 grupos KV (ratio 5:1) |
| Tokenizador | BPE de 131.072 tokens, 130.816 filas de embedding, pesos atados entrada/salida |
| Tamano del repositorio en el Hub | 4,8 GB |
| Tokens de entrenamiento | 4,7 T |

## Arquitectura y entrenamiento
El modelo usa un backbone denso decoder-only de 22 capas con dimension oculta de 2.560 y atencion Grouped-Query Attention con 20 cabezas de consulta y 4 grupos de KV. El tokenizador es un BPE propio de 131.072 entradas con embeddings de entrada y salida atados. La ventana de contexto se ha extendido hasta 131.072 tokens. La model card describe el entrenamiento como un curriculum de pretraining de 4,7 T tokens compartido con el modelo mayor de la familia (Villanova2-15B-A3B-Base), con el mismo tokenizador y la misma receta.

Los datos de preentrenamiento estan documentados fuente por fuente: fineweb-edu, fineweb-2, finepdfs, finepdfs-edu, finewiki, finemath, stack-edu, Nemotron-CC-Math-v1, Nemotron-CC-v2, dclm-baseline-1.0, FineWeb2-HQ, comma_v0.1_training_dataset y dolmino-mix-1124, cada uno bajo sus propios terminos. El modelo es de tipo base, sin RLHF ni DPO documentados en esta ficha. El informe tecnico de referencia esta en arXiv:2612.35911.

## Capacidades
- Generacion de texto y continuacion de documentacion en en, it, de, es y fr.
- Aprendizaje en few-shot: soporta prompts con ejemplos y prefijos.
- Modelo base de proposito general para adaptacion de dominio y fine-tuning (SFT, preferencia).
- Ventana de contexto larga de 131.072 tokens verificada parcialmente con RULER (4k, 16k y 32k con puntuaciones 83,0 / 70,0 / 60,1).
- Capacidad de razonamiento y matematicas: limitada, la model card recomienda no usarlo para aritmetica o matematicas de varios pasos sin trabajo adicional.
- No esta aloudado y carece de tool calling o function calling entrenados: no es una capacidad de fábrica de este modelo.
- No soporta agentes ni planificacion multi-paso en uso directo: hay que construirlo mediante fine-tuning.
- No se documentan capacidades de vision ni audio en esta variante.
- Variante instruida (Villanova2-2B) para uso conversacional y variante VL para vision-lenguaje, fuera del alcance de esta ficha.

## Casos de uso
- Preentrenamiento continuado y adaptacion de dominio: partir de Villanova2-2B-Base para especializarlo en textos legales, medicos o tecnicos en espanol o italiano, aprovechando su ventana de 131k para documentos largos y su licencia Apache 2.0.
- Fine-tuning supervisado (SFT) para construir asistentes en idiomas europeos: el modelo base es el punto de partida de la variante instruida oficial; se puede afinar con pares instruccion-respuesta en los cinco idiomas del modelo.
- Procesamiento de corpus legales o administrativas en la UE: la ventana de 131k tokens permite continuar o resumir expedientes y contratos de decenas de miles de tokens sin truncar; Vilanova2-2B-Base como punto de partida para un modelo de sumarizacion especifico.
- Generacion de codigo como dominio secundario: aunque la model card no lo presenta como especializado en codigo, stack-edu aparece en la mezcla; seria adecuado como base para un fine-tuning especifico de programacion en contextos de autocompletado.
- Investigacion sobre modelos pequenos multilingues y de contexto largo: el modelo publica pesos y datos, lo que lo hace util para reproducir experimentos sobre scaling laws, longitud de contexto o tecnicas de alignment en un presupuesto reducido.
- Destilacion de modelos corporativos de mayor tamano: usar Villanova2-2B-Base como estudiante o teacher destilado para generar un modelo compacto con 2.411B de parametros y 131k de contexto, con costes de GPU minimos.
- Evaluacion de RULER y otras pruebas de contexto largo: es un candidato practico para investigar el comportamiento en ventanas de 32k a 131k tokens con un modelo que cabe en una sola GPU.

## Benchmarks y rendimiento
La model card publica solo una comparativa frente al modelo predecesor Villanova-2B-Base-2603, evaluado ambos en la misma suite de 39 benchmarks (5-shot). No hay datos de MMLU, HumanEval, GSM8K ni de otros models en la informacion disponible.

| Metrica | Villanova-2B-Base-2603 | Villanova2-2B-Base |
|---|---:|---:|
| Media 39 benchmarks (5-shot) | 52,28 | 61,56 |
| RULER @ 4k | 73,3 | 83,0 |
| RULER @ 16k | 52,8 | 70,0 |
| RULER @ 32k | 47,0 | 60,1 |

No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los resultados detallados estan en el informe tecnico arXiv:2612.35911.

## Requisitos de hardware
- VRAM para inferencia: los pesos completos en bfloat16 ocupan aproximadamente 4,8 GB (el repositorio mide 4,8 GB), por lo que se recomienda GPU con al menos 12 GB de VRAM para inferencia en BF16 con un poco de margen para el KV cache.
- El modelo cabe holgadamente en GPUs de consumo como RTX 4090 (24 GB) o RTX 4060 Ti / 4070 (12-16 GB). Con cuantizaciones de 8 bits o 4 bits (soporte no documentado explicitamente en la ficha) seria posible en tarjetas de 8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S y, para uso de consumo, RTX 4090 o RTX 3090. Cabe tambien en una unica GPU de 24 GB.
- Carga y ejecucion: compatible con transformers (AutoModelForCausalLM) y componentes de TGI (el hub indica text-generation-inference y endpoints_compatible). La model card muestra un ejemplo con device_map="auto" y bfloat16. Tambien es factible convertirlo a GGUF/llama.cpp u Ollama, aunque no aparece en la documentacion del modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (2.411B) se espera un throughput alto en GPU de consumo para generacion no interactiva, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Villanova2-2B-Base | 2,411 B | 131.072 | Apache 2.0 | Este modelo; 5 idiomas, pretrained |
| Villanova-2B-Base-2603 | ~2 B | 32.768 | Apache 2.0 (asumido por la familia) | Predecesor; 4,4 T tokens; 52,28 en 39 benchmarks |
| Villanova2-15B-A3B-Base | 15,5 B (3,9 B activos) | 131.072 (compartido) | Apache 2.0 | Version MoE, mayor escala, mismos datos y tokenizador |
| Qwen3 (2B base) | aproximado 2 B | no disponible en esta ficha | Apache 2.0 | Referencia de arquitectura; no hay metricas comparadas publicadas en esta ficha |

Otros modelos comparables de la misma categoria no aparecen en la informacion disponible. La comparativa oficial publicada por el autor se limita al predecesor Villanova-2B-Base-2603 y a la variante MoE de la misma familia.

## Limitaciones y advertencias
- Es un modelo base, no instruido: no responde a instrucciones de tipo chat si no se afina; la model card advierte explicitamente que no debe desplegarse como asistente conversacional sin trabajo adicional.
- La model card desaconseja usos de decision critica o alto riesgo sin alineamiento adicional.
- Capacidad aritmetica y de matematicas de varios pasos no fiable, segun la propia documentacion.
- Soporte garantizado solo en ingles, italiano, aleman, espanol y frances; en otros idiomas la calidad no esta asegurada.
- Riesgo de alucinacion inherente a modelos pretrained sin alignment: no hay RLHF/DPO documentados.
- Sesgos: la model card no documenta analisis de sesgos, pero al entrenarse con corpus web y educativos (fineweb, finepdfs, stack-edu, etc.) heredara sesgos presentes en esos datos.
- Restricciones de licencia: los pesos son Apache 2.0, pero los datasets de entrenamiento tienen sus propios terminos, documentados uno a uno; algunos pueden imponer obligaciones adicionales en uso comercial.
- El reporte tecnico cita arXiv:2612.35911; los resultados publicados para 2603 no son estrictamente comparables por usar una suite distinta segun el autor.
- Estado del modelo en el Hub: solo 9 descargas y 7 likes en el momento de la ficha, lo que indica traccion limitada y poca validacion independiente.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/VillanovaAI/Villanova2-2B-Base
- Variante instruida: https://huggingface.co/VillanovaAI/Villanova2-2B
- Variante vision-lenguaje: https://huggingface.co/VillanovaAI/Villanova2-2B-VL
- Variante MoE (base): https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-Base
- Variante MoE (instruida): https://huggingface.co/VillanovaAI/Villanova2-15B-A3B
- Variante MoE (vision-lenguaje): https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-VL
- Informe tecnico: https://arxiv.org/abs/2612.35911
- Espacio del proyecto VillanovaAI: https://huggingface.co/spaces/VillanovaAI/README
- Datasets citados (referencias): HuggingFaceFW/fineweb-edu, HuggingFaceFW/fineweb-2, HuggingFaceFW/finepdfs, HuggingFaceFW/finepdfs-edu, HuggingFaceFW/finewiki, HuggingFaceTB/finemath, HuggingFaceTB/stack-edu, nvidia/Nemotron-CC-Math-v1, nvidia/Nemotron-CC-v2, mlfoundations/dclm-baseline-1.0, epfml/FineWeb2-HQ, common-pile/comma_v0.1_training_dataset y allenai/dolmino-mix-1124 (todos en https://huggingface.co/datasets/).
