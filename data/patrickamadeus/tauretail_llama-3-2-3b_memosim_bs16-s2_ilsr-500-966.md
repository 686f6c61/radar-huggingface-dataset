# patrickamadeus/tauretail_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.500.966

## Resumen

tauretail_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.500.966 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación sobre agentes conversacionales en el dominio del comercio minorista (retail), entrenado específicamente para la resolución de tareas del benchmark tau-bench retail. El nombre codifica toda la configuración del entrenamiento: brazo experimental MemoSim, batch efectivo de 16 filas por paso, y un snapshot en el paso 500 de un schedule de 966 pasos.

El modelo parte de la arquitectura Llama 3.2 de Meta (transformer decoder-only denso, 3.606.752.256 parámetros reales según los pesos safetensors) y conserva la licencia llama3.2. El ajuste se realizó con LlamaFactory mediante SFT (supervised fine-tuning) completo, sin RLHF ni DPO, sobre un conjunto de datos de trayectorias de agentes en tau-bench retail combinadas con filas de reflexión generadas por un modelo Qwen3.8-27B-FP8.

Su relevancia es acotada y experimental: se publica como material reproducible de un estudio sobre simulación de memoria (MemoSim) en agentes, con pesos únicamente y sin estado del optimizador. No es un modelo pensado para uso general en producción, sino para investigar el comportamiento de agentes de retail y reproducir resultados del proyecto imagined-experience.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin documentar en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 2. El batch efectivo es de 16 filas por paso de optimización.

El dataset de la etapa ILSR combina dos componentes: 4.838 trayectorias de retail del conjunto APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente (decisión D-140); y 2.878 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base. En total son 7.716 filas, lo que equivale a 1,04 épocas en el paso 500. El checkpoint publicado corresponde al paso 500 de un schedule de 966 pasos, es decir, un snapshot intermedio y no el modelo final. No se documenta ninguna innovación arquitectónica propia: la novedad del experimento reside en el brazo MemoSim y en la metodología de datos, no en la arquitectura.

## Capacidades

- Generación de texto y razonamiento conversacional en el dominio del comercio minorista, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en tau-bench retail: interacción multi-turno con un cliente simulado y uso de herramientas del entorno retail.
- Razonamiento de múltiples pasos orientado a la resolución de tareas (hasta 30 pasos de agente documentados en la evaluación).
- Seguimiento de instrucciones y formato de conversación del modelo base (chat template de Llama 3.2 Instruct).
- Capacidades multilingües: no documentadas en la model card; se asumen las del modelo base, sin garantía.
- Tool calling / function calling: no documentado explícitamente en la model card; la evaluación en tau-bench implica uso de herramientas del entorno, pero no se detalla el mecanismo.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre agentes de retail: reproducción de los resultados de tau-bench retail (115 tareas de test, 4 ensayos, éxito 28,9 en el paso 500) para estudiar el efecto del brazo MemoSim y de las filas de reflexión en el comportamiento del agente.
- Estudio de simulación de memoria en agentes: análisis de cómo las filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) y sus resultados simulados influyen en las decisiones del agente de 3B parámetros.
- Experimentos de ajuste fino completo en dominios verticales: el checkpoint sirve como referencia de un pipeline LlamaFactory SFT con dataset pequeño (7.716 filas) y schedule corto (966 pasos), útil para comparar metodologías de entrenamiento.
- Evaluación de checkpoints intermedios: al ser un snapshot en el paso 500 de 966, permite estudiar la evolución del rendimiento a lo largo del entrenamiento y el sobreajuste temprano.
- Docencia y divulgación sobre agentes conversacionales: caso real de un agente de dominio restringido con datos sintéticos y evaluación en un benchmark estándar.
- Base para experimentos de destilación o comparación de brazos: el nombre codifica el brazo (MemoSim) y la configuración, lo que facilita comparaciones controladas con otros checkpoints del mismo proyecto.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| tau-bench retail (115 tareas de test, 4 ensayos, pass^1/pass^4, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8) | Pesos en el update 500 de 966 | Éxito 28,9 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 8-10 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB de pesos (no se publican cuantizaciones oficiales, pero el modelo base dispone de conversiones GGUF de la comunidad).
- GPU recomendadas: A100, H100 o L40S para despliegue concurrente; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante); en cuantización 4 bits, en GPUs con 4-6 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se respete el chat template de Llama 3.2 Instruct.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 3B, se espera un throughput alto en GPUs modernas, pero no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 (entrenamiento) | Agente retail (tau-bench), checkpoint intermedio | llama3.2 | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B-FP8 (usado como cliente/generador de reflexiones) | 27B | no disponible | Propósito general, mayor capacidad | no disponible | Referenciado en el experimento, no como comparación directa |

La comparación directa con el modelo base es la más relevante: este checkpoint está especializado en tau-bench retail y pierde, previsiblemente, generalidad y longitud de contexto efectiva frente a Llama-3.2-3B-Instruct. No se dispone de resultados comparables de otros modelos de 3B en tau-bench retail en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 966, por lo que no representan el modelo final del experimento y su rendimiento puede mejorar o degradar en pasos posteriores.
- Dominio muy restringido: entrenado exclusivamente con trayectorias de retail de tau-bench; su comportamiento fuera de ese dominio no está evaluado y probablemente sea deficiente.
- Dataset pequeño y sintético: 7.716 filas, con 2.878 filas de reflexión generadas por otro modelo (Qwen3.8-27B-FP8), lo que introduce dependencia de la calidad y sesgos de ese generador.
- Riesgo de alucinación: alto en tareas fuera del dominio de entrenamiento; incluso dentro de tau-bench, el éxito es del 28,9, lo que implica un 71,1 de fallo.
- Idiomas: no documentados; se heredan del modelo base sin verificación específica.
- Contexto efectivo limitado a 4.096 tokens por el entrenamiento, aunque el modelo base soporte 128K.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue productivo.
- Sin estado del optimizador ni pipeline declarado: no es un modelo listo para producción ni para uso general; su finalidad es la reproducibilidad de un experimento de investigación.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset sintético de retail.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.500.966
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Documentación de decisiones y diseño del proyecto: report/DESIGN.md y report/DECISIONS.md (D-107, D-108, D-140) en el repositorio anterior
- Convención de nombres y campos de subida: HF_UPLOAD.md en el repositorio anterior
- Benchmark tau-bench: no se proporciona enlace directo en la información disponible
- Dataset APIGen-MT-5k: no se proporciona enlace directo en la información disponible
