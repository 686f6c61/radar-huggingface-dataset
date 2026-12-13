# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3000.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3000.5234` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint intermedio de un experimento de investigación sobre entornos ALFWorld (tareas de agente en mundos de texto tipo hogar). El nombre codifica los detalles del run: arm IWM, batch size 16, y un checkpoint guardado en el paso 3.000 de un schedule total de 5.234 pasos.

La relevancia de este artefacto es acotada: es un checkpoint de investigación, no un modelo de producción. El autor indica explícitamente que solo se publican los pesos, mientras que el estado del optimizador queda en la máquina de entrenamiento; el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. Con cero descargas y cero likes en el momento de la consulta, se trata de un repositorio de trazabilidad experimental más que de un modelo destinado a uso general.

Arquitecturalmente hereda todo de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.606.752.256 parámetros reales (según los safetensors del repo), con la licencia Llama 3.2 y el tokenizador y la ventana de contexto del modelo base. El repositorio ocupa 7,2 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la del modelo base Llama 3.2 3B Instruct es 128k tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base, sin confirmar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso con atención causal estándar, y aplica un ajuste fino adicional orientado a tareas de agente en ALFWorld. El nombre del run (`srralfabnomem`, arm `IWM`, branch `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`) sugiere un experimento de "imagined experience" o world modeling aplicado a entornos de texto, aunque la model card no detalla la composición del dataset ni el número de tokens de entrenamiento.

El detalle más relevante del entrenamiento es que se trata de un checkpoint intermedio: paso 3.000 de un schedule de 5.234 pasos, con batch size 16. El autor conserva el estado del optimizador fuera del repositorio y publica en `resume/` la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir o reanudar el entrenamiento. No se documentan técnicas de RLHF, DPO ni innovaciones arquitectónicas propias; el valor del artefacto es la reproducibilidad del experimento, no una mejora de arquitectura.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos de texto tipo ALFWorld (objetivo declarado del ajuste fino), aunque no se aportan métricas de éxito.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta de forma parcial, pero el ajuste fino puede haber alterado ese comportamiento.
- Razonamiento multi-paso y planificación de acciones: es la capacidad que el experimento pretende mejorar, sin evidencia cuantitativa publicada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles; el modelo base es solo texto.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint junto con `resume/` para reanudar el entrenamiento o comparar el paso 3.000 con el checkpoint final, gracias a que el autor publica configuración, hashes y commit.
- Evaluación de agentes en ALFWorld: usar el modelo como política para tareas de navegación y manipulación de objetos en entornos de texto, comparando su tasa de éxito con la del modelo base sin ajustar.
- Estudio de olvido catastrófico: medir cuánto se degradan las capacidades conversacionales del Llama 3.2 3B Instruct original tras el ajuste fino en un dominio estrecho.
- Línea base en experimentos de world modeling: emplear este checkpoint como referencia en trabajos que exploren "imagined experience" o modelado de entorno, dado que el nombre del run lo indica.
- Docencia y formación: ilustrar en un curso cómo se estructura un repositorio de checkpoint intermedio con trazabilidad completa (config, hashes, commit) frente a un modelo listo para producción.
- Pruebas de infraestructura de despliegue: validar pipelines de carga de safetensors de 3,6B parámetros (7,2 GB) en entornos de investigación antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de ALFWorld, MMLU, HumanEval ni de ningún otro conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos cortos.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits, alrededor de 2 GB, aunque no se publican variantes GGUF y habría que generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU consumer con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) para fp16; A100 o H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070/4080/4090 y equivalentes, siempre que se use fp16 o cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque para estas dos últimas habría que convertir los safetensors a GGUF, ya que el repo no incluye ese formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (alfworld Llama-3.2-3B IWM) | 3.606.752.256 | No disponible | llama3.2 | Repo de investigación, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. (3B nominales) | 128k tokens | llama3.2 | Modelo oficial ampliamente distribuido |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32k tokens (128k en variantes) | Apache 2.0 | Muy extendido, con variantes GGUF |
| Phi-3.5-mini-instruct | 3.820 millones aprox. | 128k tokens | MIT | Ampliamente disponible |

La comparación con alternativas de la misma categoría (modelos de ~3B para agentes y conversación) es desfavorable en términos de disponibilidad y documentación: este checkpoint no ofrece benchmarks, no tiene variantes cuantizadas y su licencia Llama 3.2 impone restricciones de uso comercial. Su interés es exclusivamente experimental.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.234), no el modelo final del experimento; su rendimiento puede ser inferior al del checkpoint completo.
- No se publican métricas de ningún tipo, por lo que no hay evidencia de que mejore al modelo base en ALFWorld ni en otras tareas.
- Riesgo de olfato catastrófico: el ajuste fino en un dominio estrecho puede degradar capacidades generales del Llama 3.2 3B Instruct original.
- Riesgo de alucinación inherente a los modelos de 3B, agravado por la falta de evaluación.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento, lo que impide evaluar sesgos específicos.
- Licencia Llama 3.2: permite uso comercial con condiciones (política de uso aceptable de Meta), pero conviene revisar los términos antes de cualquier despliegue en producción.
- Sin variantes GGUF ni cuantizadas publicadas; para usarlo en llama.cpp u Ollama hay que convertirlo manualmente.
- Idiomas soportados no confirmados; no se recomienda asumir un rendimiento multilingüe sin probarlo.
- El estado del optimizador no está incluido, por lo que reanudar el entrenamiento exactamente requiere reconstruirlo o disponer de la máquina original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3000.5234
- Repositorio de código del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
