# patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16-s2_ILSR.500.960

## Resumen

tauretail_Llama-3.2-3B_Shuffled_bs16-s2_ILSR.500.960 es un ajuste fino completo (full fine-tune) del modelo instructivo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en tareas de agente conversacional para el dominio retail, concretamente el benchmark tau-bench retail, donde el agente debe resolver peticiones de clientes (devoluciones, cambios, consultas de pedidos) interactuando con herramientas y un cliente simulado a lo largo de múltiples turnos.

El checkpoint corresponde al paso 500 de un schedule de 960 pasos de entrenamiento supervisado (SFT), lo que equivale aproximadamente a 1,04 épocas sobre un conjunto de 7.669 filas. El nombre codifica la configuración experimental: arm "Shuffled", batch efectivo de 16 filas por paso y una etapa denominada ILSR (expert + reflection rows) que mezcla trayectorias de retail con filas de reflexión generadas por un modelo Qwen3.8-27B-FP8. Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

Su relevancia es acotada: se trata de un snapshot intermedio de un experimento de ajuste fino orientado a agentes, con licencia Llama 3.2 y un rendimiento declarado de 27,4 en la métrica de éxito de tau-bench retail (115 tareas de test, 4 ensayos, pass^1 y pass^4). No incluye el estado del optimizador ni documentación de uso general fuera del dominio retail.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del modelo base: no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta multilingüe, pero la model card no lo declara para este ajuste) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parámetros, y se somete a un ajuste fino completo (no LoRA ni QLoRA) mediante LlamaFactory SFT. La configuración de entrenamiento es: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 2. El batch efectivo es de 16 filas por paso, y cada paso equivale a una actualización del optimizador.

Los datos de la etapa ILSR combinan dos fuentes: 4.838 trayectorias de retail del dataset APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente; y 2.831 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y los resultados reales, mezcladas entre estados y filtradas con el propio modelo base. El total son 7.669 filas, sobre las que el checkpoint del paso 500 representa 1,04 épocas. El estado del optimizador no se publica; el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en el dominio de atención al cliente retail.
- Ejecución de tareas de agente con tool calling: el entrenamiento se basa en trayectorias de tau-bench, que requieren invocar herramientas de consulta y modificación de pedidos.
- Razonamiento multi-paso: el agente opera con hasta 30 pasos por episodio en la evaluación declarada.
- Capacidad de reflexión destilada: las filas de reflexión generadas por Qwen3.8-27B-FP8 introducen ejemplos de autoexamen y corrección de alternativas.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generación general, código básico, multilingüismo), aunque no se documentan ni se evalúan en esta ficha.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Agente de atención al cliente retail: el modelo está entrenado específicamente sobre trayectorias de tau-bench retail, por lo que puede gestionar conversaciones multi-turno con un cliente simulado, consultar el estado de pedidos y ejecutar devoluciones o cambios mediante tool calling.
- Evaluación de pipelines de agentes: sirve como checkpoint de referencia para medir el efecto de distintas estrategias de mezcla de datos (arm Shuffled) en el éxito de tareas de agente, con una métrica declarada de 27,4 en tau-bench retail.
- Investigación en destilación de reflexión: las filas de reflexión generadas por Qwen3.8-27B-FP8 permiten estudiar cómo la destilación de razonamiento de un modelo mayor afecta a un modelo de 3B en tareas de agente.
- Reproducción de experimentos: el directorio `resume/` con configuración, hashes y commit de git facilita la replicación del entrenamiento en el repositorio github.com/patrickamadeus/imagined-experience.
- Prototipado de asistentes de comercio electrónico: con 3,6B parámetros y pesos en bf16, el modelo se puede desplegar en una GPU consumer para pruebas de concepto de flujos de devolución y consulta de pedidos.
- Baseline para comparativas de ajuste fino: al ser un snapshot intermedio (paso 500 de 960), es útil para analizar la evolución del rendimiento a lo largo del entrenamiento frente al checkpoint final.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Condiciones |
|---|---|---|---|
| tau-bench retail | success (pass^1, pass^4) | 27,4 | 115 tareas de test, 4 ensayos, 30 pasos de agente, temperatura 0, cliente = Qwen3.8-27B-FP8 local, pesos en la actualización 500 de 960 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 14 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: unos 3,6-4 GB de pesos; en 4 bits, unos 2 GB de pesos. No se distribuyen cuantizaciones oficiales, por lo que habría que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en bf16, y en 8 GB o más con cuantización de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (prevía conversión a GGUF), y transformers con el tokenizer de Llama 3.2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | tau-bench retail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_Shuffled (este) | 3,6B | 4.096 (entrenamiento) | 27,4 | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | no disponible | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B-FP8 (cliente y generador de reflexiones) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de otros modelos en la información proporcionada; la comparativa se limita a los artefactos mencionados en la model card.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 500 de 960), no el checkpoint final del schedule; su rendimiento puede no representar el del modelo tras completar el entrenamiento.
- El rendimiento declarado (27,4) se mide con un cliente simulado concreto (Qwen3.8-27B-FP8 local) y 30 pasos de agente; cambiar el cliente o el número de pasos puede alterar los resultados.
- El ajuste está especializado en retail y tau-bench; fuera de ese dominio, el comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinación en la invocación de herramientas y en la consulta de datos de pedidos, no cuantificado en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al heredar el modelo base, arrastra los sesgos de Llama 3.2.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos de la licencia de Meta antes de cualquier despliegue en producción.
- No se publican cuantizaciones oficiales ni instrucciones de despliegue; el usuario debe generar los formatos GGUF/AWQ/GPTQ por su cuenta.
- El estado del optimizador no está incluido, lo que impide reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16-s2_ILSR.500.960
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación de la licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- tau-bench: no disponible en la información proporcionada
- APIGen-MT-5k: no disponible en la información proporcionada
