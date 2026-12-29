# seanlab007/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion dedicado (ViT-G/14 de unos 1,8B), desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Se construye sobre la arquitectura de Muse Glimmer 1.0 y esta orientado a flujos de trabajo agenticos y de programacion, con enfasis en el despliegue local eficiente.

El modelo mantiene el mismo tamano que su predecesor pero mejora las capacidades agenticas y de codigo, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, y amplia la ventana de contexto hasta mas de 1 millon de tokens. Ademas incorpora soporte nativo de imagen y video como entrada, con salida exclusivamente textual.

Su relevancia actual radica en que combina contexto ultralargo, multimodalidad y un esquema de cuantizacion especifico (NVFP4 e INT4) entrenado mediante destilacion con conciencia de cuantizacion, junto con decodificacion especulativa mediante borradores DFlash-2, lo que lo hace apto para inferencia en hardware de consumo sin renunciar a una degradacion de precision contenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador de vision; 29.776.626.688 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4, INT4 (INT4w/INT8a), W4A16, MXFP8 en el codificador, Q4_1/Q8_0 en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); GGUF mencionado para el codificador en INT4 |

Otros datos tecnicos relevantes: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, codificacion posicional RoPE (theta = 500.000) solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), maximo de 4.096 tokens visuales por imagen y fecha de corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso con atencion hibrida local/global: tres capas locales con ventana deslizante de 2048 seguidas de una capa global, lo que reduce el coste de atencion en secuencias largas manteniendo acceso global periodico. La atencion usa GQA con ratio 16:1 y compuertas, y el FFN es SwiGLU. El codificador de percepcion es un ViT-G/14 de 50 capas y anchura 1536 con patch de 14, de unos 1,8B de parametros, que alimenta tokens visuales al modelo de lenguaje.

Los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta. No se indica el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es la destilacion con conciencia de cuantizacion (QAD) aplicada a dos esquemas (NVFP4 e INT4), cada uno acompanado de borradores DFlash-2 de unos 2,8B y 5 capas entrenados con QAT W4A16 para decodificacion especulativa, ademas de codificadores de percepcion con PTQ de precision mixta. Se publica tambien el motor muse-inference, basado en PyTorch, ExecuTorch y Helion, que expone un servidor HTTP local con soporte de tool calling y multi-sesion.

## Capacidades

- Generacion de texto y razonamiento con trazas mas concisas que la version 1.0.
- Programacion y tareas de codigo complejas, incluidas tareas agenticas de varios pasos.
- Entrada multimodal: texto, imagen y video; salida solo de texto.
- Llamada a herramientas (tool calling) y function calling, con secuencias de llamadas mas breves.
- Flujos agenticos multi-paso y razonamiento encadenado.
- Manejo de contexto ultralargo (1M+ tokens) para sesiones prolongadas de codigo y agentes.
- Decodificacion especulativa con borradores DFlash-2 para acelerar la inferencia local.
- Capacidades multilingues: no disponible (no se detallan idiomas).
- Modo de razonamiento extendido: no disponible como caracteristica explicita en la informacion.

## Casos de uso

- Asistentes de programacion en IDE: el modelo puede mantener sesiones de refactorizacion sobre repositorios grandes gracias a la ventana de 1M+ tokens, y su soporte de tool calling permite invocar herramientas de compilacion, tests y control de versiones dentro del bucle del agente.
- Agentes autonomos de varios pasos: la reduccion de trazas de razonamiento y de secuencias de llamadas disminuye el coste computacional por tarea, lo que lo hace adecuado para pipelines donde el agente ejecuta decenas de acciones encadenadas.
- Analisis de documentos con imagenes y video: al aceptar imagen y video como entrada (hasta 4.096 tokens visuales por imagen), sirve para extraer informacion de capturas, diagramas o grabaciones y responder preguntas sobre ellos.
- Despliegue local en estaciones de trabajo: los esquemas NVFP4 e INT4 con destilacion QAD permiten ejecutar el modelo en GPUs Blackwell o en hardware con operaciones INT8 nativas (Apple M5+, GPUs pre-Blackwell, AMD/Intel), con una perdida media de precision de 1,3% en NVFP4 y 2,0% en INT4.
- Servidor local para aplicaciones existentes: muse-inference levanta un servidor HTTP local con multi-sesion y tool calling, de modo que aplicaciones de escritorio o agentes locales pueden apuntar a el sin infraestructura en la nube.
- Revision de codigo en CI/CD: integrado como servicio local, el modelo puede analizar diffs y ficheros completos de un repositorio, emitir comentarios y proponer parches, aprovechando el contexto largo para no truncar el codigo relevante.
- Atencion al cliente multimodal: conversaciones multi-turno con contexto largo donde el usuario adjunta capturas o videos de un problema, y el modelo mantiene el hilo durante sesiones extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la perdida media de precision de las variantes cuantizadas frente al modelo BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- VRAM estimada en BF16: unos 60 GB de pesos (el repositorio ocupa 59,6 GB), mas cache KV y activaciones; requiere al menos una GPU de 80 GB (A100 80GB, H100) o reparto entre varias.
- VRAM estimada en NVFP4 o INT4: aproximadamente la mitad del peso en BF16, en torno a 15-17 GB de pesos del LLM mas el codificador y el borrador DFlash-2 (2,8B), lo que situa el total en el rango de 20-25 GB segun configuracion.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; GPUs pre-Blackwell, AMD/Intel y Apple M5+ con aceleradores neuronales para INT4/INT8. En consumer, cabe en tarjetas de 24 GB en cuantizacion de 4 bits, con margen ajustado.
- Opciones de despliegue: transformers para BF16, muse-inference (servidor HTTP local con tool calling y multi-sesion), y formatos GGUF mencionados para el codificador (Q4_1/Q8_0). No se detalla soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible; se indica que la decodificacion especulativa con DFlash-2 acelera la inferencia local en hardware de consumo compatible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible. La unica comparacion interna es con Muse Glimmer 1.0, del que se indica que 1.5 mejora capacidades agenticas y de codigo, eficiencia de razonamiento, manejo de contexto largo y velocidad de inferencia local sin aumentar el tamano.

| Modelo | Parametros | Contexto | Multimodal | Licencia |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B | 1M+ | Si (imagen y video) | Apache 2.0 |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos de productos y servicios de Meta y de terceros, es esperable que herede sesgos de esas fuentes.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de 30B, puede producir contenido incorrecto, especialmente en tareas de codigo o datos factuales.
- Limitaciones de contexto o idioma: la ventana es de 1M+ tokens, pero no se especifican idiomas soportados ni su calidad relativa; el maximo de tokens visuales por imagen es 4.096, lo que limita el detalle en imagenes muy densas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento de terceros no detalladas.
- Caveats para produccion: la cuantizacion introduce perdidas medibles (1,3% NVFP4, 2,0% INT4); el soporte nativo en motores upstream es temporalmente limitado y requiere la guia de inicio proporcionada; el motor muse-inference es reciente y su madurez no esta documentada; el modelo no genera imagenes ni audio, solo texto.
- Fecha de corte de conocimiento: 2026-02-28, por lo que no conoce eventos posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seanlab007/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor muse-inference: https://github.com/meta-models/muse-inference
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion (NVFP4, sin escala global): https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
