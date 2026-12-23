# TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

T-NemoChonk-Flash-422B-A24B-Preview-GGUF es una cuantización ternaria del modelo MoE NemoChonk-Flash-422B-A24B-Preview de Mistral, publicada por TernaryNet para su ejecución en llama.cpp. El modelo base cuenta con 422.395.253.291 parámetros totales, de los cuales 24B están activos por token, y esta versión lo comprime a 1,99 bits por peso (105,2 GB de descarga), almacenando el 87,3 % de los pesos en formato ternario y el resto en pesos de nueve niveles empaquetados.

La relevancia de esta ficha radica en que demuestra que una cuantización agresiva a ~2 bits puede conservar casi toda la precisión del modelo original: en la media de seis benchmarks de razonamiento, código, conocimiento e instrucciones, esta versión obtiene 92,1 puntos frente a los 93,6 del original (diferencia de -1,3 puntos, dentro de dos errores estándar) y supera en +13,8 puntos a la cuantización IQ1_M de tamaño comparable (104,6 GB). Requiere un fork específico de llama.cpp (TernaryNet/llama.cpp) para leer los formatos empaquetados ternarios, por lo que no es compatible con el llama.cpp upstream para los pesos ternarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), según el modelo base NemoChonk-Flash-422B-A24B-Preview |
| Parámetros totales | 422.395.253.291 |
| Parámetros activos | 24B (indicado por el sufijo A24B) |
| Longitud de contexto | Hasta 131.072 tokens en las evaluaciones; el chat template y el harness usan 65.536–131.072 tokens |
| Tipos de cuantización | Ternaria (87,3 % de los pesos) + pesos de nueve niveles empaquetados; 1,99 bits por peso en total |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (requiere TernaryNet/llama.cpp, release `t-nemochonk-v1.0-ce0c72e`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del MoE NemoChonk-Flash-422B-A24B-Preview de Mistral, no un modelo entrenado desde cero. La arquitectura subyacente es de mezcla de expertos con 422B parámetros totales y 24B activos por token; los expertos enrutados se almacenan en formato ternario y de nueve niveles en empaquetados exactos, lo que permite reducir el peso de 258,3 GB (original con expertos enrutados a 4 bits) a 105,2 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Como innovación técnica destacable, la cuantización ternaria empaquetada de TernaryNet mantiene el 87,3 % de los pesos en {-1, 0, +1} con decodificación exacta en el fork de llama.cpp, y el modelo base incluye además un codificador de visión y una capa de draft (decodificación especulativa) que no están presentes en este archivo GGUF. Las evaluaciones se realizaron con el modo de razonamiento activado (esfuerzo alto por defecto del chat template), temperatura 1,0 y resto de samplers desactivados.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos con modo de pensamiento activado (etiquetas think en el chat template).
- Razonamiento matemático avanzado: 98,8 % en AIME 2025 y 94,7 % en HMMT February 2026 con 16 muestras por pregunta.
- Razonamiento científico: 90,5 % en GPQA Diamond.
- Generación de código: 87,1 % en LiveCodeBench v6.
- Seguimiento de instrucciones: 93,3 % en IFEval (prompt-level strict).
- Conocimiento general: 88,1 % en un subconjunto de 1.203 preguntas de MMLU-Pro.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no documentado explícitamente en la model card.
- Capacidades de visión: el modelo original incluye un codificador de visión, pero no está incluido en este archivo GGUF.

## Casos de uso

- Razonamiento matemático y científico en producción: el modelo resuelve problemas de competición (AIME, HMMT) y de nivel doctoral (GPQA Diamond) con precisión cercana al original, por lo que es adecuado para asistentes de investigación, tutores de matemáticas o pipelines de verificación de soluciones.
- Generación y revisión de código: con 87,1 % en LiveCodeBench v6, puede integrarse en pipelines de CI/CD para generar parches, escribir tests o revisar código en repositorios, siempre que se ejecute con el fork de llama.cpp.
- Atención al cliente automatizada: el contexto de hasta 131.072 tokens permite gestionar conversaciones multi-turno con historiales largos y documentación de referencia extensa.
- Agentes de razonamiento multi-paso: el modo de pensamiento (esfuerzo alto) y la capacidad de mantener respuestas de hasta 65.536–131.072 tokens lo hacen apto para tareas que requieren cadenas de razonamiento largas, como planificación o análisis de documentos.
- Despliegue en hardware limitado frente al original: al ocupar 105,2 GB frente a 258,3 GB, permite servir un modelo de 422B en dos GPUs RTX PRO 6000 en lugar de cuatro H100, reduciendo costes de infraestructura.
- Evaluación comparativa de cuantizaciones: sirve como referencia para investigar el impacto de la cuantización ternaria frente a IQ1_M en tareas de razonamiento, con una ventaja media de +13,8 puntos.
- Procesamiento de documentos largos: el contexto de 131.072 tokens permite analizar contratos, informes o bases de código extensas en una sola pasada.

## Benchmarks y rendimiento

Resultados de la model card (porcentaje de acierto, respuestas limitadas a 65.536 tokens; diferencias emparejadas por pregunta y muestra con errores estándar agrupados por pregunta entre paréntesis):

| Benchmark | Muestras | T-NemoChonk-Flash | IQ1_M | vs IQ1_M | Original | vs original |
|---|---|---|---|---|---|---|
| AIME 2025 | 16 | 98,8 | 84,4 | +14,4 (5,6) | 100,0 | 0,0 |
| HMMT February 2026 | 16 | 94,7 | 79,7 | +15,0 (4,6) | 97,0 | -3,0 (5,3) |
| GPQA Diamond | 4 | 90,5 | 58,8 | +31,7 (2,9) | 92,4 | -2,0 (1,7) |
| LiveCodeBench v6 | 4 | 87,1 | 78,6 | +8,6 (2,0) | 89,1 | -1,1 (1,6) |
| IFEval (prompt-level strict) | 1 | 93,3 | 91,1 | +2,2 (1,1) | 93,3 | 0,0 (1,0) |
| MMLU-Pro (subconjunto de 1.203) | 1 | 88,1 | 77,3 | +10,8 (1,1) | 89,6 | -1,5 (0,7) |
| **Media de los 6** | | **92,1** | **78,3** | **+13,8 (1,4)** | **93,6** | **-1,3 (1,0)** |

A 131.072 tokens los resultados están pendientes de completar; con los datos parciales, la media es 92,5 para esta versión y 78,3 para IQ1_M (ventaja de +14,2), y la diferencia emparejada frente al original es -1,2 (0,7). El porcentaje de respuestas cortadas a 65.536 tokens es de 0,0 % en AIME 2025, 2,1 % en HMMT, 0,6 % en GPQA, 3,7 % en LiveCodeBench, 0,0 % en IFEval y 0,0 % en MMLU-Pro, frente a 2,9 %, 7,6 %, 1,5 %, 9,3 %, 2,4 % y 0,4 % en IQ1_M.

Rendimiento de decodificación (llama-batched-bench, 512 tokens de prompt y 256 generados, 1 petición, 2 x RTX PRO 6000 Blackwell Server Edition): 68 tokens/s para esta versión frente a 65 tokens/s para IQ1_M; el original está pendiente. El original se ejecutó en vLLM sobre 4 x H100.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 105,17 GB, por lo que se necesitan al menos ~106 GB de VRAM sumando ambas GPUs, más overhead de KV cache en F16 y activaciones.
- GPUs recomendadas: 2 x NVIDIA RTX PRO 6000 Blackwell Server Edition (configuración usada en los benchmarks, con capas repartidas entre ambas tarjetas y flash attention en modo auto).
- El modelo original (258,3 GB) requiere 4 x NVIDIA H100; esta versión reduce el requisito a dos GPUs.
- No cabe en GPUs de consumo individuales (RTX 4090, 24 GB) ni en configuraciones de una sola tarjeta de gama alta; sería necesario un sistema multi-GPU con al menos ~106 GB agregados.
- Opciones de despliegue: llama-server del fork TernaryNet/llama.cpp (release `t-nemochonk-v1.0-ce0c72e` o el commit `6c80e60c2`); el fork también lee archivos de llama.cpp upstream. No es compatible con vLLM ni con llama.cpp upstream para los pesos ternarios.
- Latencia y throughput: 68 tokens/s en decodificación con 1 petición en la configuración de 2 x RTX PRO 6000; el resto de mediciones (4, 16 y 32 peticiones simultáneas) no están detalladas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 6 benchmarks | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| T-NemoChonk-Flash-422B (esta ficha) | 422B totales / 24B activos | Hasta 131.072 | 92,1 | 105,17 GB (1,99 bits/peso) | mistral-5-ecosystem-open-weight-license | GGUF en HF, requiere fork de llama.cpp |
| IQ1_M (Xylolabs) | 422B totales / 24B activos | Hasta 131.072 | 78,3 | 104,62 GB | misma licencia del modelo base | GGUF en HF, llama.cpp |
| Original (Mistral) | 422B totales / 24B activos | Hasta 131.072 | 93,6 | 258,3 GB (expertos a 4 bits) | mistral-5-ecosystem-open-weight-license | Pesos de Mistral, vLLM |

La comparativa muestra que esta versión iguala prácticamente al original en precisión (-1,3 puntos de media) con menos de la mitad del tamaño, y supera en +13,8 puntos a IQ1_M con un tamaño casi idéntico. El original conserva además el codificador de visión y la capa de draft, ausentes en este GGUF.

## Limitaciones y advertencias

- La cuantización ternaria introduce una pérdida media de 1,3 puntos frente al original, con una diferencia estadísticamente significativa en MMLU-Pro (-1,5 puntos, 0,7 de error estándar).
- Los resultados a 131.072 tokens están pendientes de completarse; las cifras actuales corresponden a un límite de 65.536 tokens y las respuestas cortadas se contabilizan como incorrectas.
- Requiere un fork específico de llama.cpp (TernaryNet/llama.cpp); no funciona con llama.cpp upstream ni con vLLM para los pesos ternarios, lo que limita la portabilidad del despliegue.
- No incluye el codificador de visión ni la capa de draft del original, por lo que no soporta entrada de imágenes ni decodificación especulativa.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y el repositorio se creó y actualizó el mismo día (23 de diciembre de 2026), por lo que no hay validación comunitaria independiente.
- El tamaño del repo es de 105,2 GB, lo que exige infraestructura multi-GPU y descargas muy pesadas.

## Enlaces

- Hugging Face: https://huggingface.co/TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio del modelo
- Fork de llama.cpp: TernaryNet/llama.cpp (release `t-nemochonk-v1.0-ce0c72e`, commit `6c80e60c2`)
- Cuantización comparada IQ1_M: Xylolabs (referenciada en la model card, sin enlace directo disponible)
