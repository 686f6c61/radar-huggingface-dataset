# RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon

## Resumen

HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon es una cuantización GGUF de Qwen4-35B-A3B Chiseled (base: WarCollarIndustries/Qwen4-35B-A3B-Chiseled) optimizada por RagingGirlAI para mini PC con Snapdragon X de 32 GB de memoria (Hexagon NPU, CPU Oryon y GPU Adreno), y también utilizable en llama.cpp en otras máquinas. El modelo base es un Qwen4 de arquitectura Mixture-of-Experts con aproximadamente 35B parámetros y 3B activos, retuneado por WarCollarIndustries para usar menos tokens y sin censura ("abliterated"). La cuantización reduce el tamaño de 60,9 GB (Q8_0 original) a 33,7 GB con una pérdida de calidad medida del −0,23 %.

La versión publicada es el build RSI-80, resultado de un proceso de mejora recursiva automatizada (un agente construye, mide velocidad y calidad, aprende y construye la siguiente; 80 builds hasta el 26 de diciembre de 2026). Solo cambia la compresión: los pesos del modelo base se mantienen. Con el motor HexaDragon-32GB mide 620 tok/s de prefill y 53 tok/s de generación, y resuelve 52 de 80 tareas de código a la primera frente a 46 del 8-bit original. Es relevante ahora como ejemplo de cuantización guiada por búsqueda automática para ejecución on-device en ARM64 con NPU y para despliegue en entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe), con MTP y decodificación especulativa según etiquetas; detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | A3B (aproximadamente 3B, según nomenclatura del base); cifra exacta no disponible |
| Longitud de contexto | No disponible (se midió con prompts de hasta 16.384 tokens) |
| Tipos de cuantizacion | Q4_K y Q8_0 (según model card); tabla n-grama comprimida y tabla imatrix como técnicas de compresión |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); motor propietario HexaDragon incluido por SO en la carpeta /engine-(OS) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B Chiseled es un Mixture-of-Experts de la familia Qwen4, retuneado por WarCollarIndustries para reducir el número de tokens necesarios y liberado sin censura ("abliterated"). La cuantización de RagingGirlAI emplea Q4_K/Q8_0 con tabla imatrix y una tabla de n-gramas de 11,5 GB (de los 33,7 GB totales) que debe residir en SSD, no en RAM, para evitar que la memoria pase de 23 GiB a 34 GiB en llama.cpp.

El proceso de compresión es un bucle de mejora recursiva (RSI): un agente genera cada build, mide velocidad y calidad en el dispositivo y usa el resultado para el siguiente. Se han producido 80 builds; solo se publican los pesos del RSI-80, y el resto son recetas documentadas. No consta en la información disponible detalle sobre datos de entrenamiento (tokens, composición, RLHF/DPO) ni sobre innovaciones de atención.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y chino.
- Razonamiento y resolución de tareas de código (52/80 en su set de evaluación).
- Pipeline de imagen-texto a texto (etiqueta image-text-to-text), aunque el alcance exacto de visión no está detallado.
- Mixture-of-Experts con unos 3B parámetros activos, pensado para latencia baja on-device.
- Soporte de decodificación especulativa y MTP (etiquetas).
- Diseño para ejecución en ARM64 Linux/Windows con NPU Hexagon y GPU Adreno.
- Capacidad de ejecución con llama.cpp en hardware no Snapdragon.
- No se detalla soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de código en mini PC Snapdragon X: con 52/80 tareas resueltas a la primera y 53 tok/s de generación, resulta viable para autocompletado y refactorización local sin GPU dedicada.
- Agente de programación integrado en herramientas como OpenCode o Claude Code: la model card plantea que un agente instale y verifique el modelo, y luego se conecte para tareas de codificación.
- Despliegue on-device con privacidad: al ejecutarse localmente con llama.cpp o el motor HexaDragon, evita enviar datos a la nube, útil para equipos con datos sensibles.
- Prototipado rápido en memoria limitada: con 33,7 GB y 23,6 GiB en RAM (RSI-80), cabe en mini PC de 32 GB donde un Q8_0 de 60,9 GB no entraría.
- Evaluación de técnicas de cuantización: el conjunto de builds RSI con métricas de pérdida, tok/s y RAM sirve para investigar compresión guiada por búsqueda.
- Aplicaciones multilingües inglés-chino: generación y resumen en ambos idiomas con contexto medido de hasta 16.384 tokens.
- Investigación en modelos abliterated: casos donde se necesita un modelo sin rechazos para análisis de seguridad o red-teaming.

## Benchmarks y rendimiento

| Modelo | Perdida de calidad (%) | Codigo (de 80) | Prefill (tok/s) | Generacion (tok/s) | RAM (GiB) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 8-bit original | 0 | 46 | – | – | – |
| RSI-80 (publicado) | −0.23 | 52 | 620 | 53 | 23.6 |
| RSI-74 | −0.24 | 49 | 606 | 56 | 24.5 |
| RSI-73 | −0.10 | 50 | 605 | 57 | 24.5 |
| RSI-63 | −0.05 | 46 | 616 | 58 | 24.6 |

Los datos proceden de la model card y se midieron únicamente en el hardware Snapdragon del autor; el propio autor advierte que diferencias por debajo de 0,5 % de calidad, 8 tareas de código, 5 % de velocidad o 1 GB de RAM pueden ser azar. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el RSI-80 ocupa 23,6 GiB en RAM con llama.cpp; el repositorio completo pesa 130,1 GB por incluir todos los artefactos.
- Objetivo principal: Snapdragon X con 32 GB de memoria (Hexagon NPU, CPU Oryon, GPU Adreno); versiones de 8 GB y 16 GB publicadas por separado (HexaDragon-16GB).
- GPU recomendadas: no se especifican GPU NVIDIA/AMD; el autor indica que puede funcionar bien en chips rápidos con Q4_K y Q8_0 aunque solo se midió en Snapdragon.
- Consumer GPU: no disponible; no se aportan pruebas en RTX 4090 u otras.
- Despliegue: llama.cpp (probado), motor HexaDragon incluido en la carpeta /engine-(OS) (no recomendado para producción) y ToRc como motor de uso general (recomendado).
- Latencia/throughput: 620 tok/s de prefill, 53 tok/s de generación; prompt de 16.384 tokens leído en 26 s en el hardware medido.
- Almacenamiento: SSD obligatorio para la tabla de n-gramas de 11,5 GB; cargarla en RAM eleva el consumo de 23 a 34 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaDragon-32GB (RSI-80) | 55,5B totales / ~3B activos | no disponible (medido a 16.384) | 620 tok/s prefill, 53 tok/s gen; 52/80 código | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B Chiseled GGUF (8-bit) | 55,5B totales | no disponible | 46/80 código; tamaño 60,9 GB | no disponible (base) | Hugging Face |
| HexaDragon-16GB | no disponible (variante) | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo base está "abliterated" (sin censura), lo que puede producir contenido inapropiado en producción.
- Riesgo de alucinación no cuantificado; no se publican benchmarks estándar de fiabilidad.
- Solo se mide en hardware Snapdragon; el rendimiento en otras plataformas no está verificado.
- La tabla de n-gramas de 11,5 GB debe residir en SSD; cargarla en RAM supera los 32 GB.
- Motor HexaDragon marcado por el autor como no recomendado para producción; se sugiere ToRc.
- Idiomas limitados a inglés y chino; no consta castellano.
- Diferencias pequeñas de calidad, código, velocidad o RAM pueden ser ruido estadístico según el autor.
- Licencia Apache-2.0 en el cuantizado, pero la del modelo base no consta en la información disponible.
- La model card sugiere a los agentes de código instalar y ejecutar el modelo, lo que exige verificación de seguridad de las descargas.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Base GGUF 8-bit: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- Variante 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Perfil del autor: https://huggingface.co/RagingGirlAI
- Motor ToRc: https://github.com/Rendeverance/ToRc
- Usuario de Reddit citado: https://www.reddit.com/user/strawgodargument/
