# p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k-LoRA

## Resumen
Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre Qwen2.5-7B-Instruct, el modelo causal decoder-only de 7.600 millones de parametros desarrollado por Alibaba Qwen. El autor, p-sahas, ha realizado un ajuste fino supervisado con QLoRA (cuantizacion 4-bit durante el entrenamiento) y la libreria Unsloth sobre un subconjunto limpio y deduplicado del dataset medico AlpaCare-MedInstruct-52k, orientado a instrucciones clinicas en ingles.

El objetivo declarado es educativo e investigador: explorar la respuesta a preguntas medicas, la explicacion divulgativa de terminologia clinica y el resumen de notas clinicas de ejemplo, ademas de servir como banco de pruebas para flujos de QLoRA (enmascaramiento de perdida solo en la respuesta, NEFTune, evaluacion con perplexity, ROUGE-L y LLM-as-a-Judge). No es un dispositivo medico y su uso clinico esta explicitamente fuera de alcance.

Es relevante ahora porque demuestra un pipeline reproducible de especializacion medica de bajo coste (entrenado en Google Colab, autofinanciado) sobre una base solida como Qwen2.5-7B-Instruct, con un adaptador de apenas 0,2 GB que puede cargarse sobre el modelo base sin duplicar pesos completos. El entrenamiento efectivo se limita a 4.800 ejemplos durante 2 epocas, lo que acota mucho su cobertura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2.5-7B) con adaptador LoRA (PEFT) |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; pesos del adaptador en safetensors (precision del adaptador no especificada); existe repositorio con pesos fusionados en 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada de Qwen2.5-7B-Instruct; verificar terminos del dataset AlpaCare-MedInstruct-52k) |
| Formato de pesos | safetensors (adaptador PEFT); repositorio separado con modelo fusionado en 16 bits |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen2.5-7B-Instruct, un transformer causal decoder-only de la familia Qwen2.5, con atencion por grupos de consultas (GQA), RoPE y ventana de contexto larga segun la documentacion del modelo base. Sobre el se aplica un adaptador LoRA de rango 16 (r16) entrenado con QLoRA: el modelo base se cuantiza a 4 bits durante el ajuste y solo se actualizan las matrices de bajo rango, lo que reduce drasticamente los requisitos de memoria.

El entrenamiento usa la libreria Unsloth para acelerar el flujo, con enmascaramiento de perdida solo en la respuesta (`train_on_responses_only`) para que el modelo aprenda a generar respuestas y no a reproducir las instrucciones, y regularizacion NEFTune. El dataset es un subconjunto limpio y deduplicado de lavita/AlpaCare-MedInstruct-52k, con 4.800 ejemplos efectivos durante 2 epocas. No se menciona RLHF ni DPO en esta etapa; el autor sugiere DPO/RLHF como trabajo posterior de alineacion de seguridad.

## Capacidades
- Generacion de texto conversacional en ingles con formato de instruccion (chat) heredado de Qwen2.5-7B-Instruct.
- Respuesta a preguntas medicas de caracter educativo y explicacion divulgativa de terminologia clinica.
- Resumen de notas clinicas de ejemplo (siempre con supervision humana y datos no reales).
- Razonamiento basico y generacion de codigo heredados del modelo base, aunque el ajuste se centra en dominio medico.
- Soporte de tool calling y function calling heredado de Qwen2.5-7B-Instruct (no validado especificamente tras el ajuste).
- Capacidades multilingues limitadas al ingles en el dominio ajustado; el modelo base soporta mas idiomas pero el autor advierte que el rendimiento en tareas clinicas no inglesas no esta verificado.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode) en esta variante.

## Casos de uso
- Exploracion educativa de preguntas medicas: el adaptador responde en ingles a preguntas de instruccion clinica y sirve para estudiar como un modelo de 7B especializado se comporta frente a la base, comparando salidas con el modelo original.
- Divulgacion de terminologia clinica: traduccion de jerga medica a lenguaje llano para materiales formativos, con revision por profesionales antes de publicar.
- Resumen de notas clinicas sinteticas: procesar documentos de ejemplo (no datos reales de pacientes) para generar resumenes estructurados en entornos de practica o docencia.
- Banco de pruebas de QLoRA: evaluar el impacto de rango 16, NEFTune y enmascaramiento de respuesta sobre perplexity y ROUGE-L en un corpus medico controlado.
- Punto de partida para ajuste posterior: usar el adaptador como inicializacion para SFT adicional, DPO de seguridad o cuantizacion GGUF en sandboxes locales educativos.
- Evaluacion de seguridad y red-teaming: comparar respuestas del adaptador frente a la base con LLM-as-a-Judge y pruebas A/B ciegas para detectar alucinaciones o consejos peligrosos.
- Demostraciones de bajo coste: cargar el adaptador de 0,2 GB sobre el modelo base en entornos con VRAM limitada para prototipos y talleres.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Validation Loss | 0,6944 |
| Validation Perplexity | 2,0 |
| ROUGE-L F1 | 0,4134 |
| Gemini Judge (gemini-3.5-flash-lite, escala 1-5) | 3,83 |
| Blind A/B Win Rate vs Base (%) | 0,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MedQA, etc.) en la informacion disponible. El win rate del 0 % frente a la base en la prueba A/B ciega sugiere que el ajuste no supera de forma medible al modelo original en ese protocolo, dato que conviene tener en cuenta.

## Requisitos de hardware
- VRAM estimada: el adaptador LoRA ocupa unos 0,2 GB; el modelo base Qwen2.5-7B-Instruct en bf16 requiere aproximadamente 15-16 GB de VRAM, y en cuantizacion 4-bit unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para inferencia en bf16 o 4-bit; RTX 3090 (24 GB) y RTX 4080 (16 GB) para 4-bit.
- Cabe en GPU de consumo: si, en 4-bit cabe en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) con margen ajustado; en bf16 requiere 24 GB.
- Opciones de despliegue: transformers + peft (flujo oficial de la model card), vLLM y TGI tras fusionar el adaptador, llama.cpp/Ollama con GGUF generado a partir del modelo fusionado, y Unsloth para entrenamiento.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k-LoRA | 7,6 B (adaptador LoRA) | no disponible | Medico educativo (SFT QLoRA) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | no disponible en la informacion | Instruccion general | Apache-2.0 | Hugging Face |
| Meditron-7B | 7 B | no disponible | Medico (continuacion de preentrenamiento) | Llama 2 (uso restringido) | Hugging Face |
| BioMistral-7B | 7 B | no disponible | Medico (preentrenamiento biomedico) | Apache-2.0 | Hugging Face |

La comparacion de rendimiento con estas alternativas no esta disponible: el autor solo reporta metricas internas frente al modelo base, no frente a otros modelos medicos.

## Limitaciones y advertencias
- No es un dispositivo medico: prohibido su uso para diagnostico, prescripcion, dosificacion, triaje o atencion real de pacientes.
- Dataset sintetico y curado, no guias clinicas revisadas por pares: riesgo alto de alucinacion de hechos medicos u omision de contraindicaciones.
- Submuestra pequena (4.800 ejemplos, 2 epocas): cobertura pobre de enfermedades raras y protocolos clinicos actualizados.
- Solo ingles en el dominio ajustado; rendimiento en otros idiomas sin verificar.
- Sesgos demograficos y linguisticos heredados del preentrenamiento y del corpus de instrucciones en ingles.
- Resultados de benchmarks no verificados y win rate A/B del 0 % frente a la base, lo que cuestiona la mejora real en calidad.
- Licencia Apache-2.0 heredada, pero deben revisarse los terminos del dataset AlpaCare-MedInstruct-52k para uso comercial.
- Cualquier aplicacion derivada debe combinar recuperacion sobre fuentes clinicas autorizadas y supervision de profesionales, y conservar el aviso de no uso clinico.

## Enlaces
- Modelo (adaptador LoRA): https://huggingface.co/p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k-LoRA
- Modelo fusionado 16-bit: https://huggingface.co/p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset: https://huggingface.co/datasets/lavita/AlpaCare-MedInstruct-52k
- Paper Qwen2.5: https://arxiv.org/abs/2412.15115
- Paper AlpaCare: https://arxiv.org/abs/2310.14558
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Paper NEFTune: https://arxiv.org/abs/1910.09700
