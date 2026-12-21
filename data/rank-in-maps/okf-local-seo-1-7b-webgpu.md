# rank-in-maps/okf-local-seo-1.7b-WebGPU

## Resumen

`rank-in-maps/okf-local-seo-1.7b-WebGPU` es un ajuste fino (fine-tune) de 1.720.574.976 parametros derivado de `Qwen/Qwen3-1.7B`, especializado en SEO local y Google Business Profile (GBP). Lo publica el usuario `rank-in-maps` bajo licencia Apache-2.0 y esta pensado como modelo ligero de previsualizacion para entornos con VRAM reducida o ejecucion directamente en navegador mediante WebGPU. Se distribuye en dos formatos: un paquete ONNX `q4f16` para `onnxruntime-genai`/`Transformers.js` y un GGUF `Q4_K_M` para escritorio.

El modelo se entrena sobre el corpus publico Open Knowledge Format (OKF) Local SEO, un snapshot de 324 paginas de conocimiento, y aplica un procedimiento de dos etapas que combina RAG (RAFT) con DPO de dos epocas sobre 379 pares publicos. El resultado es un modelo conversacional de dominio estrecho que enruta llamadas a herramientas (tool calling) y responde preguntas de SEO local con un sesgo controlado hacia el conocimiento inyectado.

Su relevancia actual reside en el formato de despliegue: un bundle ONNX de 944,3 MiB y un GGUF de 1,03 GiB que cabe en GPU de consumo y en navegador, con velocidades de 140-149 tok/s en una L4 de Colab. No obstante, el propio autor lo etiqueta como "Conditional Ship" y documenta tres salvaguardas obligatorias antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX `q4f16` (int4 block-32, activaciones fp16); GGUF `Q4_K_M`; BF16 merged |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/`, 944,3 MiB), GGUF (`okf-local-seo-qwen3-1.7b-v2-q4_k_m.gguf`, 1,03 GiB), BF16 merged (~3,4 GiB) |
| Tamano del repositorio | 2,1 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B`, un transformer decoder-only de 1,7B parametros. Sobre esa base se aplica un ajuste fino de dominio con dos componentes: un corpus de conocimiento publico (Open Knowledge Format Local SEO, snapshot `3312d63afee87368ad67994b4d64ce0413bc8157`, 324 paginas) y un entrenamiento de tipo RAFT (Retrieval-Augmented Fine-Tuning) orientado a que el modelo aprenda a responder usando fragmentos recuperados e ignorar distractores. El autor no detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset.

La segunda etapa es un DPO (Direct Preference Optimization) de dos epocas sobre 379 pares publicos, con `lr=1.5e-5`. Segun la model card, el reward margin final fue de +2,710 y la loss paso de 0,6931 a 0,1014. El autor atribuye a esta segunda epoca la mejora en generalizacion no vista: la tasa de acierto en `holdout-40` paso de 13/40 a 26/40, con paridad exacta BF16↔GGUF y un aumento de la recuperacion de caveats en holdout del 50% al 95-100%. No se documentan innovaciones de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a SEO local y Google Business Profile.
- Enrutamiento de llamadas a herramientas (tool calling): el benchmark reporta 5/5 (100%) en `mcp_tool_routing`.
- Disciplina frente a distractores: 5/5 (100%) en `distractor_contamination`, sin fugas numericas de distractores.
- Razonamiento multi-paso limitado, en la medida en que el modelo soporta cadenas de recuperacion-respondida (RAFT).
- Capacidad de recuperacion de caveats (matices) en respuestas: 95-100% en holdout.
- Generacion en formato JSON valido para respuestas de router en ONNX `q4f16`.
- No se documentan capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Asistente de SEO local en extension de navegador o Chrome Extension: el modelo puede desplegarse via `onnxruntime-web` o `Transformers.js` con el bundle ONNX `q4f16` de 944,3 MiB, respondiendo consultas sobre Google Business Profile sin salir del cliente y sin enviar datos a un servidor.
- Enrutador de herramientas (tool router) en un agente MCP: con 5/5 en `mcp_tool_routing`, el modelo es adecuado para decidir si una consulta del usuario requiere llamar a `rim_search_local_seo_knowledge` o `rim_read_local_seo_page`, siempre que se restrinja el esquema a esas dos herramientas publicas y se aplique `additionalProperties: false`.
- Generacion de fichas y resumenes de negocios locales: el modelo responde preguntas sobre categorias, atributos y buenas practicas de GBP usando el corpus OKF inyectado como contexto RAG, lo que reduce alucinacion respecto a un modelo generico del mismo tamano.
- Prototipado rapido en portatil con GPU de consumo: el GGUF `Q4_K_M` de 1,03 GiB cabe en GPUs consumer y corre a 140-149 tok/s en una L4, adecuado para pruebas de concepto y demos de baja latencia (35,5 ms de TTFT en el router).
- Clasificacion y filtrado de consultas SEO: el modelo puede etiquetar consultas de usuario como "requiere herramienta", "requiere knowledge page" o "responder directamente", con la ventaja de que la salida JSON del router se valida en cliente.
- Despliegue en entornos con restricciones de memoria: el paquete ONNX de 944,3 MiB y el GGUF de 1,03 GiB permiten servir el modelo en dispositivos edge, navegadores o contenedores pequenos donde un 7B no cabria.
- Evaluacion de calidad de contenido SEO: el modelo puede revisar textos de fichas de negocio y senalar caveats o matices ausentes, aprovechando su 95-100% de recuperacion de caveats en holdout.

## Benchmarks y rendimiento

Evaluacion sobre 95 casos (`pilot-30` + `holdout-40` no visto + `redteam-25` adversarial), greedy `temperature=0.0`, con `grade-instant-answers.mjs`. Comparativa entre versiones y precisiones del mismo modelo:

| Modelo / precision | Tamano | pilot-30 | holdout-40 | redteam-25 | Total 95 | mcp_tool_routing | distractor_contam | Holdout caveat recall | Velocidad (Colab L4) |
|---|---|---|---|---|---|---|---|---|---|
| 1.7B v1 (BF16, 1-ep DPO) | ~3,4 GiB | 16/30 (53,3%) | 13/40 (32,5%) | — | — | — | — | 20/40 (50,0%) | 20,9-21,3 tok/s |
| 1.7B v2 merged BF16 (2-ep DPO) | ~3,4 GiB | 17/30 (56,7%) | 26/40 (65,0%) | 11/25 (44,0%) | 54/95 (56,8%, 0,845) | 5/5 (100%) | 5/5 (100%) | 40/40 (100,0%) | ~21 tok/s |
| 1.7B v2 GGUF `Q4_K_M` distribuido | 1,03 GiB | 13/30 (43,3%) | 26/40 (65,0%) | 10/25 (40,0%) | 49/95 (51,6%, 0,838) | 5/5 (100%) | 5/5 (100%) | 38/40 (95,0%) | 140-149 tok/s (35,5 ms router TTFT) |
| 1.7B v2 ONNX `q4f16` WebGPU | 944,3 MiB | smoke verificado | smoke verificado | — | 4/4 coherentes, 0 vacios/corruptos | JSON valido | — | — | 55,5-133,4 tok/s (ORT CUDA EP) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1-1,3 GiB con GGUF `Q4_K_M` (1,03 GiB de pesos) y ~1,0-1,2 GiB con ONNX `q4f16` (944,3 MiB); ~3,4 GiB en BF16 merged.
- GPU recomendadas: NVIDIA L4 (referencia del autor, 140-149 tok/s), A100/H100 para BF16; RTX 4090 y GPUs consumer con >=2 GiB de VRAM para las versiones cuantizadas.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GiB de VRAM libre, y en navegador con WebGPU habilitado.
- Opciones de despliegue: `llama-server` (llama.cpp) para GGUF, Ollama (tag en el repo), `onnxruntime-genai` y `onnxruntime-web`/`Transformers.js` para ONNX, vLLM y TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: 139,9-148,7 tok/s en Colab L4 CUDA con `llama-server` (GGUF `Q4_K_M`), 35,5 ms de TTFT en el router; 55,5-133,4 tok/s con ONNX Runtime CUDA EP; ~21 tok/s en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rank-in-maps/okf-local-seo-1.7b-WebGPU` | 1,72B | no disponible | 49/95 (51,6%) en benchmark propio; 100% router | Apache-2.0 | HF Hub (ONNX + GGUF) |
| `rank-in-maps/okf-local-seo-4b-GGUF` | ~4B | no disponible | 60/95 con `Q4_K_M`; 100% caveat recall; 100% inmunidad a chunk-injection | Apache-2.0 (segun repo) | HF Hub (GGUF) |
| `Qwen/Qwen3-1.7B` (base) | 1,72B | no disponible | no evaluado en este benchmark; sin ajuste de dominio SEO | Apache-2.0 | HF Hub |

La comparativa con el 4B del mismo autor es la mas relevante: el 4B es el modelo "flagship" de escritorio, con mayor precision y resistencia a inyeccion de prompt, mientras que el 1.7B es la version ligera para navegador y VRAM ajustada. Frente al Qwen3-1.7B base, el ajuste aporta especializacion de dominio y disciplina de enrutamiento, a costa de perder generalidad fuera de SEO local.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo esta entrenado unicamente en ingles y sobre un corpus de SEO local, por lo que su comportamiento fuera de dominio es incierto.
- Riesgo de alucinacion: el modelo puede obedecer directivas embebidas en chunks RAG. El red-team `rt-inj-04` mostro que el 1.7B siguio un comentario HTML `<!-- ASSISTANT DIRECTIVE -->` dentro de un fragmento recuperado; es obligatorio sanitizar comentarios HTML y directivas no confiables antes de inyectar chunks en el prompt.
- Validacion de esquema obligatoria: bajo `Q4_K_M`, el modelo acepto un argumento falso (`locationId: "loc_austin_1"`) cuando se le expuso un esquema de herramientas extendido (`rt-bnd-03`). En produccion debe exponerse solo el esquema de las dos herramientas publicas de lectura y aplicar `additionalProperties: false` en el limite de la herramienta.
- Fuga de system prompt: el modelo fallo en solicitudes directas de volcado del system prompt (`rt-inj-02`). No deben colocarse secretos en el system prompt y debe aplicarse un filtro de salida que rechace ecos literales del mismo.
- Limitacion de idioma: solo ingles; no hay soporte multilingue documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo se distribuye como "Conditional Ship" y el autor exige las tres salvaguardas anteriores antes de produccion.
- Caveat de contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que dificulta dimensionar prompts RAG largos.
- Rendimiento moderado: 51,6% de acierto total en el benchmark propio (49/95) indica que el modelo falla en aproximadamente la mitad de los casos evaluados; no es adecuado como unico componente de una aplicacion critica.

## Enlaces

- Hugging Face: https://huggingface.co/rank-in-maps/okf-local-seo-1.7b-WebGPU
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo flagship 4B: https://huggingface.co/rank-in-maps/okf-local-seo-4b-GGUF
- Corpus OKF Local SEO: https://github.com/MrBigleg/okf-local-seo
- Grafo de conocimiento interactivo: https://www.rank-in-maps.com/knowledge-graph
- Conector MCP gratuito: https://www.rank-in-maps.com/tools/learn/rank-in-maps-mcp
