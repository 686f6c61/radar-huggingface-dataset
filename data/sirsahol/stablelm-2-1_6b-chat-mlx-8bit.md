# SirSahOl/stablelm-2-1_6b-chat-mlx-8bit

## Resumen

stablelm-2-1_6b-chat-mlx-8bit es una conversion cuantizada a 8 bits del modelo StableLM 2 1.6B Chat de Stability AI, realizada por el usuario SirSahOl y publicada en formato MLX, el framework de inferencia nativo de Apple para sus chips de la serie M. El modelo original es un transformer causal de 1.644.515.328 parametros (aproximadamente 1.6B) con una ventana de contexto de 4096 tokens, disenado para generacion de texto y conversacion multilingue. Esta version concreta empaqueta los pesos en safetensors con cuantizacion de 8 bits (8.25 bits por peso de media) para ejecutarse de forma nativa en la GPU unificada de los Apple Silicon.

La relevancia de esta ficha es practica: permite ejecutar un modelo conversacional de 1.6B en un portatil o Mac mini con tan solo 8 GB de memoria unificada, con un footprint activo de aproximadamente 2.1 GB. Al estar cuantizado a 8 bits en lugar de 4, conserva mejor la calidad de razonamiento y generacion de codigo, a costa de duplicar el uso de memoria respecto a la variante de 4 bits del mismo autor. Es una opcion sensata para desarrolladores que trabajan en macOS y quieren un asistente local sin depender de la nube.

El modelo base pertenece a la familia StableLM 2, entrenada sobre una mezcla de datasets abiertos (Falcon-RefinedWeb, RedPajama-Data-1T, CulturaX, Pile v2, StarCoderData) y con datos verificados comercialmente. La licencia del modelo base es "other" (Stability AI Community License), lo que condiciona el uso comercial segun el tamano de la organizacion. Esta conversion hereda esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StableLmForCausalLM (transformer causal decoder-only) |
| Parametros totales | 1.644.515.328 (aprox. 1.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | 8 bits (media de 8.25 bits por peso); el autor ofrece tambien 4-bit y 16-bit |
| Idiomas soportados | en, de, es, fr, it, nl, pt (segun tags del modelo base) |
| Licencia | other (Stability AI Community License, heredada del modelo base) |
| Formato de pesos | safetensors en formato MLX (no GGUF) |
| Tamano del repo | 3.5 GB |
| Footprint de VRAM activo | aprox. 2.1 GB |
| Memoria unificada minima recomendada | 8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StableLmForCausalLM, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU, tal como se describe en el paper de StableLM 2 (arXiv:2402.17834). No emplea mezcla de expertos ni mecanismos de atencion lineal: es un transformer denso convencional de 1.6B parametros. El modelo base fue entrenado por Stability AI sobre una mezcla de datasets abiertos que incluye Falcon-RefinedWeb, RedPajama-Data-1T, CulturaX, Pile v2, StarCoderData y el conjunto Commercially-Verified-Licenses de Data Provenance Initiative. La model card de esta conversion no detalla el numero exacto de tokens de entrenamiento, la composicion porcentual del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

La innovacion tecnica de esta publicacion no esta en el modelo sino en el empaquetado: la conversion a MLX permite que los pesos se carguen directamente en la GPU unificada de Apple Silicon mediante el framework MLX de Apple, sin necesidad de capas de traduccion como llama.cpp o Metal Performance Shaders manuales. La cuantizacion a 8 bits se aplica sobre los pesos lineales, manteniendo las activaciones en mayor precision. El autor documenta plantillas de chat con etiquetas im_start/im_end y tokens de parada especificos para evitar bucles de generacion en runtimes locales.

## Capacidades

- Generacion de texto conversacional multi-turno en siete idiomas europeos (ingles, aleman, espanol, frances, italiano, neerlandes y portugues).
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1.6B parametros.
- Generacion de codigo y completado de fragmentos, con calidad moderada para un modelo de esta escala.
- Aritmetica y matematicas simples; no es fiable en problemas de varios pasos.
- Soporte de plantilla de chat con roles system, user y assistant mediante las etiquetas im_start e im_end.
- No se documenta soporte nativo de tool calling o function calling en la model card.
- No se documenta modo thinking, vision ni audio.
- Capacidad de ejecucion local offline en hardware Apple Silicon, sin llamadas a API externa.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se carga con mlx_lm.chat y responde en tiempo real con una latencia de primer token de 10-36 ms segun el chip, adecuado para un asistente personal que no envia datos a la nube.
- Autocompletado y generacion de texto en editores: con 81-243 tokens por segundo segun el tier de Apple Silicon, se puede integrar en flujos de escritura o documentacion donde se necesiten sugerencias rapidas sin conexion.
- Prototipado de pipelines de NLP: sirve para validar plantillas de prompt, formateo de chat y logica de parada antes de migrar a modelos mayores, gracias a su bajo footprint de 2.1 GB.
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse totalmente en local, permite completar funciones o generar tests en portatiles corporativos sin exponer el codigo a servicios externos.
- Traduccion y resumen de documentos cortos en idiomas europeos: el soporte de siete lenguas y el contexto de 4096 tokens permiten resumir articulos o correos de hasta unas pocas paginas.
- Educacion y demos de IA: su bajo requisito de memoria (8 GB) lo hace util para talleres donde los asistentes usan Macs de gama base y necesitan ejecutar un LLM sin GPU dedicada.
- Procesamiento por lotes en un Mac Studio o MacBook Pro: con hasta 243 tokens por segundo en chips Ultra, se pueden extraer campos estructurados de lotes de documentos moderados.

## Benchmarks y rendimiento

La model card de esta conversion no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) para el modelo cuantizado. El autor solo incluye una matriz de rendimiento de inferencia en hardware Apple Silicon, que se reproduce a continuacion como dato de throughput, no de calidad:

| Tier de Apple Silicon | Memoria unificada | VRAM activa | Velocidad estimada | TTFT estimado |
|---|---|---|---|---|
| M1/M2/M3/M4 base | 8 GB | ~2.1 GB | ~81 tokens/s | ~36 ms |
| M1/M2/M3/M4 Pro | 18-36 GB | ~2.1 GB | ~122 tokens/s | ~24 ms |
| M1/M2/M3/M4 Max | 36-128 GB | ~2.1 GB | ~174 tokens/s | ~15 ms |
| M1/M2/M3 Ultra | 64-192 GB | ~2.1 GB | ~243 tokens/s | ~10 ms |

El autor advierte que estas cifras son proyecciones basadas en la saturacion de ancho de banda de memoria de Apple Silicon para pesos de 8 bits, y que la velocidad real varia con la longitud del prompt. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.1 GB con cuantizacion de 8 bits; aproximadamente 1.2 GB con la variante de 4 bits; aproximadamente 4.0 GB con la de 16 bits.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 en sus variantes base, Pro, Max y Ultra). No es compatible con GPU NVIDIA o AMD por estar en formato MLX.
- Cabe en GPU consumer: si, en cualquier Mac con al menos 8 GB de memoria unificada; se recomienda 16 GB o mas para trabajar con comodidad junto a otras aplicaciones.
- Opciones de despliegue: mlx-lm (CLI mlx_lm.chat y mlx_lm.generate, o API de Python), y LM Studio con los tokens de parada configurados manualmente. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que requieren formatos distintos (GGUF o safetensors de PyTorch).
- Latencia y throughput estimados: TTFT de 10-36 ms y 81-243 tokens por segundo segun el chip, segun las proyecciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stablelm-2-1_6b-chat-mlx-8bit (esta ficha) | 1.6B | 4096 | MLX safetensors 8-bit | other (Stability AI Community) | Hugging Face, solo Apple Silicon |
| stabilityai/stablelm-2-1_6b (base sin cuantizar) | 1.6B | 4096 | safetensors PyTorch | other (Stability AI Community) | Hugging Face, multiplataforma |
| stablelm-2-1_6b-chat-mlx-4bit (mismo autor) | 1.6B | 4096 | MLX safetensors 4-bit | other | Hugging Face, solo Apple Silicon |
| stablelm-2-1_6b-chat-mlx-16bit (mismo autor) | 1.6B | 4096 | MLX safetensors 16-bit | other | Hugging Face, solo Apple Silicon |

No se dispone de datos de benchmarks comparativos de calidad entre estas variantes en la informacion proporcionada. La diferencia principal entre ellas es el equilibrio entre footprint de memoria y fidelidad de los pesos: la variante de 4 bits ocupa 1.2 GB y es la mas rapida, la de 8 bits ocupa 2.1 GB con calidad casi sin perdida, y la de 16 bits ocupa 4.0 GB como referencia sin cuantizar.

## Limitaciones y advertencias

- El modelo tiene solo 1.6B parametros, por lo que su capacidad de razonamiento complejo, matematicas avanzadas y conocimiento factual es limitada en comparacion con modelos de 7B o superiores.
- Riesgo de alucinacion notable en preguntas factuales, fechas, cifras y referencias; no debe usarse como fuente de verdad sin verificacion.
- La ventana de contexto de 4096 tokens limita el procesamiento de documentos largos y conversaciones muy extensas.
- La licencia "other" corresponde a la Stability AI Community License, que impone condiciones al uso comercial (habitualmente gratuita por debajo de un umbral de ingresos anuales y con requisitos de atribucion); es necesario revisar los terminos exactos antes de un despliegue en produccion.
- El formato MLX solo funciona en Apple Silicon; no es desplegable en servidores Linux con GPU NVIDIA, lo que descarta su uso en infraestructura cloud convencional.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no es adecuado para pipelines de automatizacion que requieran function calling estructurado.
- El autor recomienda configurar manualmente los tokens de parada (im_start, im_end, endoftext) en LM Studio para evitar bucles de generacion; sin esta configuracion el modelo puede repetir texto.
- Las cifras de throughput son proyecciones del autor, no mediciones publicadas de terceros, y pueden no reproducirse en todos los equipos.
- El repositorio tiene muy pocas descargas (39) y ningun "like", por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SirSahOl/stablelm-2-1_6b-chat-mlx-8bit
- Modelo base: https://huggingface.co/stabilityai/stablelm-2-1_6b
- Variante 4-bit: https://huggingface.co/SirSahOl/stablelm-2-1_6b-chat-mlx-4bit
- Variante 16-bit: https://huggingface.co/SirSahOl/stablelm-2-1_6b-chat-mlx-16bit
- Framework MLX de Apple: https://github.com/ml-explore/mlx
- Paper de StableLM 2: https://arxiv.org/abs/2402.17834
- Perfil del autor: https://huggingface.co/SirSahOl
