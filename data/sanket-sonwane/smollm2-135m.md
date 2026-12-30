# sanket-sonwane/SmolLM2-135M

## Resumen
SmolLM2-135M es el modelo de menor tamano de la familia SmolLM2 de Hugging Face, una serie de modelos de lenguaje compactos disponible en tres variantes (135M, 360M y 1.7B parametros) disenados para ejecutarse en dispositivo. Este repositorio concreto (`sanket-sonwane/SmolLM2-135M`) es una copia o redistribucion del checkpoint base de 135M parametros publicado originalmente por HuggingFaceTB, con pesos en formato safetensors y licencia Apache 2.0.

El modelo resuelve el problema de disponer de un generador de texto en ingles con huella de memoria inferior a 1 GB en precision completa (723,56 MB segun la model card) y alrededor de 270 MB en bfloat16 (134,5 millones de parametros), lo que permite inferencia en CPU, movil o GPU de gama baja. Su relevancia actual radica en servir como pieza base para experimentacion, destilacion, pruebas de pipelines de inferencia y fine-tuning ligero, no como asistente de proposito general.

La arquitectura es un transformer decoder entrenado sobre 2 billones de tokens con un dataset orientado a calidad: FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios. Incluye una variante instruct obtenida mediante SFT y DPO, y una ventana de contexto extendida a 8.000 tokens en la version base evaluada (SmolLM2-135M-8k).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Llama) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.000 tokens (version SmolLM2-135M-8k evaluada en la model card) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bfloat16/float16; cuantizaciones GGUF no listadas en este repositorio) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos del repositorio: tamano del repositorio 0,3 GB, pipeline `text-generation`, descargas 0 y likes 0 en el momento de la consulta, creado y actualizado el 2026-12-30. Tags del Hub: `transformers`, `safetensors`, `llama`, `text-generation`, `en`, `arxiv:2502.02737`, `license:apache-2.0`, `text-generation-inference`, `endpoints_compatible`, `region:us`.

## Arquitectura y entrenamiento
Transformer decoder denso de 135M parametros. El preentrenamiento se realizo sobre 2 billones (2T) de tokens en precision bfloat16 usando 64 GPU H100 y el framework de entrenamiento nanotron de Hugging Face. La composicion del dataset combina FineWeb-Edu, DCLM y The Stack, junto con conjuntos filtrados propios que el equipo anuncio que publicaria.

La version instruct se desarrollo con ajuste supervisado (SFT) sobre una mezcla de datasets publicos y propios (smol-smoltalk), seguida de Direct Preference Optimization (DPO) usando UltraFeedback binarizado. La model card indica que la version instruct anade tareas de reescritura de texto, resumen y function calling, aunque matiza que el function calling se soporta en el modelo de 1.7B. El codigo de fine-tuning esta disponible en el repositorio `huggingface/alignment-handbook` (receta `smollm2`).

## Capacidades
- Generacion de texto autoregresiva en ingles.
- Seguimiento basico de instrucciones en la variante instruct (SFT + DPO).
- Razonamiento elemental y conocimiento general de dominio limitado (MMLU cloze 31,5 en base; 29,3 en instruct).
- Reescritura de texto y resumen (variante instruct, segun la model card).
- Function calling: la model card lo atribuye al modelo de 1.7B; no confirmado para 135M.
- Capacidades multilingues: solo ingles; no hay soporte declarado de castellano.
- Modo thinking, vision, audio y agentes multi-paso: no disponibles.

## Casos de uso
- Pruebas de integracion de pipelines de inferencia: validar rapidamente un flujo con `transformers`, TGI o endpoints compatibles antes de migrar a un modelo mayor, gracias a que el checkpoint cabe en 723,56 MB en precision completa.
- Autocompletado y generacion de texto corto en local: ejecutar el modelo en CPU o en GPU de consumo para prototipos de autocompletado en editores o formularios, donde la latencia de un modelo de 135M es baja.
- Destilacion y entrenamiento de modelos pequenos: usar los pesos como inicializacion o como profesor/estudiante en experimentos de destilacion con nanotron.
- Fine-tuning ligero y ablaciones: el tamano de 134,5M parametros permite iterar sobre hiperparametros, datasets y tecnicas de DPO/SFT con coste muy bajo en una unica GPU.
- Clasificacion y scoring de texto mediante perplexity: emplear el modelo como estimador de probabilidad para filtrar o priorizar documentos en ingles en pipelines de datos (por ejemplo, control de calidad de corpus).
- Evaluacion de cuantizacion y kernels: banco de pruebas para medir precision, latencia y throughput de implementaciones de atencion o cuantizacion en un modelo cuyo peso completo ocupa menos de 1 GB.
- Generacion de texto en dispositivos con restricciones de memoria: aplicaciones de bajo consumo (edge, movil) donde no cabe un modelo de 1B o superior.

## Benchmarks y rendimiento
Resultados zero-shot reportados en la model card (herramienta lighteval). La comparativa es con SmolLM-135M, el modelo predecesor.

Modelo base:

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42,1 | 41,2 |
| ARC (media) | 43,9 | 42,4 |
| PIQA | 68,4 | 68,4 |
| MMLU (cloze) | 31,5 | 30,2 |
| CommonsenseQA | 33,9 | 32,7 |
| TriviaQA | 4,1 | 4,3 |
| Winogrande | 51,3 | 51,3 |
| OpenBookQA | 34,6 | 34,0 |
| GSM8K (5-shot) | 1,4 | 1,0 |

Version instruct:

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (media prompt/inst) | 29,9 | 17,2 |
| MT-Bench | 1,98 | 1,68 |
| HellaSwag | 40,9 | 38,9 |
| ARC (media) | 37,3 | 33,9 |
| PIQA | 66,3 | 64,0 |
| MMLU (cloze) | 29,3 | 28,3 |
| BBH (3-shot) | 28,2 | 25,2 |
| GSM8K (5-shot) | 1,4 | 1,4 |

No hay datos de HumanEval ni de benchmarks en castellano en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 723,56 MB en precision completa (bfloat16/float16, segun `model.get_memory_footprint()` de la model card); alrededor de 270-300 MB si se usan pesos de 2 bytes por parametro en la practica, mas KV cache segun contexto.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100). El entrenamiento original uso 64 H100.
- Cabe en GPU de consumo y en CPU; tambien en dispositivos moviles con memoria unificada.
- Opciones de despliegue: `transformers` (CPU, GPU unica o multi-GPU con `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles del Hub. La model card no menciona llama.cpp, Ollama ni vLLM, por lo que su uso con esos servidores no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (cloze) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M (este repo) | 134,5M | 8k | 31,5 (base) / 29,3 (instruct) | Apache 2.0 | Hugging Face (copia de sanket-sonwane) |
| SmolLM2-360M | 360M (segun model card de la familia) | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | HuggingFaceTB |
| SmolLM2-1.7B | 1,7B (segun model card de la familia) | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | HuggingFaceTB |
| SmolLM-135M (predecesor) | 135M | no disponible en la informacion | 30,2 (base) / 28,3 (instruct) | no especificada en la informacion | HuggingFaceTB |

No se incluyen modelos de otros fabricantes (por ejemplo, Qwen2.5-0.5B o Pythia-160M) porque no aparecen datos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Solo entiende y genera ingles; no hay soporte declarado de castellano ni de otras lenguas.
- Riesgo alto de alucinacion: la propia model card advierte de que el contenido generado puede no ser factualmente preciso ni logicamente consistente.
- Sesgos heredados de los datos de entrenamiento (FineWeb-Edu, DCLM, The Stack y conjuntos filtrados); no se documentan evaluaciones de sesgo.
- Rendimiento muy bajo en tareas de razonamiento matematico (GSM8K 1,4 en ambas variantes) y en conocimiento factual (TriviaQA 4,1), lo que desaconseja su uso como fuente de informacion.
- IFEval de 29,9 y MT-Bench de 1,98 indican un seguimiento de instrucciones limitado; no es adecuado para agentes autonomos complejos.
- Este repositorio es una redistribucion con 0 descargas y 0 likes; para produccion conviene usar el checkpoint oficial de HuggingFaceTB, con verificacion de integridad de pesos.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantias ni soporte; el usuario debe verificar cualquier salida critica.
- El repositorio no documenta cuantizaciones GGUF ni recetas para llama.cpp u Ollama, por lo que el despliegue en CPU via ecosistema GGUF requeriria conversion propia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sanket-sonwane/SmolLM2-135M
- Checkpoint oficial del modelo: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper (arXiv 2502.02737): https://arxiv.org/abs/2502.02737
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback (DPO): https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Codigo de fine-tuning (alignment-handbook): https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Framework de entrenamiento nanotron: https://github.com/huggingface/nanotron/tree/main
- Herramienta de evaluacion lighteval: https://github.com/huggingface/lighteval
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
