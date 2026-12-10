# patrickamadeus/tauretail_Llama-3.2-3B_SRreal_bs16_ILSR.952.952

## Resumen

tauretail_Llama-3.2-3B_SRreal_bs16_ILSR.952.952 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en tareas de agente para el dominio retail, concretamente en el benchmark tau-bench retail, y forma parte de un experimento de investigación sobre "experiencia imaginada" (imagined-experience) y autorreflexión (self-reflection) aplicada al entrenamiento de agentes.

El nombre del modelo codifica su procedimiento de entrenamiento: benchmark tauretail, modelo base Llama-3.2-3B, brazo experimental SRreal (self-reflection con reflexiones generadas por el propio Llama-3.2-3B), batch efectivo de 16 filas, y una única etapa de entrenamiento ILSR completada hasta el paso 952 de 952 (dos épocas sobre 7.612 filas). El entrenamiento combina trayectorias de agente del dataset APIGen-MT-5k retail con filas de reflexión generadas por el modelo base.

Se trata de un artefacto de investigación con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB en formato safetensors. No cuenta con descargas ni likes en el momento de la consulta, y su relevancia es fundamentalmente experimental: explora si las reflexiones autogeneradas por el modelo mejoran el rendimiento de agentes en entornos de herramientas (tool calling) dentro del dominio retail.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, con 3.606.752.256 parámetros, inicializado desde meta-llama/Llama-3.2-3B-Instruct. El ajuste fino es completo (no LoRA ni adaptadores), realizado con LlamaFactory en precisión bf16, optimizador paged AdamW de 8 bits, learning rate 1e-5, schedule coseno con 3% de warmup, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consta de una única etapa denominada ILSR (paso 952 de 952, equivalente a 2,00 épocas sobre 7.612 filas) con batch efectivo de 16 filas por actualización del optimizador. El dataset mezcla y baraja dos componentes: 4.838 trayectorias de agente retail del dataset APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por cada respuesta del agente; y 2.774 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct base a partir de las alternativas del modelo base y sus resultados reales, filtradas también con el modelo base. La innovación metodológica es el uso de "reflexiones" autogeneradas por el modelo (self-reflection) como datos de entrenamiento supervisado, en el marco de la línea de investigación "imagined-experience" del autor.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el dominio retail: el modelo fue entrenado específicamente sobre trayectorias de tau-bench retail, con llamadas a herramientas y respuestas de agente paso a paso.
- Tool calling / function calling en el contexto del benchmark tau-bench retail (interacción con APIs de dominio retail).
- Razonamiento multi-paso orientado a agentes: el entrenamiento incluye trayectorias completas con hasta 30 pasos de agente.
- Autorreflexión: el modelo fue entrenado con filas de reflexión, lo que puede favorecer la reconsideración de alternativas ante resultados negativos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles; el modelo base Llama-3.2-3B-Instruct es solo texto.

## Casos de uso

- Agente de atención al cliente en retail: el modelo puede gestionar conversaciones multi-turno con llamadas a herramientas (consultar pedidos, procesar devoluciones, cambiar direcciones) en el entorno tau-bench retail, para el que fue entrenado de forma específica.
- Automatización de flujos de posventa: integrado como agente que interpreta la petición del cliente, invoca las APIs de retail correspondientes y verifica el resultado antes de responder, aprovechando las trayectorias de entrenamiento con resultados reales.
- Evaluación de metodologías de self-reflection: sirve como artefacto de referencia para investigadores que quieran reproducir o comparar el efecto de las reflexiones autogeneradas en el rendimiento de agentes.
- Prototipado de agentes con tool calling en local: al ser un modelo de 3B parámetros, puede desplegarse en hardware modesto para experimentar con pipelines de agente antes de escalar a modelos mayores.
- Generación de datos sintéticos de trayectorias: el modelo puede producir trayectorias de agente retail que sirvan como datos de entrenamiento o de aumento para otros modelos del mismo dominio.
- Investigación sobre alineación de agentes: permite estudiar cómo el ajuste fino supervisado con reflexiones afecta al comportamiento del agente en tareas con recompensa verificable (éxito de la tarea en tau-bench).
- Base para ajustes posteriores en dominios de herramientas: al ser un fine-tune completo sobre Llama-3.2-3B-Instruct, puede servir como punto de partida para especializaciones adicionales en otros dominios de API.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| tau-bench retail (115 tareas de test, 4 trials, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8) | pass^1 | 25,9 |

El resultado de 25,9 corresponde a los pesos en la actualización 952 de 952. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para los pesos (3,6B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 10-12 GB de VRAM para contexto completo de 4.096 tokens.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits: alrededor de 2 GB, aunque no se publican versiones GGUF oficiales.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en bf16; para despliegue en producción se recomienda A100, H100 o L40S.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en bf16; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF, no publicada), así como transformers con LlamaFactory.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento tau-bench retail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRreal_bs16_ILSR.952.952 | 3,6B | 4.096 (entrenamiento) | pass^1 25,9 | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k (nativo) | no disponible en esta ficha | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,1B | 32k | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más relevante para evaluar el efecto del ajuste fino, pero no se dispone del resultado de tau-bench retail del Llama-3.2-3B-Instruct sin ajustar en la información proporcionada, por lo que no puede cuantificarse la mejora.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente de sus resultados.
- El resultado de tau-bench retail (25,9 pass^1) se obtuvo con un cliente simulado concreto (Qwen3.8-27B-FP8) y una configuración específica (4 trials, 30 pasos, temperatura 0); no es directamente comparable con otras evaluaciones sin replicar esa configuración.
- Dominio muy restringido: entrenado exclusivamente sobre trayectorias retail de tau-bench y reflexiones asociadas; su rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: como todo modelo de 3B parámetros, puede generar llamadas a herramientas inexistentes o argumentos incorrectos; el ajuste fino no elimina este riesgo.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los sesgos de Llama-3.2-3B-Instruct.
- Idiomas soportados: no disponibles; el modelo base soporta varios idiomas, pero el ajuste fino se realizó sobre datos en inglés presumiblemente (no confirmado).
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse la licencia de Meta antes de cualquier uso en producción.
- Longitud de contexto de entrenamiento de 4.096 tokens: aunque el modelo base soporta contextos mayores, el ajuste fino se realizó con esa longitud, por lo que el comportamiento más allá de ese límite no está garantizado.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ) ni pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRreal_bs16_ILSR.952.952
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Documentación de decisiones del proyecto: report/DECISIONS.md (D-107, D-108)
- Documento de diseño del proyecto: report/DESIGN.md (Amendment 2026-11-30)
- Convención de nombres: HF_UPLOAD.md en el repositorio del proyecto
