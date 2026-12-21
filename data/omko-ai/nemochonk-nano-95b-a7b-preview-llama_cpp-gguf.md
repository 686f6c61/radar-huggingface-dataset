# omko-ai/NemoChonk-Nano-95B-A7B-Preview-llama_cpp-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de mezcla de expertos (MoE) de 95.200 millones de parametros totales con 6.700 millones activos, disenado para chat y vision, y con una ventana de contexto de hasta 1.048.576 tokens. Lo desarrolla Mistral AI bajo el identificador `mistralai/NemoChonk-Nano-95B-A7B-Preview`, y esta ficha corresponde a las compilaciones GGUF cuantizadas que publica el usuario omko-ai para su uso en llama.cpp.

El repositorio ofrece dos builds principales: Omko IQ1_M (25,4 GB) y Omko IQ3_XXS (41,4 GB), ademas de un codificador visual en Q8_0 (1,8 GB) necesario para la entrada de imagenes. La propuesta es comprimir un modelo MoE de casi 100.000 millones de parametros hasta un tamano que quepa en GPUs de 32 GB y 48 GB manteniendo un contexto de 131.072 tokens y el codificador visual activo.

La relevancia inmediata es que, segun las mediciones del autor frente al modelo BF16 original sobre 268.593 tokens, el build IQ3_XXS conserva el 94,2% de coincidencia en el siguiente token con una divergencia KLD media de 0,028, mientras que el IQ1_M baja al 86,7% con KLD 0,149. Son cifras que permiten ejecutar un modelo de ese tamano en hardware de consumo o de estacion de trabajo con un compromiso de calidad cuantificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer, con codificador visual y cabeza de prediccion multi-token |
| Parametros totales | 98.492.739.727 (95,2 B segun la model card) |
| Parametros activos | 6,7 B |
| Longitud de contexto | Hasta 1.048.576 tokens (1M); 131.072 tokens en los ajustes recomendados para 32 GB y 48 GB |
| Tipos de cuantizacion | Omko IQ1_M (1-bit, 25,4 GB) y Omko IQ3_XXS (3-bit, 41,4 GB); codificador visual en Q8_0 (1,8 GB) |
| Idiomas soportados | No disponible |
| Licencia | OOML (license_name: ooml, license_link: LICENSE) |
| Formato de pesos | GGUF (llama.cpp) |
| Entrada | Texto e imagen (pipeline image-text-to-text) |
| Runtime | llama.cpp build b13487 o superior |
| Receta de cuantizacion | Omko Fit v1 |

## Arquitectura y entrenamiento

La model card describe un modelo de mezcla de expertos de 95,2 B de parametros totales con 6,7 B activos, orientado a chat y vision, con contexto de 1M tokens. El repositorio incluye tambien una cabeza de prediccion multi-token (multi-token-prediction head), que en las builds de omko-ai va incluida en el tamano del archivo, mientras que Unsloth la distribuye como archivo separado. La entrada admite texto e imagen mediante un codificador visual que se sirve aparte en cuantizacion Q8_0 de 1,8 GB y que `llama-server` descarga automaticamente al usar `-hf`.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO u otro ajuste por preferencias. Tampoco se detalla la arquitectura interna de la mezcla de expertos (numero de expertos, top-k, mecanismo de enrutamiento) ni el tipo de atencion empleado. La model card si menciona que las builds fueron evaluadas sobre 200 prompts de conjuntos publicos de chat, codigo, uso de herramientas, matematicas y multilingue, y que esos prompts no se usaron para construir las cuantizaciones.

El trabajo tecnico propio de este repositorio es la cuantizacion: la receta Omko Fit v1 produce builds IQ1_M e IQ3_XXS que el autor compara con builds publicos de Xylolabs y Unsloth en llama.cpp, midiendo coincidencia del siguiente token y divergencia KLD respecto al modelo BF16 original.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de hasta 1.048.576 tokens.
- Razonamiento y resolucion de problemas, evaluado por el autor sobre prompts de matematicas y chat.
- Generacion de codigo, evaluada en el conjunto de prompts de codigo del autor.
- Uso de herramientas y function calling, segun los prompts de tool-use empleados en la evaluacion.
- Capacidades multilingues, presentes en el conjunto de evaluacion aunque no se enumeran los idiomas soportados.
- Entrada de imagen mediante el codificador visual Q8_0 (pipeline image-text-to-text).
- Prediccion multi-token mediante la cabeza incluida en las builds.
- Servidor con API compatible con OpenAI en `llama-server` (`http://localhost:8080/v1`), apto para integrarse en agentes y aplicaciones.
- Modo conversacional (tag `conversational`) y compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite arrastrar historiales largos, politicas de empresa y documentacion de producto sin truncar. El build IQ3_XXS cabe en una GPU de 48 GB con 131.072 tokens de contexto.
- Analisis de documentos extensos y codigo: con ventana de 1M tokens se pueden procesar repositorios completos o contratos largos en una sola pasada, usando el build IQ1_M en una GPU de 32 GB si el presupuesto de memoria es ajustado.
- Agentes con uso de herramientas: el soporte de function calling y la API compatible con OpenAI permiten conectarlo a frameworks de agentes que encadenan llamadas a APIs externas, busqueda o ejecucion de codigo.
- Asistentes con entrada de imagen: el codificador visual Q8_0 de 1,8 GB habilita casos de extraccion de datos de capturas, revision de interfaces o descripcion de diagramas tecnicos dentro de la misma conversacion.
- Generacion de codigo asistida en local: al ejecutarse en llama.cpp sobre GPU de consumo o estacion de trabajo, sirve para autocompletado y refactorizacion en entornos con requisitos de privacidad, sin enviar codigo a servicios externos.
- Evaluacion y prototipado de modelos MoE de gran escala: los datos de KLD y coincidencia de token permiten a un equipo decidir que cuantizacion usar segun su hardware y su tolerancia a la deriva respecto al BF16.
- Despliegue en portatiles con GPU dedicada: la model card indica explicitamente el uso de `--device` para seleccionar la GPU dedicada en equipos con GPU integrada, lo que cubre escenarios de desarrollo fuera de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente al modelo BF16 original, medidas sobre 268.593 tokens generados por el propio modelo a partir de 200 prompts:

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| Omko IQ1_M | 25,41 | 86,7% | 0,149 |
| Xylolabs IQ1_M | 24,74 | 69,2% | 0,842 |
| Unsloth UD-IQ2_XXS | 26,76 | 84,6% | 0,205 |
| Omko IQ3_XXS | 41,45 | 94,2% | 0,028 |
| Xylolabs IQ3_XXS | 40,60 | 88,1% | 0,115 |
| Unsloth UD-IQ3_XXS | 41,40 | 92,8% | 0,044 |
| Xylolabs IQ2_XXS | 28,21 | 74,1% | 0,571 |

Notas de medicion segun el autor: "same top token" es la frecuencia con la que el build elige el mismo siguiente token que el original; "mean KLD" mide la deriva de las probabilidades del siguiente token sobre los 1.024 tokens mas probables del original (menor es mejor). Todas las builds se ejecutaron con el mismo texto, la misma version de llama.cpp y los mismos ajustes. Los tamanos de omko-ai incluyen la cabeza de prediccion multi-token; los de Unsloth no la cuentan porque la distribuyen aparte.

## Requisitos de hardware

- Omko IQ1_M (25,4 GB de pesos): pico de 27,1 GiB con contexto de 131.072 tokens y codificador visual, segun medicion del autor en CUDA. Cabe en una GPU de 32 GB.
- Omko IQ3_XXS (41,4 GB de pesos): pico de 41,5 GiB con contexto de 131.072 tokens y codificador visual. Cabe en una GPU de 48 GB.
- Codificador visual: archivo Q8_0 de 1,8 GB, necesario para entrada de imagen en ambas builds.
- Hardware de referencia del autor: NVIDIA RTX PRO 6000 Blackwell (96 GB) en la nube; las mediciones de pico se realizaron en la misma plataforma con CUDA.
- GPU de consumo: la model card no confirma ejecucion en tarjetas de 24 GB; con IQ1_M el pico medido de 27,1 GiB queda por encima de ese limite.
- Despliegue: llama.cpp build b13487 o superior, usando `llama-server` con `-ngl 99` para descargar todas las capas en GPU. La API resultante es compatible con OpenAI en `http://localhost:8080/v1`.
- Ajustes de muestreo recomendados por el autor: `--temp 1.0 --top-p 1.0 --min-p 0.005`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La comparativa disponible es entre builds GGUF del mismo modelo base, no frente a otros modelos:

| Build | Tamano (GB) | Same top token | Mean KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko IQ1_M | 25,41 | 86,7% | 0,149 | OOML | Hugging Face (omko-ai) |
| Xylolabs IQ1_M | 24,74 | 69,2% | 0,842 | No disponible | No disponible |
| Unsloth UD-IQ2_XXS | 26,76 | 84,6% | 0,205 | No disponible | No disponible |
| Omko IQ3_XXS | 41,45 | 94,2% | 0,028 | OOML | Hugging Face (omko-ai) |
| Xylolabs IQ3_XXS | 40,60 | 88,1% | 0,115 | No disponible | No disponible |
| Unsloth UD-IQ3_XXS | 41,40 | 92,8% | 0,044 | No disponible | No disponible |

No se dispone de datos para comparar este modelo con alternativas de otros desarrolladores de la misma categoria (MoE de ~95 B con vision y contexto de 1M).

## Limitaciones y advertencias

- Licencia OOML: es una licencia personalizada del autor, no una licencia estandar como Apache 2.0 o MIT. Antes de uso comercial hay que revisar el archivo LICENSE del repositorio; la informacion disponible no detalla sus terminos.
- La cuantizacion a 1 bit (IQ1_M) implica una deriva medible: 86,7% de coincidencia de siguiente token y KLD 0,149 frente al BF16. Para tareas sensibles a la precision conviene IQ3_XXS (94,2% y KLD 0,028).
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponibles. Aunque la evaluacion incluye prompts multilingues, no se enumeran los idiomas cubiertos ni su calidad relativa.
- El contexto maximo de 1.048.576 tokens no se ha verificado en las condiciones de hardware recomendadas; las cifras de pico de memoria publicadas corresponden a 131.072 tokens.
- La ejecucion en GPUs de consumo de 24 GB no esta confirmada por el autor; el pico medido de IQ1_M es de 27,1 GiB.
- Los datos de KLD solo son comparables dentro de la misma columna y sobre el mismo texto de evaluacion; no deben compararse con cifras medidas en otros conjuntos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-20, por lo que no hay historial de uso en produccion.
- Requiere llama.cpp build b13487 o superior; versiones anteriores pueden no soportar la arquitectura o la cabeza de prediccion multi-token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/NemoChonk-Nano-95B-A7B-Preview-llama_cpp-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Receta de cuantizacion Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
