# pranil00/ONIX-tinybrainbot-360m-a75m-v6-coder-GGUF

## Resumen

ONIX-tinybrainbot-360m-a75m-v6-coder-GGUF es una cuantizacion en formato GGUF (Q8_0) del modelo base nkthebass/tinybrainbot-360m-a75m-v6-coder, publicada por el usuario pranil00 bajo la etiqueta de la comunidad ONIX. Se trata de una conversion de pesos a llama.cpp realizada en Apple Silicon con Metal, orientada a ejecucion local en hardware modesto. El modelo base es un transformer de tipo mezcla de expertos (MoE) de aproximadamente 383 millones de parametros totales, segun los datos de safetensors del repositorio, con un nombre que sugiere 360M de parametros totales y 75M activos por token.

El problema que resuelve es el de disponer de un modelo conversacional y de generacion de codigo extremadamente ligero, empaquetado en un unico fichero GGUF de unos 0,38 GB, que puede ejecutarse en CPU o en GPUs de consumo muy bajas mediante Ollama o llama.cpp. Su relevancia es practica: permite desplegar inferencia local sin dependencia de servicios en la nube, con un consumo de memoria minimo.

La informacion publicada es muy escasa: la model card solo documenta el proceso de cuantizacion, el tamano del fichero y los comandos de uso, sin detallar arquitectura interna, datos de entrenamiento, contexto ni benchmarks. Esta ficha refleja unicamente lo verificable y marca como "no disponible" todo lo que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mezcla de expertos (MoE), inferido del nombre del modelo base; detalles no disponibles |
| Parametros totales | 383.429.376 (dato real de safetensors del repo base) |
| Parametros activos | 75M (inferido del sufijo "a75m" del nombre; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es, segun la nomenclatura "360m-a75m", un transformer con mezcla de expertos de aproximadamente 360 millones de parametros totales y 75 millones activos por token. El repositorio de safetensors confirma 383.429.376 parametros totales, ligeramente por encima de la cifra nominal del nombre. No se ha publicado informacion sobre el numero de capas, dimension del modelo, numero de expertos, mecanismo de enrutamiento ni tipo de atencion.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo frente a texto general), ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o instruccion supervisada. El sufijo "coder" sugiere un enfasis en generacion de codigo, pero no se documenta la mezcla de datos. La unica innovacion tecnica documentada es la cuantizacion Q8_0 realizada con llama.cpp en Apple Silicon Metal, verificada como conversion autentica de tensores.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation, tag "conversational").
- Generacion de codigo, segun el sufijo "coder" del nombre; sin evaluacion publicada que lo respalde.
- Ejecucion local en CPU y GPU de baja capacidad mediante llama.cpp y Ollama.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido en local: permite probar un pipeline de generacion de texto sin coste de API, cargando el GGUF de 0,38 GB en llama.cpp u Ollama en cuestion de segundos.
- Autocompletado de codigo en entornos con recursos limitados: por su tamano reducido y su orientacion "coder", puede integrarse como asistente de autocompletado en editores sobre portatiles sin GPU dedicada.
- Educacion y experimentacion: util para estudiar el comportamiento de un MoE pequeno y comparar tecnicas de cuantizacion sin necesidad de infraestructura.
- Pruebas de integracion de llama.cpp: sirve como modelo de referencia ligero para validar pipelines de inferencia, plantillas de chat y gestion de contexto antes de escalar a modelos mayores.
- Despliegue en dispositivos edge: su huella de memoria minima permite ejecutarlo en Raspberry Pi o mini-PCs para tareas de generacion de texto de baja exigencia.
- Generacion de respuestas conversacionales simples en demos: adecuado para maquetas de chatbots donde la calidad del contenido no es critica y prima la latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en Q8_0 (fichero de 0,38 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; tambien funciona en CPU pura.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) y en Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (ollama run pranil00/ONIX-tinybrainbot-360m-a75m-v6-coder-GGUF); vLLM y TGI no estan documentados para este formato.
- Latencia y throughput: no disponibles; por el tamano, se espera latencia de milisegundos por token en hardware moderno, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-tinybrainbot-360m-a75m-v6-coder-GGUF | 383M totales / 75M activos (inferido) | no disponible | Apache 2.0 | GGUF Q8_0 | Cuantizacion de un MoE pequeno; sin benchmarks |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | safetensors, GGUF | Mayor tamano y contexto documentado; benchmarks publicos |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | safetensors, GGUF | Contexto largo y benchmarks publicados |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | safetensors, GGUF | Tamano comparable; benchmarks publicos |

La comparativa se limita a tamano y licencia, ya que no hay datos de rendimiento del modelo ONIX. Frente a TinyLlama o Qwen2.5-0.5B, el modelo ONIX no ofrece informacion verificable de contexto ni evaluacion, lo que dificulta una comparacion tecnica rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en generacion de texto o codigo.
- Model card minima: no documenta contexto, idiomas, datos de entrenamiento ni alineacion.
- Riesgo de alucinacion elevado por el tamano reducido (383M totales) y la falta de datos de alineacion.
- Sesgos desconocidos: al no documentarse el corpus, no puede evaluarse el sesgo demografico, linguistico o de dominio.
- Contexto limitado o desconocido: no se especifica la ventana, lo que impide planificar casos de uso con contextos largos.
- Soporte multilingue no confirmado: probablemente limitado al ingles, pero no verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre la fidelidad de la conversion mas alla de la verificacion declarada.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- El tag "endpoints_compatible" sugiere compatibilidad con endpoints, pero no se documenta el contrato de API.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-tinybrainbot-360m-a75m-v6-coder-GGUF
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-coder
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
