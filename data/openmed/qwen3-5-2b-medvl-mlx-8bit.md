# OpenMed/Qwen3.5-2B-MedVL-MLX-8bit

## Resumen

OpenMed/Qwen3.5-2B-MedVL-MLX-8bit es una cuantizacion en 8 bits con el framework MLX de Apple del modelo medico multimodal Qwen3.5-2B-MedVL, desarrollado por OpenMed a partir de Qwen3.5-2B del equipo Qwen de Alibaba. Resuelve tareas de respuesta visual a preguntas (VQA) sobre imagenes medicas, en particular radiologia, devolviendo respuestas cortas en ingles a preguntas formuladas sobre una unica imagen.

El modelo esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria mlx-vlm, con un peso `model.safetensors` de 2,66 GB. Su relevancia actual radica en que permite ejecutar localmente un modelo medico multimodal de 2B parametros con una fidelidad practicamente identica al modelo completo en BF16 (295/355 aciertos en SLAKE y 192/251 en VQA-RAD), lo que facilita prototipado e investigacion sin depender de infraestructura en la nube.

La licencia es Apache-2.0 y el uso previsto declarado es exclusivamente investigacion en VQA medica; el autor indica explicitamente que no es un dispositivo medico ni debe usarse para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (existe version 4 bits MLX y versiones GGUF Q8_0 y Q4_K_M) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 2,66 GB; tamano del repo 2,7 GB |

## Arquitectura y entrenamiento

El modelo es una adaptacion medica de Qwen3.5-2B, un transformer multimodal de 2.000 millones de parametros del equipo Qwen de Alibaba, afinado por OpenMed para respuesta visual a preguntas en el dominio medico. La arquitectura concreta (tipo de atencion, codificador visual, mecanismo de fusion) no se detalla en la informacion disponible; la model card solo indica que es un modelo image-text-to-text con pipeline `image-text-to-text`.

Los pesos publicados en este repositorio no son un entrenamiento nuevo, sino una cuantizacion a 8 bits del checkpoint original OpenMed/Qwen3.5-2B-MedVL (revision `3444e54c`) generada con `python -m mlx_vlm.convert --hf-path OpenMed/Qwen3.5-2B-MedVL -q --q-bits 8` usando mlx-vlm 0.8.4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta entrenado y evaluado con preguntas sin formato adicional ("bare questions") y decodificacion greedy (`temperature=0.0`).

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes medicas, con enfasis en radiologia.
- Generacion de respuestas cortas en ingles (una o dos palabras) a preguntas de tipo si/no y de opcion breve.
- Procesamiento de una unica imagen junto con una pregunta en ingles por turno.
- Capacidad conversacional segun la etiqueta `conversational`, aunque la evaluacion publicada se centra en preguntas aisladas.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general fuera del ambito medico, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en VQA radiologica: el modelo responde preguntas si/no sobre radiografias y escaneos reales (SLAKE, VQA-RAD) con precision cercana al modelo completo en BF16, lo que permite reproducir experimentos localmente en un Mac.
- Prototipado de asistentes de triaje visual: integrado en un flujo que presenta una imagen y una pregunta cerrada al clinico, el modelo devuelve una respuesta breve que un profesional cualificado revisa antes de actuar.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion de precision entre BF16, 8 bits MLX, 4 bits MLX y GGUF en tareas medicas concretas.
- Educacion y formacion: como herramienta de apoyo para ilustrar como un modelo multimodal interpreta preguntas cerradas sobre imagenes medicas, siempre con supervision humana.
- Filtrado previo en pipelines de datos medicos: para clasificar o etiquetar imagenes con preguntas binarias de control de calidad antes de un analisis mas profundo.
- Desarrollo de aplicaciones locales en Apple Silicon: gracias a mlx-vlm y a un peso de 2,66 GB, permite ejecutar inferencia offline en portatiles Mac sin GPU dedicada, util en entornos con restricciones de privacidad de datos clinicos.

## Benchmarks y rendimiento

Los datos publicados comparan la cuantizacion con el modelo completo en preguntas si/no de los conjuntos de test SLAKE (355 preguntas, CC BY 4.0) y VQA-RAD (251 preguntas, CC0), con decodificacion greedy y lectura de la respuesta por su primera palabra.

| Pesos | SLAKE 355: aciertos | SLAKE: misma respuesta que el modelo completo | VQA-RAD 251: aciertos | VQA-RAD: misma respuesta que el modelo completo |
|---|---:|---:|---:|---:|
| Modelo completo BF16 (Transformers) | 295 | (el mismo) | 191 | (el mismo) |
| MLX 8 bits | 295 | 351 | 192 | 244 |
| MLX 4 bits | 292 | 336 | 190 | 232 |
| GGUF Q8_0 (llama.cpp) | no disponible | no disponible | 192 | 246 |
| GGUF Q4_K_M (llama.cpp) | no disponible | no disponible | 182 | 231 |

El autor aclara que esta comparacion verifica la conversion frente al modelo completo y no constituye un benchmark nuevo; la evaluacion propia del modelo esta en la model card del modelo base.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el peso en 8 bits ocupa 2,66 GB, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria unificada en Apple Silicon, segun el overhead de mlx-vlm (estimacion no publicada por el autor).
- GPU recomendadas: hardware Apple Silicon con soporte MLX; no se documentan requisitos para GPU NVIDIA o AMD en esta version.
- Cabe en equipos consumer Apple Silicon (Mac con memoria unificada de 8 GB o superior), siempre que se use el backend MLX.
- Opciones de despliegue: mlx-vlm (libreria principal, version 0.8.4 en la evaluacion); para otros entornos existen versiones GGUF Q8_0 y Q4_K_M ejecutables con llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en VQA-RAD (251) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/Qwen3.5-2B-MedVL-MLX-8bit | 2B (sin verificar) | no disponible | 192 aciertos | Apache-2.0 | Hugging Face, MLX |
| OpenMed/Qwen3.5-2B-MedVL (BF16) | 2B (sin verificar) | no disponible | 191 aciertos | Apache-2.0 | Hugging Face, Transformers |
| OpenMed/Qwen3.5-2B-MedVL-MLX-4bit | 2B (sin verificar) | no disponible | 190 aciertos | Apache-2.0 | Hugging Face, MLX |
| OpenMed/Qwen3.5-2B-MedVL-GGUF (Q8_0) | 2B (sin verificar) | no disponible | 192 aciertos | Apache-2.0 | Hugging Face, llama.cpp |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico y no debe usarse para diagnostico; las respuestas estan pensadas para ser revisadas por un profesional cualificado.
- Responde en una o dos palabras y puede cambiar de respuesta si se reformula la pregunta; el autor recomienda preguntar de varias formas antes de confiar en el resultado.
- La evaluacion publicada cubre solo preguntas si/no; las preguntas abiertas no se compararon.
- Solo soporta ingles.
- Procesa una unica imagen y una pregunta por turno; no se documenta soporte multi-imagen.
- Riesgo de alucinacion inherente a modelos de lenguaje; en ambito clinico el impacto de un falso positivo o falso negativo es alto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso previsto declarado por el autor es investigacion; el uso clinico real queda fuera del alcance declarado.
- Dependencia del backend MLX: esta version concreta solo es ejecutable en Apple Silicon; para otros entornos hay que recurrir a las versiones GGUF o al modelo BF16.
- El recuento de parametros de 2B procede del nombre del modelo y no ha sido verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL-MLX-8bit
- Modelo base (BF16): https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Version MLX 4 bits: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL-MLX-4bit
- Version GGUF: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL-GGUF
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Organizacion OpenMed: https://huggingface.co/OpenMed
- SDK OpenMed: https://github.com/maziyarpanahi/openmed
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil en X: https://x.com/OpenMed_AI
