# patrickamadeus/tauretail_Llama-3.2-3B_SRreal_bs16-s2_ILSR.952.952

## Resumen

tauretail_Llama-3.2-3B_SRreal_bs16-s2_ILSR.952.952 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus dentro de un proyecto de investigación sobre "experiencia imaginada" (imagined-experience) y auto-reflexión. El modelo está especializado en tareas de agente para el dominio retail del benchmark tau-bench, y su nombre codifica de forma explícita todo el linaje de entrenamiento: benchmark (tauretail), modelo base (Llama-3.2-3B), brazo experimental (SRreal, self-reflection con reflexiones generadas por el propio Llama-3.2-3B), batch efectivo (16 filas por paso) y el estado del checkpoint (etapa ILSR completada en el paso 952 de 952).

El problema que aborda es el de mejorar el comportamiento de un agente conversacional de 3B parámetros en tareas de atención al cliente retail multi-turno, mediante entrenamiento supervisado sobre trayectorias expertas (APIGen-MT-5k) combinadas con filas de reflexión generadas por el propio modelo base a partir de alternativas y resultados reales. Es relevante ahora porque documenta una receta reproducible de bajo coste (SFT con LlamaFactory, full fine-tune, 2 épocas sobre 7.612 filas) para dotar a modelos pequeños de capacidades agénticas en dominios concretos, con resultados medidos en tau-bench retail.

El modelo tiene 3.606.752.256 parámetros reales según los pesos safetensors (7,2 GB en el repositorio), una longitud máxima de entrenamiento de 4.096 tokens y se distribuye bajo licencia Llama 3.2. Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la ficha, orientado a reproducibilidad experimental más que a uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune completo del Instruct) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantización | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del base Llama-3.2-3B-Instruct, sin declaración explícita) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros. Sobre esta base se aplica un ajuste fino completo (no LoRA) con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 2. El batch efectivo es de 16 filas por actualización de optimizador.

El entrenamiento consta de una única etapa documentada, ILSR (expert + reflection rows, shuffled together), que alcanza el paso 952 de 952, equivalente a 2,00 épocas sobre 7.612 filas. El dataset combina 4.838 trayectorias retail de APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente (decisión D-140), más 2.774 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct base a partir de las alternativas del modelo y sus resultados reales, filtradas con el modelo base. La innovación metodológica es el uso de "experiencia imaginada" y auto-reflexión (brazo SRreal, prompt B.1 del paper) para enriquecer el SFT con señales de corrección derivadas de los propios errores del modelo.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en el dominio retail.
- Ejecución de tareas agénticas de atención al cliente: consultas de pedidos, devoluciones, cambios, cancelaciones y similares, dentro del entorno tau-bench retail.
- Tool calling / function calling implícito en el protocolo de agente de tau-bench (el agente invoca herramientas del entorno retail).
- Razonamiento multi-paso con hasta 30 pasos de agente por tarea (configuración de evaluación declarada).
- Auto-reflexión entrenada: el modelo ha visto filas de reflexión sobre sus propias alternativas y resultados reales, lo que puede favorecer la corrección de errores en interacciones posteriores.
- Capacidades multilingües: no disponibles de forma explícita; hereda las del base Llama-3.2-3B-Instruct.
- No se declaran capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Atención al cliente automatizada en retail: el modelo puede gestionar conversaciones multi-turno de gestión de pedidos y devoluciones con hasta 30 pasos de agente, aprovechando su entrenamiento específico sobre trayectorias tau-bench retail.
- Agente de soporte postventa: integrado en un orquestador que exponga las herramientas de pedidos y devoluciones, el modelo decide qué herramienta invocar en cada turno siguiendo el protocolo aprendido en las trayectorias APIGen-MT-5k.
- Investigación en aprendizaje por auto-reflexión: sirve como artefacto reproducible para estudiar si las filas de reflexión generadas por el propio modelo mejoran el éxito en tareas agénticas frente a SFT solo con trayectorias expertas.
- Baseline para experimentos de experiencia imaginada: al estar etiquetado con brazo SRreal y checkpoint exacto, permite comparar contra otros brazos del mismo proyecto (github.com/patrickamadeus/imagined-experience) en igualdad de condiciones.
- Evaluación de agentes pequeños en tau-bench: útil para medir el techo de un modelo de 3B en tareas retail y calibrar expectativas antes de escalar a modelos mayores.
- Generación de datos sintéticos de diálogo retail: el modelo puede producir trayectorias plausibles para aumentar datasets de entrenamiento, siempre con revisión humana por el riesgo de alucinación.
- Prototipado de bajo coste en local: con 3,6B parámetros y pesos bf16 de 7,2 GB, es viable en GPUs de consumo para pruebas de concepto de agentes retail antes de desplegar modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Configuración |
|---|---|---|---|
| tau-bench retail | success (pass^1) | 25,7 | 115 tareas de test, 4 trials, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8, pesos en el update 952 de 952 |

El autor declara además la métrica pass^4 en la configuración de evaluación, pero no se proporciona su valor numérico en la información disponible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 9 y 12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican pesos cuantizados, habría que generarlos).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a máxima longitud de contexto y batches grandes; RTX 4090 (24 GB) para inferencia bf16 holgada; RTX 3090/4080 (16-24 GB) también suficiente en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y transformers con accelerate.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRreal | 3,6B | 4.096 (entrenamiento) | Agente retail tau-bench | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Propósito general | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Propósito general | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K | Propósito general | MIT | Hugging Face |

La comparación directa con el base Llama-3.2-3B-Instruct en tau-bench retail no está disponible en la información proporcionada, por lo que no puede cuantificarse la mejora atribuible al fine-tune. Frente a alternativas de propósito general, este modelo sacrifica contexto nativo (4.096 frente a 32K-128K) y generalidad a cambio de especialización en el dominio retail.

## Limitaciones y advertencias

- Especialización estrecha: entrenado exclusivamente sobre trayectorias retail de tau-bench; su rendimiento fuera de ese dominio no está medido y probablemente sea inferior al del base.
- Contexto limitado a 4.096 tokens en entrenamiento, muy por debajo de los 128K nativos del Llama-3.2-3B-Instruct; usarlo con contextos mayores puede degradar el comportamiento.
- Riesgo de alucinación en tool calling: como todo agente pequeño, puede invocar herramientas con argumentos incorrectos o inventar identificadores de pedido; requiere validación en producción.
- Sesgos: no documentados por el autor; hereda los del base Llama-3.2-3B-Instruct, sin evaluación específica de sesgo en la información disponible.
- Licencia Llama 3.2: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución "Built with Llama", límite de 700 millones de usuarios mensuales para licenciatarios que no sean titulares de la licencia de Meta); revisar los términos completos antes de desplegar.
- Artefacto de investigación: 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados; no hay garantía de mantenimiento ni soporte.
- Evaluación dependiente de configuración: el resultado de 25,7 en tau-bench retail se obtuvo con un cliente simulado concreto (Qwen3.8-27B-FP8) y temperatura 0; no es directamente comparable con otras evaluaciones que usen otro cliente.
- El checkpoint corresponde a un schedule completado (952 de 952), pero el nombre incluye la convención de estados intermedios; verificar que los pesos descargados coinciden con la etapa final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRreal_bs16-s2_ILSR.952.952
- Repositorio del proyecto imagined-experience: https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción: https://github.com/patrickamadeus/imagined-experience/tree/repro/srreal
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Benchmark tau-bench: https://github.com/sierra-research/tau-bench
- Dataset APIGen-MT-5k: no disponible como enlace directo en la información proporcionada
