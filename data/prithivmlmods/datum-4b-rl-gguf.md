# prithivMLmods/Datum-4B-RL-GGUF

## Resumen

Datum-4B-RL es un modelo de visión-lenguaje de 4.205 millones de parámetros (4B) orientado a robótica y agentes de manipulación ("robot-use agent"), desarrollado sobre Qwen/Qwen3.5-4B. El modelo base original, benni23/Datum-4B-RL, se obtuvo mediante ajuste supervisado (Datum-4B-SFT) seguido de 40 actualizaciones de aprendizaje por refuerzo en línea, con un coste total de 130,1 horas-GPU equivalentes a H100. Esta ficha corresponde a la versión cuantizada a GGUF publicada por prithivMLmods.

La propuesta técnica del modelo es prescindir de herramientas externas de percepción, librerías de habilidades, demostraciones humanas o datos de robots reales: lee instrucciones en lenguaje natural, el estado del robot y dos vistas de cámara, y genera explicaciones textuales junto con comandos de control de brazo y pinza. En la evaluación estándar LIBERO (2.000 inicios en cuatro suites de 500), el RL eleva el éxito global del 74,3% al 80,6%, con la mayor mejora en LIBERO-10 (42,4% a 55,4%). Su relevancia actual radica en que demuestra que un modelo de 4B puede actuar como política de manipulación con transferencia zero-shot a un brazo físico, distribuido bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen/Qwen3.5-4B, con entrenamiento SFT + RL en línea |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_0, Q5_1, Q5_K_S, Q5_K_M (calibración imatrix) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); pesos originales en Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena en dos fases: primero un ajuste supervisado (Datum-4B-SFT) cuyas etiquetas de supervisión se generan mediante scripts de simulador, y después 40 actualizaciones de RL en línea con rollouts de 16 grupos × 8 episodios. El entrenamiento completo consumió 130,1 horas-GPU equivalentes a H100. El modelo recibe instrucciones en lenguaje natural, el estado del robot y dos vistas de cámara, y emite explicaciones textuales junto con comandos de control de brazo y pinza.

La innovación destacable es el enfoque "native robot-use agent" (RUA): no depende de percepción externa, librerías de habilidades ni demostraciones humanas, y aprende la política directamente. La evaluación se realiza en LIBERO (cuatro suites de 500 inicios), LIBERO-Plus (784 ensayos) y LIBERO-Pro (448 ensayos perturbados), con transferencia zero-shot a un brazo físico (15/20 ensayos de pick-and-place). No se indica decodificación especulativa (MTP: no). Los archivos GGUF emplean calibración mediante matriz de importancia (imatrix).

## Capacidades

- Generación de texto con explicaciones en lenguaje natural acompañando las acciones del robot.
- Comprensión de imagen y texto (pipeline image-text-to-text): procesa dos vistas de cámara junto con el estado del robot.
- Generación de comandos de control de brazo y pinza para manipulación robótica.
- Agente de manipulación multi-paso con razonamiento secuencial (mejora especialmente en LIBERO-10, tareas de múltiples etapas).
- Aprendizaje por refuerzo en línea para mejorar la política de control.
- Transferencia sim-to-real zero-shot a un brazo físico.
- Capacidad conversacional (tag "conversational").
- Idiomas: únicamente inglés.
- No se documenta soporte de tool calling, function calling ni vision/audio adicionales más allá de las cámaras.

## Casos de uso

- Manipulación robótica en laboratorio: el modelo actúa como política de control que, a partir de dos vistas de cámara y el estado del brazo, genera comandos de agarre y movimiento; es adecuado por su entrenamiento específico en LIBERO y su transferencia zero-shot al brazo físico.
- Pick-and-place industrial con objetos nombrados: en las pruebas de transferencia resolvió 5/5 tareas de bloque nombrado y 5/5 de cesta con coincidencia de color, lo que lo hace útil para tareas de clasificación y colocación con instrucciones textuales.
- Investigación en sim-to-real: sirve como referencia reproducible para estudiar la brecha entre simulación y robot real, dado que el modelo se entrenó sin datos de robot real y se evalúa en un brazo físico.
- Evaluación de agentes de manipulación: el CLI `datum` y los conjuntos LIBERO-Plus y LIBERO-Pro permiten comparar políticas bajo perturbaciones controladas.
- Despliegue en hardware limitado: las cuantizaciones IQ4_XS (2,55 GB) y Q4_K_M (2,74 GB) permiten ejecutar el modelo en GPUs de consumo para prototipado de control robótico.
- Generación de explicaciones para depuración de políticas: el modelo emite explicaciones textuales junto a los comandos, útiles para auditar decisiones del agente en entornos de simulación.
- Integración en pipelines de robótica con llama.cpp: los archivos GGUF permiten ejecución local vía llama-cli y llama-cpp sin dependencias de servidores externos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| LIBERO (global, 2.000 inicios) | 80,6% (1.612/2.000) tras RL | 74,3% (1.485/2.000) antes de RL |
| LIBERO-10 (multi-etapa) | 55,4% tras RL | 42,4% antes de RL |
| LIBERO-Plus (784 ensayos) | 73,2% | — |
| LIBERO-Pro (448 ensayos perturbados) | 68,3% | — |
| Transferencia a brazo físico | 15/20 ensayos pick-and-place | 5/5 bloque nombrado, 5/5 cesta con color, 4/10 sin señal |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1-3,2 GB para cuantizaciones de 3 a 5 bits (IQ3_XXS 1,95 GB hasta Q5_1 3,21 GB); 8,42 GB en BF16. Hay que sumar el coste de procesar las dos vistas de cámara.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabe en GPUs de consumo (RTX 3060, RTX 4070, RTX 4090) en cuantizaciones de 4 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 3 a 5 bits; BF16 requiere al menos 12 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli), llama-cpp, text-generation-inference, Transformers (==5.10.4) con AutoModelForImageTextToText y AutoProcessor, y el CLI `datum`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Datum-4B-RL | 4,2B | no disponible | Vision-language para robótica (RUA) | Apache 2.0 |
| Qwen3.5-4B (base) | ~4B | no disponible | LLM multimodal general | no disponible |
| Alternativas específicas de robot-use agent | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación no evaluado en la información disponible; al generar comandos de control físico, errores pueden traducirse en acciones incorrectas del robot.
- La transferencia sim-to-real es limitada: 4/10 ensayos sin señal (uncued), lo que indica dependencia de instrucciones explícitas.
- El entrenamiento se basa en scripts de simulador y rollouts; puede no generalizar bien fuera de las distribuciones de LIBERO.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan restricciones adicionales ni garantías.
- El repo GGUF ocupa 77,2 GB en total por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- No se documenta longitud de contexto, tool calling ni function calling; no asumir estas capacidades en producción.
- Las cuantizaciones de 3 bits (IQ3_XXS, Q3_K_S) tienen calidad reducida según la propia model card.

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/prithivMLmods/Datum-4B-RL-GGUF
- Modelo base: https://huggingface.co/benni23/Datum-4B-RL
- Modelo SFT: https://huggingface.co/benni23/Datum-4B-SFT
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: arXiv:2612.35146
