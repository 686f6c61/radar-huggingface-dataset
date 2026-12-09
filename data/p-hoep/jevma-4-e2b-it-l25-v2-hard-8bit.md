# p-hoep/jevma-4-E2B-it-L25-v2-hard-8bit

## Resumen

jevma-4-E2B-it-L25-v2-hard-8bit es una compilación cuantizada a 8 bits del modelo p-hoep/jevma-4-E2B-it-L25-v2-hard, publicado por el usuario p-hoep en Hugging Face. Se trata de un modelo de clasificación de texto (pipeline text-classification) construido sobre la familia gemma4_text y etiquetado como equivariante y de contexto largo, con una ventana de 2048 tokens. El repositorio pesa 5,4 GB y contiene 3.304.504.601 parámetros reales según los pesos safetensors.

La relevancia de esta versión concreta reside en su compromiso entre precisión y coste: frente al modelo base en bf16, la cuantización a 8 bits reduce el tamaño en disco de 6,19 GB a 5,06 GB manteniendo idéntica precisión en el conjunto easy de JevBench (97,92%) y una precisión prácticamente igual en el conjunto original (91,67%). Está pensada para despliegues de clasificación con requisitos de memoria ajustados, usando cuantización de 8 bits vía bitsandbytes.

El modelo se distribuye con licencia Apache 2.0, solo soporta inglés y está entrenado sobre el corpus de destilación SargeDev/jev-distill-corpus-v3. Su adopción es todavía muy reducida (30 descargas, 0 likes), lo que conviene tener en cuenta al evaluar su madurez para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma4_text (transformer de la familia Gemma 4), etiquetada como equivariante |
| Parámetros totales | 3.304.504.601 |
| Parámetros activos | no disponible |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | 8 bits (bitsandbytes); existen variantes bf16, 4bit y ONNX-Q4 del mismo modelo base |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización 8-bit vía bitsandbytes) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura gemma4_text, un transformer de la familia Gemma 4, y el autor lo etiqueta explícitamente como equivariante (equivariant). No se detalla en la información disponible la composición interna de capas, el mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. La variante corresponde a la etapa 2 ("stage-2") del proceso de entrenamiento del autor, orientada a casos difíciles ("hard") y a contexto largo de 2048 tokens.

El entrenamiento se realizó sobre el dataset SargeDev/jev-distill-corpus-v3, un corpus de destilación. No se especifica el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La información disponible tampoco detalla el proceso de cuantización más allá de que se emplea 8 bits con bitsandbytes y de que el modelo base es p-hoep/jevma-4-E2B-it-L25-v2-hard.

## Capacidades

- Clasificación de texto: es la tarea principal declarada en el pipeline tag (text-classification), evaluada mediante el conjunto de benchmarks JevBench.
- Razonamiento sobre casos difíciles: la variante "hard" está específicamente entrenada para escenarios de clasificación complejos.
- Contexto largo: ventana de 2048 tokens, adecuada para documentos y secuencias de longitud media.
- Evaluación calibrada: el modelo reporta métricas de calibración (ECE, Brier) además de precisión, lo que indica que el autor mide la fiabilidad de las probabilidades de salida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Moderación de contenido en inglés: el modelo puede clasificar textos de hasta 2048 tokens con probabilidades calibradas (ECE de 0,1286 en el conjunto original), lo que permite fijar umbrales de decisión con una fiabilidad medible.
- Clasificación de tickets de soporte: con 3.300 millones de parámetros y una huella en disco de 5,06 GB, puede desplegarse en una GPU de consumo para etiquetar automáticamente incidencias por categoría o urgencia.
- Filtrado de documentos largos: su ventana de 2048 tokens permite procesar artículos, correos o informes completos sin truncar en exceso, clasificándolos en una sola pasada.
- Enrutamiento de consultas en pipelines RAG: como clasificador previo que decide a qué índice o herramienta derivar una consulta, aprovechando su bajo coste de inferencia en 8 bits.
- Análisis de sentimiento o intención en inglés: la variante hard está orientada a casos ambiguos, útil cuando los ejemplos fáciles ya están resueltos por modelos más pequeños.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto real de 8 bits frente a bf16 (misma precisión easy, 97,92%) en un despliegue de clasificación.
- Detección de casos límite en producción: las métricas de calibración publicadas permiten integrarlo en sistemas donde la confianza de la predicción importa tanto como la etiqueta.

## Benchmarks y rendimiento

Resultados oficiales de JevBench (suite L25-v2-hard) publicados por el autor:

| Variante | Disco (GB) | easy Acc | easy ECE | original Acc | original ECE | original Para | hard Acc | hard Brier | original p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|
| bf16 | 6,19 | 97,92% | 0,0326 | 91,67% | 0,1114 | 83,3% | 47,75% | 0,6982 | 56,2 |
| 8bit | 5,06 | 97,92% | 0,0171 | 91,67% | 0,1286 | 83,3% | 45,95% | 0,7039 | 236,4 |
| 4bit | 4,51 | 95,83% | 0,0116 | 83,33% | 0,0914 | 77,8% | 44,14% | 0,7152 | 88,1 |
| onnx_q4 | 1,97 | 97,92% | 0,0269 | 87,50% | 0,0840 | 80,6% | 46,85% | 0,6710 | 64,3 |

La variante 8bit iguala en precisión a bf16 en easy y original, cede 1,8 puntos en hard y mejora la calibración en easy (ECE 0,0171 frente a 0,0326). Su latencia mediana en el conjunto original es la más alta de la tabla (236,4 ms), muy por encima de bf16 (56,2 ms) y de onnx_q4 (64,3 ms), un dato relevante para despliegues sensibles a la latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en 8 bits ocupan aproximadamente 3,3 GB (3.304 millones de parámetros a 1 byte por parámetro); con overhead de activaciones y contexto de 2048 tokens, se recomienda reservar entre 5 y 7 GB de VRAM.
- GPU recomendadas: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4090, A100 o H100. Cualquier GPU con al menos 8 GB de VRAM debería poder cargarlo.
- GPU de consumo: sí, cabe en tarjetas consumer de gama media con 8 GB o más.
- Opciones de despliegue: la cuantización bitsandbytes es compatible con la pila de Transformers; para servir en producción se puede usar vLLM o TGI con soporte de bitsandbytes, o bien recurrir a la variante ONNX-Q4 (1,97 GB) si se necesita latencia baja.
- Latencia y throughput: latencia mediana de 236,4 ms por ejemplo en el conjunto original según el autor; el throughput no está disponible. Nótese que la variante 8bit es más lenta que bf16 y que onnx_q4 en la medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión hard (JevBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-hard-8bit | 3.304 M | 2048 | 45,95% | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2-hard (bf16) | 3.304 M | 2048 | 47,75% | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2-hard-4bit | 3.304 M | 2048 | 44,14% | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2-hard-ONNX-Q4 | 3.304 M | 2048 | 46,85% | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos de otras familias comparables en la misma tarea y rango de parámetros.

## Limitaciones y advertencias

- Solo soporta inglés; no se debe emplear con texto en castellano u otros idiomas.
- La precisión en el conjunto hard es moderada (45,95%), lo que indica dificultades en casos ambiguos; conviene validar con datos propios antes de producción.
- Riesgo de alucinación y de clasificaciones erróneas con confianza alta: las métricas de calibración (ECE de 0,1286 en original) muestran desviaciones entre probabilidad y acierto.
- La latencia de la variante 8bit (236,4 ms p50) es notablemente superior a bf16 y onnx_q4; si la latencia es crítica, valorar otras variantes.
- La cuantización bitsandbytes puede requerir versiones específicas de las librerías y no es portable a todos los motores de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo derivado de la familia Gemma conviene revisar los términos de la licencia original de Gemma que apliquen al modelo base.
- Adopción muy baja (30 descargas, 0 likes) y autor individual: no hay garantías de mantenimiento ni de soporte.
- El pipeline declarado es text-classification, no generación de texto; no debe asumirse capacidad generativa pese al tamaño del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-8bit
- Modelo base (bf16): https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard
- Variante 4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-4bit
- Variante ONNX-Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-ONNX-Q4
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
