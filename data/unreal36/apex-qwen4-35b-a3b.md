# unreal36/Apex-Qwen4-35B-A3B

## Resumen

Apex-Qwen4-35B-A3B es un ajuste fino (post-entrenamiento completo en BF16) del modelo multimodal Qwen/Qwen4-35B-A3B de Alibaba, publicado por el desarrollador independiente Karl (`unreal36`). Se trata de un modelo de mezcla de expertos (MoE) con una columna vertebral de 35B parámetros y 3B activos por token, que integra la torre de visión nativa Qwen4VL y se distribuye junto con un borrador especulativo DFlash 2 re-alineado.

El modelo se orienta a tareas agénticas, uso de ordenador (computer-use), grounding de interfaz gráfica, razonamiento y generación de código, con soporte multilingüe limitado al inglés. Su relevancia radica en que ofrece pesos listos para ejecutar en múltiples formatos (BF16, MXFP8, NVFP4 `.basalt`, FP8, GGUF y MLX) y en que el autor publica una comparación controlada frente al modelo base con datos de evaluación auditables.

El repositorio ocupa 290,8 GB y almacena 56.823.261.843 parámetros en BF16, el mismo recuento que el modelo oficial de Alibaba, ya que incluye las tablas de embedding por capa (PLE), la torre de visión y la cabeza MTP además del backbone MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con torre de visión Qwen4VL y cabeza MTP; borrador especulativo DFlash 2 |
| Parametros totales | 56.823.261.843 (BF16 almacenados; el nombre comercial indica 35B de backbone) |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, MXFP8, NVFP4 (`.basalt`), FP8, GGUF, MLX |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF y MLX disponibles |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parámetros de backbone y 3B activos por token, al que se añade la torre de visión nativa Qwen4VL para entrada de imagen y texto. El ajuste se realizó como post-entrenamiento completo en BF16 y se acompaña de un borrador especulativo DFlash 2 re-alineado, con una mejora declarada del 23,0 % en pérdida de validación retenida. El autor menciona una fase de fusión "Split-Tower" con 7 candidatos evaluados sobre los mismos conjuntos de benchmarks que se reportan, lo que puede inflar las puntuaciones de una sola ejecución.

El proceso de descontaminación (`decontaminate_v3.py`) indexó 13.943 prompts de HumanEval, MBPP, MATH-500, MMLU-Pro, IFEval, AIME 2024, AIME 2025 Parte I y SWE-bench Verified, pero no cubrió GPQA Diamond, AIME 2025 Parte II ni ScreenSpot basado en imagen. El autor reconoce además que una comparación inicial en la nube estaba contaminada por pasar el esfuerzo de razonamiento como línea de system prompt en lugar de como parámetro de API, y publica una comparación corregida con presupuestos de razonamiento emparejados.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen y texto como entrada).
- Razonamiento matemático y de dominio científico (evaluado en AIME 2025 y GPQA Diamond).
- Generación de código y tareas de ingeniería de software (HumanEval, MBPP, SWE-bench Verified en el índice de descontaminación).
- Uso de ordenador y grounding de interfaz gráfica (computer-use, gui-grounding).
- Capacidades agénticas y razonamiento multi-paso.
- Soporte de tool calling y function calling, orientado a flujos agénticos.
- Decodificación especulativa mediante el borrador DFlash 2 incluido.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Automatización de interfaz gráfica: el modelo puede localizar elementos y ejecutar acciones sobre pantallas gracias a sus capacidades de computer-use y gui-grounding, integrándose en agentes que operan aplicaciones de escritorio o web.
- Agentes de razonamiento multi-paso: con soporte de tool calling y razonamiento agéntico, es adecuado para pipelines que descomponen tareas complejas en llamadas a herramientas y verifican resultados intermedios.
- Asistencia a la ingeniería de software: puede generar y revisar código en pipelines de CI/CD, con evaluación publicada en HumanEval, MBPP y SWE-bench Verified.
- Resolución de problemas matemáticos y científicos: los resultados en AIME 2025 y GPQA Diamond lo sitúan como opción para asistencia en cálculo y preguntas de posgrado, con la cautela de que las diferencias frente al modelo base no son estadísticamente significativas.
- Atención al cliente multimodal: al aceptar imagen y texto, puede procesar capturas de pantalla o documentos adjuntos en conversaciones de soporte, aunque su soporte se limita al inglés.
- Investigación sobre geometría de rechazo: el repositorio companion `-Abliterated` permite estudiar comportamientos de rechazo con pesos que preservan la norma.
- Despliegue en hardware Blackwell: los formatos MXFP8 y NVFP4 `.basalt` permiten ejecutar el modelo en GPUs de nueva generación con menor huella de memoria que BF16.
- Evaluación comparativa de ajustes finos: los JSON de benchmarks archivados permiten auditar y reproducir las comparaciones frente al modelo base.

## Benchmarks y rendimiento

Comparación controlada con parámetro de API `reasoning_effort` emparejado y `lm-eval` oficial en 1× RTX 5090 con MXFP8:

| Suite | Ámbito y semillas | Stock Qwen4-35B-A3B | Apex-Qwen4-35B-A3B | Delta (IC bootstrap 95 %) | Notas |
|---|---|---|---|---|---|
| `lm-eval` IFEval (prompt strict) | n=541, temp=0.0 | 80,04 % | 80,41 % | +0,37 pp ([-2,96, +3,70], p=0,91) | 1,27× más rápido; -16,8 % tokens |
| `lm-eval` IFEval (inst strict) | 834 instrucciones | 85,85 % | 86,45 % | +0,60 pp ([-1,68, +2,76], p=0,68) | Sustituye al parser retirado |
| `lm-eval` IFEval (prompt / inst loose) | n=541 / 834 inst | 83,92 % / 88,85 % | 84,47 % / 89,33 % | +0,55 pp / +0,48 pp | Ventaja leve en las 4 métricas |
| AIME 2025 (media 3 semillas) | n=30 × 3 (42, 123, 777) | 72,22 % ± 5,09 % | 75,56 % ± 1,93 % | +3,33 pp ([-2,22, +8,89], p=0,46) | Empate en semillas 42 y 777; 2,6× menor desviación |
| GPQA Diamond (media 3 semillas) | n=198 × 3 | 82,32 % ± 2,67 % | 83,84 % ± 2,32 % | +1,52 pp ([-1,01, +4,04], p=0,30) | Lidera en las 3 semillas; no indexado en descontaminación |

El propio autor interpreta que, con presupuestos de razonamiento emparejados, el modelo queda ligeramente por encima del base en precisión media con menor varianza entre semillas en AIME y un 16,8 % menos de tokens en IFEval-541, pero que los intervalos de confianza al 95 % cruzan cero, por lo que la mejora en razonamiento textual es modesta. También se retiraron de las tablas principales un parser personalizado de IFEval (43 %) y un script roto de LiveCodeBench (6–9 %).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 56,8B parámetros almacenados, BF16 requiere del orden de 113 GB de pesos; MXFP8 y NVFP4 reducen sustancialmente esa cifra, pero el autor no publica cifras exactas de memoria.
- GPU recomendadas: el autor reporta ejecuciones en 1× RTX 5090 con el motor MXFP8 `basalt v0.7.4`; los formatos MXFP8 y NVFP4 apuntan a GPUs Blackwell. No se detallan recomendaciones para A100, H100 u otras.
- Viabilidad en GPU de consumo: la RTX 5090 aparece como plataforma de evaluación validada en MXFP8; no hay datos sobre otras GPUs de consumo.
- Opciones de despliegue: transformers, `basalt` (motor MXFP8/NVFP4), GGUF y MLX; el autor no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: en IFEval-541 el modelo fue 1,27× más rápido que el base (696,6 s frente a 886,1 s) con un 16,8 % menos de tokens (374K frente a 450K). No hay cifras de latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apex-Qwen4-35B-A3B | 56,8B totales / 3B activos | No disponible | IFEval 80,41 %; AIME 2025 75,56 %; GPQA 83,84 % (3 semillas) | Apache 2.0 | Hugging Face, formatos BF16/MXFP8/NVFP4/FP8/GGUF/MLX |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | No disponible | IFEval 80,04 %; AIME 2025 72,22 %; GPQA 82,32 % (3 semillas) | Apache 2.0 | Hugging Face |
| Apex-Qwen4-35B-A3B-Abliterated | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (repositorio companion) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las diferencias de precisión frente al modelo base en AIME 2025 y GPQA Diamond tienen intervalos de confianza al 95 % que cruzan cero; no deben presentarse como mejoras significativas.
- Los 7 candidatos de fusión Split-Tower se puntuaron sobre los mismos conjuntos que se reportan, no sobre una validación estrictamente retenida, lo que puede inflar las puntuaciones de una sola ejecución.
- La descontaminación no cubrió GPQA Diamond, AIME 2025 Parte II ni ScreenSpot basado en imagen, por lo que esos resultados pueden estar parcialmente contaminados.
- Una tabla inicial de benchmarks en la nube estaba sesgada por pasar el esfuerzo de razonamiento como prompt de sistema; el autor la retiró, pero conviene desconfiar de cifras antiguas que circulen.
- Los parsers personalizados de IFEval y LiveCodeBench fueron retirados por defectuosos.
- El soporte de idiomas se limita al inglés según los metadatos; no hay evidencia de rendimiento en castellano.
- La longitud de contexto no está documentada en la información disponible.
- Riesgo de alucinación y sesgos: no hay análisis publicado en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B, cuyos términos deben verificarse por separado.
- El repositorio companion `-Abliterated` modifica la geometría de rechazo; no debe usarse en producción sin evaluar sus implicaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio companion Abliterated: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated
- Repositorio GitHub con evaluaciones: https://github.com/KarlMagenDavid/Apex-Qwen4-35B-A3B/tree/main/eval/multiseed_rtx5090
- Directorio de benchmarks archivados: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B/tree/main/benchmarks
