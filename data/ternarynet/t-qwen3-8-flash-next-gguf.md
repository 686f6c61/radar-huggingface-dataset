# TernaryNet/T-Qwen3.8-Flash-Next-GGUF

## Resumen

T-Qwen3.8-Flash-Next-GGUF es una cuantización ternaria y de cinco niveles del modelo Qwen3.8-Flash-Next de Qwen, publicada por TernaryNet en formato GGUF para su uso en llama.cpp. El modelo comprime los pesos del original (aproximadamente 252 GB en BF16, 125.743.752.064 parámetros según los metadatos del Hub) hasta 37,81 GB de pesos principales, lo que equivale a 2,41 bits por parámetro, manteniendo el 98,9 % de la puntuación media del modelo original en seis benchmarks de razonamiento, código y conocimiento.

Es relevante porque permite ejecutar un modelo MoE de gran tamaño con una ventana de contexto completa de 262.144 tokens en una única GPU de 48 GB, algo imposible con el modelo en BF16. La tabla de n-gramas de 28,8 GB puede residir en RAM del sistema, y los expertos enrutados se almacenan en formatos empaquetados exactos de tres o cinco niveles que requiere el fork de llama.cpp de TernaryNet. Además, conserva el codificador de visión original en BF16 y una capa de predicción multi-token que actúa como modelo borrador, acelerando la decodificación de una sola petición.

La ficha se basa en la model card del autor y en los metadatos del Hub; los idiomas soportados figuran como no disponibles en esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) heredada de Qwen3.8-Flash-Next, con pesos enrutados ternarios y de cinco niveles; codificador de visión incluido |
| Parametros totales | 125.743.752.064 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria y de cinco niveles (exactamente empaquetada), equivalente a 2,41 bits por parámetro; pesos principales de 37,81 GB |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (licencia "other") |
| Formato de pesos | GGUF (llama.cpp); archivo de visión mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos (MoE). Esta cuantización no reentrena el modelo: convierte los pesos del original a formatos ternarios y de cinco niveles empaquetados con exactitud para los expertos enrutados, y mantiene los restantes en el formato del fork de TernaryNet. El repositorio conserva la capa de predicción multi-token del original como modelo borrador para la decodificación especulativa, y el codificador de visión y el proyector se convierten sin cuantizar (pesos BF16, normas F32), con tensores idénticos byte a byte al archivo de visión del GGUF de Unsloth.

No hay disponibles datos sobre tokens de entrenamiento, composición del dataset, RLHF ni DPO, ya que se trata de una cuantización y no de un modelo entrenado desde cero. La innovación técnica destacable es el formato de pesos que logra 2,41 bits por parámetro manteniendo el 98,9 % de la puntuación del modelo en BF16, junto con la separación de la tabla de n-gramas de 28,8 GB que puede cargarse en RAM del sistema para reducir la VRAM requerida.

## Capacidades

- Generación de texto, razonamiento y matemáticas: puntuar 100,00 en AIME 2025 y 96,97 en HMMT febrero 2026 con la ventana de contexto completa.
- Generación de código y conocimiento: 87,14 en LiveCodeBench v6, 90,91 en GPQA Diamond y 88,45 en MMLU-Pro (subconjunto de 1.203 preguntas).
- Cumplimiento de instrucciones: 93,07 en IFEval (modo estricto a nivel de prompt).
- Modo de razonamiento con etiquetas think activado durante los benchmarks.
- Procesamiento de imágenes: 84,0 en RealWorldQA; el servidor lee imágenes PNG y JPEG (hay que convertir antes WebP).
- Decodificación especulativa mediante la capa de predicción multi-token del original como modelo borrador, con 212 tokens/s en una sola petición frente a 157 sin borrador.
- Contexto de 262.144 tokens utilizable en las respuestas.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite incluir historiales largos y documentación de producto sin truncar.
- Generación de código en producción: el rendimiento de 87,14 en LiveCodeBench v6 y 96,97 en HMMT lo hace apto para tareas de programación y resolución de problemas matemáticos en pipelines de asistencia al desarrollo.
- Despliegue en una única GPU de 48 GB: sustituir el modelo en BF16 (unos 252 GB) en laboratorios o departamentos con una RTX PRO 6000 o similar, manteniendo el 98,9 % de la calidad.
- Análisis de imágenes y documentos: responder preguntas sobre capturas, diagramas o documentos escaneados con el codificador de visión en BF16 (84,0 en RealWorldQA).
- Inferencia de alto rendimiento con varias peticiones simultáneas: 740,5 tokens/s con 16 peticiones concurrentes en RTX PRO 6000, adecuado para servicios con múltiples usuarios.
- Evaluación e investigación de cuantizaciones: servir como referencia de comparación frente a cuantizaciones de 1 bit como UD-IQ1_S con mayor puntuación (+1,14 puntos de media).
- Razonamiento de contexto largo: tareas que requieran analizar documentos o repositorios completos cerca del límite de 262.144 tokens; con un presupuesto de salida de 65.536 tokens la media baja a 86,97, y a 77,19 con 32.768.

## Benchmarks y rendimiento

Resultados de la model card, con el mismo harness (llama-server del fork de llama.cpp de TernaryNet, temperatura 1,0, top-p 0,95, top-k 20, min-p 0,05, thinking activado) y el mismo archivo de tabla de n-gramas de 4 bits. "Original" es el GGUF Q8_0 de Unsloth del mismo modelo.

| Benchmark | Muestras | T-Qwen3.8 | UD-IQ1_S | vs UD-IQ1_S | Original | vs original |
|---|---|---|---|---|---|---|
| HMMT febrero 2026 | 8 | 96,97 | 96,21 | +0,76 | 98,48 | −1,52 |
| AIME 2025 | 8 | 100,00 | 99,17 | +0,83 | 99,58 | +0,42 |
| LiveCodeBench v6 | 2 | 87,14 | 82,86 | +4,29 | 89,71 | −2,57 |
| GPQA Diamond | 4 | 90,91 | 90,15 | +0,76 | 92,30 | −1,39 |
| MMLU-Pro (1.203 preguntas) | 2 | 88,45 | 88,15 | +0,29 | 89,11 | −0,67 |
| IFEval (estricto por prompt) | 2 | 93,07 | 93,16 | −0,09 | 93,44 | −0,37 |
| Media de los 6 | | 92,76 | 91,62 | +1,14 | 93,77 | −1,02 |

| Límite de salida | T-Qwen3.8 | UD-IQ1_S | vs UD-IQ1_S | Original | vs original |
|---|---|---|---|---|---|
| 262.144 tokens | 92,76 | 91,62 | +1,14 | 93,77 | −1,02 |
| 65.536 tokens | 86,97 | 86,33 | +0,64 | 88,95 | −1,99 |
| 32.768 tokens | 77,19 | 77,47 | −0,28 | 78,14 | −0,94 |

Visión:

| Benchmark | Muestras | T-Qwen3.8 | Original | vs original |
|---|---|---|---|---|
| RealWorldQA | 2 | 84,0 | 85,9 | −1,9 |

Velocidad en una NVIDIA RTX PRO 6000 (`llama-batched-bench`, 256 tokens generados por petición, mejor de dos ejecuciones):

| Escenario | T-Qwen3.8 | UD-IQ1_S |
|---|---|---|
| Decode, 1 petición (prompt de 512 tokens) | 156,8 tokens/s | 146,8 tokens/s |
| Decode, 4 peticiones simultáneas | 404,5 tokens/s | 356,2 tokens/s |
| Decode, 16 peticiones simultáneas | 740,5 tokens/s | 665,3 tokens/s |
| Decode, 1 petición tras prompt de 131.072 tokens | 125,1 tokens/s | no disponible |
| Decode, 1 petición con modelo borrador | 212 tokens/s | no disponible |

## Requisitos de hardware

- VRAM para contexto completo: 44,8 GB en el escenario medido (28,8 GB de tabla de n-gramas en RAM del sistema); pesos principales de 37,81 GB.
- GPU recomendada: NVIDIA RTX PRO 6000 (48 GB) validada por el autor con contexto completo de 262.144 tokens.
- GPU de consumo (RTX 4090 de 24 GB): no cabe en el escenario de contexto completo; no hay datos de configuraciones con GPU consumer en la información.
- Despliegue: llama-server del fork de llama.cpp de TernaryNet en la release `t-qwen3.8-v2-4fa92f1`; soporta peticiones por lotes (hasta 16 concurrentes en las pruebas). Otros motores como vLLM, Ollama o TGI no están documentados para este formato.
- Latencia y throughput: 156,8 tokens/s con una petición, 404,5 con 4, 740,5 con 16, y 125,1 tokens/s con una petición tras prompt de 131.072 tokens; 212 tokens/s con modelo borrador. No hay datos de latencia.

## Comparativa con modelos similares

| Modelo | Tamaño de pesos | Precisión media (6 benchmarks) | VS original | Decode, 1 petición | Decode, 16 peticiones | Licencia |
|---|---|---|---|---|---|---|
| T-Qwen3.8-Flash-Next | 37,81 GB (2,41 bpp) | 92,76 | 98,9 % | 157 tokens/s | 741 tokens/s | qwen-community-1.0 |
| Unsloth UD-IQ1_S | 37,57 GB | 91,62 | 97,7 % | 147 tokens/s | 665 tokens/s | misma familia Qwen |
| Original (Q8_0 GGUF) | ~252 GB (BF16) | 93,77 | 100 % | no disponible | no disponible | qwen-community-1.0 |

El original en BF16 supone un tamaño de pesos de unos 252 GB que no cabe en una única GPU de 48 GB; el T-Qwen3.8 mantiene el 98,9 % de la puntuación con una reducción de tamaño de aproximadamente 6,7 veces, y supera en 1,14 puntos de media a UD-IQ1_S con un tamaño casi idéntico.

## Limitaciones y advertencias

- Requiere el fork de llama.cpp de TernaryNet; los formatos ternarios y de cinco niveles empaquetados no funcionan en build estándar de llama.cpp según la model card.
- La decodificación especulativa depende de la tabla de n-gramas de 28,8 GB; el autor la coloca en RAM del sistema, por lo que la máquina necesita memoria de sistema adicional.
- Riesgo de alucinación: no hay datos específicos sobre tasas de alucinación; el modelo hereda los riesgos del original y la cuantización reduce la precisión un 1,02 % de media frente al original.
- Visión limitada a PNG y JPEG; las imágenes WebP deben convertirse antes.
- La ventana de 262.144 tokens es utilizable, pero con presupuestos de salida más bajos la precisión cae (77,19 con 32.768 tokens).
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles en los metadatos.
- Licencia qwen-community-1.0: es necesario revisar el texto completo en el enlace de licencia del repositorio base para uso comercial, ya que la model card no detalla condiciones.
- Dos respuestas de este archivo y una de UD-IQ1_S no terminaron en 262.144 tokens y contaron como incorrectas; la cola de la distribución de salida puede ser larga.
- En el benchmark de 32.768 tokens, este archivo queda ligeramente por debajo de UD-IQ1_S (−0,28).

## Enlaces

- Repositorio GGUF: https://huggingface.co/TernaryNet/T-Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Fork de llama.cpp de TernaryNet: release `t-qwen3.8-v2-4fa92f1` (sin URL directa en la información proporcionada)
