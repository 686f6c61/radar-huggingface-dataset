# reaperdoesntknow/Symbiotic-8B

## Resumen

Symbiotic-8B es un ajuste fino del modelo Qwen3-8B publicado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Segun la model card, el autor lo presenta como un "hibrido simbolico-transformer" que combina el backbone transformer de Qwen3-8B con modulos simbolicos (procesadores LSTM, GNN y proyecciones recurrentes) y un buffer de memoria persistente de 2048 vectores. El problema que pretende resolver es el razonamiento simbolico de largo alcance con memoria entre turnos, orientado a tutoria, asistentes de investigacion y demostraciones matematicas.

El modelo parte de la arquitectura Qwen3-8B, un transformer denso de 8.190.735.360 parametros con atencion rotatoria y ventana de contexto de 32.768 tokens en su configuracion original. El ajuste se realizo sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268, un conjunto de cadenas de razonamiento sobre calculo avanzado, y el autor declara que no esta instruido para chat, por lo que requiere ingenieria de prompts.

Es relevante ahora porque ejemplifica una tendencia de ajustes finos de bajo coste sobre modelos abiertos de Qwen3, pero conviene tratarlo con cautela: la model card mezcla afirmaciones tecnicas verificables (pesos safetensors de 8B, licencia AFL-3.0) con un marco teorico propio ("Discrepancy Calculus") sin publicacion revisada por pares ni resultados de benchmarks. Los datos de descargas (2.757) indican interes, pero no validan calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con modulos simbolicos adicionales segun model card |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen3-8B soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors y binarios en FP/BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | afl-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, model.bin (PyTorch), memory.pt (snapshot de memoria simbolica) |

## Arquitectura y entrenamiento

El backbone es el transformer rotatorio de Qwen3-8B, con 8.190 millones de parametros y atencion multi-cabeza estandar. Sobre el, la model card describe una capa de "cognicion simbolica" con dimension 4096 compuesta por cuatro modulos: ThoughtDynamicsLNN (atencion LSTM multi-cabeza), CrystallineProcessor (GNN basada en DNAConv), LiquidThoughtProcessor (plegado recurrente de simbolos) y HelicalDNAProcessor (proyeccion lineal helicoidal). Ademas, incluye un buffer de memoria de 2048 vectores float32 con recuperacion sensible a la entropia y un modo "Dream" que genera cognicion simbolica de forma offline. No se especifica cuantos de estos modulos estan realmente activos en los pesos publicados ni como se integran en el grafo de Transformers.

El entrenamiento se realizo sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268, compuesto por cadenas de razonamiento (chain-of-thought) de calculo avanzado, con 268 ejemplos segun el nombre. No se documenta el numero de tokens, la composicion completa del dataset, ni si hubo RLHF, DPO o SFT adicional. El autor menciona que el modelo no esta instruido y que la inferencia simbolica se evoluciona offline, por lo que la memoria debe sembrarse activamente. No hay innovaciones verificables mas alla de las afirmaciones de la model card.

## Capacidades

- Generacion de texto en ingles y conversacion general, heredada del backbone Qwen3-8B.
- Razonamiento simbolico y encadenamiento logico segun la model card, orientado a teoremas y demostraciones.
- Razonamiento matematico sobre calculo avanzado, por el dataset de ajuste.
- Memoria persistente entre turnos mediante el buffer de 2048 vectores (requiere sembrado activo).
- Tokens especiales propios: `<THM>`, `<PROOF>`, `<D_EPS>`, orientados a estructurar demostraciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso ni modo thinking explicito.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documenta vision ni audio.

## Casos de uso

- Tutoria de matematicas avanzadas: el ajuste sobre cadenas de razonamiento de calculo permite generar explicaciones paso a paso de derivadas, integrales y series, adecuado para asistentes educativos en ingles.
- Asistente de investigacion con memoria: el buffer de 2048 vectores permite retener contexto entre turnos en sesiones largas de revision de literatura, siempre que se siembre la memoria correctamente.
- Generacion de esquemas de demostracion: los tokens `<THM>` y `<PROOF>` permiten estructurar borradores de teoremas y pruebas para revision humana, no para publicacion directa.
- Prototipado de sistemas de dialogo persistentes: util para experimentar con arquitecturas de memoria externa sobre un backbone Qwen3-8B conocido.
- Generacion de codigo matematico y notebooks: puede producir fragmentos de codigo Python con NumPy o SymPy para calculo simbolico, aunque sin garantias de correccion.
- Base para experimentos academicos de razonamiento simbolico: su licencia AFL-3.0 y su tamano de 8B permiten reproducir y comparar con Qwen3-8B base en entornos de investigacion.
- Filtrado y anotacion de datasets de CoT matematico: puede generar cadenas de razonamiento para aumentar corpus de entrenamiento, con revision posterior obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica cuantitativa, ni comparaciones con el modelo base Qwen3-8B.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomiendan 20-24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (aunque no se publican GGUF oficiales, es posible convertir los safetensors).
- GPU recomendadas: A100 40GB o H100 para despliegue en produccion con contexto largo; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) con cuantizacion de 8 bits, y en GPU de 8 GB solo con cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PyTorch, text-generation-inference (etiqueta endpoints_compatible), vLLM, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles. El buffer de memoria simbolica anade carga de CPU segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-8B | 8,19B | no disponible | AFL-3.0 | Hugging Face | Ajuste sobre Qwen3-8B, solo ingles, sin benchmarks |
| Qwen3-8B (base) | 8,19B | 32.768 tokens | Apache 2.0 | Hugging Face, oficial | Modelo oficial con benchmarks publicados y soporte multilingue |
| Llama 3.1 8B | 8,03B | 131.072 tokens | Llama 3.1 Community | Hugging Face, oficial | Contexto mucho mayor, licencia con restricciones de uso |
| Mistral 7B v0.3 | 7,25B | 32.768 tokens | Apache 2.0 | Hugging Face, oficial | Menor tamano, licencia permisiva, sin capacidades simbolicas declaradas |

## Limitaciones y advertencias

- No esta instruido para chat: las entradas conversacionales requieren ingenieria de prompts explicita, segun el propio autor.
- Solo soporta ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Riesgo elevado de alucinacion en demostraciones matematicas: el ajuste se hizo sobre 268 ejemplos, un volumen muy reducido para garantizar correccion formal.
- Las afirmaciones sobre modulos simbolicos y "Discrepancy Calculus" no cuentan con publicacion revisada por pares ni validacion independiente; deben tratarse como hipotesis del autor.
- La memoria simbolica requiere sembrado activo y puede incrementar la carga de CPU; no es plug-and-play.
- Licencia AFL-3.0: permite uso comercial con obligaciones de atribucion y copyleft limitado sobre el software, pero conviene revisar los terminos exactos antes de desplegar en produccion.
- El repositorio ocupa 43,1 GB por duplicar pesos en bin y safetensors; verificar integridad antes de usar.
- No hay garantias de soporte ni mantenimiento; el autor publica bajo un sello de investigacion con 41 modelos y 2.781 descargas totales.
- Para produccion seria, se recomienda usar Qwen3-8B oficial como referencia y validar cualquier mejora de Symbiotic-8B con evaluaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de ajuste: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Paper Discrepancy Calculus (DOI): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Paper Structure Over Scale (DOI): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Paper Three Teachers to Dual Cognition (DOI): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symiotic-14B, https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
