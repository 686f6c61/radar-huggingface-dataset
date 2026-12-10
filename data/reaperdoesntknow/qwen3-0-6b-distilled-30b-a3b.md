# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B

## Resumen

Qwen3-0.6B-Distilled-30B-A3B es un modelo de lenguaje causal de 0,6 mil millones de parámetros (751.632.384 según los pesos en safetensors) desarrollado por reaperdoesntknow bajo el sello de Convergent Intelligence LLC. Se trata de un ajuste fino por destilación de conocimiento sobre Qwen/Qwen3-0.6B, usando como maestro a Qwen3-30B-A3B-Thinking-2507. El objetivo es transferir estructura de razonamiento STEM (cadena de pensamiento) desde un modelo MoE de 30B a un estudiante denso 50 veces más pequeño, de modo que quepa en dispositivos de borde.

La propuesta diferencial no es el tamaño, sino la receta: un maestro en variante Thinking (con trazas de razonamiento extendidas y mayor entropía en la distribución softmax) y una función de pérdida ponderada por prueba que amplifica la señal en los tokens de derivación frente a los de formato. El entrenamiento emplea 6.122 muestras CoT de 12 dominios STEM procedentes de los datasets de 0xZee, con una ventana de contexto de solo 1.024 tokens.

Es relevante ahora por dos motivos: por un lado, demuestra una técnica de destilación reproducible sobre la familia Qwen3 con licencia Apache 2.0, lo que permite uso comercial; por otro, ofrece un razonador STEM de bolsillo (menos de 500 MB cuantizado, según el autor) para escenarios de inferencia en el borde donde no cabe nada mayor. Sus descargas (2.355) indican interés, aunque los likes son cero, lo que sugiere adopción sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3 (RoPE, GQA) |
| Parametros totales | 751.632.384 (0,6B nominales) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; el autor menciona versiones cuantizadas por debajo de 500 MB |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB, precisión bf16) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-0.6B sin modificaciones estructurales: transformer causal denso con atención de grupos de consulta (GQA) y embeddings posicionales rotatorios (RoPE). El cambio está en los pesos, obtenidos por destilación. El maestro, Qwen3-30B-A3B-Thinking-2507, es un MoE con 30B totales y 3B activos; el estudiante hereda su comportamiento de razonamiento, no su topología.

La pérdida combina dos términos: entropía cruzada ponderada por prueba (55% del total) y divergencia KL de destilación (45%) a temperatura T=2,0 escalada por T². Los tokens dentro de la región de derivación reciben un peso de 2,5x que decae linealmente hasta 1,5x durante el entrenamiento, de modo que el modelo se penaliza más por errores en pasos de razonamiento que por errores de formato. Se entrenó una sola época sobre 5.815 muestras (95% de 6.122) con 307 reservadas para evaluación, batch efectivo de 8, AdamW con weight decay 0,01, learning rate 1,5e-5 con decaimiento coseno hasta 1e-6 y 30 pasos de warmup, clipping de gradiente 1,0 y precisión bf16. El formato de entrenamiento fuerza la estructura `Problem:` / `Proof:` / `Final Answer:`, lo que condiciona la forma de las respuestas en producción. La model card menciona además un marco teórico propio, "Discrepancy Calculus", sin resultados empíricos asociados en la información disponible.

## Capacidades

- Generación de texto y razonamiento paso a paso en formato de derivación estructurada (`Proof:` seguido de `Final Answer:`).
- Resolución de problemas STEM: cálculo avanzado, álgebra lineal, ecuaciones diferenciales, electromagnetismo, mecánica clásica y teórica, física moderna, ingeniería, matemáticas generales, biología molecular y fisiología (estos dos últimos con pocas muestras).
- Razonamiento matemático de varios pasos con trazas intermedias explícitas.
- Conversación multi-turno básica (etiqueta `conversational`), aunque el entrenamiento se centró en problemas puntuales.
- Compatible con text-generation-inference y endpoints, según los tags del repositorio.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo thinking explícito con etiquetas; la model card no documenta ninguna de estas funciones.
- Multilingüe: no. Solo inglés declarado.

## Casos de uso

- Tutoría educativa en dispositivos de borde: el modelo cabe cuantizado en menos de 500 MB y puede ejecutarse en tablets o mini-PC para resolver ejercicios de cálculo o física mostrando la derivación, útil en entornos sin conectividad.
- Borrador de demostraciones matemáticas: dado un enunciado, genera un esqueleto de prueba con pasos intermedios que un humano revisa después; adecuado porque el formato `Proof:` está internalizado y reduce el texto boilerplate.
- Componente rápido en pipelines multi-modelo: actuar como primer razonador que filtra o preestructura problemas antes de enviarlos a un modelo mayor, aprovechando su baja latencia y su coste computacional mínimo.
- Inferencia en IoT y sistemas embebidos: con cuantización agresiva y 1.024 tokens de contexto, sirve para asistentes técnicos locales en hardware con poca memoria.
- Generación de ejercicios resueltos para plataformas de aprendizaje: producir pares problema-solución de álgebra lineal o mecánica clásica a escala, con revisión humana posterior obligatoria.
- Preprocesado de preguntas STEM en un sistema RAG: normalizar y esbozar la derivación antes de recuperar documentación, reduciendo el coste frente a usar un modelo grande en cada consulta.
- Prototipado de investigación en destilación: sirve como referencia reproducible para estudiar la transferencia de trazas de razonamiento desde maestros Thinking a estudiantes pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, GSM8K, HumanEval ni ninguna otra métrica numérica de evaluación, y tampoco se aportan resultados del conjunto de evaluación de 307 muestras reservadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bf16 (tamaño del repo); en torno a 400-500 MB en cuantizaciones de 4 bits, según la afirmación del autor de "menos de 500 MB cuantizado".
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 lo ejecutan sin problema, aunque en las de gama alta el modelo está muy infrautilizado.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU dedicadas modernas e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: transformers (documentado en la model card), llama.cpp y Ollama tras conversión a GGUF, vLLM y TGI (el repositorio incluye el tag text-generation-inference).
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera decodificación muy rápida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B | 0,6B | 1.024 | Apache 2.0 | Destilado de un maestro Thinking; especializado en derivaciones STEM |
| Qwen/Qwen3-0.6B (base) | 0,6B | 32.768 (nativo de la familia Qwen3) | Apache 2.0 | Modelo generalista; contexto mucho mayor, sin especialización en prueba estructurada |
| Qwen3-30B-A3B-Thinking-2507 (maestro) | 30B totales / 3B activos | no disponible en la información proporcionada | Apache 2.0 | Calidad de razonamiento muy superior, pero requiere hardware de datacenter |
| Destilados pequeños tipo Qwen3-1.7B o Llama-3.2-1B | 1,2-1,7B | variable | Apache 2.0 / Llama | Más capacidad que 0,6B, pero mayor huella de memoria; sin datos comparativos de rendimiento disponibles |

La comparación de rendimiento con alternativas no puede establecerse porque no hay benchmarks publicados para este modelo. La diferencia más objetiva frente a su base es la ventana de contexto: 1.024 tokens en el destilado frente a los 32.768 nativos de Qwen3-0.6B.

## Limitaciones y advertencias

- Capacidad restringida por tamaño: el propio autor advierte que fallará en pruebas de más de unos 8 pasos de razonamiento y en problemas con muchas variables.
- Contexto muy corto (1.024 tokens): inadecuado para conversaciones largas, documentos extensos o razonamiento con contexto amplio.
- Riesgo de pasos intermedios plausibles pero incorrectos; la model card exige verificación humana explícita.
- Dominios infrarrepresentados: biología molecular (71 muestras) y fisiología (114) tienen muy pocos ejemplos, por lo que el rendimiento ahí será débil.
- Solo inglés: no hay soporte multilingüe declarado, lo que limita su uso en castellano sin un ajuste adicional.
- Sin validación comunitaria: cero likes y ausencia de benchmarks independientes; la calidad declarada no está contrastada por terceros.
- No apto para verificación formal de pruebas, análisis de seguridad crítica, consejo médico o legal.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución y verificar las condiciones de los datasets de entrenamiento de 0xZee.
- El identificador usado en el ejemplo de código de la model card (`reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking`) no coincide con el ID real del repositorio, lo que puede provocar errores de carga si se copia tal cual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo maestro: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Autor de los datasets: https://huggingface.co/0xZee
- Organización Convergent Intelligence LLC: https://convergentintel.com
