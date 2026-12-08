# ultra-labs/Ultra-135M-Instruct

## Resumen

Ultra-135M-Instruct es un modelo de lenguaje causal compacto de 134.515.008 parametros, publicado por Ultra Labs y afinado para instrucciones. Su proposito es la inferencia de latencia ultrabaja en el borde, la actuacion como modelo borrador en decodificacion especulativa y la integracion en asistentes que corren en dispositivo. Con 135 millones de parametros y un peso en BF16 de aproximadamente 0,3 GB, es lo bastante pequeno como para desplegarse en hardware muy limitado.

Tecnicamente se trata de un transformer denso de 30 capas con atencion multi-consulta agrupada (GQA), embeddings rotatorios (RoPE) y una ventana de contexto de 8K tokens. Se distribuye en safetensors en BF16 y tambien en formatos MLX y GGUF, lo que cubre tanto el ecosistema transformers como el despliegue en Apple Silicon y en llama.cpp.

Su relevancia actual radica en la categoria de modelos "draft": modelos de muy bajo coste que aceleran la generacion de un modelo grande mediante decodificacion especulativa, o que sirven como asistentes locales sin conexion. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (30 capas, GQA, RoPE) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | BF16 nativo; variantes GGUF y MLX publicadas por el autor |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 30 capas con atencion de consultas agrupadas (GQA) y embeddings rotatorios (RoPE), con una ventana de contexto de 8192 tokens. La eleccion de GQA reduce el coste de memoria de la cache KV frente a la atencion multi-cabeza clasica, lo que resulta critico en un modelo pensado para inferencia en dispositivo y para servir como borrador en decodificacion especulativa, donde se genera un gran numero de tokens candidatos por paso.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion figura como no disponible. Se indica unicamente que el modelo esta afinado para instrucciones y orientado a conversacion. Tampoco se documentan innovaciones adicionales mas alla del uso de GQA, RoPE y la publicacion de variantes MLX y GGUF para despliegue optimizado.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con plantilla de chat integrada (`apply_chat_template`).
- Seguimiento de instrucciones basicas gracias al afinado instructivo.
- Razonamiento de corto alcance y respuestas de formato corto; no esta disenado para cadenas de razonamiento largas.
- Capacidad de servir como modelo borrador en decodificacion especulativa para acelerar modelos mayores.
- Inferencia en dispositivo y en el borde por su reducido tamano.
- Soporte de tool calling y function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision, audio o modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Decodificacion especulativa: usar Ultra-135M-Instruct como modelo borrador que propone varios tokens por paso y validarlos con un modelo objetivo mayor, reduciendo la latencia de generacion sin cambiar la distribucion de salida.
- Asistentes locales sin conexion: integrar el modelo en aplicaciones de escritorio o moviles para autocompletado, resumenes cortos y respuestas conversacionales, gracias a su huella de 0,3 GB en BF16.
- Clasificacion y etiquetado de texto en el borde: emplearlo para tareas de extraccion de intencion, categorizacion o enrutamiento de consultas en pipelines con requisitos estrictos de latencia y sin GPU dedicada.
- Generacion de texto auxiliar en herramientas de desarrollo: sugerencias de comentarios, mensajes de commit o descripciones breves dentro de un IDE, donde el coste por token debe ser minimo.
- Prototipado rapido de pipelines de chat: validar plantillas de conversacion y flujos de `transformers` con un modelo de bajo coste antes de escalar a un modelo mayor con la misma interfaz.
- Filtrado y preprocesado en pipelines RAG: generar consultas reformuladas o resumenes comprimidos de documentos antes de pasarlos a un modelo de recuperacion o a un LLM de mayor tamano.
- Despliegue en Apple Silicon: usar la variante MLX para inferencia nativa en Mac, y la variante GGUF para llama.cpp u Ollama en CPU y GPU de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 0,27 GB solo para pesos, mas la cache KV; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- VRAM estimada en cuantizacion de 4 bits (GGUF): del orden de 0,1 GB para pesos, adecuada para CPU y dispositivos integrados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante, RTX 4090) queda sobredimensionada; el modelo esta pensado para CPU, Apple Silicon y aceleradores de borde.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs de portatil y graficos integrados con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (safetensors), llama.cpp y Ollama mediante GGUF, MLX en Apple Silicon, y text-generation-inference por su compatibilidad declarada con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Ultra-135M-Instruct | 134,5 M | 8192 | Apache 2.0 | safetensors, GGUF, MLX | Enfocado a borde y decodificacion especulativa |
| SmolLM-135M-Instruct | 135 M | 2048 (segun version) | Apache 2.0 | safetensors, GGUF | Alternativa de tamano casi identico de Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32768 | Apache 2.0 | safetensors, GGUF | Mayor capacidad y contexto, a costa de mas recursos |

Los datos de SmolLM-135M-Instruct y Qwen2.5-0.5B-Instruct se incluyen como referencia de categoria; no se dispone de comparaciones de rendimiento publicadas para Ultra-135M-Instruct.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado ni documentado.
- Con 135 millones de parametros, la capacidad de razonamiento, el conocimiento factual y la coherencia en contextos largos son limitados; es propenso a errores y a alucinaciones en preguntas factuales.
- No se documentan datos de entrenamiento, por lo que no es posible evaluar sesgos conocidos ni la composicion del corpus.
- La ventana de 8K tokens no implica buen rendimiento en el extremo superior; los modelos de este tamano suelen degradarse con contextos largos.
- No hay informacion publicada sobre tool calling, agentes ni modo de razonamiento; no debe asumirse su soporte en produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion con obligacion de incluir el aviso de licencia; no impone restricciones de uso adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y no se han publicado benchmarks; conviene evaluarlo internamente antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultra-labs/Ultra-135M-Instruct
- Variante MLX: https://huggingface.co/ultra-labs/Ultra-135M-Instruct-MLX
- Variante GGUF: https://huggingface.co/ultra-labs/Ultra-135M-Instruct-GGUF
