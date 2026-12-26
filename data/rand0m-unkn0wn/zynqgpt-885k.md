# Rand0m-Unkn0wn/ZynqGPT-885K

## Resumen
ZynqGPT-885K es un modelo de lenguaje experimental de generación de texto desarrollado por Rand0m-Unkn0wn. Se trata de un modelo híbrido poco convencional que combina un núcleo de cómputo ternario BitNet b1.58 de 884.736 parámetros con una tabla de memoria externa de tipo Engram de 240 MiB en INT8 (3.932.160 entradas de 64 valores), inspirada en el diseño de memoria de DeepSeek.

El modelo resuelve un problema concreto: separar el conocimiento factual del razonamiento lingüístico. El núcleo ternario aporta circuitos aritméticos y de lenguaje, mientras que la tabla Engram actúa como memoria de acceso O(1) que suministra hechos del mundo con un coste de lectura de 704 bytes por token. Un interruptor en inferencia (Engram ON/OFF) permite activar o desactivar esa memoria y observar cómo el modelo abandona hechos y cae en una abstención calibrada sin perder la aritmética.

Es relevante para investigación en eficiencia extrema: el núcleo activo ocupa unos 200 KB pese a que el repositorio completo contenga 252.558.991 parámetros en disco. El modelo se entrenó desde cero en unas 8,5 horas de GPU con una sola A100-40GB, y su ID (885K) apunta a 0 descargas y 1 like en el momento de la ficha, lo que indica un proyecto de nicho con validación comunitaria mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BitNet b1.58 ternaria con bloques en bucle (LoopLM): Prelude B0 -> Core B1-B3 (R=1..4) -> Coda B4, SubLN + ReLU^2, MQA con sharing YOCO/CLA y conv causal Canon |
| Parámetros totales | 252.557.991 en disco (252.557.974 según la model card; núcleo activo 884.736 ternarios + ~15K escalares cuantizados + ~66K proyecciones del gate Engram) |
| Parámetros activos | no disponible (no es MoE; el núcleo activo es de 884.736 parámetros) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | Ternaria 1.58 bits para el núcleo, INT8 para la tabla Engram, escalares cuantizados; pesos de la tabla almacenados nativamente como int8 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, ~255 MB) |

Datos adicionales: dimensiones internas d=128, FFN=448, 4 cabezas Q y 1 cabeza KV (MQA), vocabulario de 512 tokens mediante BPE propio (tokenizer_512.json). La tabla Engram tiene 3.932.160 entradas x 64 valores INT8 (240,0 MiB) y se lee mediante 11 cabezas hash multigranulares con 704 bytes/token (11 x 64 B).

## Arquitectura y entrenamiento
El tronco es un transformer BitNet b1.58 ternario con pesos en {-1, 0, +1}. En la documentación se reporta un 41,9 % de ceros y 1,581 bits por parámetro efectivos. Los bloques se organizan como un Prelude (B0), un núcleo en bucle (B1-B3) que se repite entre R=1 y R=4 veces con inyección de prelude tipo Huginn y puertas beta aprendidas, y una Coda (B4). El modelo aplica compartición de KV con esquema YOCO/CLA y una convolución causal en profundidad Canon, con radio r=0 para R=AUTO, con el fin de preservar la invarianza causal. El contexto máximo es de 384 tokens, corto para estándares actuales y consistente con el diseño de modelo pequeño.

El entrenamiento se realizó desde cero en tres fases, con un total aproximado de 8,5 horas de GPU en una única A100 de 40 GB: una fase Stage-0 de 2,0 mil millones de tokens en BF16 para esculpir la memoria, una fase Stage-1 de 4,5 mil millones de tokens de destilación ternaria y una SFT de 360 millones de tokens de alta relación señal-ruido. No se menciona RLHF ni DPO. La innovación principal es la memoria Engram de acceso O(1), que puede anularse en inferencia (e_t = 0) para eliminar hechos del mundo sin destruir las capacidades aritméticas del núcleo ternario.

## Capacidades
- Generación de texto en inglés con vocabulario reducido de 512 tokens.
- Aritmética de tres dígitos con trace de razonamiento interno (suma, resta, multiplicación de 3d x 1d y conversión km -> m).
- Recuperación de hechos del mundo desde la tabla Engram: capitales, puntos de ebullición, símbolos químicos, números atómicos y planetas.
- Abstención calibrada ante preguntas sin memoria verificado (por ejemplo, "atomic number of vibranium"), respondiendo que el dato no está en su memoria verificada.
- Interruptor Engram ON/OFF en inferencia para activar o desactivar los hechos almacenados.
- Modo de razonamiento con etiquetas think que genera trazas aritméticas intermedias.
- No se documenta tool calling, function calling, uso de agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso
- Experimentación en eficiencia de inferencia: permite medir el impacto real de una tabla de memoria externa frente a parámetros en el tronco, comparando Engram ON y OFF sobre el mismo prompt sin reentrenar.
- Investigación en cuantización ternaria: sirve como banco de pruebas para técnicas BitNet b1.58 con bloques en bucle y compartición KV, con pesos de 1,58 bits y un núcleo de 885K parámetros fácil de inspeccionar.
- Educación y demos sobre separación memoria/computo: el interruptor ON/OFF hace visible en una sola ejecución cómo el conocimiento factual vive en la tabla Engram y no en el tronco ternario.
- Prototipos de memoria hash de acceso O(1): la tabla de 3,9 millones de entradas INT8 con 11 cabezas hash sirve de referencia para diseñar memorias dispersas de bajo coste de lectura (704 B/token).
- Análisis de rendimiento aritmético de modelos diminutos: los 80 problemas de aritmética de tres dígitos permiten evaluar si un núcleo de 885K parámetros con trazas think mantiene circuitos aritméticos.
- Pruebas de abstención y calibración: los 5 casos trampa con entidades ficticias sirven para validar que un modelo pequeño puede negarse a responder en lugar de alucinar.
- Evaluación comparativa reproducible: el harness local con 6.386 ítems MC de 0-shot (SciQ, ARC-Easy, ARC-Challenge, PIQA) y descontaminación de 13-gramas permite replicar la comparativa frente a Pythia, TinyStories, GPT-2 y SmolLM2.

## Benchmarks y rendimiento
Los resultados provienen de un harness unificado local (`eval/comparison_p5v3_vs_baselines.json`): 6.386 ítems MC de 0-shot con 13-gramas descontaminados contra 220.716 n-gramas, 80 problemas aritméticos no vistos de 3 dígitos y 10 hechos básicos más 5 trampas ficticias. Los 10 hechos básicos fueron reforzados en el paquete de referencia de la SFT.

| Modelo | Núcleo activo | Bytes/tok | SciQ (1k) | ARC-E (2.4k) | ARC-C (1.2k) | PIQA (1.8k) | 80 problemas math | Hechos | Trampas ficticias |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZynqGPT-885K (ON) | 885K (1.58b) | 200,7 KB | 33,1 % (base 34,5 %) | 30,3 % | 21,3 % (base 22,4 %) | 55,1 % (base 56,1 %) | 73,8 % (75,0 % maj@5) | 10/10 | 5/5 |
| ZynqGPT-885K (OFF) | 885K (1.58b) | 200,0 KB | 25,9 % | 27,7 % | 20,1 % | 52,7 % | 36,2 % (mul 65 %) | 0/10 (8/10 abstain) | 5/5 |
| TinyStories-1M (FP16) | 3,75M | 7,5 MB | 28,5 % | 27,9 % | 21,4 % | 51,4 % | 0,0 % | 0/10 | 0/5 |
| Pythia-14M (FP16, 300B) | 14,1M | 28,1 MB | 35,6 % | 28,8 % | 21,6 % | 57,7 % | 0,0 % | 0/10 | 0/5 |
| Pythia-31M (FP16, 300B) | 30,5M | 61,0 MB | 40,4 % | 31,4 % | 20,7 % | 57,6 % | 0,0 % | 0/10 | 0/5 |
| GPT-2 Small (FP16) | 124,4M | 248,9 MB | 46,5 % | 38,3 % | 22,8 % | 61,5 % | 0,0 % | 0/10 | 0/5 |
| SmolLM2-135M-Instruct (2T) | 134,5M | 269,0 MB | 61,4 % | 50,7 % | 28,5 % | 67,5 % | 12,5 % | 8/10 | 0/5 |

Son benchmarks autoinformados por el autor, no verificados de forma independiente. El modelo supera a los baselines en aritmética y en hechos con Engram activada, pero queda por debajo de SmolLM2-135M-Instruct en las cuatro tareas MC.

## Requisitos de hardware
- VRAM estimada para inferencia: el núcleo activo es de ~200 KB y la tabla Engram de 240 MiB; en FP16 el total en memoria se sitúa alrededor de 0,5-1 GB, por lo que cabe en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no específicas; se entrenó en una sola A100-40GB en 8,5 horas. Para inferencia no se requieren GPU de datacenter.
- Cabe en GPU consumer con holgura (RTX 3060, RTX 4090, GPUs integradas) y en CPU con Python y PyTorch; el cuello de botella es la latencia, no la memoria.
- Opciones de despliegue: la model card documenta PyTorch con screenpdown (script `python demo.py --interactive` o `load_zynqgpt`/`ask_zynqgpt`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se reportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros activos | Contexto | SciQ | ARC-E | PIQA | 80 math | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| ZynqGPT-885K | 885K (ternaria) | 384 | 33,1 % | 30,3 % | 55,1 % | 73,8 % | MIT |
| Pythia-31M | 30,5M | no disponible | 40,4 % | 31,4 % | 57,6 % | 0,0 % | no disponible |
| SmolLM2-135M-Instruct | 134,5M | no disponible | 61,4 % | 50,7 % | 67,5 % | 12,5 % | no disponible |
| GPT-2 Small | 124,4M | no disponible | 46,5 % | 38,3 % | 61,5 % | 0,0 % | no disponible |
| TinyStories-1M | 3,75M | no disponible | 28,5 % | 27,9 % | 51,4 % | 0,0 % | no disponible |

En comparación con los baselines, ZynqGPT-885K es el único que reporta 73,8 % en los 80 problemas aritméticos y 5/5 en trampas ficticias, a costa de un rendimiento MC inferior a Pythia-31M o SmolLM2-135M. La comparativa de contexto y licencia de los baselines no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Contexto muy corto: 384 tokens, incompatible con conversaciones multi-turno largas, resúmenes de documentos o RAG con contexto extenso.
- Solo inglés; no hay soporte multilingüe documentado.
- Vocabulario BPE de 512 tokens: puede fragmentar peor el texto y afectar la calidad general.
- Sesgos: no se documenta ninguna evaluación de sesgos ni de seguridad.
- Riesgo de alucinación: el modelo se autoinforma de una abstención calibrada cuando Engram está desactivada o falta el dato, pero esas afirmaciones no han sido verificadas de forma independiente.
- Los resultados de los benchmarks son autoinformados y proceden de un harness local del autor; no constan evaluaciones externas.
- Licencia MIT, sin restricciones de uso comercial conocidas, pero el autor no ofrece garantías ni declaración de responsabilidad sobre el modelo.
- El proyecto tiene 0 descargas y 1 like en el Hub en la fecha de la ficha, sin mantenimiento ni soporte comunitario verificado.
- No hay documentación de despliegue en frameworks de producción (vLLM, llama.cpp, TGI) ni de cuantizaciones adicionales a las nativas.
- La model card manifiesta que el entrenamiento duró unas 8,5 horas en una A100; el tamaño de datos y el procedimiento pueden ser insuficientes para aplicaciones serias de producción.

## Enlaces
- Hugging Face: https://huggingface.co/Rand0m-Unkn0wn/ZynqGPT-885K
- No se han encontrado enlaces adicionales (paper, blog, repositorio o demo) en la información proporcionada.
