# timmyboy26/gemma-3-12b-it-qat-q4_0-gguf

## Resumen

Este repositorio contiene una copia sin modificar de los ficheros del modelo `google/gemma-3-12b-it-qat-q4_0-gguf`, alojada por el usuario timmyboy26 para su uso en la aplicacion LLM Hub. Se trata de la version cuantizada en formato GGUF del modelo Gemma 3 12B en su variante instruction-tuned (it) y con Quantization-Aware Training (QAT) a 4 bits, publicada originalmente por Google. El repositorio no anade ninguna modificacion tecnica sobre el original: es un espejo de ficheros seleccionados de la revision `7929e34ac7c459bbfd1f38d7358e6839f204578b`.

Gemma 3 es la tercera generacion de la familia de modelos abiertos de Google, disenada para tareas conversacionales, razonamiento, generacion de codigo y comprension multimodal (texto e imagen en las variantes que lo soportan). La variante de 12B de parametros ofrece un equilibrio entre capacidad y coste de inferencia, y la version QAT q4_0 reduce el peso del modelo a aproximadamente 8,9 GB en disco, lo que facilita su despliegue en hardware de consumo.

La relevancia de esta ficha radica en que el modelo base (Gemma 3 12B) es uno de los modelos abiertos de referencia de 2025-2026, y la cuantizacion QAT oficial de Google preserva buena parte de la calidad del modelo en precision completa mientras reduce drasticamente los requisitos de memoria. Este repositorio concreto es un espejo comunitario, por lo que para produccion conviene referenciar el repositorio oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), no disponible el detalle exacto en la informacion proporcionada |
| Parametros totales | 11.765.788.416 (11,77 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 con Quantization-Aware Training (QAT), formato GGUF |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |
| Tamano del repositorio | 8,9 GB |
| Modelo base | google/gemma-3-12b-it-qat-q4_0-gguf |
| Revision base | 7929e34ac7c459bbfd1f38d7358e6839f204578b |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de la pertenencia a la familia Gemma 3 y de que se trata de un modelo decoder-only instruction-tuned. El modelo base emplea Quantization-Aware Training (QAT): durante el entrenamiento se simula la cuantizacion a 4 bits para que los pesos aprendan a ser robustos frente a la perdida de precision, de modo que la version q4_0 resultante conserva mas calidad que una cuantizacion post-entrenamiento equivalente. El resultado se serializa en formato GGUF, el formato nativo de llama.cpp y de los runners compatibles.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO mas alla del ajuste de instrucciones implicito en la variante "it". Tampoco se detalla si esta variante de 12B incorpora vision, aunque la familia Gemma 3 incluye capacidades multimodales en algunas de sus variantes; para este repositorio concreto no hay confirmacion en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline etiquetado como "conversational").
- Ajuste de instrucciones (instruction-tuned), orientado a seguir indicaciones del usuario.
- Razonamiento y generacion de codigo, segun las capacidades declaradas de la familia Gemma 3; no hay detalle especifico en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere despliegue via servicios de inferencia compatibles con la API de Hugging Face.

## Casos de uso

- Asistente conversacional local: al ser un GGUF de ~8,9 GB, puede ejecutarse en un portatil con GPU de consumo o incluso en CPU con llama.cpp, ofreciendo un chatbot privado sin dependencia de la nube.
- Generacion de codigo en entornos sin conexion: la variante instruction-tuned permite autocompletar y explicar codigo en un IDE local, con la ventaja de que no se envian datos a terceros.
- Prototipado rapido de aplicaciones LLM: la compatibilidad con endpoints y con runners GGUF (llama.cpp, Ollama) permite integrar el modelo en un backend de pruebas en minutos.
- Procesamiento por lotes de documentos: con 12B de parametros y cuantizacion QAT, se puede ejecutar en una sola GPU de 16-24 GB para resumir, clasificar o extraer informacion de lotes de texto.
- Educacion e investigacion: sirve como modelo de referencia abierto para experimentos de evaluacion de cuantizacion, comparando la calidad de la version QAT q4_0 frente al modelo en BF16.
- Despliegue en dispositivos con memoria limitada: el formato GGUF y la cuantizacion a 4 bits permiten ejecutarlo en GPUs consumer como RTX 3060 de 12 GB o superiores, algo inviable con el modelo en precision completa.
- Fine-tuning ligero sobre la base: aunque el repositorio es de inferencia, el modelo base puede servir de punto de partida para adaptaciones con LoRA en tareas de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 8,9 GB; se recomienda al menos 10-12 GB de VRAM para cargar el modelo completo en GPU con contexto moderado, o ~10 GB de RAM si se ejecuta en CPU.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100, H100. Cualquier GPU con 12 GB o mas puede alojar el modelo; con 16 GB o mas se dispone de margen para contextos largos.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; en GPUs de 8 GB seria necesario descargar capas a CPU (offloading parcial).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con la API de Hugging Face (tag `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-12b-it-qat-q4_0-gguf (este repo) | 11,77 B | No disponible | GGUF q4_0 | Gemma Terms | Espejo comunitario |
| google/gemma-3-12b-it-qat-q4_0-gguf (original) | 11,77 B | No disponible | GGUF q4_0 | Gemma Terms | Repositorio oficial de Google |
| Gemma 3 12B en BF16 (referencia) | 11,77 B | No disponible | safetensors | Gemma Terms | Repositorio oficial de Google |
| Otros modelos abiertos de ~12B (p. ej. variantes de Llama o Mistral) | ~7-13 B | Variable | safetensors/GGUF | Variable | Segun cada modelo |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los datos de contexto y rendimiento de los modelos comparados no se han facilitado.

## Limitaciones y advertencias

- Es un espejo comunitario, no el repositorio oficial: para uso en produccion conviene referenciar `google/gemma-3-12b-it-qat-q4_0-gguf` y verificar la integridad de los ficheros.
- La cuantizacion a 4 bits introduce una perdida de precision respecto al modelo en BF16; aunque QAT mitiga parte de esa perdida, no la elimina por completo.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones especificas en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada; se recomienda evaluar el modelo en el dominio de aplicacion antes de desplegarlo.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, que imponen condiciones adicionales frente a licencias puramente permisivas (Apache 2.0, MIT).
- Idiomas soportados no confirmados: no se puede garantizar un rendimiento adecuado fuera de los idiomas cubiertos por el modelo base.
- Longitud de contexto no confirmada en la informacion disponible; conviene consultar la model card oficial de Google antes de disenar aplicaciones con contextos largos.
- El repositorio no incluye demos, espacio de inferencia ni pipeline declarado, por lo que la validacion de calidad corre a cargo del usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/timmyboy26/gemma-3-12b-it-qat-q4_0-gguf
- Repositorio oficial del modelo base: https://huggingface.co/google/gemma-3-12b-it-qat-q4_0-gguf
- Aplicacion LLM Hub: https://github.com/timmyy123/LLM-Hub
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
