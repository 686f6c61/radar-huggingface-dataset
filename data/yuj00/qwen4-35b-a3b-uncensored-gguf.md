# yuj00/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, distribuida por el usuario yuj00 a partir del trabajo de cuantización de AtomicChat. Se trata de una variante "uncensored" obtenida mediante técnicas de abliteration (eliminación de direcciones de rechazo en los pesos), orientada a ejecución local con llama.cpp y con soporte de pipeline image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

El modelo pertenece a la familia Qwen4 en configuración MoE (Mixture of Experts), con 35B parámetros totales y aproximadamente 3B parámetros activos por token según la nomenclatura A3B. La cuantización se realizó con imatrix y se ofrecen múltiples niveles de compresión (desde IQ2_XXS hasta IQ4_XS en la información disponible), lo que permite desplegarlo en hardware de consumo con VRAM limitada.

Su relevancia radica en combinar un modelo MoE de gran tamaño total con activación reducida, cuantizaciones agresivas y una versión sin filtros de contenido, lo que lo hace atractivo para investigación en alineación, evaluación de sesgos y despliegue local en entornos donde se requiere control total sobre el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, según nomenclatura A3B del modelo base |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS (GGUF); también disponibles BF16, FP8 y NVFP4 en safetensors según la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso equivalente. La variante distribuida aquí ha sido sometida a un proceso de abliteration para eliminar las direcciones de activación asociadas al rechazo de peticiones, dando lugar a la versión "uncensored". La cuantización GGUF se realizó con imatrix (matriz de importancia) para preservar la calidad en niveles de compresión bajos.

La model card menciona dos versiones: v1.8 (original) y v6 (con un Repair LoRA separado). Según los datos del autor, en 2.400 ejecuciones emparejadas, v6 con Repair utilizó un 19,1% menos de tokens de salida y tardó un 17,1% menos de tiempo que v1.8. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text declarado).
- Ejecución local mediante llama.cpp y Atomic Chat.
- Versión sin filtros de contenido (uncensored) mediante abliteration.
- Soporte de cuantizaciones dinámicas AD (Atomic Dynamic) con imatrix.
- Compatibilidad con Repair LoRA en la versión v6 para reducir tokens de salida y latencia.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible.

## Casos de uso

- Investigación en alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con la versión original de Qwen4-35B-A3B, útil para analizar qué comportamientos se eliminan y cuáles persisten.
- Evaluación de sesgos y robustez: al carecer de filtros de rechazo, sirve para generar conjuntos de datos adversarios y medir la respuesta del modelo ante prompts sensibles en entornos controlados de laboratorio.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones IQ2/IQ3/IQ4, puede ejecutarse en GPUs de consumo con VRAM limitada usando llama.cpp, sin depender de APIs externas.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en flujos locales.
- Generación de contenido creativo sin restricciones editoriales: para proyectos donde se requiere libertad expresiva y el operador asume la responsabilidad del filtrado posterior.
- Experimentación con cuantizaciones dinámicas: útil para comparar calidad y velocidad entre AD-IQ2_XXS, AD-IQ3_S y AD-IQ4_XS en distintas configuraciones de hardware.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: la disponibilidad de múltiples formatos (GGUF, safetensors BF16/FP8/NVFP4) facilita validar comportamiento entre precisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas comparativas internas entre v1.8 y v6 con Repair LoRA: en 2.400 ejecuciones emparejadas, v6 con Repair usó un 19,1% menos de tokens de salida y tardó un 17,1% menos de tiempo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repo (517,5 GB para todas las variantes) y en las cuantizaciones IQ2 a IQ4 de un modelo de 35B parámetros, las versiones IQ2 rondarían ~10-12 GB, IQ3 ~15-17 GB e IQ4 ~19-21 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente sí en cuantizaciones IQ2/IQ3 para GPUs con 12-24 GB de VRAM, pero no confirmado.
- Opciones de despliegue: llama.cpp (principal), Atomic Chat; también existen safetensors BF16/FP8/NVFP4 y una versión MLX 4-bit para Apple Silicon.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| yuj00/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Variante uncensored con abliteration, cuantizaciones IQ2-IQ4 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con filtros de seguridad |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX | Misma familia, formato para Apple Silicon |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible sin restricciones; el operador asume la responsabilidad legal y ética de su uso.
- Riesgo elevado de alucinación inherente a modelos cuantizados en niveles IQ2/IQ3, donde la pérdida de precisión puede degradar la coherencia.
- No se dispone de información sobre idiomas soportados ni sobre longitud de contexto, lo que dificulta planificar despliegues en producción.
- El recuento de parámetros está marcado como "sin verificar" por la propia plataforma; no debe inferirse VRAM exacta a partir del nombre.
- El tamaño del repositorio (517,5 GB) incluye todas las variantes y shards; descargar solo los ficheros necesarios.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales que conviene revisar.
- No hay benchmarks públicos que permitan comparar el rendimiento de esta variante uncensored frente al modelo base.
- La fecha de creación (2026-12-17) y el estado del repositorio (0 descargas, 0 likes) sugieren un modelo reciente y sin validación comunitaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/yuj00/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio original de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Versión MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Acceso vía API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
