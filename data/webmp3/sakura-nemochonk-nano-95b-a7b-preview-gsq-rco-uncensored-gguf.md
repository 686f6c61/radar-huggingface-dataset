# webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Uncensored-GGUF

## Resumen

Sakura · NemoChonk-Nano-95B-A7B-Preview GSQ-RCO Uncensored es una conversión a GGUF (cuantización IQ3_XXS) de una versión con el comportamiento de rechazo reducido del modelo Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) de 95B parámetros totales y 7B activos. La cuantización base (GSQ-RCO) fue producida por ISTA-DASLab y la edición de rechazo procede de OpenUncensored (LoRA) y la conversión a GGUF de biscet. Es un lanzamiento comunitario independiente, no oficial de Mistral ni de ISTA.

El modelo es multimodal: el pipeline declarado es image-text-to-text, y el repositorio incluye ficheros `mmproj` para la torre de visión. La relevancia de esta versión radica en que permite ejecutar un MoE multimodal de 95B en equipos con alrededor de 40-64 GB de memoria gracias a la cuantización de 3 bits, con soporte de decodificación especulativa mediante el fichero `mtp-` del repositorio de ISTA.

La edición "uncensored" elimina los rechazos ante prompts sensibles, según la prueba declarada por el autor (0/16 rechazos frente a 15/16 del original de ISTA en 16 prompts sensibles), pero la calidad tras la modificación no ha sido medida por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (multimodal con torre de visión) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (según nomenclatura A7B) |
| Longitud de contexto | 32.768 recomendado en el comando de ejecución (ventana máxima real no disponible) |
| Tipos de cuantizacion | IQ3_XXS (fichero principal, 37,2 GB); mmproj en Q8_0 (1,8 GB) y BF16 (3,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 42,4 GB |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, una arquitectura de mezcla de expertos con 95.192.439.439 parámetros totales y 7B parámetros activos por token (por ello la denominación A7B). Incluye capacidad multimodal (torre de visión separada en ficheros `mmproj`) y soporta decodificación especulativa mediante un módulo `mtp-` (multi-token prediction) proporcionado en el repositorio de ISTA-DASLab.

No se dispone de información sobre los datos de entrenamiento (número de tokens, composición, uso de RLHF/DPO) en la documentación proporcionada. La cuantización base GSQ-RCO fue realizada por ISTA-DASLab con imatrix. La reducción del comportamiento de rechazo se aplicó mediante un LoRA de OpenUncensored, convertido posteriormente a GGUF por biscet. El autor indica que no ha medido la calidad tras la edición de rechazo.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversational).
- Entrada multimodal de imagen y texto (image-text-to-text), con torre de visión en `mmproj` Q8_0 o BF16.
- Modos de esfuerzo de razonamiento: `low`, `high` (por defecto) y `max`.
- Decodificación especulativa mediante el fichero `mtp-` del repositorio de ISTA.
- Comportamiento de rechazo reducido: en la prueba declarada por el autor, 0/16 rechazos en prompts sensibles frente a 15/16 del original de ISTA.
- Soporte de tool calling y agentes: no verificado por el autor (declarado como no medido).
- Multilingüismo: no disponible en la información proporcionada.
- Compatible con llama.cpp y `llama-server` (bandera `--jinja` para plantillas de chat).

## Casos de uso

- Ejecución local de un MoE multimodal de 95B en equipos con 40-64 GB de memoria: la cuantización IQ3_XXS (37,2 GB) permite cargar el modelo en un PC con GPU unificada o en una GPU con 48 GB o más, manteniendo 7B parámetros activos por token para una inferencia razonablemente rápida.
- Investigación sobre seguridad y alineación: disponer de una versión "abliterated" (sin rechazos) junto al original de ISTA permite comparar comportamientos de rechazo y evaluar los efectos de la edición en un MoE de gran tamaño.
- Asistencia multimodal de imágenes en local: con los ficheros `mmproj` se puede realizar preguntas y respuestas sobre imágenes sin enviar datos a servicios en la nube.
- Prototipado de agentes conversacionales: el modo de razonamiento (`low`/`high`/`max`) y la plantilla Jinja de `llama-server` permiten ajustar el coste de cómputo frente a la profundidad de razonamiento.
- Aceleración de inferencia con decodificación especulativa: el fichero `mtp-` de ISTA permite reducir latencia en generación de texto largo mediante predicción multi-token.
- Evaluación de cuantizaciones de 3 bits: el repositorio permite estudiar las pérdidas de calidad de IQ3_XXS frente a pesos BF16 en un MoE de 95B, útil para investigadores que deciden qué cuantización desplegar.
- Pruebas de prompts sensibles: el autor realizó una comprobación con 16 prompts sensibles y 6 inocuos; este tipo de pruebas puede replicarse para validar comportamiento tras la edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El único dato experimental es la prueba de rechazos del autor, que no es un benchmark:

| | Sensibles rechazados | Inocuos rechazados |
|---|---:|---:|
| IQ3_XXS original de ISTA | 15/16 | 0/6 |
| Este fichero | 0/16 | 0/6 |

Condiciones: mismo conjunto de prompts, esfuerzo de razonamiento `low`, una sola ejecución, detección por coincidencia de frases, límite de 900 tokens por respuesta (5 prompts se repitieron con 6.000 tokens). El gráfico de benchmarks de ISTA (`figs/ista-benchmarks.png`) corresponde a sus ficheros originales, no a esta versión. Calidad tras la modificación, visión, tool calling y contextos largos no han sido medidos por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: 37,2 GB (fichero IQ3_XXS) + 1,8 GB (mmproj Q8_0) + margen para contexto (32.768 tokens) y caché KV. Con mmproj BF16 serían 3,4 GB.
- GPU recomendadas: GPU con 48 GB o más (A6000, L40S, A100 40/80 GB, H100) para cargar el modelo completo con `-ngl 99`. Alternativa en memoria unificada: PC con 64 GB (AMD Strix Halo, como el usado por el autor con el motor Strata).
- Cabe en consumer GPU: con 37,2 GB de pesos no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) a esta cuantización; requeriría cuantizaciones más agresivas no disponibles en este repositorio (no se ofrecen Q2 en la información disponible).
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -c 32768 --temp 1.0 --top-p 1.0 --min-p 0.005 -ngl 99`), motor Strata (probado por el autor), y otros motores compatibles con GGUF. vLLM, TGI y Ollama no aparecen en la documentación proporcionada como verificados.
- Latencia y throughput estimados: no disponibles. El autor solo indica que el modelo carga y genera texto en llama.cpp y que se ejecutó en un PC de 64 GB con GPU unificada AMD Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Situación |
|---|---|---|---|---|---|
| Este fichero (Sakura, IQ3_XXS) | 95B totales / 7B activos | 32.768 (recomendado) | Mistral 5 Ecosystem Open-Weight | GGUF IQ3_XXS | No oficial, editado (sin rechazos) |
| ISTA-DASLab NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | GGUF (cuantización original) | Base oficial de cuantización, con rechazos (~15/16 en prompts sensibles) |
| Mistral 5 Nano Preview (original) | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Safetensors (presumible) | Publicación oficial sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~95B con 7B activos) en la información proporcionada; por tanto, la comparativa se limita a las tres variantes del mismo modelo.

## Limitaciones y advertencias

- La edición "uncensored" elimina los rechazos: el modelo puede producir contenido dañino o incorrecto, y el autor declara explícitamente que la responsabilidad del uso recae en el usuario.
- La calidad tras la sustitución del comportamiento de rechazo no ha sido medida por el autor; se desconoce si otros modos de expertos del MoE se han degradado.
- La prueba de rechazos es una comprobación puntual (16 prompts sensibles, 6 inocuos, una ejecución, `low`), no un benchmark; no es representativa.
- No se han verificado visión, tool calling ni contextos largos en esta versión; las capacidades correspondientes se heredan del modelo base sin validación declarada.
- Riesgo de alucinación: no cuantificado en la documentación.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia: mistral-5-ecosystem-open-weight-license (etiquetada como "other"), lo que impone restricciones específicas al uso comercial; consultar `LICENSE.md` incluido en el repositorio.
- Lanzamiento comunitario independiente: no está respaldado por Mistral ni por ISTA-DASLab.
- Compatibilidad de motores: solo llama.cpp y el motor Strata están declarados; otros motores (vLLM, TGI, Ollama) no constan verificados.
- La cuantización IQ3_XXS de 3 bits implica pérdida de calidad frente a BF16 que no está documentada cuantitativamente en esta versión.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Uncensored-GGUF
- Repositorio de cuantización base de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Modelo original Mistral 5 Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- LoRA de edición de rechazo (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA
- Conversión a GGUF (biscet): https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-ABLITERATED-LoRA
- Licencia incluida en el repositorio: LICENSE.md
- README en chino: README_zh.md
