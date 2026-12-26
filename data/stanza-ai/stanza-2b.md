# stanza-ai/Stanza-2B

## Resumen
Stanza 2B es un asistente conversacional multimodal de 2B de parametros aproximados desarrollado por Stanza AI, un finetune con LoRA de Qwen3.5-2B orientado al publico indio. El modelo esta especializado en Hinglish (mezcla de hindi e ingles), hindi e ingles, y cubre chat general, orientacion, programacion, diseno de UI/UX, diseno grafico y comprension de imagenes via un proyector de vision de 331M de parametros.

Su relevancia reside en tres factores: una ventana de contexto de 262.144 tokens (muy superior a lo habitual en modelos de 2B), un empaquetado en GGUF Q4_K_M que ocupa 1,32 GB y permite ejecutarlo en equipos Windows con 8 GB de RAM mediante Ollama, y una licencia Apache 2.0 heredada del modelo base. Es la primera publicacion de Stanza AI y se distribuye de forma gratuita con un instalador `.bat` y una interfaz web local (`stanza-chat.html`) para Windows.

El modelo no se entrena desde cero: parte de los pesos de Qwen3.5-2B y aplica un ajuste LoRA sobre un dataset propio de Stanza AI. Esto condiciona tanto sus capacidades (hereda lenguaje general y codigo del base) como sus limitaciones (el modelo reconoce explicitamente errores en matematicas paso a paso).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LM base Qwen3.5-2B + proyector de vision de 331M); finetune LoRA sobre base Qwen3.5-2B |
| Parametros totales | 1,9B (LM) + 331M (proyector de vision) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K); la pagina de chat usa 8.192 |
| Tipos de cuantizacion | GGUF Q4_K_M (1,32 GB) y mmproj de vision en F16 (0,67 GB) |
| Idiomas soportados | Hindi (hi), ingles (en), Hinglish y otros idiomas indios (sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) + mmproj F16 para vision |

## Arquitectura y entrenamiento
Stanza 2B es un modelo de arquitectura transformer multimodal con dos componentes: un modelo de lenguaje de 1,9B parametros derivado de Qwen3.5-2B y un proyector de vision de 331M parametros que procesa imagenes y las proyecta al espacio del LM. El pipeline declarado es `image-text-to-text`, lo que permite entrada de texto e imagen y salida de texto. La ventana de contexto nativa sube hasta 262.144 tokens, aunque la interfaz de chat suministrada limita a 8.192 tokens.

El entrenamiento se realizo con LoRA (fine-tuning de bajo rango) sobre un dataset propio de Stanza AI en Hinglish, hindi e ingles, compuesto por conversaciones generales, asistencia y orientacion, programacion, diseno de UI/UX y diseno grafico. No es un modelo entrenado desde cero. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. Las etiquetas del repositorio mencionan soporte de GGUF y Ollama para despliegue local.

## Capacidades
- Generacion de texto y conversacion multi-turno en Hinglish, hindi e ingles.
- Comprension de imagenes (image-text-to-text) mediante el proyector de vision de 331M.
- Programacion asistida y explicacion de codigo (capacidad declarada en la model card).
- Asistencia en diseno de UI/UX y diseno grafico.
- Consultas generales y orientacion (preguntas cotidianas, guia de uso de herramientas).
- Soporte de otros idiomas indios (no se especifica la lista ni el nivel de calidad).
- Empaquetado con Ollama y GGUF; instalador Windows y UI web local.
- Capacidades de tool calling / function calling: no disponibles (no se mencionan).
- Capacidades de agentes o razonamiento multi-paso: no disponibles.
- Modo "thinking": no disponible.

## Casos de uso
- Atencion al usuario en Hinglish para el mercado indio: el modelo atiende consultas mixtas hindi-ingles, tipicas de usuarios indios, con un contexto de hasta 8.192 tokens en la UI suministrada y 262.144 en uso programatico. Es adecuado porque el Hinglish es la lengua de su dataset de ajuste.
- Asistencia local en escritorio Windows sin GPU dedicada: con 8 GB de RAM y 2,5 GB de disco, la distribucion GGUF Q4_K_M + mmproj puede instalarse con `install.bat` y ejecutarse en un PC domestico. Apropiado para usuarios sin internet o con privacy requirements.
- Explicacion de capturas y fotos para soporte tecnico: el proyector de vision permite adjuntar imagenes desde el chat (boton +), por ejemplo capturas de errores o pantallas de aplicaciones, y obtener explicaciones en hindi, ingles o Hinglish.
- Consultas de programacion basicas: la card declara soporte de programacion. Se usaría como primer nivel de triaje en soporte a desarrolladores juniors indios, sin sustituir a un asistente de codigo con tool calling.
- Asistencia a diseno de UI/UX y composicion de diseno grafico: pregunta-respuesta sobre recomendaciones de layout, paletas o tipografia, con entrada opcional de imagenes de referencia.
- Procesamiento de documentos largos en hindi/ingles: con 262.144 tokens de contexto en uso programatico, se puede resumir o hacer preguntas sobre documentos extensos sin trocear.
- Prototipado y evaluacion en investigacion: como modelo de referencia Apache 2.0 y 2B para probar pipelines de inference local con Ollama o llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: la distribucion declarada (GGUF Q4_K_M + mmproj F16) suma 1,99 GB en disco; con overhead de contexto 8K–32K se estima en el rango de 3–5 GB en GPU o RAM.
- RAM en CPU: el autor especifica 8 GB de RAM como requisito para el instalador Windows.
- GPU recomendadas: no se listan. El despliegue target prioritario es CPU en Windows.
- Cabida en GPU de consumo: el tamano Q4_K_M (~1,32 GB) y el mmproj (~0,67 GB) indican que cabria en GPU de consumo con al menos 4 GB de VRAM (por ejemplo, RTX 3050 8 GB, RTX 4060, RTX 3060 12 GB), aunque el autor no lo confirma.
- Opciones de despliegue: Ollama (link en la card), GGUF via llama.cpp; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Vision | Notas |
|---|---|---|---|---|---|
| Stanza 2B | 1,9B LM + 331M vision | 262.144 (8.192 en chat) | Apache 2.0 | Si | Finetune LoRA de Qwen3.5-2B; Hinglish/Hindi/English |
| Qwen3.5-2B (base) | 2B aprox. | No disponible en la info | Apache 2.0 | No disponible | Modelo base del que parte Stanza 2B |
| Qwen2.5-VL-3B (referencia) | 3B aprox. | 32.768 (referencia estandar) | Apache 2.0 | Si | Alternativa multimodal de tamano similar |
| Gemma 3 4B (referencia) | 4B aprox. | 128K (referencia estandar) | Gemma license | Si | Alternativa multimodal con licencia mas restrictiva |

La comparativa es aproximada: la informacion proporcionada no incluye datos tecnicos detallados de Qwen3.5-2B ni de los modelos alternativos. Los modelos listados como referencia son comparables por tamano y categoria, pero sus cifras exactas no se han podido verificar en el contexto de esta ficha.

## Limitaciones y advertencias
- El propio autor advierte que es un modelo pequeno y comete errores, especialmente en matematicas paso a paso.
- Sin acceso a internet en vivo: no conoce noticias ni eventos recientes.
- Al ser un finetune LoRA de un modelo base, sus capacidades de codigo, razonamiento y multilingue estan acotadas por las de Qwen3.5-2B.
- La lista de "otros idiomas indios" no esta enumerada; no se puede garantizar calidad fuera de hindi, ingles y Hinglish.
- La ventana de 262.144 tokens aplica en uso programatico; la interfaz de chat suministrada limita a 8.192, lo que puede confundir al usuario.
- Riesgo de alucinacion propio de modelos de 2B, no medida con benchmarks en la informacion.
- Sesgos: no hay evaluacion publicada ni datos de dataset; la orientacion al publico indio puede introducir sesgos culturales.
- La licencia Apache 2.0 permite uso comercial, modificacion y redsitribucion, siempre con atribucion y conservacion del aviso de licencia.
- No hay evidencia publica de tool calling, function calling, agentes o modo thinking; no asumirlos en produccion.
- Descargas y likes del repositorio son 0 en el momento de la ficha; el ecosistema y la comunidad que lo respalde son minimos.

## Enlaces
- Hugging Face: https://huggingface.co/stanza-ai/Stanza-2B
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Ollama: https://ollama.com
