# thatacube/Qwen3.8-27B-MoE-GGUF

## Resumen

Qwen3.8-27B-MoE es una conversión del modelo denso Qwen3.8-27B (equipo Qwen) en una arquitectura de mezcla de expertos (MoE) realizada por el usuario thatacube. El modelo resultante mantiene 27.331.680.256 parámetros totales, pero activa únicamente 19 expertos más un experto compartido por capa, lo que reduce el coste computacional por token y acelera la generación en hardware limitado. Esta ficha documenta específicamente la versión cuantizada en GGUF para llama.cpp, publicada bajo licencia Apache-2.0.

La relevancia de esta variante radica en su perfil de rendimiento: según la model card, genera aproximadamente 1,5 veces más rápido que el modelo denso original en una GPU de 8 GB con parte de los pesos en RAM del sistema, y alrededor de 1,2 veces más rápido con el modelo completo en dos Tesla T4. El coste en calidad es medible pero moderado en tareas de inglés y código (MMLU −4,9 puntos, ARC −0,8, HellaSwag −3,6), mientras que las lenguas de bajos recursos sufren pérdidas mucho mayores (suajili −16, amárico −19).

El repositorio GGUF incluye cinco archivos de cuantización (Q8_0, Q4_K_M, IQ4_XS, IQ3_XXS-mac16 y una imatrix), con Q4_K_M como opción recomendada para GPUs de 8–12 GB con 32 GB de RAM. El modelo conserva la cabeza MTP (multi-token prediction) del original, lo que permite decodificación especulativa en llama.cpp, aunque su utilidad depende de si los expertos residen en GPU o en RAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 32 expertos por capa, 19 activos más un experto compartido; incluye cabeza MTP |
| Parámetros totales | 27.331.680.256 |
| Parámetros activos | 19 expertos activos + 1 compartido por capa (número exacto de parámetros activos no disponible) |
| Longitud de contexto | Hasta 256k tokens probados con KV cache q8_0 (el contexto nativo del modelo base no se especifica en la información disponible) |
| Tipos de cuantización | Q8_0, Q4_K_M, IQ4_XS, IQ3_XXS-mac16; imatrix incluida |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en`, `multilingual`); evaluación en 15 idiomas vía Belebele |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso del equipo Qwen, y lo transforma en una arquitectura MoE con 32 expertos por capa, de los cuales 19 están activos en cada paso más un experto compartido. Esta configuración mantiene el número total de parámetros (27,3 mil millones) pero reduce el cómputo activo por token, lo que explica la aceleración observada en inferencia. El modelo conserva la cabeza MTP del original, que permite decodificación especulativa con `--spec-type draft-mtp` en llama.cpp.

No se detallan en la información disponible los datos exactos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni el procedimiento completo de conversión a MoE; la model card remite a la ficha del modelo base para esos detalles. La cuantización se realizó con llama.cpp b12110 mediante `convert_hf_to_gguf.py` a Q8_0 y posterior `llama-quantize` con una importance matrix de 147.000 tokens (inglés, código, matemáticas, chat y otros idiomas). La pérdida de cuantización medida frente al Q8_0 del mismo modelo es de KL 0,031 y top-1 93,3% para Q4_K_M, y KL 0,033 / top-1 92,4% para IQ4_XS.

## Capacidades

- Generación de texto conversacional y razonamiento en inglés y varios idiomas.
- Modo thinking y modo no-thinking, con parámetros de muestreo recomendados distintos para cada uno.
- Generación de código y matemáticas (GSM8K 83,6%, superior al denso original en +3,7 puntos).
- Tool calling / function calling: 95,8% de llamadas válidas (+2,0 frente al denso).
- Recuperación en contexto largo: needle in a haystack al 100% hasta 32k tokens.
- Decodificación especulativa mediante la cabeza MTP integrada (solo rentable con el modelo completo en GPU).
- Capacidades multilingües evaluadas en 15 idiomas (Belebele 84,5%, −4,8 frente al denso).
- No se mencionan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo de 8 GB: con Q4_K_M (16,85 GB) y todos los expertos en RAM del sistema, el modelo funciona a 5,4–6,1 tok/s en una RTX 5060 con 32 GB de RAM, lo que permite asistentes locales con contexto de 16k.
- Servicio de inferencia en 2× Tesla T4: con el modelo completo en GPU y Q4_K_M se alcanzan 16,3 tok/s a contexto corto y 3,46 tok/s a 128k, adecuado para APIs internas de generación de texto.
- Asistente de código en pipelines de CI/CD: el 95,8% de llamadas de herramienta válidas y su rendimiento en GSM8K lo hacen apto para agentes que invocan funciones de build o test.
- Análisis de documentos largos: la recuperación perfecta hasta 32k tokens y el soporte de hasta 256k con KV cache q8_0 permiten resumir o extraer información de contratos y expedientes extensos.
- Chat multilingüe para mercados europeos: cobertura de 15 idiomas con Belebele al 84,5%, suficiente para atención al cliente en lenguas mayoritarias, con cautela en lenguas de bajos recursos.
- Prototipado en Macs de 16 GB: la cuantización IQ3_XXS-mac16 (9,35 GB) permite ejecutar el modelo aunque con calidad claramente inferior (KL 0,217, top-1 80,3%).
- Evaluación comparativa de arquitecturas MoE: útil para investigadores que quieran medir el impacto de la esparsidad en calidad y velocidad sobre un mismo modelo base.

## Benchmarks y rendimiento

Calidad frente a Qwen3.8-27B denso (ambos en bf16), según la model card:

| Benchmark | MoE | Denso | Diferencia |
|---|---:|---:|---:|
| MMLU | 78,6% | 83,5% | −4,9 |
| ARC | 73,4% | 74,2% | −0,8 |
| HellaSwag | 78,7% | 82,3% | −3,6 |
| Belebele (15 idiomas) | 84,5% | 89,3% | −4,8 |
| GSM8K | 83,6% | 79,9% | +3,7 |
| Tool calls válidas | 95,8% | 93,8% | +2,0 |
| Needle in a haystack | 100% hasta 32k | no disponible | — |

Velocidad de generación (llama-bench tg128, llama.cpp b12110):

| Configuración | Denso Q4_K_M | MoE Q4_K_M | Aceleración |
|---|---:|---:|---:|
| RTX 5060 8 GB, contexto 0 | 3,72 tok/s | 5,47 tok/s | 1,47× |
| RTX 5060 8 GB, contexto 4.096 | 3,22 tok/s | 5,40 tok/s | 1,68× |
| RTX 5060 8 GB, mejor split manual | 4,06 tok/s | 6,08 tok/s | 1,50× |
| 2× T4, contexto 0 | 13,48 tok/s | 16,34 tok/s | 1,21× |
| 2× T4, contexto 128k (KV q8_0) | 3,27 tok/s | 3,46 tok/s | 1,06× |
| 2× T4, contexto 256k (KV q8_0) | 1,45 tok/s | 1,65 tok/s | 1,14× |

El procesamiento de prompt es prácticamente igual al del modelo denso (0,91–1,01×). La decodificación especulativa con MTP aporta 1,08× en 2× T4 (67% de borradores aceptados) pero ralentiza en RTX 5060 con expertos en RAM (35–40% aceptados, 5,0–5,4 tok/s frente a 5,7).

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere 29,1 GB; Q4_K_M, 16,85 GB; IQ4_XS, 15,35 GB; IQ3_XXS-mac16, 9,35 GB. Con expertos en RAM, el resto del modelo más KV cache de 16k q8_0 ocupa unos 7,3 GB en una GPU de 8 GB.
- GPUs recomendadas: RTX 4090 o A100/H100 de 80 GB para Q8_0 completo; 2× T4 (16 GB cada una) o GPUs de 24 GB para Q4_K_M completo; RTX 5060 de 8 GB con 32 GB de RAM para Q4_K_M con expertos en RAM.
- ¿Cabe en GPU de consumo? Sí: Q4_K_M en GPUs de 24 GB, IQ4_XS en 16 GB, y Q4_K_M en 8 GB si se descargan los expertos a RAM del sistema.
- Opciones de despliegue: llama.cpp (b12110 o superior), llama-server, LM Studio. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 5,68 tok/s en RTX 5060 8 GB con contexto 16k, KV q8_0 y MTP desactivado; 16,3 tok/s en 2× T4 a contexto corto; 3,46 tok/s a 128k y 1,65 tok/s a 256k.
- Ajuste recomendado en 8 GB: `-ngl 99 -ncmoe 65` (todos los expertos en RAM); `--fit on` automatiza el reparto.
- En LM Studio: GPU Offload al máximo, forzar todos los pesos MoE a CPU en tarjetas de 8 GB, Number of Experts = 19, MTP desactivado con expertos en RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (MMLU) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Qwen3.8-27B-MoE (esta ficha) | 27,3B totales, 19 expertos activos | hasta 256k probados | 78,6% | Apache-2.0 | GGUF |
| Qwen3.8-27B (denso, base) | 27,3B | no disponible | 83,5% | Apache-2.0 | safetensors, GGUF |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo denso del que deriva muestra la disyuntiva central: el MoE gana en velocidad (1,2–1,7×) y en GSM8K y tool calling, pero pierde 3,6–4,9 puntos en MMLU, HellaSwag y Belebele, y hasta 16–19 puntos en lenguas de bajos recursos. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad respecto al denso original: MMLU −4,9, HellaSwag −3,6, Belebele −4,8; el deterioro es especialmente severo en lenguas de bajos recursos (suajili −16, amárico −19).
- La cuantización IQ3_XXS-mac16 presenta una degradación notable (KL 0,217, top-1 80,3%) y solo debería usarse en Macs de 16 GB sin alternativa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad en la información disponible.
- La decodificación especulativa MTP ralentiza la generación cuando los expertos están en RAM del sistema; debe desactivarse en ese escenario.
- En GPUs de 8 GB, añadir capas de expertos a la GPU más allá del límite provoca desbordamiento de VRAM y reduce la velocidad a la mitad.
- El rendimiento en Apple Silicon es estimado a partir de los tamaños de archivo; el autor indica que no se probó en hardware Apple.
- Licencia Apache-2.0 permisiva para uso comercial, pero al ser una modificación de Qwen3.8-27B conviene revisar la atribución y los términos del modelo base.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/thatacube/Qwen3.8-27B-MoE-GGUF
- Modelo base MoE: https://huggingface.co/thatacube/Qwen3.8-27B-MoE
- Modelo denso original: https://huggingface.co/Qwen/Qwen3.8-27B
- Hilo de anuncio y reportes de velocidad: https://huggingface.co/thatacube/Qwen3.8-27B-MoE/discussions/1
