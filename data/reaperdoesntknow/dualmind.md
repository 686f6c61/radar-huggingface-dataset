# reaperdoesntknow/DualMind

## Resumen

DualMind es un modelo de lenguaje de 1,7B parámetros efectivos (2,03B totales en los pesos del repositorio) desarrollado por reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC. Se trata de un ajuste fino por SFT (supervised fine-tuning) sobre el modelo base `reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored`, que a su vez deriva de Qwen3-1.7B. Su propuesta principal es el "razonamiento de doble modalidad mental": un único conjunto de pesos que genera tres bloques diferenciados por tokens de rol (`explore`, `examine` y `response`), simulando un diálogo interno entre una fase de exploración libre, una fase de crítica adversarial y una fase de síntesis final.

El modelo está pensado para tareas de razonamiento lógico y matemático con autocorrección estructurada. La arquitectura subyacente es un transformer causal Qwen3ForCausalLM con 28 capas, hidden size de 2048, atención GQA (16 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 40.960 tokens. Se entrenó en BF16 sobre una GPU H100 de Colab durante 512 pasos con una tasa de aprendizaje de 5e-6 usando TRL.

Su relevancia actual radica en que propone una alternativa ligera (1,7B) a los modelos de razonamiento de mayor tamaño, incorporando un mecanismo de autoverificación explícito en la propia estructura de generación, lo que lo hace candidato para despliegues en el borde (edge) y entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos tecnicos relevantes: hidden size 2048, 28 capas, 16 cabezas de atencion Q y 8 KV (GQA), precision de entrenamiento BF16, tamano del repositorio 4,1 GB.

## Arquitectura y entrenamiento

DualMind emplea la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only con atención por grupos (GQA) para reducir el coste de memoria en la caché KV. El modelo parte de la cadena de destilación `Qwen3-1.7B → DiStil-Qwen3-1.7B-uncensored → Disctil-Qwen3-1.7B → DualMind`, donde cada eslabón aplica un ajuste adicional (primero un SFT sin censura, después un refinamiento denominado DISC y finalmente el SFT de DualMind).

El entrenamiento se realizó mediante SFT con TRL sobre el dataset `KK04/LogicInference_OA`, transformado al formato de bucle cognitivo de DualMind: las frases de derivación se asignan al bloque `explore`, las de verificación al bloque `examine` y la respuesta final al bloque `response`. El particionado por frases usa detección de disparadores (check, verify, however, but wait, etc.) con un fallback posicional 70/30. Se ejecutaron 512 pasos con lr 5e-6 en una H100 de Colab en BF16. La model card menciona además una siguiente iteración en curso sobre `Crownelius/Opus-4.6-Reasoning-3300x` (2.160 muestras de razonamiento de Claude Opus 4.6 con columnas `thinking`/`solution` pre-separadas), que eliminaría la necesidad de particionado heurístico. El autor vincula el diseño a una teoría propia denominada Discrepancy Calculus (DISC), sin validación externa conocida.

## Capacidades

- Generación de texto con razonamiento estructurado en tres fases (`explore`, `examine`, `response`) mediante tokens de rol.
- Autocrítica adversarial: la fase `examine` relee la salida de `explore` para detectar errores y refinar la respuesta.
- Razonamiento lógico y matemático (el dataset de entrenamiento son problemas de inferencia lógica).
- Síntesis limpia de la respuesta final en el bloque `response`.
- Soporte de conversación multi-turno mediante el formato `##USER:` presente en los ejemplos de la model card.
- Capacidad de generación con muestreo configurable (temperature, top_p, repetition_penalty).
- No se documentan capacidades de visión, audio, tool calling ni function calling.
- No se documenta explícitamente soporte multilingüe; los idiomas no están listados.
- No se documenta un modo de pensamiento adicional distinto de los bloques de rol propios.

## Casos de uso

- Razonamiento matemático con autocorrección: el modelo puede resolver demostraciones y problemas algebraicos generando primero una derivación libre en `explore`, criticándola en `examine` y produciendo una respuesta verificada en `response`. Es adecuado porque el mecanismo de doble fase está entrenado específicamente para detectar errores en la propia derivación.
- Tutoría educativa paso a paso: en un asistente de aprendizaje, el bloque `explore` puede mostrarse como borrador de trabajo y el bloque `response` como explicación final, ayudando al estudiante a ver el proceso de verificación. La ventana de 40.960 tokens permite mantener el contexto de un problema largo.
- Generación de explicaciones verificables en pipelines de datos: el modelo puede procesar problemas de inferencia lógica en lote y producir trazas estructuradas que un sistema posterior puede auditar separando la fase de exploración de la de verificación.
- Despliegue en el borde (edge): con 1,7B parámetros efectivos y pesos en BF16 (4,1 GB), el modelo cabe en GPUs de consumo y en dispositivos con memoria moderada, lo que lo hace apto para asistentes locales sin conexión.
- Prototipado de investigación sobre razonamiento estructurado: investigadores pueden estudiar el efecto de los tokens de rol en la calidad de la autocorrección sin necesidad de infraestructura de gran escala.
- Filtrado y revisión de razonamientos: dado un problema y una solución candidata, el modelo puede generar un bloque `examine` que actúe como revisor adversarial de la solución propuesta, integrándose en pipelines de control de calidad de datos sintéticos.
- Asistente conversacional de dominio lógico: con el formato `##USER:` y contexto largo, puede mantener conversaciones multi-turno sobre problemas de lógica y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB de pesos más la caché KV; con contexto completo de 40.960 tokens la caché KV puede añadir varios GB adicionales, por lo que se recomienda al menos 8-12 GB de VRAM para contextos largos.
- GPU recomendadas: H100 o A100 para entrenamiento (la model card indica H100 de Colab); para inferencia, GPUs con 8 GB o más son suficientes en BF16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores; en GPUs de 8 GB puede requerir cuantización o contextos reducidos.
- Opciones de despliegue: transformers (soporte nativo indicado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se documentan explícitamente llama.cpp, Ollama ni vLLM, aunque al ser un Qwen3ForCausalLM estándar en safetensors es compatible con las herramientas habituales del ecosistema.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DualMind | ~2,03B (1,7B efectivos) | 40.960 | Apache 2.0 | Razonamiento en tres fases con tokens de rol |
| Qwen3-1.7B | 1,7B | no disponible en esta ficha | Apache 2.0 | Modelo base de la cadena de destilacion |
| DiStil-Qwen3-1.7B-uncensored | 1,7B | no disponible en esta ficha | no disponible en esta ficha | Base directa de DualMind, SFT sin censura |
| Disctil-Qwen3-1.7B | 1,7B | no disponible en esta ficha | no disponible en esta ficha | Refinamiento DISC previo a DualMind |

La comparativa se limita a los eslabones de la propia cadena de destilación porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de 1,7B, puede generar derivaciones incorrectas; el bloque `examine` mitiga pero no elimina este riesgo, y no hay benchmarks publicados que cuantifiquen la tasa de error.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del inglés, idioma de los ejemplos de la model card.
- El modelo base es una variante "uncensored", lo que implica que las salvaguardas de contenido pueden ser reducidas; debe evaluarse antes de usarlo en producción orientada al público.
- La partición en bloques durante el entrenamiento se basó en heurísticas de detección de frases (con fallback 70/30), lo que puede introducir ruido en la estructura de los bloques aprendidos.
- La fundamentación teórica (Discrepancy Calculus) es una propuesta del propio autor sin validación externa conocida; no debe tratarse como resultado contrastado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- No hay información sobre sesgos conocidos ni sobre evaluación de seguridad.
- El modelo tiene 0 likes y 2.020 descargas en el momento de la consulta; es un proyecto de investigación con poca validación comunitaria.
- La model card menciona una siguiente iteración en entrenamiento; el estado actual puede quedar desactualizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo previo en la cadena: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/KK04/LogicInference_OA
- Dataset de la siguiente iteración: https://huggingface.co/datasets/Crownelius/Opus-4.6-Reasoning-3300x
- Perfil del autor (experimentos de colisión multi-arquitectura): https://huggingface.co/reaperdoesntknow
