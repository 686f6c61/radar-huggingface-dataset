# ramachandrajoshi/Agent-Venus-35BA3B-FP8

## Resumen

Agent-Venus-35BA3B-FP8 es una cuantizacion en FP8 del modelo multimodal y agentico Agent-Venus-35BA3B, desarrollado por el equipo Venus de inclusionAI. Esta version concreta es una conversion no oficial de la comunidad (autor ramachandrajoshi) que reduce el peso del checkpoint base de 114 GB a 60 GB manteniendo los tensores criticos en su precision original. El modelo resuelve tareas de razonamiento multimodal con uso de herramientas, function calling y computer use, en un rango de 35B parametros activos sobre una arquitectura MoE de 56.800 millones de parametros totales.

La relevancia de este lanzamiento ahora es practica: permite servir el modelo en configuraciones de dos GPUs de 48 GB (por ejemplo 2x L40S) con un consumo de pesos de aproximadamente 18,6 GiB por GPU en tensor parallel x2, y eleva la capacidad de cache KV hasta casi un millon de tokens con cache nvfp4. La receta de cuantizacion replica la del lanzamiento oficial FP8 del modelo base sobre el que se afinó Agent-Venus, Qwen4-35B-A3B, lo que facilita la compatibilidad con las herramientas de vLLM ya existentes para esa familia.

El checkpoint no ha sido re-evaluado en benchmarks: las metricas publicadas corresponden al modelo base sin cuantizar. Esta ficha documenta por tanto la utilidad de la conversion, sus requisitos de despliegue y las limitaciones derivadas de ser una cuantizacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal tipo qwen4_moe (transformers), con torre de vision y capa MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~35B (según nomenclatura 35BA3B; no se detalla el numero exacto en la informacion disponible) |
| Longitud de contexto | Maximo probado en el checkpoint FP8: 16.384 tokens; el modelo base no especifica el limite nativo en la informacion disponible |
| Tipos de cuantizacion | FP8 E4M3 con escalas de bloque 128x128 (expertos MoE y capa MTP), FP8 E4M3 con escala global (tabla de embeddings N-gram/PLE); resto de componentes en precision original; cache KV opcional FP8 o NVFP4 en vLLM |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), compatible con vLLM |

## Arquitectura y entrenamiento

Diez líneas. Se trata de un transformer con mezcla de expertos (MoE) denominado qwen4_moe en los metadatos, afinado a partir del modelo Qwen4-35B-A3B y posteriormente especializado en capacidades agenticas por el equipo Venus en el trabajo "Agent-Venus: Advancing the Capability–Safety Frontier in Efficient Agentic Intelligence" (arXiv:2612.39625). Incluye torre de vision para entrada image-text-to-text, una tabla de embeddings N-gram (denominada PLE) y una capa MTP (multi-token prediction). El checkpoint que nos ocupa aplica cuantizacion FP8 E4M3 a los expertos MoE de todas las capas y a la capa MTP con escalas por bloque de 128x128, y a la tabla de embeddings N-gram con una unica escala global; la atencion, la atencion lineal, los routers, los expertos compartidos, la torre de vision, los embeddings convencionales, el lm_head y las normalizaciones se mantienen sin cuantizar. Las activaciones se cuantizan dinamicamente, sin datos de calibracion.

La validacion de la conversion comprueba los 64.361 tensores frente al modelo fuente: los tensores no cuantizados son identicos y el error relativo maximo observado en cualquier tensor cuantizado es del 2,7%. No se dispone en la informacion proporcionada de detalles sobre composicion del dataset, numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO al modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Razonamiento extendido con esfuerzo configurable: por defecto `reasoning_effort` es `xhigh`, y puede reducirse a `low` mediante `chat_template_kwargs` para respuestas mas breves.
- Soporte de tool calling y function calling, con parsers especificos en vLLM (`qwen4`).
- Comportamiento agentico y computer use, orientado a tareas multi-paso con uso de herramientas.
- Capacidad multilingue limitada a ingles y chino.
- Decodificacion especulativa/MTP por la capa multi-token prediction incluida en la arquitectura.
- Integracion directa con endpoints compatibles y vLLM (`--enable-auto-tool-choice`, `--reasoning-parser qwen4`).

## Casos de uso

- Agentes que operan interfaces graficas: el modelo soporta computer use y descripciones visuales, lo que permite automatizar clics y navegacion web a partir de capturas de pantalla, encadenando pasos mediante tool calling.
- Atencion al cliente multimodal: gestion de conversaciones que incluyen imagenes (capturas de error, fotos de producto) y respuestas con longitud controlada ajustando `reasoning_effort`.
- Automatizacion de flujos RPA con razonamiento: integracion en pipelines que deciden que herramienta llamar en cada paso, aprovechando los parsers `qwen4` de vLLM para parsear invocaciones de funciones.
- Asistentes de codificacion con llamadas a herramientas: el checkpoint permite function calling sobre APIs de compilacion o busqueda, y admite despliegue en entornos con solo 2x L40S.
- Extraccion de informacion de documentos escaneados en ingles y chino: la torre de vision permite procesar imagenes y devolver texto estructurado con contexto extendido.
- Evaluacion y prototipado de agentes en investigacion: el bajo coste de servir el checkpoint (18,6 GiB por GPU en TP2) y la disponibilidad de cache KV de hasta casi un millon de tokens con nvfp4 facilitan experimentos con trazas largas.
- Analisis de imagenes con razonamiento matematico o factual: el modelo combina vision con razonamiento multi-paso, adecuado para preguntas verificables sobre diagramas o tablas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint cuantizado. La model card indica explicitamente que los benchmarks del modelo base no se re-evaluaron tras la cuantizacion; las unicas pruebas realizadas fueron comprobaciones basicas de aritmetica, codigo, chino, hechos, color de imagen y un tool call en vLLM sobre 2x L40S.

## Requisitos de hardware

- VRAM: los pesos FP8 ocupan aproximadamente 18,6 GiB por GPU con tensor parallel x2 (doce mil millones de parametros FP8 + componentes sin cuantizar), por lo que se necesita un minimo de dos GPUs con al menos 24 GB cada una para TP2 en produccion; con vLLM configurado a `--gpu-memory-utilization 0.7`.
- GPU recomendadas: 2x L40S (configuracion validada por el autor), tambien 2x A100 40/80GB o 2x H100 como alternativas logicas por capacidad; en una sola GPU habria que reducir precision del resto de componentes o redimensionar.
- Consumer GPU: no cabe en una unica GPU de consumo tipo RTX 4090 24GB por los 60 GB del checkpoint; seria necesario un reparto multi-GPU o cuantizacion adicional (por ejemplo GGUF) no publicada.
- Memoria del sistema: vLLM mantiene por defecto la tabla N-gram en memoria del host; prever aproximadamente 20 GB de RAM.
- Opciones de despliegue: vLLM con imagen `vllm/vllm-openai:qwen4` (validada); compatibilidad con endpoints OpenAI (`endpoints_compatible`); transformers como libreria de referencia. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Cache KV y throughput: con `--gpu-memory-utilization 0.7` y `--max-model-len 16384`, la capacidad de cache KV en 2x L40S es de 520.898 tokens con cache BF16 por defecto, 741.180 con `--kv-cache-dtype fp8` y 980.005 con `--kv-cache-dtype nvfp4`. No se informan datos de latencia o throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-FP8 (este) | 56,8B totales, ~35B activos | 16K max en la validacion | Apache 2.0 | Safetensors FP8 | Especializado en agentes multimodal y computer use; conversion comunitaria |
| inclusionAI/Agent-Venus-35BA3B | 56,8B totales, ~35B activos | No disponible | Apache 2.0 | Safetensors (BF16) | Modelo fuente sin cuantizar (114 GB); referencia de calidad |
| Qwen4-35B-A3B-FP8 | 35B totales, ~3B activos (según nomenclatura) | No disponible | Licencia de Qwen (no detallada) | Safetensors FP8 | FP8 oficial del modelo base sobre el que se afinó Agent-Venus; su receta es la referencia |
| Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | Licencia de Qwen | Safetensors | Modelo base del que parte Agent-Venus, sin especializacion agentica |

Los datos comparativos de rendimiento no estan disponibles porque no se han publicado benchmarks del checkpoint cuantizado ni del modelo fuente en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial de la comunidad: el autor no es inclusionAI, por lo que no existe garantia de soporte ni actualizaciones.
- Sin re-evaluacion de calidad tras cuantizar: el error relativo maximo de los tensores cuantizados es del 2,7% frente al original, pero su impacto en tareas de razonamiento o agentes no esta medido.
- Las pruebas de vLLM son smoke tests (aritmetica, codigo, chino, hechos, color de imagen y un tool call), no una evaluacion sistematica.
- Requiere `--trust-remote-code`; la model card advierte de revisar el codigo Python del repositorio antes de habilitarlo (copiado sin cambios del modelo original).
- Contexto probado limitado a 16.384 tokens: no se ha medido el rendimiento con ventanas mayores.
- Cache KV FP8 en este checkpoint carece de escalas calibradas; el autor recomienda quedarse con la cache BF16 si hay memoria disponible.
- Idioma: solo ingles y chino; el castellano no esta declarado como idioma soportado.
- Uso de razonamiento `xhigh` por defecto: incrementa el consumo de tokens y la latencia si no se ajusta `reasoning_effort`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos de la licencia del modelo base (Qwen4-35B-A3B) si la distribucion final usa pesos derivados.
- No se dispone de informacion sobre sesgos conocidos ni resultados de seguridad del checkpoint cuantizado.

## Enlaces

- Checkpoint FP8: https://huggingface.co/ramachandrajoshi/Agent-Venus-35BA3B-FP8
- Modelo base sin cuantizar: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Receta de cuantizacion de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Articulo tecnico: https://arxiv.org/abs/2612.39625
- Receta de despliegue en vLLM: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
