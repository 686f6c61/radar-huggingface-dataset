# omegabiel/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje multimodal nativo y de pesos abiertos desarrollado por Moonshot AI, presentado como su modelo mas capaz de la clase 3T hasta la fecha. Se trata de un Mixture-of-Experts (MoE) de 2,8 billones de parametros totales con 104.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos frontera de gran escala. Segun la model card, ha sido post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream, y es el primer modelo de la serie K3.1.

El modelo resuelve el problema de construir agentes autonomos capaces de operar sobre ventanas de contexto extremadamente largas (1 millon de tokens) manteniendo capacidades de codigo, creacion 3D, investigacion financiera y precision factual. Su naturaleza nativamente multimodal (pipeline image-text-to-text) le permite procesar imagenes ademas de texto. La arquitectura combina atencion KDA (Kimi Delta Attention) y Gated DSA (DeepSeek Sparse Attention) en una proporcion de 69 y 24 capas respectivamente, con 93 capas en total.

Es relevante ahora porque representa uno de los pocos modelos abiertos de escala 3T con contexto de 1M tokens y capacidades agenticas declaradas, publicado bajo una licencia propia (kimi-k3.1-pro). El repositorio de Hugging Face ocupa 1561,4 GB y esta disponible en formato safetensors con cuantizacion de 8 bits mediante compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida KDA + Gated DSA |
| Parametros totales | 2,8 billones (2.780.110.363.392) |
| Parametros activos | 104.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8 bits (compressed-tensors); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (licencia propia, categoria "other") |
| Formato de pesos | safetensors (compressed-tensors, 8 bits) |
| Capas totales | 93 (1 capa densa) |
| Composicion de atencion | 69 capas KDA + 24 capas Gated DSA |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de cabeza indice DSA | 128 |
| Cabezas indice DSA | 32 |
| Top-K indice DSA | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160K |
| Tamano del repositorio | 1561,4 GB |

## Arquitectura y entrenamiento

Kimi K3.1 Pro emplea una arquitectura transformer con mezcla de expertos (MoE) de tipo disperso. De las 93 capas, solo una es densa; el resto combina dos mecanismos de atencion: 69 capas con KDA (Kimi Delta Attention) y 24 capas con Gated DSA (DeepSeek Sparse Attention). La capa DSA incorpora un mecanismo de indexacion con 32 cabezas de dimension 128 y un Top-K de 2048, lo que permite atender de forma selectiva y eficiente sobre contextos muy largos. El MoE cuenta con 896 expertos, de los cuales se activan 16 por token, mas 2 expertos compartidos, con una dimension latente de 3584 y 3072 por experto. La dimension oculta de atencion es 7168 con 96 cabezas.

Segun la model card, el modelo es nativamente multimodal (entrada de imagen y texto) y fue post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas adicionales como DPO o RLHF supervisado mas alla del RL conjunto mencionado. La innovacion tecnica destacable es la combinacion de atencion KDA y Gated DSA para sostener una ventana de 1M tokens, junto con el esquema MoE de grano fino (896 expertos, 16 activos).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Razonamiento complejo y resolucion de problemas en multiples pasos.
- Generacion y comprension de codigo, con mejoras sustanciales declaradas en la model card.
- Capacidades matematicas y de investigacion financiera.
- Creacion 3D (declarada como mejora sustancial en la model card).
- Precision factual mejorada respecto a Kimi K3.
- Procesamiento de imagenes (image-text-to-text, multimodal nativo).
- Capacidades agenticas: el modelo se describe como "agentic model" orientado a tareas de agente.
- Ventana de contexto de 1M tokens para documentos y conversaciones extensas.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Analisis de repositorios completos de codigo: con 1M tokens de contexto, el modelo puede ingerir grandes bases de codigo y responder preguntas de arquitectura, refactorizacion o deteccion de bugs sin fragmentar el contexto.
- Agentes autonomos de investigacion: el modelo puede orquestar tareas multi-paso (busqueda, sintesis, verificacion) gracias a su entrenamiento con RL sobre dominios downstream y su capacidad agentica declarada.
- Investigacion financiera asistida: analisis de informes anuales, transcripciones de llamadas de resultados y datos de mercado en una sola ventana de contexto para generar resumenes y comparativas.
- Creacion 3D y prototipado: generacion de descripciones y assets 3D a partir de imagenes de referencia, aprovechando su naturaleza multimodal.
- Asistencia en documentacion tecnica extensa: procesamiento de manuales, normativas o papers de cientos de miles de tokens para responder consultas con trazabilidad al documento.
- Atencion al cliente especializada: gestion de conversaciones multi-turno con historial largo e imagenes adjuntas (capturas, productos) gracias al pipeline image-text-to-text.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD para revision automatica de cambios y generacion de tests, aunque requiere validacion del soporte de tool calling no confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1561,4 GB en safetensors de 8 bits, por lo que la inferencia requiere del orden de 1,5 TB de memoria agregada. No es viable en una sola GPU.
- GPU recomendadas: despliegue multi-nodo con GPUs de centro de datos (H100 80 GB, H200, A100 80 GB). Se necesitarian decenas de aceleradores para alojar los pesos en 8 bits.
- Consumer GPU: no cabe en ninguna GPU de consumo (RTX 4090 de 24 GB, etc.) ni en configuraciones multi-GPU de consumo.
- Opciones de despliegue: al estar en formato compressed-tensors y transformers, el despliegue requeriria frameworks compatibles con cuantizacion compressed-tensors y paralelismo tensorial/mixto (por ejemplo vLLM o TGI con soporte de la arquitectura kimi_k31 y custom_code). llama.cpp y Ollama no son viables por el tamano.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8 T | 104 B | 1M | kimi-k3.1-pro (propia) | Pesos abiertos en HF |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Referenciado como base del post-entrenamiento |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgos derivados de los datos de entrenamiento, no especificados.
- Riesgo de alucinacion: la model card declara mejoras en precision factual, pero no se aportan metricas que cuantifiquen la tasa de alucinacion.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible, por lo que no puede garantizarse un rendimiento uniforme fuera del ingles.
- Restricciones de licencia: la licencia es propia (kimi-k3.1-pro, categoria "other"); es imprescindible revisar los terminos del archivo LICENSE del repositorio oficial antes de cualquier uso comercial.
- Requisitos de infraestructura: el tamano de 1561,4 GB y los 2,8 T de parametros hacen inviable el despliegue en hardware de consumo; se requiere infraestructura de centro de datos.
- Soporte de tool calling y modo thinking no confirmados: no deben asumirse en produccion sin validacion previa.
- El repositorio indicado (omegabiel/Kimi-K3.1-Pro) es un espejo o reupload; conviene verificar la procedencia y la integridad de los pesos frente al repositorio oficial de Moonshot AI.
- Fecha de creacion del repositorio: 2026-12-06, sin actualizaciones posteriores registradas.

## Enlaces

- Hugging Face (repositorio indicado): https://huggingface.co/omegabiel/Kimi-K3.1-Pro
- Hugging Face oficial de Moonshot AI: https://huggingface.co/moonshotai
- Repositorio oficial del modelo (referenciado en la model card): https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Homepage: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
