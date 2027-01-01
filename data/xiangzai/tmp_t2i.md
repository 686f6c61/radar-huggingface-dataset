# xiangzai/tmp_T2I

## Resumen
JsFlow × RAEv2 es un archivo de investigación de un experimento de generación texto-a-imagen desarrollado por el usuario xiangzai, fechado el 1 de enero de 2027. El modelo explora la combinación de flow matching (FM) con métodos de reducción de pasos de muestreo (meanflow/iMF, consistency training y una variante llamada JsFlow) sobre el entrenamiento de un modelo de difusión con representación latente RAEv2, usando un conjunto de datos sintético de pares texto-imagen generado con FLUX.2 a resolución 256.

El repositorio no es un modelo listo para producción: es un paquete de reproducibilidad de 112,8 GB que contiene 16 checkpoints de generador, logs de 7 entrenamientos, 35 evaluaciones formales, 13 diagnósticos independientes y 138.364 imágenes generadas. La relevancia radica en la comparación sistemática de rutas de muestreo en pocos pasos (1-2 pasos frente a 50 pasos) con métricas GenEval y DPG-Bench, útil para investigadores que estudian destilación de modelos de difusión y flow matching.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching con codificador/decodificador latente RAEv2 (tipo transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints de PyTorch; safetensors no confirmado) |

## Arquitectura y entrenamiento
El experimento parte de flow matching (FM) sobre latentes RAEv2, un codificador/decodificador latente tipo RAE (representación de autoencoder). Sobre esa base se comparan cuatro líneas de reducción de pasos: FM nativo (5K-50K pasos de entrenamiento), una versión iMF protegida de 5K (reutilizando pesos FM 50K), interval consistency training (CT) desde cero con 20K pasos y batch 512, y la variante JsFlow basada en "semantic velocity" con xiangzai. El conjunto de entrenamiento es la versión a 256 de resolución del set sintético texto-imagen generado con FLUX.2.

La tabla de resultados del autor mide GenEval (4 imágenes por prompt, 6 categorías equiponderadas) y DPG-Bench (1,065 imágenes, 14.391 preguntas): el FM nativo JsFlow 50K alcanza 82,56 en GenEval y 87,46 en DPG-Bench con 50 pasos y CFG 6, mientras que la versión iMF 5K llega a 79,10/84,66 con 2 pasos y a 77,39/83,41 con 1 paso. El modelo RAEv2 puro de 50K con pesos públicos alcanza 84,09/87,22 en el re-test local. No se documenta el número total de tokens de entrenamiento ni uso de RLHF/DPO.

## Capacidades
- Generación de imágenes a partir de texto en chino e inglés.
- Muestreo en pocos pasos (1, 2 y 50 pasos) con distintas configuraciones de guiado (CFG 6, guiado incorporado 1 y 6, sin guiado adicional).
- Evaluación reproducible con GenEval, DPG-Bench y métricas COCO (5.000 imágenes, 2.212 prompts GenEval + 5.000 COCO + 1.065 DPG).
- Diagnósticos de línea base: intercambio de imagen intermedia, intervención semántica y aumento de pasos (conjunto de 553 prompts).
- Investigación de mecanismos: estimación de velocidad instantánea, JVP replay de versiones inestables, análisis de varianza de condición semántica y comparación RAE vs VA-VAE.
- No se documenta soporte de tool calling, agentes, razonamiento textual ni visión de entrada.

## Casos de uso
- Investigación en destilación de modelos de difusión: el archivo permite reproducir las 35 evaluaciones formales y comparar rutas de 1-2 pasos con la línea base de 50 pasos usando los CSV y checkpoints incluidos.
- Reproducción de resultados con los scripts de verificación: `verify_scores.py` y `verify_models.py` permiten auditar las puntuaciones y las formas de pesos sin ejecutar generación de imágenes, solo con Python estándar y NumPy.
- Estudios de flow matching en resolución 256: los checkpoints de 5K a 50K con EMA y pesos "online" sirven para analizar la evolución del error de velocidad instantánea.
- Auditoría de evaluaciones: los manifiestos de 48 ZIP con 138.364 imágenes y los registros por imagen (geneval.jsonl, dpg.jsonl) permiten recomponer las métricas y verificar consistencia estadística con intervalos de confianza por pares.
- Formación de investigadores: el repositorio incluye código fuente de definición de modelo, entrenamiento, muestreo, evaluación y diagnóstico, además de configuraciones y versiones de dependencias, como material de estudio de un experimento real.
- Diagnóstico de fallos de entrenamiento: las versiones inestables con JVP replay y la documentación de归因 (atribución de fallos) sirven para estudiar inestabilidades en meanflow e iMF.

## Benchmarks y rendimiento
| Entrenamiento | Pasos | Guiado | GenEval | DPG-Bench |
|---|---:|---|---:|---:|
| JsFlow FM 50K | 1 | EMA, sin guiado extra | 52,08 | — |
| JsFlow FM 50K | 2 | EMA, sin guiado extra | 73,24 | — |
| iMF protegido 5K (desde FM 50K) | 1 | online, incorporado 1 | 77,39 | 83,41 |
| iMF protegido 5K (desde FM 50K) | 2 | online, incorporado 6 | 79,10 | 84,66 |
| Consistency training CT 20K | 1 | EMA, sin guiado extra | 36,63 | 64,30 |
| Consistency training CT 20K | 2 | EMA, sin guiado extra | 40,54 | 65,52 |
| Semantic velocity 10K | 50 | EMA, CFG 6 | 78,29 | 84,70 |
| Semantic velocity 20K | 50 | EMA, CFG 6 | 82,33 | 86,13 |
| JsFlow 50K | 50 | EMA, CFG 6 | 82,56 | 87,46 |
| RAEv2 50K (pesos públicos, re-test) | 50 | EMA, CFG 6 | 84,09 | 87,22 |

Nota: GenEval y DPG-Bench son métricas percentuales (más alto mejor). El autor advierte que las rutas iMF y CT no se pueden comparar como experimentos de igual presupuesto.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 112,8 GB y contiene 16 checkpoints, por lo que un único checkpoint completo puede ser muy grande (no se especifica tamaño por archivo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible (resolución 256 sugiere inferencia leve, pero no se confirma en la información).
- Opciones de despliegue: el código fuente está incluido en `source/experiment_sources.zip` y requiere PyTorch y RAEv2; no se documentan vLLM, llama.cpp ni Ollama (no aplica a modelos texto-a-imagen de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Pasos de muestreo | GenEval | DPG-Bench | Licencia |
|---|---|---|---|---|---|
| JsFlow 50K (este repo) | no disponible | 1-50 | 52,08-82,56 | 64,30-87,46 | no disponible |
| RAEv2 50K (pesos públicos, re-test) | no disponible | 50 | 84,09 | 87,22 | no disponible (upstream) |
| iMF protegido 5K | no disponible | 1-2 | 77,39-79,10 | 83,41-84,66 | no disponible |
| Consistency training CT 20K | no disponible | 1-2 | 36,63-40,54 | 64,30-65,52 | no disponible |

No se incluyen en la información comparativas con modelos generativos externos de igual categoría.

## Limitaciones y advertencias
- Es un archivo de investigación, no un modelo listo para producción: los pesos incluyen estados de diagnósticos (junto con estados aleatorios para JVP replay) y se han eliminado el optimizador y el estado completo de continuación del entrenamiento.
- La comparación entre iMF y CT no es equitativa en presupuesto de cómputo: iMF reutiliza pesos iniciales FM 50K mientras CT parte de inicialización aleatoria.
- Las métricas de confianza por pares (paired) solo reflejan la variación de muestreo de prompts, no la aleatoriedad de reentrenamientos independientes.
- Licencia no disponible: no se puede asumir uso comercial; los modelos externos (RAEv2, GMuon, evaluadores) y el conjunto de datos FLUX.2 se rigen por sus términos de origen.
- Solo hay generación en chino e inglés; no se documentan otros idiomas.
- Riesgo de alucinación visual (artefactos, objetos incorrectos) inherente a modelos de difusión con métricas GenEval/DPG en el rango 52-87%.
- Las rutas de pocos pasos (FM 1-2 pasos y CT) obtienen puntuaciones muy inferiores, por lo que no son adecuadas para calidad final sin más entrenamiento.
- Varias líneas quedan pendientes (meanflow de diferencias finitas, iMF 620 pasos, cabeza transitoria independiente 340 pasos) y no tienen evaluación formal.
- El repositorio queda referenciado a rutas locales `/workspace/t2i` en los scripts originales, lo que exige adaptación para ejecutarse en otra máquina.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/xiangzai/tmp_T2I
- Prompts y metadatos: https://huggingface.co/xiangzai/tmp_T2I/tree/main/results/prompts
- Análisis y PDFs: https://huggingface.co/xiangzai/tmp_T2I/tree/main/analysis
- Vistas previas: https://huggingface.co/xiangzai/tmp_T2I/tree/main/previews
- Web del autor/paper: no disponible
