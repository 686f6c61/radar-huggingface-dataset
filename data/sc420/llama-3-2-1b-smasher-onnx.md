# sc420/Llama-3.2-1B-smasher-onnx

## Resumen

`sc420/Llama-3.2-1B-smasher-onnx` es una exportación ONNX en 4 bits del modelo `meta-llama/Llama-3.2-1B-Instruct`, orientada a la ejecución de `onnxruntime-genai` con backend WebGPU directamente en navegador. El autor, `sc420`, publica el artefacto el 28 de diciembre de 2026 a partir de los pesos de `unsloth/Llama-3.2-1B-Instruct`, y el repositorio ocupa 0,8 GB en total.

La particularidad técnica es el formato "smasher": el grafo contiene entradas empaquetadas para escalas por capa, omisiones de RMSNorm y desconexiones de residuales. Es decir, no se trata de una versión estándar del modelo en ONNX INT4, sino de una variante en la que el autor ha modificado el grafo para admitir atajos por capa; el resultado solo es ejecutable con el grafo y el fichero de pesos externos que se distribuyen de forma conjunta.

Su relevancia es limitada pero concreta: permite ejecutar un modelo de 1B en navegador con WebGPU sin infraestructura de servidor. No es una alternativa a un modelo de mayor escala ni hay evidencia publicada de calidad tras la cuantización: la model card no incluye evaluación alguna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), exportado a ONNX y cuantizado a 4 bits |
| Parametros totales | 1B (modelo base `meta-llama/Llama-3.2-1B-Instruct`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits; el resto de esquemas de cuantizacion no se indica |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License (`license: llama3.2`) |
| Formato de pesos | ONNX con pesos externos (`model.onnx` + `model.onnx.data`) y tokenizador `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 1B Instruct, un transformer decoder-only con atención de tipo Llama 3 y plantilla de chat instruct. Esta ficha no añade entrenamiento: la contribución de `sc420` es exclusivamente de exportación y cuantización. Los pesos provienen de `unsloth/Llama-3.2-1B-Instruct` según la propia model card.

La innovación declarada está en el grafo ONNX: "packed smash inputs" para escalas por capa, omisiones de RMSNorm (RMSNorm skips) y desconexiones de residuales (residual disconnects). Se trata de modificaciones estructurales introducidas durante la exportación, no de cambios en el entrenamiento. No se documentan detalles del proceso de cuantización (método, calibración, número de bits por tensor) ni datos de la evaluación de degradación. Tampoco se indica la composición del dataset de entrenamiento del modelo base, ni si hubo RLHF o DPO; únicamente se hereda lo que corresponde a Llama 3.2 1B Instruct.

## Capacidades

- Generación de texto y conversación de un turno o varios, con plantilla de chat incluida en `tokenizer_config.json` y, cuando el repositorio la contiene, en `chat_template.jinja`.
- Inferencia en navegador mediante `onnxruntime-genai` con backend WebGPU.
- Ejecución en entornos sin servidor: el paquete es autocontenido (grafo, pesos externos, tokenizador, configs).
- Capacidad de razonamiento y generación de código: heredada del modelo base Llama 3.2 1B Instruct, sin evaluación publicada para mega formato.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-turno: no disponible; no se documenta.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Demostraciones de inferencia en navegador: el propósito principal del artefacto es cargar el grafo en una aplicación web con WebGPU. Encaja porque incluye el tokenizador de navegador y la plantilla de chat.
- Asistentes embebidos en páginas estáticas: un chat local sin API puede usar el modelo para respuestas breves; el tamaño del repositorio (0,8 GB) es compatible con una descarga inicial razonable.
- Prototipado de productos de texto sin backend: un equipo puede validar un flujo conversacional en cliente antes de invertir en infraestructura de servidores.
- Educación y divulgación sobre cuantización y ONNX: el repositorio sirve para estudiar cómo se estructuran las entradas empaquetadas, las escalas por capa y los atajos de RMSNorm/residuales en un grafo real.
- Comparación de calidad pre/post cuantización en investigación: permite medir la degradación de una cuantización 4 bits "smasher" frente al modelo original, aunque esta ficha no aporta esos resultados.
- Generación de texto en entornos con GPU integrada: WebGPU permite aprovechar hardware sin CUDA; el caso de uso sería más demostrativo que de producción, dado el tamaño de 1B y la ausencia de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de calidad, ni antes ni después de la cuantización. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,8 GB en 4 bits; una estimación de trabajo en memoria rondaría 1-1,5 GB, con la advertencia de que no se publica medición real.
- GPU recomendadas: no disponible; el modelo es de tamaño reducido y está orientado a WebGPU, por lo que no requiere datacenter.
- Compatibilidad con GPU de consumo: plausible en tarjetas con WebGPU (NVIDIA RTX, AMD RDNA, Apple Silicon); no se documentan pruebas concretas.
- Opciones de despliegue: `onnxruntime-genai` con WebGPU es la vía declarada. No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Consideraciones de empaquetado: es obligatorio mantener `model.onnx` y `model.onnx.data` juntos, y no renombrar el fichero externo a `.onnx_data`, porque el grafo lo referencia por nombre.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Evaluación publicada |
|---|---|---|---|---|---|
| `sc420/Llama-3.2-1B-smasher-onnx` | 1B | no disponible | ONNX 4 bits + WebGPU | Llama 3.2 Community | no |
| `meta-llama/Llama-3.2-1B-Instruct` | 1B | 128k (según Llama 3.2) | Safetensors | Llama 3.2 Community | sí (en el paper de Llama 3.2) |
| `unsloth/Llama-3.2-1B-Instruct` | 1B | 128k | Safetensors | Llama 3.2 Community | no propio |
| `onnx-community/Llama-3.2-1B-Instruct` (ONNX estándar) | 1B | 128k | ONNX | Llama 3.2 Community | no |

La comparativa con otros modelos de 1B de otro linaje (por ejemplo, Gemma 2B) no se ha incluido porque no hay datos en la información proporcionada; `no disponible`.

## Limitaciones y advertencias

- No hay evaluación de calidad tras la cuantización 4 bits ni de los atajos de grafo; la degradación por los "RMSNorm skips" y "residual disconnects" es, por tanto, desconocida.
- La licencia Llama 3.2 Community impone condiciones de uso comercial, incluidas obligaciones de atribución (`NOTICE` y `LICENSE.txt` están en el repositorio) y restricciones de escala.
- La terminología y las modificaciones de grafo ("smasher", entradas empaquetadas) no están especificadas de forma exhaustiva; la interoperabilidad con herramientas distintas de `onnxruntime-genai` no está garantizada.
- Riesgo de alucinación: propio de un modelo de 1B; no hay evaluación.
- Idiomas y contexto: no disponibles en la información proporcionada; la ficha no puede confirmar cobertura lingüística ni la longitud efectiva de contexto tras la exportación.
- Riesgo de fragmentación del artefacto: si se separan o renombran `model.onnx` y `model.onnx.data`, la ejecución falla.
- Número de descargas (118) y likes (1): señales de adopción muy bajas, sin pruebas de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sc420/Llama-3.2-1B-smasher-onnx
- Modelo base en Hugging Face: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Origen de los pesos declarado por el autor: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Licencia Llama 3.2 Community: incluida en el repositorio (`LICENSE.txt`, `NOTICE`); no se proporciona enlace externo adicional.
