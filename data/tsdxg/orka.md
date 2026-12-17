# TSDXG/Orka

## Resumen

Orka es un componente de investigación experimental publicado por TSDXG que implementa un Universal Transformer (UT) orientado a una tarea sintética de seguimiento de estado algorítmico: sustitución secuencial de símbolos. No es un modelo de lenguaje conversacional, sino un paquete de núcleos UT de 128 y 256 dimensiones, un codificador simbólico, un codebook aleatorio fijo y un adaptador experimental, distribuidos como tensores safetensors en ModelScope. El repositorio de Hugging Face actúa únicamente como puente de descarga, verificación (SHA256) y documentación; no contiene pesos.

El modelo base declarado es deepseek-ai/DeepSeek-V2-Lite-Chat, pero el paquete no incluye ese底座 ni pesos del mismo: el adaptador de estados ocultos, que sí depende de DeepSeek, es experimental y no superó su evaluación independiente. La relevancia del proyecto es metodológica: documenta resultados negativos y positivos bajo protocolos controlados (200 estructuras independientes, múltiples semillas de parada), lo que lo convierte en un caso de estudio sobre evaluación rigurosa de mecanismos de razonamiento en arquitecturas recurrentes.

El proyecto se distribuye bajo una licencia específica por componente ("orka-component-specific"), con código, paper y componentes sintéticos en Apache-2.0 y el adaptador de estados ocultos sujeto a las condiciones de licencia de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Universal Transformer (UT) con núcleos de 128 y 256 dimensiones; adaptador experimental sobre estados ocultos de DeepSeek-V2-Lite-Chat |
| Parametros totales | no disponible (el paper describe "aproximadamente el mismo número de parámetros" frente a DRN original, sin cifra concreta en la información proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tarea de sustitución secuencial sobre cadenas de símbolos; no se especifica ventana) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (según metadatos de la model card) |
| Licencia | orka-component-specific; código, paper y componentes sintéticos Apache-2.0; adaptador de estados ocultos bajo licencia de DeepSeek |
| Formato de pesos | safetensors (alojados en ModelScope, no en Hugging Face) |

## Arquitectura y entrenamiento

Orka se basa en un Universal Transformer, una variante de transformer con pesos compartidos entre capas y número variable de pasos de recurrencia, aplicada aquí a una tarea sintética de sustitución global de símbolos (por ejemplo, aplicar reglas A→B, B→C, C→D, D→E sobre una cadena de entrada). El paquete incluye núcleos UT de 128 y 256 dimensiones, un codificador simbólico, un codebook aleatorio fijo y un adaptador experimental que intenta conectar los estados ocultos de DeepSeek-V2-Lite-Chat con el mecanismo UT. Los detalles de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica destacable no es arquitectónica sino metodológica: el proyecto publica un protocolo de evaluación con 200 estructuras independientes, tres semillas de política de parada común y un único inicialización de entrenamiento, y documenta explícitamente resultados negativos (el adaptador independiente obtuvo 33/120 caracteres y 0/20 cadenas completas, sin superar el umbral predefinido). También se reportan diagnósticos de interfaz como el relleno de resultados en texto plano (20/20 cadenas completas) y un sesgo de probabilidad UT congelado (15/20 cadenas completas), que el propio paper distingue de una transferencia real de razonamiento. El informe técnico es empírico y no ha pasado revisión por pares ni se ha enviado a arXiv.

## Capacidades

- Resolución de la tarea sintética de sustitución secuencial de símbolos sobre cadenas de entrada, con reglas de reemplazo globales.
- Seguimiento de estado algorítmico mediante recurrencia compartida del Universal Transformer.
- Evaluación controlada con métricas exact-match sobre conjuntos de 200 estructuras independientes.
- Codificación simbólica mediante codebook aleatorio fijo incluido en el paquete.
- Adaptador experimental para estados ocultos de DeepSeek-V2-Lite-Chat (no apto para producción; no superó la evaluación independiente).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso general ni generación de texto libre.
- No es un modelo de chat: no debe cargarse con `AutoModelForCausalLM.from_pretrained` para conversación general.
- Capacidades multilingües limitadas a los metadatos en/zh del repositorio; no hay evidencia de uso lingüístico real.

## Casos de uso

- Investigación en arquitecturas recurrentes: el paquete permite reproducir el experimento de sustitución secuencial y comparar UT frente a DRN original bajo el mismo protocolo de parada, útil para estudiar cómo la recurrencia compartida afecta al seguimiento de estado.
- Estudio de evaluación rigurosa: los resultados negativos documentados (adaptador 33/120 caracteres, 0/20 cadenas) sirven como referencia para diseñar protocolos de blind test en proyectos de razonamiento algorítmico.
- Análisis de transferencia de representaciones: el adaptador experimental sobre estados ocultos de DeepSeek-V2-Lite-Chat permite investigar si las representaciones de un LLM pueden alinearse con un mecanismo UT, aunque los resultados reportados son negativos.
- Diagnóstico de interfaces de evaluación: los experimentos de relleno de texto plano (20/20) y sesgo de probabilidad congelado (15/20) ilustran cómo distinguir una ganancia real de una fuga de información por la interfaz.
- Docencia y formación: el código de descarga, verificación SHA256 y carga (`download_orka.py`, `orka_components.OrkaBundle`) es un ejemplo práctico de empaquetado reproducible de componentes de investigación.
- Benchmarking de mecanismos de parada: las tres semillas de política de parada común permiten estudiar la sensibilidad de los resultados a la política de terminación en tareas de estado algorítmico.

## Benchmarks y rendimiento

| Experimento | Resultado | Condiciones / límites |
|---|---|---|
| UT aprox. mismo nº de parámetros vs DRN original | 74,67 % / 12,83 % exact | 200 estructuras independientes, tres semillas de parada, una sola inicialización de entrenamiento |
| Cuello de botella de ruido sintético | k128: 197/200; k256: 200/200 | No son estados ocultos reales de DeepSeek; el mismo conjunto de monitorización se usó en los pasos 500 y 1000 |
| Adaptador independiente en blind test | 33/120 caracteres, 0/20 cadenas completas (nativo: 27/120) | No superó el umbral predefinido; intervalo pareado cruza 0 |
| Relleno de resultados en texto plano | 20/20 cadenas completas | Diagnóstico de interfaz; la respuesta conocida la aporta un UT externo |
| Diferencia de profesor en la misma posición | 0/20 cadenas, 30/120 caracteres | Sin beneficio conductual en esta ronda |
| Sesgo de probabilidad UT congelado | 15/20 cadenas, 115/120 caracteres | Distribución de respuestas externa auxiliar; no implica que el modelo principal aprenda a razonar |

Las 20 preguntas más recientes estuvieron en el conjunto de entrenamiento del adaptador antiguo; el paper distingue explícitamente este diagnóstico de interfaz del blind test independiente. H2 no se ejecutó por incompatibilidad de dimensiones y no se registra como 0. El histórico completo de resultados negativos, protocolos y limitaciones está en el informe técnico.

## Requisitos de hardware

- VRAM estimada: no disponible. Los núcleos UT de 128 y 256 dimensiones son componentes pequeños, pero la información proporcionada no incluye cifras de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el paquete no publica requisitos de inferencia.
- Opciones de despliegue: descarga y carga mediante `download_orka.py` y `orka_components.OrkaBundle` desde ModelScope; no hay soporte nativo de GGUF, vLLM, llama.cpp, Ollama ni TGI, ni servicio de inferencia gestionado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orka (TSDXG) | no disponible | no disponible | 74,67 % exact en sustitución secuencial (UT vs DRN 12,83 %) | orka-component-specific | Pesos en ModelScope; repo HF solo como puente |
| DeepSeek-V2-Lite-Chat (modelo base declarado) | no disponible en la información proporcionada | no disponible | no disponible | licencia DeepSeek | Hugging Face |
| DRN original (referencia del paper) | aprox. igual a UT | no disponible | 12,83 % exact en la misma tarea | no disponible | no disponible |

No se dispone de datos suficientes para comparar Orka con alternativas de la misma categoría (Universal Transformers aplicados a tareas algorítmicas) más allá de la referencia interna al DRN original.

## Limitaciones y advertencias

- No es un modelo de chat ni un LLM de propósito general: no debe usarse con `AutoModelForCausalLM.from_pretrained` para conversación.
- El adaptador experimental no superó su evaluación independiente (33/120 caracteres, 0/20 cadenas) y su intervalo pareado cruza 0; no es apto para producción.
- Los resultados de relleno de texto plano y sesgo de probabilidad congelado no demuestran transferencia de razonamiento: son diagnósticos de interfaz con respuestas ya calculadas.
- Las 20 preguntas más recientes estuvieron en el conjunto de entrenamiento del adaptador antiguo; existe riesgo de sobreestimación si se usan como benchmark.
- El cuello de botella de ruido sintético no corresponde a estados ocultos reales de DeepSeek y el mismo conjunto de monitorización se reutilizó en los pasos 500 y 1000.
- H2 no se ejecutó por incompatibilidad de dimensiones y no debe interpretarse como resultado nulo.
- El informe técnico es empírico, no revisado por pares ni publicado en arXiv.
- Licencia por componente: el código, paper y componentes sintéticos son Apache-2.0, pero el adaptador de estados ocultos queda sujeto a la licencia de DeepSeek; no se puede relicenciar todo el paquete como Apache-2.0.
- El底座 DeepSeek-V2-Lite-Chat no se distribuye con el paquete y debe obtenerse por separado de su repositorio upstream.
- Sesgos conocidos y riesgo de alucinación: no aplicables en el sentido habitual de un LLM, pero no hay evaluación de sesgos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TSDXG/Orka
- Pesos en ModelScope: https://www.modelscope.cn/models/bilitsdxg/Orka
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat
- Licencia del proyecto: https://huggingface.co/TSDXG/Orka/blob/main/LICENSE
- Aviso y licencias por componente: https://huggingface.co/TSDXG/Orka/blob/main/NOTICE.md
- Licencia DeepSeek para el adaptador: https://huggingface.co/TSDXG/Orka/blob/main/licenses/DeepSeek-LICENSE.txt
- Informe técnico (PDF): https://huggingface.co/TSDXG/Orka/blob/main/paper/Orka_Technical_Report.pdf
- Informe técnico (Markdown): https://huggingface.co/TSDXG/Orka/blob/main/paper/Orka_Technical_Report.md
- Catálogo de historia y evidencias: https://huggingface.co/TSDXG/Orka/blob/main/HISTORY_CATALOG.md
- Resultados experimentales: https://huggingface.co/TSDXG/Orka/blob/main/evidence/results.json
- Manifiesto de pesos SHA256: https://huggingface.co/TSDXG/Orka/blob/main/weights_manifest.json
- Metadatos de ModelScope: https://huggingface.co/TSDXG/Orka/blob/main/modelscope.json
- Documentación de arquitectura (histórica): https://huggingface.co/TSDXG/Orka/blob/main/ARCHITECTURE.md
- Registro de experimentos (histórico): https://huggingface.co/TSDXG/Orka/blob/main/EXPERIMENTS.md
- Métricas Core RL20: https://huggingface.co/TSDXG/Orka/blob/main/core-rl20-metrics.json
- Métricas de un solo carácter: https://huggingface.co/TSDXG/Orka/blob/main/singlechar-rl20-metrics.json
