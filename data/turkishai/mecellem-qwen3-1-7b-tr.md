# turkishai/Mecellem-Qwen3-1.7B-TR

## Resumen

Mecellem-Qwen3-1.7B-TR es un modelo de lenguaje decoder-only de 1.700 millones de parámetros especializado en turco jurídico, desarrollado por newmindai y redistribuido por turkishai en Hugging Face. Parte de Qwen/Qwen3-1.7B y se ha adaptado mediante preentrenamiento continuado (continual pre-training, CPT) sobre aproximadamente 225.000 millones de tokens de textos legales y oficiales turcos, con una estrategia de aprendizaje curricular en cuatro fases.

El problema que resuelve es la brecha de dominio: los modelos generalistas entrenados mayoritariamente en inglés rinden peor en la redacción administrativa y judicial turca, con una morfología aglutinante especialmente exigente. El modelo reporta una reducción del 36,2 % en perplejidad sobre texto legal turco respecto al Qwen3-1.7B base, manteniendo capacidades generales gracias a la mezcla de datos legales (Yargıtay, Danıştay, YÖKTEZ) con corpus web turcos (FineWeb2, CulturaX).

Es relevante ahora por su licencia Apache 2.0, su tamaño reducido (apto para GPU de consumo) y su disponibilidad en formato safetensors compatible con transformers y text-generation-inference. La model card incluye una tarjeta de demostración interactiva orientada a la continuación de frases administrativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con GQA, RoPE, RMSNorm y SwiGLU |
| Parametros totales | 2.031.739.904 (metadatos del Hub); ~1.7B segun model card |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (max position embeddings) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Turco (tr) y ingles (en); la model card menciona datos adicionales en espanol, arabe, ruso y chino durante el entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros parametros de arquitectura reportados: 28 capas, hidden size 2048, FFN hidden size 6144, 16 cabezas de atencion y 8 cabezas KV (GQA).

## Arquitectura y entrenamiento

Arquitectura Qwen3 decoder-only con Grouped Query Attention (GQA), embeddings posicionales rotatorios (RoPE), normalizacion RMSNorm y activacion SwiGLU. Tiene 28 capas, hidden size de 2048, FFN hidden size de 6144, 16 cabezas de atencion y 8 cabezas KV. El modelo base es Qwen/Qwen3-1.7B y la adaptacion se realizo con preentrenamiento continuado usando NVIDIA NeMo con Megatron-Core en BF16 sobre GPUs H100 del supercomputador MareNostrum 5 (BSC).

El CPT se estructuro en cuatro fases curriculares sumando 250.739.476.454 tokens (~225.000 millones): Fase 1 (~3,7B tokens, textos turcos cortos y generales para adaptar patrones del idioma), Fase 2 (~57B), Fase 3 (~165B) y Fase 4 (~24,9B), con transicion progresiva de datos generales a contenido juridico. La composicion del dataset incluye fuentes legales turcas (Yargıtay: 10,3M secuencias, ~3,43B tokens; Danıştay: 151K secuencias, ~0,11B tokens; YÖKTEZ: 21,1M secuencias, ~9,61B tokens tras procesado DocsOCR), datos web turcos generales (FineWeb2 y CulturaX: 212M secuencias, ~96,17B tokens) y categorias adicionales de ingles, matematicas, codigo Python y contenido multilingue. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion y continuacion de texto en turco con registro formal legal y administrativo.
- Finalizacion de frases de resoluciones judiciales y documentos oficiales manteniendo la estructura gramatical del original.
- Capacidades bilingues turco-ingles, con datos de entrenamiento adicionales en espanol, arabe, ruso y chino que no se listan como idiomas oficialmente soportados.
- Comprension y generacion de textos administrativos (decisiones de consejos, resoluciones, comunicados).
- Estandarizacion de lenguajes de acuerdo y lenguaje legal.
- Entrenamiento con datos de codigo Python, matematicas y contenido multilingue como categorias auxiliares.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion y autocompletado de actas administrativas: dado un texto parcial de una resolucion (por ejemplo, la apertura de un consejo municipal), el modelo completa la frase siguiendo la sintaxis formal turca; el modelo base y su entrenamiento en textos oficiales lo hacen apto para borradorado asistido de documentos internos.
- Redaccion de lenguaje legal estandarizado en contratos y avisos: el modelo interioriza el registro de Turquía judicial y administrativo gracias a los corpus de Yargıtay y Danıştay, reduciendo revisiones de estilo en textos de compliance y avisos legales.
- Clasificacion y normalizacion de lenguaje en expedientes: con 40.960 tokens de contexto se pueden pasar extractos largos de sentencias o decisiones para que el modelo los reformule o extraiga con coherencia estructural.
- Asistente de redaccion para estudiantes de Derecho: la combinacion de tesis academicas (YÖKTEZ) y jurisprudencia permite ayudar a redactar resumenes y justificaciones con el habla academico-juridica turca.
- Traduccion informativa turco-ingles en contextos legales: el modelo maneja ambos idiomas de forma nativa en el entrenamiento, lo que permite usarlo como traductor interno de avisos y extractos breves entre turco e ingles sin depender de un servicio externo.
- Despliegue en entornos con recursos limitados: con 1,7B parametros y licencia Apache 2.0, se puede servir en una GPU de consumo o incluso en CPU cuantizando, lo que facilita prototipos y demos locales de tareas legales turcas.
- Sistemas de autocompletado en editores de documentos para despachos: como modelo de completion ligero integrado en un editor, sirve para sugerir continuaciones de clausulas ya empezadas.

## Benchmarks y rendimiento

La informacion disponible reporta una reduccion del 36,2 % en perplejidad sobre texto legal turco respecto al Qwen3-1.7B base. No se han publicado resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Valor | Base/comparativa |
|---|---|---|
| Perplejidad en texto legal turco | No disponible | Reduccion del 36,2 % respecto a Qwen3-1.7B |

## Requisitos de hardware

- VRAM estimada para inferencia (inferencia en BF16): aproximadamente 4-6 GB para los pesos mas la cache KV; con cuantizacion en 4 bits cabria en menos de 2 GB, aunque la model card no detalla esquemas de cuantizacion.
- GPU recomendadas: H100 para el entrenamiento reportado (MareNostrum 5, BSC); para inferencia es suficiente una GPU de consumo como RTX 3060/3070/4060 con 8 GB o superior en BF16.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en precisiones reducidas; en 16 GB (RTX 4080/4090) se ejecuta holgadamente.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y otras compatibles con safetensors como vLLM o llama.cpp (no mencionadas en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mecellem-Qwen3-1.7B-TR | ~1,7B (2.031.739.904 en Hub) | 40.960 tokens | Turco juridico (CPT) | Apache 2.0 | Hugging Face (turkishai / newmindai) |
| Qwen/Qwen3-1.7B | ~1,7B | No disponible | Generalista multilingue | Apache 2.0 | Hugging Face |
| newmindai/Mecellem-Qwen3-1.7B-TR | ~1,7B | 40.960 tokens | Turco juridico | Apache 2.0 | Hugging Face (version original) |

El modelo de turkishai es una redistribucion de los pesos originales de newmindai/Mecellem-Qwen3-1.7B-TR, por lo que su principal punto de comparacion es la version original y el Qwen3-1.7B base. La mejora reportada es de 36,2 % en perplejidad legal turca frente al base. No se dispone de otros modelos legales turcos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan en la informacion proporcionada; los corpus juridicos de Turquia pueden reflejar sesgos institucionales de las fuentes originales (Yargıtay, Danıştay, YÖKTEZ).
- Alucinacion: como modelo de continuacion de texto, puede inventar fechas, numeros o referencias legales plausibles al completar frases; la model card advierte explicitamente de verificar si "uyduruyor mu" (inventa) nuevas fechas o decisiones al continuar una acta.
- Contexto: la ventana maxima es de 40.960 tokens; no se ha validado cual es el contexto efectivo optimo.
- Idioma: solo turco e ingles soportados oficialmente; otros idiomas del entrenamiento no estan garantizados.
- Licencia: Apache 2.0 permite uso comercial; la version de turkishai conserva los pesos de newmindai y pide atencion al original para citas.
- Uso en produccion: el modelo es de 1,7B parametros y no esta disenado para razonamiento complejo ni tareas de codigo extensas; conviene restringir su aplicacion a generacion de texto legal turco y revisar todas las salidas en contextos juridicos sensibles.
- No hay datos sobre cuantizacion publicados por el autor.

## Enlaces

- Hugging Face (turkishai): https://huggingface.co/turkishai/Mecellem-Qwen3-1.7B-TR
- Hugging Face (newmindai, version original): https://huggingface.co/newmindai/Mecellem-Qwen3-1.7B-TR
- Tree de la version original: https://huggingface.co/newmindai/Mecellem-Qwen3-1.7B-TR/tree/107c3162858d2b2d2f70ef98f7c1de61d0cd0a59
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper (arXiv:2601.16018): https://arxiv.org/abs/2601.16018
- Paper (arXiv:2409.00000, citado en tags): https://arxiv.org/abs/2409.00000
- Repositorio de codigo: https://github.com/newmindai/mecellem-models
- Tarjeta de demostracion: https://turkishai-blog.static.hf.space/kartlar/mecellem-qwen3-1-7b-tr.html
- Blog relacionado: https://turkishai-blog.static.hf.space/posts/hukuk-verisinde-test.html
- Listado de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Dataset ResmiGazete: https://huggingface.co/datasets/morfagen/ResmiGazete
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
