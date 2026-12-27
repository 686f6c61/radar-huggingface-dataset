# tencent/Hy4.1-flash-INT4

## Resumen

Hy4.1-flash-INT4 es la version cuantizada en INT4 del modelo multimodal Hy4.1 flash de Tencent, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disenado para ser la opcion mas coste-eficiente de la familia Hy. Combina una columna vertebral de lenguaje de 42 capas con un codificador de vision adaptado de SigLIP2-So400m-Patch16-Res512, conectado mediante un proyector MLP, y acepta de forma nativa entradas de texto e imagen para generar texto.

El modelo declara 220.000 millones de parametros totales, de los cuales 63.500 millones corresponden a parametros Engram (embeddings de n-gramas), con solo unos 12.000 millones de parametros activos por token (11.300 millones de texto mas 430 millones de vision). Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que le situa en la gama alta de modelos de contexto largo.

Esta version concreta del repositorio (INT4) pesa 215,4 GB y emplea el formato de cuantizacion compressed-tensors. Es relevante ahora porque permite desplegar un modelo MoE multimodal de 1M de contexto en hardware mas asequible que los pesos en precision completa, e incluye un drafter integrado (DFly2.1, 0,85B) para decodificacion especulativa de bajo coste constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con atencion hibrida (sparse attention + sliding-window attention), MLA e iHC |
| Parametros totales | 155,5B excluyendo Engram, ViT y DFly2.1; 63,5B de parametros Engram; 0,43B de ViT; 0,85B de DFly2.1 (metadatos del Hub: 91.736.046.125) |
| Parametros activos | 11,3B de texto + 0,43B de vision por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | INT4 (formato compressed-tensors); disponible version GGUF en AngelSlim/Hy4.1-flash-GGUF |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La columna vertebral de lenguaje tiene 42 capas: 1 capa densa y 41 capas MoE, con tamano oculto de 3.072 y vocabulario de 120.832 tokens. Las conexiones residuales usan iHC (identity Hyper-Connections) con 4 flujos residuales. La atencion es hibrida: combina atencion dispersa (IndexPool) y atencion de ventana deslizante (SWA) en proporcion 1:3, con el patron de capas 2 sparse seguidas de 10 bloques (3 SWA + 1 sparse). Emplea MLA (Multi-head Latent Attention) con q_lora_rank 1.024, kv_lora_rank 512 y codificacion posicional MRoPE intercalada. La seleccion de contexto disperso alcanza hasta 2.048 tokens mediante seleccion a nivel de grupo; la ventana SWA es de 512 tokens causales.

En las capas MoE hay 512 expertos enrutados y 1 compartido por capa, activando 16 expertos enrutados por token. Los expertos operan en un espacio latente de dimension 1.536 (LatentMoE). Ademas, la columna vertebral incorpora embeddings de n-gramas (Engram): bigramas y trigramas recuperados mediante busqueda hash multi-cabeza, insertados en las capas 1, 11, 21 y 31, con 8 cabezas hash por orden, vocabulario hash de 10,3M por cabeza y dimension de embedding de 768 por orden (tabla de 63,4B parametros). El codificador de vision tiene 27 capas, tamano oculto 1.152, 16 cabezas de atencion y parches de 16x16 con fusion de caracteristicas visuales 2x2. El drafter DFly2.1 (0,85B, 5 capas) reutiliza el KV cache y los indices dispersos del modelo objetivo para decodificacion especulativa de contexto largo.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento y conocimiento general.
- Comprension de imagenes y entrada multimodal imagen-texto (pipeline image-text-to-text).
- Desarrollo frontend: capacidades declaradas de programacion web.
- Computer use / uso de ordenador (capacidad destacada en la model card).
- Contexto largo de hasta 1M de tokens.
- Decodificacion especulativa integrada mediante DFly2.1.
- Soporte de deployment mediante API compatible con OpenAI.
- Capacidades multilingues: no disponibles de forma explicita; los idiomas soportados no se detallan.

## Casos de uso

- Atencion de documentos extensos: gracias a su ventana de 1M de tokens, el modelo puede procesar manuales, informes o expedientes completos en una sola pasada sin trocear el contexto, manteniendo coherencia a lo largo de la consulta.
- Analisis de imagenes con texto asociado: su entrada multimodal permite describir capturas, extraer informacion de fotografias o diagramas y combinar esa lectura con contexto textual largo en conversaciones multi-turno.
- Desarrollo frontend asistido: el modelo declara capacidad especifica en desarrollo frontend y puede generar y revisar codigo de interfaces web, integrarse en editores o en pipelines de revision.
- Automatizacion de navegador y computer use: sus capacidades declaradas de computer use permiten construir agentes que interpretan la pantalla y ejecutan tareas sobre aplicaciones.
- Despliegue de bajo coste: al estar cuantizado en INT4 y activar solo ~12B parametros por token, es adecuado para servicios en produccion con presupuesto de VRAM limitado pero con requisitos de contexto largo.
- Agentes de conocimiento (knowledge work): su contexto de 1M y la capacidad de mezclar texto e imagen resultan utiles para asistentes que consultan, resumen y razonan sobre grandes bases documentales.
- Inferencia especulativa en produccion: el drafter DFly2.1 integrado permite acelerar la generacion sin infraestructura adicional, util en servicios de baja latencia con contexto muy largo.

## Benchmarks y rendimiento

La model card incluye una grafica de bits-per-byte (BPB) sobre validacion interna de codigo y agentes (menor es mejor) bajo el apartado "Pretrained model capability". No se proporcionan cifras numericas concretas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio INT4 ocupa 215,4 GB en disco, lo que orienta el requisito minimo de memoria; al ser MoE con ~12B parametros activos, el consumo en ejecucion depende en gran medida de los pesos totales cargados.
- GPU recomendadas: no disponible en la informacion; por tamano y contexto de 1M, se requiere infraestructura de gran memoria (multiples GPU de gama alta tipo A100/H100), aunque no hay cifras oficiales publicadas en la fuente.
- Consumer GPU: no disponible; no hay datos que permitan confirmar ejecucion en GPU de consumo.
- Opciones de despliegue: Transformers, vLLM, SGLang, API compatible con OpenAI; version GGUF publicada (AngelSlim/Hy4.1-flash-GGUF) para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; la model card menciona decodificacion especulativa con DFly2.1 para reducir coste en contexto largo, sin cifras.

## Comparativa con modelos similares

No hay datos de benchmarks ni de modelos comparables en la informacion proporcionada. Se puede senalar que Hy4.1 flash se presenta en la model card como la variante mas coste-eficiente de la familia Hy de Tencent, pero no se dispone de comparativas cuantitativas con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash-INT4 (Tencent) | 220B totales (155,5B + 63,5B Engram), ~12B activos | 1M | tencent-hy-license | Hugging Face, ModelScope, AtomGit |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo generativo multimodal presenta el riesgo habitual, no documentado en la model card.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el contexto tiene un maximo de 1M de tokens y el mecanismo disperso selecciona hasta 2.048 tokens, lo que puede afectar a la recuperacion de informacion muy distante.
- Restricciones de licencia: la licencia es "other" bajo tencent-hy-license; deben revisarse los terminos en el enlace de licencia antes de cualquier uso comercial.
- Cuantizacion INT4: la precision reducida puede degradar el rendimiento frente a pesos completos; la model card enlaza una version GGUF alternativa.
- Requisitos de memoria: los 215,4 GB del repositorio implican infraestructura considerable; no hay datos oficiales de despliegue en hardware de consumo.
- Caveat de produccion: la informacion sobre idiomas, benchmarks numericos y requisitos de hardware no esta disponible en la fuente; convendria validarla antes de un despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Licencia: https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/main/LICENSE
- Repositorio del modelo en HF (referencia): https://huggingface.co/tencent/Hy4.1-flash
- Version GGUF: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Web oficial de Hy: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
