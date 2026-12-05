# pranil00/ONIX-Qwen2.5-Coder-7B-Instruct-GGUF

## Resumen

ONIX-Qwen2.5-Coder-7B-Instruct-GGUF es una cuantizacion en formato GGUF (concretamente Q5_K_M) del modelo Qwen2.5-Coder-7B-Instruct desarrollado originalmente por Alibaba Qwen. La publica el usuario pranil00 bajo la etiqueta "ONIX Community", y su unico valor anadido respecto al modelo original es la conversion de pesos a un formato optimizado para inferencia en CPU y GPU de consumo mediante llama.cpp y Ollama.

El modelo base es un transformer decoder-only de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) especializado en generacion de codigo y conversacion tecnica. La cuantizacion Q5_K_M reduce el peso de los pesos a unos 5,07 GB, lo que permite ejecutar el modelo en hardware modesto manteniendo una calidad cercana al original en punto flotante.

Es relevante para desarrolladores que quieran desplegar un asistente de codigo local sin depender de servicios en la nube, ya que el formato GGUF es compatible con Ollama, llama.cpp y otros runners de inferencia en el borde. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5) |
| Parametros totales | 7.615.616.512 (aprox. 7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct soporta 32.768 tokens, segun la documentacion de Qwen) |
| Tipos de cuantizacion | Q5_K_M (unico publicado en este repo) |
| Idiomas soportados | no disponibles en la model card; el modelo base es multilingue (ingles y chino principalmente, con soporte limitado de otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5,07 GB para Q5_K_M) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-Coder-7B-Instruct, que a su vez es un transformer decoder-only con atencion por ventanas deslizantes y RoPE, entrenado por Alibaba Qwen sobre un corpus masivo de codigo y texto tecnico. La model card del repositorio no aporta detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion solo esta disponible en la model card del modelo base original.

La innovacion tecnica de este repositorio concreto es la conversion a GGUF Q5_K_M realizada con llama.cpp sobre Apple Silicon Metal, con verificacion de que la conversion de tensores es autentica. No se documentan tecnicas adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (hereda las capacidades del modelo base Qwen2.5-Coder).
- Razonamiento tecnico y explicacion de fragmentos de codigo.
- Conversacion multi-turno en formato instructivo.
- Generacion de texto general y documentacion tecnica.
- Soporte de tool calling y function calling: no confirmado en la model card de este repositorio; el modelo base lo soporta, pero la cuantizacion GGUF puede degradar el formato de llamadas a herramientas.
- Capacidades de agente y razonamiento multi-paso: no documentadas en este repositorio.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo local en el editor: el modelo puede autocompletar y explicar funciones en un IDE mediante integracion con llama.cpp u Ollama, sin enviar codigo a la nube, lo que es adecuado para entornos con requisitos de privacidad.
- Revision de pull requests en local: se puede ejecutar en un portatil con GPU de consumo para generar resumenes de cambios y detectar posibles errores en diffs pequenos, gracias al tamano reducido del GGUF.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo produce casos de prueba en lenguajes como Python o JavaScript; su naturaleza instructiva facilita el dialogo para refinar los tests.
- Documentacion automatica de APIs: el modelo puede redactar docstrings y documentacion tecnica a partir de firmas de funciones, aprovechando su entrenamiento en codigo.
- Chatbot de soporte tecnico para desarrolladores: con contexto de conversacion multi-turno, puede responder dudas sobre APIs y errores comunes, desplegado en una maquina con Ollama.
- Prototipado rapido en entornos sin GPU: al ser un GGUF Q5_K_M de 5,07 GB, puede ejecutarse en CPU con llama.cpp en equipos de 8-16 GB de RAM, util para demos y pruebas de concepto.
- Traduccion de pseudocodigo a codigo real: el modelo convierte descripciones en lenguaje natural a implementaciones en un lenguaje concreto, adecuado para tareas de onboarding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. Cualquier cifra de rendimiento deberia consultarse en la model card del modelo base Qwen2.5-Coder-7B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6,5 GB con Q5_K_M (5,07 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para mayor contexto; A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 8 GB, RTX 4060, RTX 3070), y en CPU con 8-16 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Qwen2.5-Coder-7B-Instruct-GGUF`), llama.cpp (`llama-cli`), y cualquier runner compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; dependen del hardware y del numero de tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-Coder-7B-Instruct-GGUF (este) | 7,6 B | no disponible (base: 32.768) | Apache 2.0 | GGUF Q5_K_M | Hugging Face, Ollama |
| Qwen2.5-Coder-7B-Instruct (original) | 7,6 B | 32.768 | Apache 2.0 | safetensors | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7 B (2,4 B activos, MoE) | 128.000 | DeepSeek License | safetensors, GGUF | Hugging Face |
| CodeLlama-7B-Instruct | 6,7 B | 16.384 | Llama 2 License | safetensors, GGUF | Hugging Face |

La comparativa se basa en datos publicos de los modelos citados; el rendimiento relativo en benchmarks no se ha verificado en la informacion disponible para este repositorio.

## Limitaciones y advertencias

- La cuantizacion Q5_K_M introduce una perdida de precision respecto al modelo original en punto flotante; puede degradar tareas de razonamiento complejo y la fidelidad del tool calling.
- Riesgo de alucinacion inherente al modelo base, especialmente en APIs y funciones poco documentadas o recientes.
- La model card no documenta los idiomas soportados ni el comportamiento multilingue de esta cuantizacion.
- El contexto maximo no se especifica en el repositorio; asumir el del modelo base (32.768 tokens) puede no ser valido si la conversion no preserva la configuracion de RoPE.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- El repositorio tiene muy pocas descargas (288) y cero likes, sin validacion de la comunidad; no hay garantia de mantenimiento ni de que la conversion sea reproducible.
- El autor no es el desarrollador original del modelo; para produccion se recomienda usar los pesos oficiales de Qwen o verificar la integridad del GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-Coder-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
