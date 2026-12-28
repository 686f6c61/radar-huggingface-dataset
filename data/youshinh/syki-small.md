# youshinh/syki-small

## Resumen
syki-small es un ajuste fino (fine-tune) del modelo `llm-jp/llm-jp-4.2-8b-thinking` de NII LLMC, desarrollado por el usuario youshinh y distribuido como cuantización GGUF (`Q4_K_M` con técnica `imatrix`) para su uso con llama.cpp. El objetivo del ajuste es mejorar el seguimiento de instrucciones en japonés, el control de formato (incluido furigana), el cumplimiento de restricciones y el estilo de razonamiento, sin degradar el conocimiento del mundo en japonés ni la generación de código Python. El modelo está asociado al proyecto `syki`, una herramienta pensada para ejecución local y offline.

El modelo tiene 8.590.200.832 parámetros (unos 8,59 millares de millones) y se distribuye en un único archivo GGUF de 4.9406 GiB. Su entrenamiento combina una fase de SFT en japonés con "zero leakage" y una segunda fase de refuerzo guiado por verificador (GRPO/RLVR), según los tags del repositorio. Los idiomas declarados son japonés (`ja`) e inglés (`en`), y la licencia es Apache 2.0. Es relevante ahora porque ofrece una alternativa local y sin dependencias de API para tareas de instrucciones y razonamiento en japonés, ejecutable en GPU de consumo como una RTX 4070.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base de razonamiento `llm-jp-4.2-8b-thinking`; detalles de atención y capas no disponibles) |
| Parametros totales | 8.590.200.832 (8,59 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens según el script de evaluación proporcionado (`-c 8192`) |
| Tipos de cuantizacion | `Q4_K_M` con `imatrix` (tamaño del archivo: 4.9406 GiB) |
| Idiomas soportados | Japonés (`ja`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de `llm-jp/llm-jp-4.2-8b-thinking`, un modelo de la familia llm-jp orientado a razonamiento. Sobre esa base se aplica un ajuste en dos etapas: una primera fase de SFT en japonés con criterio de "zero leakage" (evitando fugas de datos o de idioma) y una segunda fase de GRPO/RLVR (Group Relative Policy Optimization con recompensas por verificador), identificada en el artefacto como `v5_grpo2c_a075`. Este enfoque refuerza el cumplimiento de restricciones y el formato de salida sin supervisión humana directa, usando verificadores automáticos para las recompensas.

Los datos concretos de entrenamiento (número de tokens, composición del dataset, proporción de RLHF/DPO) no están disponibles en la información proporcionada. El modelo conserva el comportamiento de razonamiento del base, con soporte de etiquetas think y un modo de esfuerzo de razonamiento configurable (`--reasoning-format deepseek`, `reasoning_effort=low` en las evaluaciones). La cuantización final se realizó con `imatrix` para preservar la calidad del modelo en un formato compacto apto para inferencia local.

## Capacidades
- Generación de texto conversacional en japonés e inglés.
- Razonamiento con etiquetas think y control de esfuerzo de razonamiento (`reasoning_effort`).
- Seguimiento de instrucciones y cumplimiento de restricciones en japonés, con mejoras medibles en formato y control de estilo.
- Control de formato y estilo: furigana, terminación unificada de frases, palabras prohibidas y respuestas dobles (según métricas reportadas).
- Generación de código Python: mantiene un rendimiento cercano al modelo base en HumanEval y HumanEval+.
- Conocimiento del mundo en japonés: preserva resultados en JMMLU y JamC-QA.
- Ejecución local y offline mediante llama.cpp/llama-server.
- Capacidades de tool calling y function calling: no disponibles en la información proporcionada.

## Casos de uso
- Asistente conversacional local en japonés: el modelo puede gestionar conversaciones multi-turno con una ventana de 8192 tokens y ejecutarse completamente offline en una GPU de consumo, lo que lo hace adecuado para entornos con requisitos de privacidad.
- Normalización y control de formato de texto japonés: útil para tareas que exigen furigana, terminaciones de frase consistentes o listas de palabras prohibidas, donde el ajuste muestra mejoras frente al modelo base (por ejemplo, `sentence_unified_end` pasó del 23,1 % al 61,5 % en el conjunto sellado).
- Generación de código Python en pipelines locales: con un rendimiento del 92,68 % de `pass@1` en HumanEval y del 85,98 % en HumanEval+, puede integrarse en herramientas de autocompletado o generación de tests en entornos de desarrollo sin conexión.
- Evaluación y generación de contenido educativo en japonés: su conocimiento cultural y regional (medido en JamC-QA y JMMLU) permite usarlo para responder preguntas de cultura general y geografía de Japón.
- Razónamiento paso a paso con presupuesto controlado: el ajuste de `reasoning_effort` y el modo de razonamiento permiten limitar tokens de pensamiento y latencia, adecuado para servicios interactivos con restricciones de tiempo.
- Despliegue embebido en aplicaciones de escritorio: el archivo GGUF de 4,94 GiB cabe en GPU de 8-12 GB y en estaciones de trabajo con llama.cpp, lo que facilita su inclusión en herramientas de escritorio.
- Prototipado de agentes conversacionales en japonés: aunque no se documenta tool calling, su seguimiento de instrucciones lo hace útil como base para experimentos de diálogo estructurado en local.

## Benchmarks y rendimiento
Los resultados se obtuvieron en una única NVIDIA GeForce RTX 4070 (12 GB) con `llama-server b12818 (Vulkan)`, `-ngl 99 -c 8192 --reasoning auto --reasoning-format deepseek`, `temperature=0.0`, `repeat_penalty=1.0`, `reasoning_effort=low` y `max_tokens=4096`.

| Benchmark | N | Base `llm-jp-4.2-8b-thinking` | syki-small (`v5_grpo2c_a075`) | Diferencia |
|---|---:|---:|---:|---:|
| M-IFEval-Ja (v3, strict) | 161 | 71,43 % | 77,64 % | +6,21 pt |
| suite_dev_v3 (compound JA IF) | 80 | 56,25 % | 70,00 % | +13,75 pt |
| suite_test_v3 (sealed) | 80 | 36,25 % | 42,50 % | +6,25 pt |
| eval_60_v3 (practical JA/MD) | 60 | 100,00 % | 100,00 % | +0,00 pt |
| holdout_ja_100 (external val) | 100 | 86,00 % | 88,00 % | +2,00 pt |
| JMMLU (3/subject, seed=42) | 168 | 80,36 % | 79,76 % | -0,60 pt |
| JamC-QA (v1.0/test, 4-choice) | 2.309 | 50,67 % | 51,06 % | +0,39 pt |
| HumanEval (Base, greedy pass@1) | 164 | 93,29 % | 92,68 % | -0,61 pt |
| HumanEval+ (EvalPlus, pass@1) | 164 | 87,20 % | 85,98 % | -1,22 pt |
| Tamaño GGUF Q4_K_M | — | 5,1222 GiB | 4,9406 GiB | -0,1816 GiB |

Rendimiento y latencia medidos (candidato): 81,6-83,2 tok/s; en `suite_dev_v3`, mediana de 8,21 s, media de 11,04 s y p95 de 29,26 s; en `HumanEval`, mediana de 3,88 s y p95 de 9,32 s, con 129,2 tokens de razonamiento frente a 146,5 del base. En `suite_test_v3`, la precisión por instrucción pasó de 58,85 % a 64,06 %, con mejoras destacadas en `sentence_unified_end` (+38,5 pt), `furigana` (+13,3 pt), `two_responses` (+11,1 pt) y `forbidden_words` (+7,7 pt). No se reportan truncamientos (`trunc=0`) en `eval_60_v3`, `JamC-QA` ni `HumanEval`.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo `Q4_K_M` ocupa 4,9406 GiB; con caché KV para 8192 tokens, se estima un uso aproximado de 6-8 GB de VRAM, aunque el dato exacto no está disponible.
- GPU recomendadas: RTX 4070 (12 GB) fue la GPU usada en todas las pruebas con `-ngl 99`, lo que indica que el modelo cabe cómodamente en 12 GB. También es válido para RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A100, H100, entre otras.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (con posible cuantización adicional si se reduce la ventana de contexto).
- Opciones de despliegue: GGUF compatible con llama.cpp (`llama-server`), y por extensión con Ollama y otras herramientas que consumen GGUF; no se documenta soporte oficial para vLLM o TGI en la información proporcionada.
- Latencia y throughput estimados: 81,6-83,2 tok/s en RTX 4070 con Vulkan; latencias por benchmark detalladas en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| syki-small (este modelo) | 8,59 B | 8192 | M-IFEval-Ja 77,64 %; HumanEval 92,68 %; JamC-QA 51,06 % | Apache 2.0 | GGUF en Hugging Face |
| llm-jp/llm-jp-4.2-8b-thinking | no disponible | no disponible | M-IFEval-Ja 71,43 %; HumanEval 93,29 %; JamC-QA 50,67 % | Apache 2.0 | Hugging Face |
| Otros modelos de la familia llm-jp | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación directa se limita al modelo base, ya que la información proporcionada no incluye datos de otros modelos comparables.

## Limitaciones y advertencias
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar contenido factualmente incorrecto, especialmente en preguntas abiertas de conocimiento general.
- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada; cabe esperar sesgos típicos de los datos de entrenamiento en japonés e inglés.
- Limitaciones de idioma: el modelo está orientado a japonés e inglés; su rendimiento en otros idiomas no está evaluado y puede ser pobre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y se indique cambios realizados.
- Caveats para producción: los benchmarks se midieron con `temperature=0.0` y `reasoning_effort=low` en una configuración concreta; el rendimiento puede variar con otras configuraciones. En el conjunto sellado `suite_test_v3` la mejora es modesta (+6,25 pt) y para tareas `k=3` el resultado empeoró (-3,12 pt). Se recomienda validación adicional en el dominio de producción.
- Reportes con truncamientos: en la configuración de evaluación se registraron 9 truncamientos en `fat_base` con `max_tokens=4096`; en producción conviene ampliar el límite de tokens o validar el razonamiento.
- Formato exclusivamente GGUF: no se distribuyen pesos completos en safetensors en este repositorio, por lo que la cuantización `Q4_K_M` introduce una pérdida de precisión respecto al modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/youshinh/syki-small
- Repositorio del proyecto syki: https://github.com/youshinh/syki
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- README en japonés: https://huggingface.co/youshinh/syki-small/blob/main/README.ja.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset JamC-QA citado: https://huggingface.co/datasets/sbintuitions/JamC-QA
