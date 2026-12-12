# walasacikus/gemma3-1b-lt-200m

## Resumen

Gemma3-1b-lt-200m es un modelo de lenguaje de 1.000 millones de parametros derivado de google/gemma-3-1b-pt mediante preentrenamiento continuado (continual pretraining) sobre aproximadamente 200 millones de tokens en lituano. Lo publica el usuario walasacikus en Hugging Face con el objetivo declarado de adaptar el modelo base de Google a la lengua lituana y de servir como objeto de estudio en interpretabilidad. Es, por tanto, un modelo de investigacion mas que un modelo de produccion, y su interes radica en ser un ejemplo de adaptacion linguistica de bajo coste sobre una base pequena.

El modelo conserva la arquitectura del Gemma 3 de 1B parametros, un transformer decoder-only con atencion por ventanas deslizantes y contexto nativo de 32.000 tokens (segun la familia Gemma 3). No se han publicado detalles sobre la composicion exacta del corpus de preentrenamiento continuado, mas alla de la referencia al dataset HuggingFaceFW/fineweb-2, ni sobre si hubo fases de alineacion posteriores (SFT, RLHF o DPO).

La relevancia actual es limitada pero concreta: demuestra el flujo de trabajo de adaptacion de un modelo base pequeno a un idioma de bajos recursos y publica los pesos en safetensors para que otros investigadores puedan reproducir o auditar el proceso. Al no contar con descargas ni evaluaciones publicas, debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3) |
| Parametros totales | 1.000 millones (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Gemma 3 1B soporta 32.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lituano (objetivo del preentrenamiento continuado); el resto no disponible |
| Licencia | Gemma (terminos de la licencia Gemma de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-pt, un transformer decoder-only de la familia Gemma 3. La adaptacion consiste en un preentrenamiento continuado sobre aproximadamente 200 millones de tokens en lituano, presumiblemente extraidos de HuggingFaceFW/fineweb-2, segun la referencia del dataset en las etiquetas del repositorio. No se especifican hiperparametros, tasa de aprendizaje, numero de epochs ni estrategia de mezcla de datos.

No hay informacion sobre fases de alineacion (SFT, RLHF, DPO) ni sobre innovaciones tecnicas adicionales mas alla de las propias del modelo base. El autor etiqueta el modelo como "interpretability", lo que sugiere que el interes esta en analizar como cambian las representaciones internas tras el preentrenamiento continuado en un idioma distinto, pero no se detalla la metodologia.

## Capacidades

- Generacion de texto en lituano, presumiblemente mejorada respecto al modelo base tras el preentrenamiento continuado.
- Generacion de texto en otros idiomas heredada del modelo base Gemma 3 1B, aunque no se documenta su calidad tras el ajuste.
- Razonamiento basico y respuesta a instrucciones, limitados por el tamano de 1B parametros y por la ausencia de fases de alineacion documentadas.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multimodales: no disponibles (Gemma 3 1B es text-only; las variantes 4B, 12B y 27B incorporan vision).
- Modo thinking: no disponible.

## Casos de uso

- Investigacion en interpretabilidad: analizar como se reorganizan las representaciones internas de un modelo pequeno tras un preentrenamiento continuado en un idioma de bajos recursos; el modelo sirve como caso controlado frente al base.
- Experimentos de adaptacion linguistica de bajo coste: servir de referencia para reproducir el flujo de preentrenamiento continuado con 200 millones de tokens y comparar con otras estrategias (LoRA, fine-tuning completo).
- Generacion de texto en lituano en entornos de investigacion: prototipado de tareas de continuacion de texto o resumen en lituano, asumiendo calidad limitada por el tamano.
- Evaluacion comparativa de modelos pequeños: incluirlo como linea base en estudios sobre degradacion del ingles tras el ajuste a otro idioma.
- Docencia y formacion: ejemplo practico de pipeline transformers + safetensors para ilustrar el ciclo de vida de un modelo adaptado.
- Analisis de sesgos y alucinacion en modelos de 1B: estudiar como el preentrenamiento continuado afecta a la fidelidad factual en un modelo de baja capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en fp16 (1B parametros), unos 1 GB en cuantizacion de 8 bits y alrededor de 0,6-0,8 GB en 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles; en una RTX 4090 se espera un throughput alto por el reducido tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma3-1b-lt-200m | ~1B | no disponible (base: 32k) | lituano (objetivo) | Gemma | Hugging Face |
| google/gemma-3-1b-pt | ~1B | 32k | multilingue | Gemma | Hugging Face |
| Qwen2.5-1.5B | ~1,5B | 32k | multilingue | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | ~1,2B | 128k | multilingue | Llama 3.2 Community | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no hay datos de rendimiento para el modelo lituano que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion sin evaluaciones publicas: no hay benchmarks que respalden su calidad en lituano ni en otros idiomas.
- Riesgo elevado de alucinacion y de degradacion del ingles u otros idiomas tras el preentrenamiento continuado, un efecto habitual en ajustes de este tipo.
- Capacidad limitada por el tamano (1B parametros): razonamiento complejo, matematicas y codigo quedan fuera de su alcance practico.
- Ausencia de fases de alineacion documentadas: no se garantiza el seguimiento de instrucciones ni la seguridad de las respuestas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que imponen restricciones y obligaciones de atribucion.
- Sin descargas ni validacion de la comunidad: el repositorio tiene 0 descargas, por lo que no hay evidencia externa de funcionamiento correcto.
- Fecha de creacion futura (2026-12-11) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/walasacikus/gemma3-1b-lt-200m
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Dataset de referencia: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
