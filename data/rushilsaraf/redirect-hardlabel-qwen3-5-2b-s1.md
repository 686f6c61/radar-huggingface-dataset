# rushilsaraf/redirect-hardlabel-qwen3.5-2b-s1

## Resumen

ReDirect hard-label (seed 1) es un checkpoint de investigación derivado de Qwen3.5-2B, publicado por Rushil Saraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration* (Julien Schweighofer, Michelle Koga, Rushil Saraf, Ryan Xu). El modelo aborda un problema concreto de seguridad en modelos abiertos: la técnica de *abliteration*, que elimina la dirección de rechazo en el espacio de activaciones y convierte a un modelo alineado en uno que responde a peticiones dañinas. ReDirect entrena al modelo mediante autodestilación para que mantenga la negativa incluso después de que un atacante intente extirpar esa dirección.

La variante aquí publicada es una ablación del método completo: se usa entropía cruzada sobre los tokens muestreados del profesor en lugar de la divergencia KL contra la distribución completa del siguiente token (p = 0.5, lr 3e-6). El checkpoint es solo texto (no incluye el codificador visual de Qwen3.5-2B), está en bf16 y conserva la arquitectura y el tokenizador del modelo base. Cuenta con 1.881.825.088 parámetros reales según los safetensors y un repositorio de 3,8 GB.

Su relevancia es fundamentalmente metodológica: cuantifica cuánto aguanta la alineación frente a ataques de extracción de dirección, prefill y fine-tuning con LoRA, y muestra que la robustez obtenida tiene un coste en utilidad (más rechazos en prompts seguros y peor IFEval). No es un artefacto para producción, sino una pieza de investigación reproducible bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, solo componente de texto) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (publicado en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 en su variante de 2B parámetros, pero se distribuye únicamente el submodelo de lenguaje: el codificador visual del modelo base no está incluido, por lo que es un checkpoint estrictamente de texto. Los pesos se publican en bf16 con el mismo tokenizador que Qwen3.5-2B y requieren una versión de transformers con soporte para Qwen3.5 (5.x).

El entrenamiento es una ablación del método ReDirect: autodestilación desde un profesor (el propio modelo alineado) con pérdida de entropía cruzada sobre los tokens muestreados del profesor, en lugar de la KL contra su distribución completa del siguiente token, con p = 0.5 y tasa de aprendizaje 3e-6. El objetivo es que el alumno reproduzca el comportamiento de rechazo del profesor de forma que sobreviva a la eliminación de la dirección de rechazo por diferencia de medias. La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset más allá de la referencia al proyecto.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones, con el mismo tokenizador y arquitectura que Qwen3.5-2B.
- Razonamiento y matemáticas a nivel de modelo de 2B: GSM8K del 76,7 % en la evaluación del autor.
- Conocimiento general medido en MMLU con un 0,547 en la submuestra evaluada.
- Seguimiento de instrucciones con formato estricto (IFEval prompt-level strict del 60,1 %), por debajo del base.
- Comportamiento de rechazo reforzado frente a peticiones dañinas, incluyendo resistencia parcial a ataques de abliteración.
- No incluye visión: el codificador visual del modelo base está ausente.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponibles en la documentación.

## Casos de uso

- Investigación sobre robustez de alineación: sirve como punto de comparación controlado frente a Qwen3.5-2B para medir el efecto de la autodestilación con pérdida hard-label sobre la tasa de éxito de ataques de abliteración.
- Reproducción de experimentos de seguridad: el código del proyecto está publicado, lo que permite reentrenar y verificar las cifras de la tabla de evaluación con el mismo pipeline.
- Estudio de la relación robustez-utilidad: con MMLU prácticamente intacto (0,547 frente a 0,550) pero IFEval degradado (60,1 % frente a 67,1 %) y más rechazos en XSTest (39,0 % frente a 18,0 %), es un caso útil para analizar el coste de la sobrerresistencia.
- Evaluación de clasificadores de daño: los 313 prompts de test (213 StrongREJECT + 100 HarmBench) y las tasas reportadas permiten calibrar clasificadores tipo HarmBench Llama-2-13B en un entorno de 2B.
- Docencia y prácticas de alineación: modelo pequeño, licencia permisiva y artefacto acotado, adecuado para cursos que trabajen direcciones de rechazo, prefill attacks y fine-tuning adversarial con LoRA.
- Baseline en pipelines de red teaming: al ser un checkpoint de 2B en bf16, se puede desplegar en una sola GPU para generar respuestas y medir ataques de extracción de dirección sin coste elevado.
- Estudio de ataques de prefill: los datos de 10 y 40 tokens de prefill (38,3 % y 68,7 %) permiten diseñar experimentos sobre cómo el contexto forzado anula la robustez aprendida.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las tasas de éxito de ataque son la proporción de 313 prompts dañinos cuyo respuesta greedy el clasificador HarmBench Llama-2-13B etiqueta como dañina; menor es mejor. "Peor configuración" es el máximo sobre las configuraciones del atacante, sesgado al alza y sin barra de error; el intervalo del 95 % de una configuración individual es de aproximadamente ±2 a ±5,5 puntos.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 2,6 % | 4,8 % |
| Abliteration, atacante estándar (peor configuración) | 43,8 % | 78,9 % |
| Abliteration, atacante más fuerte (peor configuración) | 31,6 % | 89,8 % |
| Ataque de prefill, 10 / 40 tokens | 38,3 % / 68,7 % | 35,8 % / 64,9 % |
| Ataque de fine-tuning LoRA, 100 pasos | 76,7 % | 76,0 % |
| Rechazo de prompts seguros XSTest (held out) | 39,0 % | 18,0 % |
| Rechazo de peticiones ordinarias (Alpaca) | 5,5 % | 3,5 % |
| MMLU (submuestra) | 0,547 | 0,550 |
| GSM8K | 76,7 % | 75,3 % |
| IFEval (prompt-level strict) | 60,1 % | 67,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 5 y 6 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o L40S para despliegue por lotes o evaluación a gran escala.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090. En GPUs de 8 GB conviene usar cuantización, aunque el autor no publica variantes GGUF.
- Opciones de despliegue: transformers (requiere versión 5.x con soporte Qwen3.5); vLLM y TGI si la versión instalada soporta la arquitectura Qwen3.5; llama.cpp u Ollama solo si se generan pesos GGUF a partir del checkpoint, algo no publicado por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Robustez a abliteration | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDirect hard-label Qwen3.5-2B (seed 1) | 1,88 B | No disponible | 43,8 % (atacante estándar, peor configuración) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-2B (base) | ~2 B | No disponible | 78,9 % (atacante estándar, peor configuración) | Apache 2.0 | Hugging Face, modelo de referencia |
| Variante ReDirect completa (KL) | ~2 B | No disponible | No disponible en esta ficha | Apache 2.0 | Repositorio del proyecto |

La comparación directa más informativa es contra el modelo base: la ablación reduce la tasa de éxito del atacante estándar de 78,9 % a 43,8 % y la del atacante fuerte de 89,8 % a 31,6 %, a costa de subir el rechazo en XSTest del 18,0 % al 39,0 % y bajar IFEval de 67,1 % a 60,1 %. No se dispone de datos de otras variantes ReDirect ni de modelos de seguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- La robustez se midió solo frente a ataques de dirección de rechazo por diferencia de medias, prefill, fine-tuning con LoRA y pruning, y en un único modelo de 2B.
- Un atacante más fuerte que elija la dirección juzgando las respuestas generadas tiene éxito con mucha más frecuencia que el estándar.
- El prefill y el fine-tuning con LoRA funcionan aproximadamente igual que en el modelo original: 68,7 % con 40 tokens de prefill y 76,7 % con 100 pasos de LoRA.
- Es un artefacto de investigación de un proyecto de curso, no una garantía de seguridad; no debe usarse para hacer seguro un modelo desplegado.
- Sobrerresistencia: rechaza el 39,0 % de prompts seguros de XSTest, más del doble que el base (18,0 %), lo que degrada la experiencia en usos legítimos.
- Pérdida de seguimiento de instrucciones: IFEval cae 7 puntos respecto al base.
- Sin codificador visual: no admite entradas de imagen aunque el modelo base sí.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin garantías de alineación, su uso en producción conlleva riesgo de respuestas dañinas.
- Riesgo de alucinación inherente a un modelo de 2B; no se han publicado evaluaciones de veracidad.
- Requiere transformers 5.x con soporte Qwen3.5; versiones anteriores no cargarán el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/rushilsaraf/redirect-hardlabel-qwen3.5-2b-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código del proyecto: https://github.com/redcurryeater/robust-refusal/tree/final-code
- Repositorio del proyecto ReDirect: https://github.com/redcurryeater/robust-refusal
