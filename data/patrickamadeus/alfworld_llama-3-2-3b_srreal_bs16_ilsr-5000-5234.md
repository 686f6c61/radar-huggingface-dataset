# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.5000.5234

## Resumen

alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.5000.5234 es un ajuste fino completo (full fine-tune) del modelo instructivo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado como agente para el entorno ALFWorld, un benchmark de tareas de manipulación de objetos en mundos textuales simulados (TextWorld) que exige razonamiento multi-paso, planificación y ejecución de acciones discretas. No es un modelo de propósito general: es un artefacto de investigación orientado a evaluar técnicas de entrenamiento de agentes.

La contribución técnica principal es la incorporación de "auto-reflexión" (self-reflection) generada por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno, mezclada con filas expertas de las partidas de entrenamiento de ALFWorld. El entrenamiento sigue el método "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y utiliza el conjunto de datos osunlp/early-experience. Se publica el checkpoint correspondiente a la actualización 5.000 de un calendario de 5.234 actualizaciones (1,91 épocas sobre 41.872 filas), sin estado del optimizador.

El modelo reporta una tasa de éxito del 80,5% en 128 episodios del split `valid_seen` de ALFWorld. Es relevante ahora porque documenta de forma reproducible una receta de ajuste fino de agentes con reflexiones auto-generadas y verificación en entorno, un área activa de investigación en aprendizaje por refuerzo y experiencia temprana para LLMs. El repositorio tiene 41 descargas y ningún "like", lo que refleja su carácter de artefacto de investigación más que de modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, base meta-llama/Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (3,61 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la ventana nativa de Llama 3.2 3B Instruct es 128K, pero no se ha validado para este ajuste) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se han subido versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluación específica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3,61 mil millones de parámetros, idéntico en arquitectura a Llama 3.2 3B Instruct (atención con RoPE, GQA, activación SwiGLU, normalización RMSNorm). El ajuste fino es completo (todos los parámetros), en bf16, con gradient checkpointing, usando LlamaFactory y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB. El optimizador es paged AdamW de 8 bits con learning rate 1e-5, calendario coseno con 3% de warmup y semilla 0. El batch es de 16 filas por actualización (4 por GPU) y la longitud máxima de secuencia es de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente en cada fila, incluidas las filas multi-turno.

Los datos de entrenamiento combinan 21.335 filas expertas (procedentes de las partidas de entrenamiento de ALFWorld con las guías doradas integradas) y 20.537 filas de reflexión generadas por el propio modelo base. Para generar cada reflexión, el modelo base propone acciones alternativas desde un estado experto, cada una se ejecuta en el entorno y el modelo escribe 5 reflexiones con el prompt del artículo (sección 4.3); se conserva la primera reflexión que es completa, evita las palabras prohibidas del release y conduce al mismo modelo a la acción experta. Los estados sin ninguna reflexión válida se descartan. El entrenamiento total es de 41.872 filas, 1,91 épocas, 5.234 actualizaciones previstas, de las que se publica el checkpoint 5.000. No se incluye estado del optimizador, por lo que no es posible reanudar el entrenamiento de forma exacta desde este checkpoint.

## Capacidades

- Generación de texto y razonamiento multi-paso en dominios textuales estructurados (instrucciones de ALFWorld: navegar, examinar, coger, calentar, enfriar, limpiar, poner, usar).
- Ejecución de acciones discretas en formato de agente (selección de comandos válidos del entorno ALFWorld).
- Razonamiento con auto-reflexión: el modelo ha sido entrenado para producir reflexiones sobre acciones alternativas y sus consecuencias reales en el entorno.
- Soporte de conversaciones multi-turno con historial de acciones y observaciones (hasta 4.096 tokens).
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct (generación general, código, matemáticas básicas, tool calling en formato Llama), aunque no han sido evaluadas tras el ajuste fino y pueden haberse degradado.
- Capacidades multilingües: no evaluadas; se asume el perfil del modelo base, sin garantías.
- No se documenta soporte de visión, audio, modo thinking explícito ni etiquetas think.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir y comparar la receta de "early experience" con auto-reflexión frente a ajuste fino supervisado puro sobre ALFWorld, usando este checkpoint como referencia de la actualización 5.000.
- Evaluación de agentes en entornos textuales: desplegar el modelo como política de agente en ALFWorld `valid_seen` con el protocolo del autor (máximo 50 pasos, temperatura 0,4, top-p 1,0) para obtener la tasa de éxito del 80,5% y comparar con otros checkpoints.
- Estudio de auto-reflexión verificada: analizar cómo las reflexiones generadas por el modelo base y filtradas por ejecución real en el entorno afectan a la planificación, reutilizando el pipeline de generación de datos descrito.
- Generación de datos sintéticos para agentes: usar el modelo para proponer acciones alternativas y reflexiones en nuevos estados, que luego se verifican ejecutándolas en el entorno, como paso previo a un nuevo ciclo de entrenamiento.
- Baseline en benchmarks de agentes con mundo textual: servir como punto de comparación para métodos de RL, DPO o búsqueda en árbol sobre ALFWorld, dado que el checkpoint y la configuración están documentados.
- Docencia y demostraciones: ilustrar en un curso o tutorial cómo un LLM de 3B parámetros puede resolver tareas de planificación de horizonte largo cuando se ajusta con datos expertos y reflexiones verificadas, con requisitos de hardware modestos (cabe en una GPU consumer de 24 GB en bf16).

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld `valid_seen` | Tasa de éxito | 80,5% | 128 episodios, worker seeds 1000+, máximo 50 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que no hay conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos más caché KV y activaciones; en la práctica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluación a gran escala; para inferencia basta una RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) o incluso una RTX 4060 Ti de 16 GB en cuantización.
- Cabe en GPU consumer: sí, en bf16 en tarjetas de 12-16 GB o superiores con contexto reducido, y en cuantización 4/8 bits en tarjetas de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (requiere convertir los pesos safetensors a GGUF, ya que no se publican versiones cuantizadas), así como transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles; no se han publicado mediciones. El entrenamiento se realizó con 4 x A100 40 GB y batch de 16 filas, pero no se documenta throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.5000.5234 | 3,61B | 4.096 (entrenamiento) | Agente ALFWorld con auto-reflexión | llama3.2 | Hugging Face, 41 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de la literatura (p. ej., los reportados en el artículo de Early Experience) | variable | variable | Agentes ALFWorld | variable | no disponible en detalle |

No se dispone de datos de benchmarks comparables de otros checkpoints de la misma familia (otras actualizaciones o brazos del método) en la información proporcionada. La comparación con Llama-3.2-3B-Instruct base en ALFWorld no se ha publicado, por lo que no puede cuantificarse la mejora atribuible al ajuste fino.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: está especializado en ALFWorld y no se ha evaluado en tareas generales; su uso fuera de ese entorno no está validado.
- Puntuación optimista: no hay conjunto de validación separado; los checkpoints se comparan sobre el mismo test `valid_seen` de 128 episodios, por lo que el 80,5% puede estar sobreestimado.
- Sesgos: no documentados; hereda los sesgos del modelo base Llama 3.2 3B Instruct, sin evaluación específica.
- Riesgo de alucinación: alto en tareas fuera del dominio; dentro de ALFWorld el modelo puede emitir acciones inválidas, aunque el entorno las rechaza.
- Limitaciones de contexto: el ajuste se hizo con 4.096 tokens; no se ha validado el comportamiento con contextos más largos aunque el modelo base soporte 128K.
- Idiomas: no evaluados; el entrenamiento se realizó presumiblemente en inglés (ALFWorld es un benchmark en inglés), por lo que el rendimiento en castellano no está garantizado.
- Licencia: Llama 3.2 Community License; permite uso comercial con restricciones (límite de 700 millones de usuarios mensuales, obligación de mostrar "Built with Llama", etc.). Revisar los términos antes de cualquier despliegue.
- No incluye estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint.
- Repositorio con muy poca tracción (41 descargas, 0 likes): no hay validación independiente de los resultados por parte de la comunidad.
- Fecha de creación futura (2026-12-01): verificar la autenticidad y vigencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.5000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Artículo del método (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Conjunto de datos: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
