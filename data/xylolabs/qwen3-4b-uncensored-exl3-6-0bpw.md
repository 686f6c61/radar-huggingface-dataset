# Xylolabs/Qwen3-4B-Uncensored-EXL3-6.0bpw

## Resumen

Qwen3-4B-Uncensored-EXL3-6.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) de 6,0 bits por peso del modelo Qwen/Qwen3-4B, publicada por el usuario Xylolabs. Se trata de un derivado de la familia Qwen3 de Alibaba, una serie de modelos de lenguaje decoder-only con modo de razonamiento ("think") y soporte nativo de tool calling. La cuantizacion reduce el peso del modelo a aproximadamente 3,9 GB en repositorio, lo que permite ejecutarlo en GPUs de consumo con GPU de gama alta o incluso en tarjetas de 8-12 GB de VRAM dependiendo de la longitud de contexto.

La etiqueta "Uncensored" indica que el autor ha aplicado un ajuste fino adicional o una modificacion con el objetivo de reducir los rechazos y filtros de contenido frente a las politicas de seguridad del modelo original; no obstante, la ficha tecnica del repositorio no detalla la metodologia exacta de ese proceso de "desbloqueo". El modelo base Qwen3-4B tiene 4.000 millones de parametros nominales y soporta un contexto largo nativo, aunque el repositorio cuantizado no explicita la ventana de contexto soportada tras la conversion.

El modelo es relevante ahora porque Qwen3 ha sido una de las familias open source mas descargadas en 2025-2026, y su cuantizacion a 6 bits con EXL3 permite inferencia rapida en GPUs consumer sin renunciar excesivamente a la calidad del modelo completo. El acceso al repositorio es restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B); cuantizacion EXL3 de ExLlamaV3 |
| Parametros totales | 4.000 millones nominales (base); 1.948.342.656 parametros segun metadatos de pesos completos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio |
| Tipos de cuantizacion | EXL3 a 6,0 bits por peso (6.0bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B pertenece a la tercera generacion de la familia Qwen de Alibaba. Se trata de un transformer decoder-only con atencion por grupos (GQA) y atencion a escala de contexto extendida, entrenado con post-entrenamiento que incluye RLHF y, segun la documentacion de Qwen3, fases de razonamiento con modo "think" (etiquetas think) y sin modo de razonamiento, asi como refuerzo para tool calling y codigo. La ficha del repositorio cuantizado no incluye informacion sobre el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La intervencion especifica de Xylolabs consiste en una cuantizacion EXL3 a 6,0 bpw sobre el modelo base, presumiblemente combinada con un "uncensoring" (abliteracion o ajuste fino adversarial) cuyo metodo no se documenta en los metadatos. EXL3 es el formato de cuantizacion de ExLlamaV3, que usa cuantizacion por grupos con escalas y puntos cero para reducir el error de reconstruccion respecto a cuantizaciones de 4 bits, manteniendo un tamaño de modelo apto para desplegarlo con GPUs consumer.

## Capacidades

- Generacion de texto en modo conversacional y de instrucciones, heredado de Qwen3-4B.
- Razonamiento con modo think (etiquetas think) segun el modelo base Qwen3, activable o desactivable.
- Generacion de codigo y matemáticas basicas, caracteristicas de la familia Qwen3.
- Tool calling / function calling, soportado por Qwen3 en su formato nativo.
- Razonamiento multi-paso y uso dentro de flujos de agentes, segun el modelo base.
- Capacidades multilingues (el modelo base Qwen3 soporta varios idiomas, aunque el repositorio cuantizado no lista idiomas).
- Modo "uncensored": el autor declara un ajuste destinado a reducir rechazos de contenido, aunque no se documenta la metodologia.
- No incluye vision ni audio en el modelo base Qwen3-4B (es un modelo de texto).

## Casos de uso

- Motor de chat local en una GPU consumer: el cuantizado en EXL3 a 6 bpw ocupa unos 3,9 GB en disco, por lo que puede servirse con ExLlamaV3 en una RTX 4070 o superior manteniendo una calidad cercana al Qwen3-4B original, adecuado para entornos de desarrollo personal.
- Generacion de codigo en local: Qwen3-4B rinde bien en tareas de codigo; el formato EXL3 permite alojarlo en una GPU de 12-16 GB y generar codigo en pipelines de CI/CD o asistentes de IDE sin depender de la nube.
- Agentes y tool calling en prototipos: hereda el soporte de function calling de Qwen3, por lo que puede usarse en prototipos de agentes multi-paso donde se valora el coste cero de API y la privacidad de datos.
- Atencion al cliente o generacion de respuestas en entornos con requisitos de contenido flexibles: la version "uncensored" puede encajar en aplicaciones creativas o editoriales donde los filtros por defecto bloquean contenido legitimo; conviene validar el comportamiento antes de produccion.
- Evaluacion de modelos cuantizados: util para researchers que comparan la degradacion de calidad de EXL3 a 6 bpw frente a Q4_K_M/GGUF o FP16 en tareas de razonamiento, codigo y matemáticas.
- Despliegue en entornos con GPU limitada: al ocupar menos de 4 GB de pesos, cabe en GPUs de 8 GB con contextos moderados, lo que facilita su uso en estaciones de trabajo modestas o servidores con varias instancias por GPU.
- Fine-tuning o LoRA de bajo coste: puede servir como base cuantizada para experimentos de adaptacion de bajo rango, siempre que la carga en memoria lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos de aproximadamente 3,9 GB en EXL3 a 6 bpw; con overhead de contexto y KV cache, se recomienda un minimo de 6-8 GB de VRAM para contextos cortos y 10-12 GB para contextos medios.
- GPUs recomendadas: RTX 3090/4070 Ti Super/4080/4090 con 12-24 GB para un rendimiento comodo; A100/H100 innecesarias salvo con contextos muy largos; compatible con RTX 3060 de 12 GB en configuraciones conservadoras.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (con contextos moderados), y con holgura en tarjetas de 12-24 GB.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato EXL3), integrable con Text Generation WebUI y otros frontends que soporten exllamav3; no es compatible directamente con llama.cpp/Ollama/GGUF, que requieren conversion a otro formato. TGI y vLLM no soportan EXL3 de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la GPU y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Uncensored-EXL3-6.0bpw | 4B nominales (1.948.342.656 en metadatos) | No disponible | EXL3 / safetensors | Apache 2.0 | Gated |
| Qwen/Qwen3-4B (original) | 4B | Contexto largo del modelo base (no disponible en esta ficha) | safetensors (FP16/BF16) | Apache 2.0 | Publico |
| Cuantizaciones GGUF de Qwen3-4B (Q4_K_M, Q5_K_M) | 4B | Segun implementacion | GGUF | Apache 2.0 | Publico, amplia comunidad |
| Otros modelos 4B open source (p. ej. Llama-3.2-3B, Gemma-2-2B) | 2-3B | Diversos | safetensors/GGUF | Licencias especificas | Publicos |

La ventaja principal de este repositorio es el formato EXL3 a 6 bpw con mejor fidelidad que las cuantizaciones GGUF de 4 bits, a cambio de menor portabilidad (no funciona en llama.cpp/Ollama). Frente al Qwen3-4B original, pierde algo de calidad por la cuantizacion y la modificacion "uncensored". Los modelos comparables exactos de la misma familia/tamano en EXL3 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion "uncensored" puede eliminar salvaguardas de seguridad del modelo original; el comportamiento puede ser impredecible y no apto para aplicaciones orientadas al publico sin filtros adicionales.
- La cuantizacion a 6 bpw introduce una perdida de calidad respecto al modelo en FP16/BF16, especialmente en tareas de razonamiento y codigo con pocos ejemplos.
- Riesgo de alucinacion propio de un modelo de 4B; en contextos largos y tareas complejas puede empeorar.
- No hay informacion sobre idiomas soportados en el repositorio; el soporte multilingue depende del modelo base.
- El acceso es restringido (gated): hay que aceptar las condiciones en Hugging Face antes de descargar.
- Restriccion de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen3-4B y la nota sobre "uncensoring".
- No compatible con llama.cpp, Ollama ni GGUF; requiere ExLlamaV3 y GPU NVIDIA con drivers/CUDA compatibles.
- No se han publicado benchmarks ni curvas de degradacion de la cuantizacion en el repo; para produccion se recomienda validar en el dominio concreto.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la ficha, por lo que no hay evidencia comunitaria de calidad ni mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Uncensored-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Documentacion de ExLlamaV3: no disponible en la informacion proporcionada
- Paper y blog de Qwen3: no disponible en la informacion proporcionada
