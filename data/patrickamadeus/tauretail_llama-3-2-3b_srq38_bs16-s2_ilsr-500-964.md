# patrickamadeus/tauretail_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.964

## Resumen

tauretail_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.964 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en tareas de agente para el dominio retail del benchmark tau-bench, es decir, interacciones multi-turno en las que el modelo actúa como agente que consulta y modifica el estado de un sistema de comercio (pedidos, devoluciones, inventario) mediante llamadas a herramientas. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación sobre entrenamiento de agentes.

El nombre del repositorio codifica la receta de entrenamiento: benchmark `tauretail`, modelo base Llama-3.2-3B, brazo experimental `SRq38`, batch efectivo de 16 filas por paso, y una etapa de entrenamiento etiquetada `ILSR` que va del paso 500 al 964. El peso publicado es un snapshot tomado en el paso 500 de una programación de 964 pasos, por lo que no representa el modelo final del experimento sino un estado intermedio.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de ajuste fino de Llama-3.2-3B para agentes con tool calling en dominios transaccionales; por otro, ilustra una convención de nomenclatura y trazabilidad de experimentos (configuración exacta, hashes de dataset y commit de git incluidos en `resume/`) que resulta útil como referencia para reproducibilidad. El modelo tiene 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; el modelo base soporta más, pero no se documenta aquí) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (heredados del modelo base Llama-3.2-3B-Instruct, sin evaluación específica en esta ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa de entrenamiento | ILSR, paso 500 de 964 (snapshot intermedio) |
| Tamaño del repositorio | 7,2 GB |
| Descargas | 26 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros, un transformer decoder-only con atención causal estándar y 3.606.752.256 parámetros totales. No hay modificaciones arquitectónicas documentadas: se trata de un ajuste fino completo (full fine-tune, no LoRA) de todos los pesos del modelo base. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, programación coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 2.

Los datos de entrenamiento de la etapa ILSR combinan dos fuentes: 4.838 trayectorias de retail del dataset APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente; y 2.860 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y sus resultados reales, filtradas con el propio modelo base. En total son 7.698 filas, lo que equivale a 1,04 épocas en 964 pasos con batch efectivo de 16. El snapshot publicado corresponde al paso 500, es decir, a mitad de la programación. La innovación metodológica destacable no está en la arquitectura sino en el pipeline: generación de trayectorias sintéticas, replay en el entorno tau-bench, filtrado por resultados reales y filas de reflexión derivadas de las alternativas del propio modelo.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama-3.2-3B-Instruct.
- Tool calling y function calling en el contexto del dominio retail de tau-bench: consulta y modificación de pedidos, devoluciones, inventario y datos de cliente.
- Razonamiento agéntico de varios pasos: el protocolo de evaluación usa 30 pasos de agente por tarea.
- Seguimiento de instrucciones y políticas de negocio específicas del entorno tau-bench retail.
- Capacidad de reflexión sobre alternativas de acción, inducida por las 2.860 filas de reflexión del dataset de entrenamiento.
- Capacidades multilingües: no evaluadas de forma específica en esta ficha; se heredan del modelo base.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido más allá del heredado del base.

## Casos de uso

- Agente de atención al cliente en comercio electrónico: el modelo puede gestionar conversaciones multi-turno con un cliente simulado y ejecutar acciones sobre el estado del sistema (cancelar pedidos, tramitar devoluciones) mediante tool calling, que es exactamente el escenario para el que fue entrenado en tau-bench retail.
- Automatización de back-office de devoluciones: dado un pedido y una política de devolución, el agente consulta el estado, verifica elegibilidad y emite la acción correspondiente, con trazabilidad de cada paso.
- Evaluación de pipelines de agentes: sirve como modelo de referencia para comparar estrategias de entrenamiento (el propio nombre codifica el brazo experimental) en entornos de simulación con recompensa verificable.
- Generación de datos sintéticos de interacción: sus trayectorias pueden usarse para aumentar datasets de entrenamiento de agentes en dominios transaccionales, dado que el pipeline original ya emplea APIGen-MT-5k y replay.
- Prototipado de asistentes con herramientas en pymes: al ser un modelo de 3B parámetros, puede desplegarse en infraestructura modesta para validar flujos de tool calling antes de invertir en modelos mayores.
- Investigación en reproducibilidad de experimentos: el repositorio incluye `resume/` con configuración exacta, hashes de dataset y commit de git, lo que lo convierte en un artefacto útil para estudiar la trazabilidad de ajustes finos.

## Benchmarks y rendimiento

El único resultado publicado en la información disponible es la evaluación en tau-bench retail sobre las 115 tareas de test, con 4 ensayos (pass^1 y pass^4), 30 pasos de agente, temperatura 0 para el agente y un cliente simulado local Qwen3.8-27B-FP8 (decisión D-140).

| Benchmark | Metrica | Resultado |
|---|---|---|
| tau-bench retail (115 tareas test) | success (pesos en el update 500 de 964) | 26,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible. Tampoco se ofrece la comparación con el modelo base ni con el checkpoint final de 964 pasos, por lo que no es posible determinar la ganancia atribuible al ajuste fino con los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 9-11 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, unos 2 GB de pesos, aunque no se publican cuantizaciones oficiales y habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para serving de producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y pruebas en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16, y en tarjetas de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (estos dos últimos requieren convertir los safetensors a GGUF), además de transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.964 | 3,6B | 4.096 (entrenamiento) | Agente retail (tau-bench) | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B-FP8 (usado como cliente y generador de reflexiones) | 27B | no disponible | Propósito general | no disponible | no disponible |
| Modelos de agente tau-bench de referencia | no disponible | no disponible | Agente retail | no disponible | no disponible |

La comparación directa más relevante es con el modelo base Llama-3.2-3B-Instruct: mismo tamaño y licencia, pero sin especialización en tool calling para retail y con una ventana de contexto nominal mucho mayor (128K frente a los 4.096 tokens usados aquí en entrenamiento). No se dispone de resultados de tau-bench para el modelo base en esta información, por lo que no puede cuantificarse la mejora.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 964), no el modelo final del experimento; su rendimiento puede ser inferior al del estado final de la programación.
- El resultado de 26,1 en tau-bench retail es un valor de éxito absoluto sin referencia del modelo base ni de alternativas, por lo que no permite concluir sobre la calidad relativa.
- Especialización estrecha: está entrenado para el dominio retail de tau-bench y puede degradarse fuera de ese entorno o en tareas de propósito general.
- La longitud de contexto efectiva está limitada a 4.096 tokens por el entrenamiento, aunque el base soporte más; usarlo con contextos mayores no está validado.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en la invención de identificadores de pedidos, políticas o estados del sistema.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del dataset sintético APIGen-MT-5k y las reflexiones generadas por Qwen3.8-27B-FP8.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos de la Llama 3.2 Community License antes de un despliegue en producción.
- El repositorio no incluye el estado del optimizador ni cuantizaciones oficiales; solo pesos en safetensors y la carpeta `resume/` con la configuración.
- No hay evaluación multilingüe ni de seguridad publicada; el uso en producción requeriría evaluaciones adicionales.
- El pipeline de datos depende de un cliente simulado (Qwen3.8-27B-FP8) y de decisiones internas del proyecto (D-140), lo que dificulta la reproducción externa sin acceso al repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.964
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama del experimento: repro/srreal (referenciada en la model card)
- Documentación interna citada: report/DESIGN.md, report/DECISIONS.md (D-107, D-108, D-140), HF_UPLOAD.md
- Benchmark tau-bench: no se proporciona enlace directo en la información disponible
- Dataset APIGen-MT-5k: no se proporciona enlace directo en la información disponible
