# Xylolabs/gemma-4-E2B-MLX-8bit

## Resumen

Gemma 4 E2B MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo google/gemma-4-E2B, el miembro más pequeño de la familia Gemma 4 de Google DeepMind. La publica Xylolabs, un tercero que convierte los pesos originales a MLX para su ejecución en hardware Apple Silicon mediante la librería mlx-lm. El resultado es un checkpoint de 4.628.569.379 parámetros (4,63 mil millones) y 4,9 GB en disco, pensado para inferencia local en Macs con memoria unificada.

El modelo base es multimodal (texto, imagen y audio), pero esta conversión omite deliberadamente las torres de visión y audio, por lo que solo procesa y genera texto. Mantiene la ventana de contexto de 128K tokens que Gemma 4 asigna a los modelos pequeños de la familia, así como el soporte de más de 140 idiomas y los modos de razonamiento configurables del modelo original.

Es relevante porque permite ejecutar un modelo de la familia Gemma 4 en un Mac mini M4 de 16 GB con pérdida de calidad mínima frente a los pesos BF16: la model card reporta una KL de 0,002446 en WikiText-2 y un 97,441% de acuerdo top-1 con la referencia BF16, lo que lo convierte en una opción práctica para desarrollo y prototipado en local sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; variante E2B del modelo base) |
| Parametros totales | 4.628.569.379 (4,63 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (32K configurados en la guía de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta version); existe version 4 bits del mismo autor |
| Idiomas soportados | más de 140 idiomas (según la model card del modelo base); no se detalla lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm); también hay GGUF en otro repositorio del mismo autor |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B es un transformer de la familia Gemma 4 de Google DeepMind, disponible en variantes preentrenada e instruida. La familia combina arquitecturas densas y Mixture-of-Experts según el tamaño; la model card del modelo base no detalla la configuración interna concreta de la variante E2B, por lo que no se dispone de datos sobre número de capas, dimensión oculta ni composición exacta del dataset de entrenamiento. La familia se entrena con datos multimodales (texto, imagen, vídeo y audio) y aplica ajuste por instrucciones; la model card menciona modos de razonamiento configurables y capacidades mejoradas de código y agentes, pero no especifica el volumen de tokens ni si se empleó RLHF o DPO.

Esta conversión concreta de Xylolabs aplica cuantización de 8 bits sobre los pesos BF16 en formato MLX y elimina las torres de visión y audio, conservando únicamente el camino de texto. No se trata de un reentrenamiento: los pesos son una transformación del checkpoint original. La model card documenta la fidelidad de la cuantización mediante divergencia KL y acuerdo top-1 frente a BF16, lo que permite estimar la degradación introducida.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think en el modelo base).
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma, según la model card del modelo base.
- Soporte nativo de function calling y tool calling en el modelo base.
- Capacidades multilingües en más de 140 idiomas.
- En esta conversión MLX: solo texto; las capacidades de visión, vídeo y audio del modelo base no están disponibles porque las torres correspondientes se han omitido.
- Ejecución local en Apple Silicon mediante mlx-lm 0.32.2.

## Casos de uso

- Asistente de código en local: el modelo puede generar y explicar código en un Mac sin conexión a servicios externos, aprovechando los 4,9 GB de peso y la ventana de contexto amplia para incluir varios ficheros en el prompt.
- Prototipado de agentes con tool calling: al conservar el soporte de function calling del modelo base, sirve para desarrollar y depurar bucles de agente multi-paso en local antes de desplegar en servidores.
- Procesamiento de documentos largos: con contexto de hasta 128K tokens (32K según la configuración recomendada en la model card), puede resumir o extraer información de contratos, informes o transcripciones extensas.
- Atención al cliente automatizada en entornos con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, los datos de las conversaciones no salen del equipo, lo que facilita el cumplimiento de normativas de protección de datos.
- Generación de texto multilingüe: útil para redactar o traducir contenido en cualquiera de los más de 140 idiomas soportados por la familia, con la salvedad de que la calidad por idioma no está documentada en esta ficha.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 frente a BF16 y una alternativa de 4 bits, lo que lo convierte en un banco de pruebas práctico para medir el impacto de la cuantización en tareas propias.
- Educación e investigación sin GPU: estudiantes e investigadores pueden experimentar con un modelo de la familia Gemma 4 en un portátil Apple, sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

La model card de esta conversión solo publica métricas de fidelidad de cuantización (WikiText-2 y conjunto held-out) frente a los pesos MLX BF16 del modelo base, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit (esta version) | MLX 4-bit (mismo autor) |
|---|---|---|
| Tamano | 4,918 GB | 3,159935 GB |
| WikiText-2 KL | 0,002446 | 0,027355 |
| WikiText-2 top-1 | 97,441% | 92,676% |
| Held-out KL | 0,002459 | 0,025299 |
| Held-out top-1 | 97,902% | 93,069% |
| Answer check | 6/7 | 6/7 |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 4,9 GB para los pesos en 8 bits; la model card recomienda configurar 32K de contexto, lo que añade memoria para la caché KV no cuantificada en la tabla.
- Hardware validado en la model card: Mac mini M4 con 16 GB y 24 GB de memoria unificada, Mac Studio M5 Max (32, 40 y 48 GB), Mac Studio M5 Ultra (96, 256 y 512 GB).
- Cabe en GPUs de consumo Apple Silicon desde 16 GB de memoria unificada; no se documenta soporte para GPUs NVIDIA en esta conversión (el formato es MLX).
- Despliegue: mlx-lm 0.32.2 (comando mlx_lm.generate); para otros entornos existe la versión GGUF en Xylolabs/gemma-4-E2B-GGUF, compatible con llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-8bit | 4,63 mil millones | 128K (32K recomendado) | MLX safetensors 8-bit | Apache 2.0 | Solo texto; fidelidad top-1 97,4% vs BF16 |
| Xylolabs/gemma-4-E2B-MLX-4bit | no disponible (repo de 3,16 GB) | 128K (32K recomendado) | MLX safetensors 4-bit | Apache 2.0 | Solo texto; fidelidad top-1 92,7% vs BF16 |
| google/gemma-4-E2B (original) | no disponible en la informacion | 128K | safetensors BF16 | Apache 2.0 | Multimodal completo (texto, imagen, audio) |

No se dispone de datos de benchmarks de capacidad ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Esta conversión omite visión y audio: no puede procesar imágenes ni audio aunque el modelo base sí pueda.
- La cuantización a 8 bits introduce una degradación pequeña pero medible (KL de 0,002446 en WikiText-2); para tareas sensibles conviene validar contra los pesos BF16.
- No se documentan sesgos concretos en la información disponible; al ser un modelo entrenado con datos web a gran escala, es previsible que herede sesgos de esos datos.
- Riesgo de alucinación inherente a los modelos generativos; la model card no publica tasas de alucinación.
- La calidad por idioma no está documentada; el soporte de más de 140 idiomas es una afirmación de la model card del modelo base sin métricas por idioma en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio, que documenta la conversión y cuantización de los pesos.
- Dependencia de mlx-lm 0.32.2 y de hardware Apple Silicon; el despliegue en servidores con GPU NVIDIA requiere la versión GGUF.
- El repositorio tiene muy poca tracción (95 descargas, 0 likes en el momento de la consulta), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Versión MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Versión GGUF: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
