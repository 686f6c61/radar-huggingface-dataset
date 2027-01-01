# TeamUNLa/Qwen4-35B-A3B-Preview-AntiOverthink-exl3-3.13bpw-hb5-ng8

## Resumen

Qwen4-35B-A3B-Preview-AntiOverthink-exl3-3.13bpw-hb5-ng8 es una cuantización en formato ExLlamaV3 (EXL3) del ajuste Qwen4-35B-A3B-AntiOverthink-Preview-BF16, publicada por TeamUNLa (Comunidad de Sistemas de la UNLa). El ajuste de origen reduce la tendencia del modelo base a extender innecesariamente sus bloques de razonamiento (etiquetas think), de modo que el modelo entrega respuestas iguales o mejores en menos tiempo de cómputo.

Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35B parámetros totales, unos 3B activos por token, más una caché de embeddings n-gram de 20B parámetros y 2B de cabezas MTP. La cuantización emplea 3.13 bits por peso (esquema hb5-ng8) con asignación no uniforme de bits por tensor, orientada a maximizar la velocidad de inferencia sin degradar la capacidad de razonamiento.

Es relevante porque demuestra que un MoE de este tamaño puede ejecutarse en equipos de consumo con recursos mixtos de VRAM y RAM, siempre que la caché de embeddings n-gram resida en un SSD. La versión publicada es una versión previa (preview); el autor anuncia una v1.0 con mejoras en el ajuste, la plantilla de chat y las cabezas MTP, además de un modelo borrador DFlash.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), con caché de embeddings n-gram y cabezas MTP |
| Parámetros totales | 35B (más 20B de embeddings n-gram y 2B de MTP; recuento sin verificar según la plataforma) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 a 3.13 bpw (hb5-ng8) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token. Adicionalmente incorpora una caché de embeddings n-gram de 20B parámetros, que puede leerse desde disco en tiempo de ejecución, y 2B parámetros en cabezas MTP (multi-token prediction). Esta combinación reduce el coste por token generado y permite decodificación más rápida cuando se acompaña de una unidad de almacenamiento con baja latencia.

El proceso de cuantización utiliza ExLlamaV3 con una asignación no uniforme de bits por tensor a 3.13 bpw (esquema hb5-ng8), diseñada para preservar la capacidad de razonamiento en un tamaño reducido. El ajuste AntiOverthink se aplicó sobre una variante previa adaptada para opencode; el autor no documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en español e inglés.
- Razonamiento con bloques de pensamiento reducidos respecto al modelo base (etiquetas think), orientado a disminuir el tiempo de cómputo desperdiciado.
- Uso como agente en editores e IDE mediante API compatible con OpenAI a través de TabbyAPI.
- Inferencia local en equipos con VRAM y RAM combinadas, gracias a la carga repartida de capas y expertos.
- Aprovechamiento de la caché de embeddings n-gram leída desde SSD para ampliar capacidad sin ocupar VRAM.
- Soporte de decodificación acelerada mediante cabezas MTP (multi-token prediction), según la arquitectura del modelo base.

## Casos de uso

- Asistente de código local en el IDE: el modelo puede levantarse con TabbyAPI como servidor compatible con la API de OpenAI y usarse como agente en VS Code; su tamaño activo (~3B por token) y la cuantización a 3.13 bpw permiten respuestas rápidas en hardware de consumo.
- Conversación multirrondo en español e inglés: al reducirse el exceso de razonamiento, el modelo evita bloques de pensamiento extensos y mantiene tiempos de respuesta más predecibles en sesiones interactivas.
- Despliegue en equipos con VRAM limitada: con 8 GB de VRAM mínimos y unos 24 GB de memoria total (VRAM + RAM), puede ejecutarse en PC hogareñas repartiendo capas y expertos, adecuado para prototipado y pruebas locales.
- Procesamiento por lotes en background: la decodificación acelerada por MTP y la lectura desde SSD facilitan tareas de generación masiva de texto en una estación de trabajo con SSD adicional para la caché n-gram.
- Entornos de investigación con requisitos de coste cero: servir el modelo con hardware subvencionado o de laboratorio sin GPU de datacenter, aprovechando el formato EXL3 y la licencia Apache-2.0.
- Escenarios donde la latencia importa más que el techo de calidad: el ajuste AntiOverthink reduce el tiempo total de razonamiento, lo que lo hace adecuado para tareas agenticas iterativas que encadenan varias llamadas al modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima recomendada: 8 GB, repartiendo capas y expertos entre VRAM y RAM.
- Memoria total recomendada (VRAM + RAM): unos 24 GB.
- Tamaño de descarga: 33.1 GB (la plataforma informa de 37.2 GB de tamaño de repositorio).
- GPU: cualquier GeForce GTX 10 o posterior con VRAM suficiente para CUDA; para ROCm, serie RX 7000 o más nueva (las RX 6800 y superiores de la serie 6000 deberían funcionar, aunque no están probadas). Las GPU Intel no están soportadas.
- Disco: la caché de embeddings n-gram de 20B parámetros debe residir en un SSD, ya que los discos mecánicos no tienen una latencia suficiente para búsquedas aleatorias en tiempo real.
- Despliegue: TabbyAPI (APIs CUDA y ROCm) para servir como endpoint compatible con OpenAI; el formato es ExLlamaV3 (EXL3), por lo que vLLM, llama.cpp y Ollama no son compatibles de forma directa con este formato.
- Parámetros de muestreo recomendados (uso general): temperature=0.75, top_p=0.95, top_k=20, min_p=0.0, presence_penalty=0.6.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Preview-AntiOverthink-exl3-3.13bpw-hb5-ng8 | 35B totales / ~3B activos (+20B embeddings n-gram, 2B MTP) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (TeamUNLa) |
| Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | 35B totales / ~3B activos (+20B embeddings n-gram, 2B MTP) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (TeamUNLa) |
| Qwen4-35B-A3B-opencode-adapted-xhigh-preview (harness-hub) | 35B totales / ~3B activos | no disponible | sin benchmarks publicados | no disponible en la información | Hugging Face (harness-hub) |

## Limitaciones y advertencias

- Es una versión previa (preview): el autor anuncia una v1.0 con mejoras en el ajuste, la plantilla de chat y las cabezas MTP, por lo que la calidad puede variar respecto a la versión final.
- El formato EXL3 restringe las opciones de despliegue: solo funciona con ExLlamaV3/TabbyAPI, no con vLLM, llama.cpp u Ollama.
- La caché de embeddings n-gram de 20B parámetros exige un SSD; en disco mecánico el rendimiento se degrada gravemente.
- Las GPU Intel no están soportadas; en ROCm solo se recomienda la serie RX 7000 o más nueva.
- Riesgo de alucinación: no se han publicado evaluaciones de benchmarks ni métricas de calidad en la información disponible, por lo que el comportamiento en dominios sensibles es desconocido.
- Sesgos conocidos: no disponible en la información proporcionada.
- Longitud de contexto no especificada: conviene verificar la ventana máxima antes de usarlo en tareas que requieran contexto largo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar también las condiciones del modelo base de origen (Qwen4) y del ajuste intermedio (opencode-adapted-xhigh-preview), cuyas condiciones no se detallan aquí.
- El recuento de parámetros de la plataforma está sin verificar; los 35B totales y ~3B activos proceden de la model card del autor.

## Enlaces

- [Hugging Face: TeamUNLa/Qwen4-35B-A3B-Preview-AntiOverthink-exl3-3.13bpw-hb5-ng8](https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-Preview-AntiOverthink-exl3-3.13bpw-hb5-ng8)
- [Modelo base: TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16](https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16)
- [Índice de modelos LLMs-UNLa](https://huggingface.co/TeamUNLa/LLMs-UNLa)
- [ExLlamaV3 (GitHub)](https://github.com/turboderp-org/exllamav3)
- [TabbyAPI (GitHub)](https://github.com/theroyallab/tabbyAPI)
- [Qwen4-35B-A3B-opencode-adapted-xhigh-preview (harness-hub)](https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview)
