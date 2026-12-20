# nokkela-ai/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un modelo multimodal que acepta texto, imagen y vídeo como entrada y genera texto, incorporando un codificador de percepción ViT-G/14 de unos 1,8B parámetros. Su arquitectura se basa en la de Muse Glimmer 1.0 y está orientada a flujos de trabajo agénticos, programación y despliegue local eficiente.

La versión 1.5 mantiene el tamaño del modelo pero mejora las capacidades agénticas y de código, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, amplía el contexto hasta más de 1 millón de tokens y acelera la inferencia local mediante destilación con conciencia de cuantización (QAD) y decodificación especulativa con borradores DFlash-2 de unos 2,8B parámetros. La ficha corresponde a un fork independiente publicado por nokkela-ai con pesos completos en BF16, etiquetado con la región EU y compatible con endpoints.

Su relevancia actual radica en que combina ventana de contexto de 1M+, multimodalidad nativa y esquemas cuantizados (NVFP4 e INT4) pensados para hardware de consumo y aceleradores con operaciones INT8 nativas, lo que facilita su ejecución local sin renunciar a capacidades agénticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (29.776.626.688 segun metadatos del Hub, incluyendo codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos); NVFP4 (1x16 bloques, escalas FP8 + escala tensorial FP32); INT4 asimetrico (grupo 256, escalas y puntos cero FP16); W4A16 para el borrador DFlash-2; PTQ mixto para el codificador visual |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variantes cuantizadas en GGUF (Q4_1 / Q8_0 para el codificador visual) |

Datos adicionales de arquitectura: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), maximo de 4.096 tokens visuales por imagen y corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con un patron de atencion hibrido que alterna tres capas locales con ventana deslizante de 2048 y una capa global, lo que reduce el coste computacional en contextos largos mientras mantiene el acceso global. La atencion usa GQA con ratio 16:1 y compuertas, y la codificacion posicional RoPE con theta 500.000 se aplica solo en las capas locales. El codificador de percepcion es un ViT-G/14 de unos 1,8B parámetros con 50 capas, anchura 1536 y tamano de parche 14, que permite procesar hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento provienen de contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados por redes de proveedores externos y personal de Meta. La model card no detalla el numero de tokens ni si hubo fases de RLHF o DPO. La innovacion destacada es la destilacion con conciencia de cuantizacion (QAD) aplicada desde el modelo BF16 para producir dos esquemas cuantizados (NVFP4 e INT4), cada uno acompanado de un borrador DFlash-2 de unos 2,8B parámetros, 5 capas y QAT W4A16 para decodificacion especulativa. Ademas, se publica el motor muse-inference basado en PyTorch, ExecuTorch y Helio.

## Capacidades

- Generacion de texto y razonamiento con trazas mas concisas que en la version 1.0.
- Programacion y tareas de codigo complejas, con enfasis en flujos agénticos multi-paso.
- Comprension multimodal de imagen y video como entrada (salida solo texto).
- Llamada a herramientas (tool calling / function calling) con secuencias mas breves y eficientes.
- Razonamiento agéntico multi-paso para tareas de larga duracion.
- Manejo de contexto de 1M+ tokens para sesiones largas de codigo y agentes.
- Decodificacion especulativa mediante borradores DFlash-2 para acelerar la inferencia local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en IDE: con 1M+ tokens de contexto y soporte de tool calling, el modelo puede mantener el estado de un repositorio completo y ejecutar tareas de edicion multi-archivo dentro de un bucle agéntico.
- Agentes autonomos de larga duracion: las trazas de razonamiento y las secuencias de llamadas a herramientas mas concisas reducen el coste por tarea en pipelines agénticos de varios pasos.
- Atencion al cliente multimodal: el modelo acepta imagenes y video, lo que permite gestionar consultas con capturas de pantalla o clips de video junto con texto en conversaciones multi-turno.
- Analisis de documentos y capturas: con hasta 4.096 tokens visuales por imagen, es adecuado para extraer informacion de interfaces, graficos o documentos escaneados.
- Despliegue local en estaciones de trabajo: las variantes NVFP4 e INT4 con QAD permiten ejecutar el modelo en GPUs de consumo y en hardware con operaciones INT8 nativas (Apple M5+, GPUs pre-Blackwell, AMD/Intel y CPU).
- Generacion de codigo en produccion: su integracion en pipelines de CI/CD es viable gracias a la compatibilidad con endpoints y a la disponibilidad de pesos en safetensors y GGUF.
- Revision de codigo asistida por video o imagenes: puede analizar grabaciones de pantalla o diagramas junto con el codigo fuente para detectar problemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que NVFP4 presenta una perdida media de precision del 1,3% frente al modelo BF16, mientras que INT4 presenta un 2,0%, con un consumo de memoria similar entre ambos esquemas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 60 GB para los pesos (el repositorio ocupa 59,6 GB), mas la cache KV y activaciones; requiere GPU de clase A100 80GB, H100 o similar.
- VRAM estimada en NVFP4 o INT4: aproximadamente 15-20 GB para los pesos del LLM, mas el codificador visual y la cache KV; cabe en GPUs de consumo de gama alta (RTX 4090 24GB) y en Apple M5+ con Neural Accelerators.
- Aceleracion nativa NVFP4: NVIDIA Blackwell (Tensor Cores NVFP4 nativos).
- Aceleracion nativa INT8: Apple M5+, NVIDIA pre-Blackwell, GPUs AMD/Intel y CPU.
- Runtimes sin aceleracion nativa: pueden servir ambos formatos en W4A16 con activaciones BF16/FP16.
- Opciones de despliegue: transformers, motor muse-inference (PyTorch, ExecuTorch, Helio), GGUF para llama.cpp/Ollama; la model card menciona una guia de inicio temporal hasta que los motores upstream soporten Muse Glimmer 1.5 de forma nativa.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash-2 y la QAD se presentan como mecanismos de aceleracion, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B (denso) | 1M+ | Texto, imagen, video (entrada) | Apache 2.0 | Hugging Face (fork nokkela-ai y original meta-models) |
| Muse Glimmer 1.0 30B | ~29,6B (denso) | No disponible | No disponible | Apache 2.0 | Coleccion Muse Glimmer 1.5 en Hugging Face |
| Alternativas de ~30B denso | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos comparables, por lo que la comparativa se limita a parametros, contexto, modalidades y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento usa datos de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como todo LLM, puede generar contenido incorrecto, especialmente en tareas de codigo o agentes con herramientas.
- Limitaciones de contexto: aunque soporta 1M+ tokens, la atencion local con ventana de 2048 en tres de cada cuatro capas puede degradar el acceso preciso a informacion muy distante.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingue en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de los datos de entrenamiento de Meta.
- Caveats de produccion: el soporte nativo de Muse Glimmer 1.5 en motores upstream es temporalmente limitado (la model card remite a una guia de inicio); los esquemas cuantizados pierden entre un 1,3% y un 2,0% de precision media frente a BF16; el fork de nokkela-ai tiene 0 descargas y 0 likes, por lo que su mantenimiento y verificacion son responsabilidad del publicador.
- El codificador visual en PTQ mixto puede introducir degradacion adicional en tareas de percepcion fina.

## Enlaces

- Fork en Hugging Face: https://huggingface.co/nokkela-ai/Muse-Glimmer-1.5-30B
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre escalas NVFP4 en cache KV: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Banner del fork: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
