# StephenDev/GLM-4.7-Flash-mmproj

## Resumen

GLM-4.7-Flash-mmproj es un proyector multimodal experimental para el modelo de lenguaje zai-org/GLM-4.7-Flash (MoE de 31.2 B parametros totales, aproximadamente 3 B activos y dimension oculta 2048), empaquetado en formato GGUF mmproj compatible con llama.cpp. Lo publica el usuario StephenDev y combina el LLM base con el codificador visual google/siglip2-so400m-patch14-384 congelado en fp16, conectados mediante un proyector de dos capas lineales con activacion GELU (tanh) y tipo Janus-Pro. El resultado es un adaptador que habilita la entrada de imagenes (image-text-to-text) en el flujo de llama.cpp sin modificar los pesos del modelo de lenguaje.

La pieza es relevante porque permite desplegar capacidades de vision sobre un LLM MoE de ultima generacion usando la infraestructura estandar de llama.cpp, con un unico archivo `mmproj` adicional mediante el flag `--mmproj`. El autor lo marca explicitamente como experimental: el entrenamiento se realizo solo con captions cortos, se han procesado 24.129 de 60.000 muestras previstas y no hay evaluacion con benchmarks publicada. La licencia del paquete es MIT, aunque la disponibilidad comercial final depende tambien de las licencias de los modelos base (GLM-4.7-Flash y SigLIP2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (MLP de dos capas) sobre LLM MoE GLM-4.7-Flash + codificador visual SigLIP2-SO400M |
| Parametros totales | 31.2 B (LLM base); parametros del proyector no disponibles |
| Parametros activos | ~3 B (LLM base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Proyector en f16 (GGUF); cuantizacion del LLM base depende del usuario (ejemplo con IQ4_XS) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (paquete mmproj) |
| Formato de pesos | GGUF (mmproj f16) y safetensors (proyector y carpeta export) |

## Arquitectura y entrenamiento

El componente principal es el LLM zai-org/GLM-4.7-Flash, un transformer de mezcla de expertos (MoE) con 31.2 B parametros totales, aproximadamente 3 B activos y dimension oculta 2048. Los tokens visuales los produce el codificador google/siglip2-so400m-patch14-384, que permanece congelado en fp16. Un proyector de tipo Janus-Pro compuesto por `Linear(1152->2048) -> GELU(tanh) -> Linear(2048->2048)` con maestro en fp32 proyecta las representaciones visuales (1152 dimensiones) al espacio del LLM (2048). El preprocesado de imagen usa fondo gris 127 cuadrado, interpolacion bicubica, media y desviacion estandar 0.5/0.5, sin token CLS y 729 parches.

El entrenamiento del proyector uso datasets en streaming sin materializar: pixparse/cc3m-wds, Lin-Chen/ShareGPT4V, liuhaotian/LLaVA-Instruct-150K y StephenDev/GLM-4.7-Flash-mmproj-Dataset. Se procesaron 24.129 de las 60.000 muestras previstas, con una perdida final de 1.1550. El entrenamiento se realizo exclusivamente con captions cortos y no se ha realizado evaluacion con benchmarks. El artefacto se compila y ejecuta con un commit concreto de llama.cpp (`d106dbe71754139eb02cee17317ee915e8ffc0cd`).

## Capacidades

- Generacion de texto a partir de imagenes (descripcion de imagenes, VQA basico) mediante el pipeline image-text-to-text.
- Integracion con llama.cpp y su servidor `llama-server` mediante `--mmproj`.
- Funciona con el LLM base GLM-4.7-Flash, heredando sus capacidades de generacion de texto, razonamiento y codigo (siempre que se use el GGUF correspondiente del LLM base).
- Soporte de imagenes JPEG en base64 a traves de la API compatible con OpenAI `/v1/chat/completions`.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan tool calling, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Descripcion automatica de imagenes: el proyector transforma la imagen en 729 parches proyectados a la dimension del LLM para generar captions cortos, util en pipelines de catalogacion de contenidos.
- Asistencia de accesibilidad: generar descripciones textuales de imagenes subidas por un usuario mediante el endpoint `/v1/chat/completions`, aprovechando la simplicidad del despliegue con llama-server.
- Preprocesado de datasets visuales: etiquetado inicial de imagenes con descripciones breves para construir datasets de entrenamiento de mayor calidad.
- Prototipado de aplicaciones de vision en local: por la naturaleza experimental y la falta de benchmarks, encaja en pruebas de concepto y demos internas mas que en produccion.
- Integracion en flujos de CI en torno a llama.cpp: fijando el commit de llama.cpp documentado y un GGUF cuantizado del LLM base (por ejemplo IQ4_XS), se puede reproducir el entorno de inferencia.
- Moderacion de contenido basada en imagen y texto breve: generacion de resumenes textuales de imagenes para revision manual, dada la limitacion a captions cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha realizado evaluacion con benchmarks y que el entrenamiento solo cubrio captions cortos.

## Requisitos de hardware

- VRAM del proyector: el proyector en f16 y el codificador SigLIP2 congelado anaden una sobrecarga modesta; el repo completo ocupa 13.4 GB, pero el archivo `mmproj` es solo el proyector. No se especifica VRAM exacta para el proyector.
- VRAM del LLM base: depende de la cuantizacion del GGUF de GLM-4.7-Flash (el ejemplo usa IQ4_XS). No se publican cifras exactas de VRAM en la informacion disponible.
- GPUs recomendadas: no disponible (no se documentan).
- GPU de consumo: no disponible; la viabilidad depende del GGUF del LLM base y de la cuantizacion elegida.
- Despliegue: llama.cpp en el commit `d106dbe71754139eb02cee17317ee915e8ffc0cd`, usando `llama-server -m GLM-4.7-Flash-IQ4_XS.gguf --mmproj mmproj-GLM-4.7-Flash-f16.gguf`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables.

## Limitaciones y advertencias

- Experimental: entrenado solo con captions cortos y sin evaluacion con benchmarks, por lo que las capacidades visuales pueden ser fragiles y no aptas para produccion sin validacion.
- Entrenamiento incompleto: 24.129 de 60.000 muestras previstas.
- Solo idioma ingles segun la model card.
- Licencia MIT para el paquete mmproj, pero el uso comercial final depende tambien de las licencias de zai-org/GLM-4.7-Flash y google/siglip2-so400m-patch14-384, que no se detallan en la informacion disponible.
- Requiere un commit especifico de llama.cpp; otros commits pueden ser incompatibles con el formato Janus-Pro del proyector.
- Riesgo de alucinacion inherente al LLM base y a un proyector poco entrenado; no se han documentado sesgos especificos.
- El codificador visual va congelado en fp16 y el proyector en f16, lo cual fija parcialmente la precision del pipeline multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/StephenDev/GLM-4.7-Flash-mmproj
- LLM base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch14-384
- Dataset del autor (referenciado): https://huggingface.co/datasets/StephenDev/GLM-4.7-Flash-mmproj-Dataset
- Datasets de entrenamiento citados: https://huggingface.co/datasets/Lin-Chen/ShareGPT4V, https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Commit de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/d106dbe71754139eb02cee17317ee915e8ffc0cd
