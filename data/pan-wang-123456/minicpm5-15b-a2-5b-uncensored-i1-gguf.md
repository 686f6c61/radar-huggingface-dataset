# Pan-Wang-123456/MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF es una cuantización GGUF del modelo MiniCPM5-15B-A2.5B-Uncensored, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 15.002.556.640 parámetros totales y, según el nombre, aproximadamente 2.500 millones de parámetros activos por token. El modelo base procede del ecosistema MiniCPM y ha sido sometido a un proceso de "uncensoring" (eliminación o reducción de los mecanismos de rechazo y alineación) por parte de terceros. Esta ficha concreta es un espejo de respaldo del repositorio de cuantizaciones de mradermacher, publicado por el usuario Pan-Wang-123456.

El repositorio contiene un único archivo GGUF con cuantización i1-Q4_K_M de 9,12 GB, generado con el método de cuantización por importancia (imatrix) de mradermacher. El modelo está etiquetado como compatible con endpoints y orientado a uso conversacional. La relevancia de esta ficha es limitada: se trata de un espejo de backup de un modelo derivado, con cero descargas y cero interacciones en el momento de la consulta, y sin documentación técnica propia más allá de la tabla de archivos.

No se dispone de información sobre la composición del dataset de entrenamiento, el proceso de alineación original ni los detalles arquitectónicos internos del modelo base en la información proporcionada. Los datos que siguen se limitan a lo verificable en el repositorio y a las inferencias razonables a partir de la nomenclatura y el tamaño del archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 15.002.556.640 (dato real de safetensors del modelo base) |
| Parametros activos | ~2.500 millones (inferido del nombre "A2.5B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q4_K_M (única incluida en este repo); otras disponibles en el repo de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `MiniCPM5-15B-A2.5B-Uncensored.i1-Q4_K_M.gguf`, 9,12 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts con 15.000 millones de parámetros totales y aproximadamente 2.500 millones activos por token, lo que sitúa el coste computacional de inferencia en el orden de un modelo denso de ~2,5B pese a almacenar 15B en memoria. La nomenclatura "MiniCPM5" sugiere continuidad con la familia MiniCPM, pero no se dispone en la información proporcionada de detalles sobre el número de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composición del dataset de preentrenamiento.

El sufijo "Uncensored" indica que el modelo ha sido modificado para reducir o eliminar las respuestas de rechazo y los sesgos de alineación del modelo original, presumiblemente mediante fine-tuning sobre datasets sin filtrado o mediante técnicas de abliteration. No se documenta en la model card el método exacto, el volumen de datos de ajuste ni si se aplicó RLHF o DPO. La cuantización i1-Q4_K_M con imatrix es una técnica de mradermacher que calcula una matriz de importancia para preservar los pesos más relevantes durante la cuantización a 4 bits, mejorando la fidelidad respecto a una cuantización Q4_K_M estándar.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational" del repositorio.
- Razonamiento y generación de código: capacidades esperables en un modelo de la familia MiniCPM, aunque no confirmadas en la documentación disponible.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible"), lo que facilita su despliegue en infraestructuras tipo TGI o vLLM con soporte GGUF.
- Comportamiento sin censura: el ajuste "Uncensored" reduce los rechazos ante peticiones que el modelo original declinaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; los idiomas no están declarados en el repositorio.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar cómo varía el comportamiento de un MoE de 15B tras eliminar los mecanismos de rechazo, comparando respuestas con el modelo base original en experimentos controlados.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles y que modelos alineados rechazarían, con la salvedad de revisión humana obligatoria.
- Despliegue en hardware de consumo: al ser un MoE con ~2,5B activos y cuantización Q4_K_M de 9,12 GB, puede ejecutarse en GPU consumer con 12-16 GB de VRAM (RTX 3060 12GB, RTX 4070 Ti, RTX 4090), lo que lo hace adecuado para prototipado local.
- Experimentación con cuantización imatrix: útil para evaluar la degradación de calidad de i1-Q4_K_M frente a otras cuantizaciones del mismo modelo en tareas de razonamiento y generación larga.
- Backend de chat autoalojado: integrable en interfaces tipo Open WebUI o LM Studio mediante llama.cpp u Ollama para asistentes personales sin dependencia de APIs externas.
- Pruebas de robustez y red teaming: servir como modelo "sin restricciones" en ejercicios de evaluación de seguridad para medir la eficacia de filtros y clasificadores externos.
- Fine-tuning posterior sobre el GGUF: no recomendable directamente, pero el modelo base sin cuantizar podría servir de punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,5-10 GB para el archivo Q4_K_M de 9,12 GB más overhead de contexto y caché KV; con contexto largo, prever 11-13 GB.
- GPU recomendadas: RTX 3060 12GB, RTX 4070 Ti Super 16GB, RTX 4090 24GB para uso local; A100 40GB o H100 para despliegue con contexto extendido y concurrencia.
- Cabe en GPU consumer: sí, en modelos con 12 GB o más de VRAM; en 8 GB requeriría offloading parcial a RAM y perdería velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI con soporte GGUF (verificar compatibilidad con la arquitectura MoE concreta).
- Latencia y throughput: no disponibles; al tener ~2,5B parámetros activos, se espera un throughput notablemente superior al de un modelo denso de 15B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored (este) | 15B / ~2,5B | no disponible | Apache 2.0 | GGUF Q4_K_M | Derivado sin censura, espejo de backup |
| MiniCPM5-15B-A2.5B (base, sin uncensor) | 15B / ~2,5B | no disponible | Apache 2.0 (presumible) | safetensors / GGUF | Modelo original alineado; referencia para comparar comportamiento |
| Mixtral 8x7B | 46,7B / ~12,9B | 32k | Apache 2.0 | safetensors / GGUF | MoE más grande y costoso; mayor calidad potencial |
| Qwen2.5-14B | 14,7B denso | 32k | Apache 2.0 | safetensors / GGUF | Denso, sin activación selectiva; comparable en VRAM a Q4 |

La comparación con el modelo base es la más relevante para evaluar el efecto del "uncensoring". No se dispone de datos de rendimiento que permitan una comparación cuantitativa con Mixtral o Qwen2.5.

## Limitaciones y advertencias

- El ajuste "Uncensored" elimina o reduce los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o explícito sin advertencia; requiere filtros externos en cualquier despliegue orientado al público.
- Riesgo elevado de alucinación: no hay datos de benchmarks que permitan estimar la fiabilidad factual; los modelos sin alineación tienden a ser más propensos a afirmaciones no verificadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor del ajuste no ofrece garantías sobre el cumplimiento legal del contenido generado; la responsabilidad recae en el desplegador.
- Es un espejo de backup de un repositorio de terceros (mradermacher): la trazabilidad del modelo base y del proceso de uncensoring no está documentada en este repositorio.
- Solo se incluye una cuantización (i1-Q4_K_M); no hay versiones de mayor precisión en este repo, lo que limita la evaluación de la degradación por cuantización.
- Idiomas y longitud de contexto no declarados: no se puede garantizar un rendimiento adecuado en castellano ni en contextos largos sin pruebas previas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- La fecha de creación del repositorio (2026-12-10) y la referencia a un commit de origen sugieren un modelo reciente o de disponibilidad limitada; verificar la vigencia del repo de origen antes de depender de él en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pan-Wang-123456/MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF
- Repositorio de origen (cuantizaciones de mradermacher): https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF
- Commit de origen referenciado: `ed1fcb0de3013ab2a15ed0b439e2dfac8c276b78`
