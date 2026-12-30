# YvyrAI/Tajy-1B-A240M

## Resumen
Tajy 1B-A240M es un modelo de lenguaje de tipo mezcla de expertos (MoE) entrenado desde cero por YvyrAI en Paraguay, con foco en español y guaraní y en conocimiento específico de Paraguay. Cuenta con 1.032.466.432 parámetros totales, de los que aproximadamente 240 millones se activan por token (4 de 25 expertos), y se ha preentrenado con 28.138.799.104 tokens, incluidos unos 1.245 millones procedentes de fuentes paraguayas y en guaraní. El coste de cómputo declarado del entrenamiento completo es de 83 USD.

Es un modelo base: no ha recibido ajuste de instrucciones (IT) ni SFT clásico, aunque el corpus de preentrenamiento mezcla documentos y conversaciones, por lo que mantiene cierta capacidad conversacional. Su relevancia radica en que el corpus, el tokenizador y los pesos se construyeron para este proyecto, sin partir de un ajuste fino de otro modelo, y en que ofrece un rendimiento superior a otros modelos latinoamericanos entrenados desde cero en pruebas como PY-AIEval, MGSM y HumanEval-XL, según los datos publicados por el autor.

La longitud de contexto es de 4.096 tokens, los pesos se distribuyen en safetensors en BF16 (2,1 GB de repositorio) y la licencia es CC BY 4.0. El modelo está orientado a generación de texto, conversación básica, matemáticas sencillas, código simple y consultas sobre Paraguay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 25 expertos con 4 activos por token; tipo `qwen3_moe` en transformers |
| Parametros totales | 1.032.466.432 (los metadatos del Hub indican 1.057.632.256) |
| Parametros activos | ~240 millones por token |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Español (es) y guaraní (gn) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (BF16, ~2,1 GB) |

## Arquitectura y entrenamiento
Tajy 1B-A240M emplea una arquitectura de mezcla de expertos con 25 expertos, de los que se activan 4 por token, lo que da unos 240 millones de parámetros activos sobre un total de 1.032 millones. Se trata de un modelo entrenado desde cero: el corpus, el tokenizador y los pesos se construyeron específicamente para el proyecto, sin partir de un modelo preexistente. El preentrenamiento consumió 28.138.799.104 tokens, con unos 1.245 millones procedentes de fuentes paraguayas y en guaraní, y un coste de cómputo declarado de 83 USD.

La conversación, el razonamiento y la matemática están integrados en el corpus de preentrenamiento desde el primer paso, en lugar de incorporarse en una etapa posterior de ajuste. No se ha aplicado ajuste de instrucciones ni SFT clásico, ni se mencionan etapas de RLHF o DPO. El autor no detalla la composición completa del dataset ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto en español y guaraní, con conocimiento específico de Paraguay.
- Conversación multi-turno básica, adquirida durante el preentrenamiento al mezclar documentos y conversaciones.
- Razonamiento directo y resolución de problemas matemáticos sencillos (por ejemplo, operaciones aritméticas con guaraníes).
- Generación de código simple, evaluado con HumanEval-XL en Python.
- Explicación de conceptos generales (por ejemplo, la fotosíntesis).
- Capacidad de identificación propia como modelo de YvyrAI.
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Asistente conversacional en español para usuarios de Paraguay: el modelo responde preguntas generales y mantiene conversaciones gracias a la mezcla de documentos y diálogos en su corpus de preentrenamiento.
- Consultas sobre cultura, geografía y datos locales de Paraguay: el entrenamiento con unos 1.245 millones de tokens de fuentes paraguayas y en guaraní lo hace adecuado para preguntas sobre el país.
- Atención al cliente básica en español y guaraní: puede gestionar intercambios sencillos dentro de su ventana de 4.096 tokens, aunque sin tool calling ni integración con sistemas externos.
- Educación y cálculo cotidiano: resuelve operaciones aritméticas directas, como el cálculo de precios en guaraníes, útil en aplicaciones de comercio o formación básica.
- Generación de código sencillo en Python: puede producir fragmentos simples, aunque su rendimiento en HumanEval-XL es limitado (10,8 % de media).
- Investigación y experimentación en modelos MoE de bajo coste: sirve como base para estudiar el entrenamiento desde cero de mezclas de expertos en idiomas de baja presencia digital.
- Punto de partida para ajuste fino (fine-tuning) posterior: al ser un modelo base con licencia CC BY 4.0, puede adaptarse a tareas específicas de español o guaraní.

## Benchmarks y rendimiento
Los resultados publicados por el autor comparan Tajy 1B-A240M con modelos latinoamericanos entrenados desde cero. Tajy se mide como modelo base; los modelos internacionales, en sus versiones ajustadas para instrucciones.

| Modelo | ARC | HellaSwag | Belebele | Global-MMLU | Uso real | MGSM | HumanEval-XL | Promedio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tajy 1B-A240M | 29,9 | 42,7 | 35,2 | 27,8 | 27,8 | 14,0 | 10,8 | 26,9 |
| Tucano2 0.6B | 33,1 | 49,1 | 38,6 | 28,3 | 11,4 | 0,0 | 0,0 | 22,9 |
| Tucano 2.4B | 29,1 | 49,7 | 37,2 | 25,7 | 14,5 | 1,3 | 1,3 | 22,7 |
| Manacá 1B | 26,9 | 42,8 | 35,2 | 25,9 | 10,9 | 1,3 | 0,0 | 20,4 |
| Pascal Mini 1.1B | 27,8 | 36,8 | 33,3 | 25,6 | 4,0 | 0,4 | 7,5 | 19,3 |
| Bee 350M | 26,6 | 41,3 | 33,4 | 26,4 | 5,9 | 0,4 | 0,0 | 19,1 |
| IPORÉ 1.6B | 26,6 | 35,4 | 32,9 | 25,2 | 4,8 | 1,3 | 1,3 | 18,2 |

Resultados en %. Opción múltiple 0-shot por probabilidad de cada opción. MGSM: 250 problemas sin ejemplos, greedy. HumanEval-XL: 80 problemas de Python ejecutados en sandbox; en Tajy, promedio de 5 semillas (rango 8,8–15,0). "Uso real": 200 pedidos de m-ArenaHard comparados a ciegas contra Qwen3 0.6B, con Claude Haiku 5.5 como juez; porcentaje de victorias de Tajy con intervalo de confianza del 95 % de 23,2–32,4.

En PY-AIEval (conocimiento de Paraguay):

| Modelo | Estricto (respuesta exacta) |
|---|---:|
| Tajy 1B-A240M | 30,2 |
| Qwen3 0.6B | 11,2 |
| Llama 3.2 1B Instruct | 3,7 |
| Salamandra 2B IT | 1,7 |

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos en BF16 ocupan unos 2,1 GB; la memoria total dependerá del runtime y de la caché KV, no disponible en la documentación.
- GPU recomendadas: no disponible; por tamaño de pesos, el modelo puede ejecutarse en GPU de consumo con al menos 4 GB de VRAM en BF16, aunque el autor no especifica modelos concretos.
- Cabe en GPU de consumo: sí, según el tamaño de los pesos (2,1 GB en BF16), siempre que el runtime y el contexto de 4.096 tokens no superen la VRAM disponible.
- Opciones de despliegue: soporte de `transformers` y `endpoints_compatible` según las etiquetas del Hub; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Promedio (benchmarks del autor) | Disponibilidad |
|---|---|---|---|---|---|
| Tajy 1B-A240M | 1.032M totales / ~240M activos | 4.096 | CC BY 4.0 | 26,9 | Hugging Face |
| Tucano2 0.6B | 0,6B | no disponible | no disponible | 22,9 | no disponible |
| Tucano 2.4B | 2,4B | no disponible | no disponible | 22,7 | no disponible |
| Manacá 1B | 1B | no disponible | no disponible | 20,4 | no disponible |

La comparativa se limita a los datos de la model card; el contexto y la licencia de los modelos alternativos no se detallan en la información proporcionada.

## Limitaciones y advertencias
- Es un modelo base sin ajuste de instrucciones ni SFT clásico; no debe esperarse un comportamiento de asistente plenamente alineado.
- Riesgo de alucinación inherente a un modelo de 1B parámetros entrenado con 28.139 millones de tokens; el propio autor reconoce que "se equivoca a veces".
- Rendimiento limitado en código (HumanEval-XL: 10,8 % de media, rango 8,8–15,0) y en matemáticas (MGSM: 14,0 %).
- Ventana de contexto de solo 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados únicamente español y guaraní; no se documenta cobertura de otros idiomas.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; deben respetarse las condiciones de la licencia.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía inexistente.

## Enlaces
- Hugging Face: https://huggingface.co/YvyrAI/Tajy-1B-A240M
- No se han proporcionado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
