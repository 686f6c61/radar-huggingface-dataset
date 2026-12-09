# nkmyeti-lab/yetipure-qwen38-27b-ja-v1-lora

## Resumen

yetipure-qwen38-27b-ja-v1-lora es un adaptador LoRA desarrollado por nkmyeti-lab que ajusta el modelo Qwen3.8-27B (distribuido en formato GGUF por Unsloth) sobre datos de instrucciones en japones de la familia llm-jp. El objetivo declarado del autor es corregir la debilidad del modelo base en japones mediante SFT nativo en ese idioma, en lugar de recurrir a trucos de temperatura o prompts compensatorios. El repositorio contiene unicamente los pesos del adaptador (PEFT safetensors y LoRA GGUF para llama.cpp), no los pesos del modelo base.

El adaptador tiene 79.691.776 parametros entrenables distribuidos en 512 tensores LoRA (r=16, alpha=32) que cubren las proyecciones de atencion y MLP. Se entreno con QLoRA sobre la version bnb-4bit del modelo base en dos GPU Kaggle T4, con 2.400 ejemplos (2.230 de datos japoneses y 170 de lastre FineTome) durante una epoca y 600 pasos. El resultado reportado por el autor es una mejora de 8 puntos (119 a 127 sobre 130) en un examen de adopcion privado de 26 preguntas, manteniendo cero mezcla de caracteres chinos simplificados en las pruebas de sondeo en japones.

La relevancia actual del modelo es acotada: se trata de un adaptador de nicho para japones, con licencia CC BY-SA 4.0 y un unico idioma declarado. Su interes tecnico esta en la metodologia de filtrado del dataset (presencia obligatoria de hiragana, exclusion de caracteres simplificados, limite de ratio latino, lista negra de temas del examen y eliminacion de solapamiento por n-gramas) y en la documentacion detallada de las condiciones de medicion, poco habitual en adaptadores de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; r=16, alpha=32, 512 tensores en proyecciones de atencion y MLP |
| Parametros totales | 79.691.776 (solo adaptador; el modelo base no se distribuye en este repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (condiciones de evaluacion con llama.cpp) |
| Tipos de cuantizacion | Adaptador en safetensors (FP) y LoRA GGUF; el base usado en evaluacion es UD-Q4_K_S; se anuncia un GGUF fusionado Q4_K_M |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 (adaptador); el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (adapter_model.safetensors, 318.843.352 bytes) y GGUF (yetipure_qwen38_ja_v1_lora.gguf, 159.419.200 bytes) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer denso del que la informacion disponible no detalla la arquitectura interna mas alla de su naturaleza de modelo de lenguaje. El entrenamiento fue QLoRA con r=16, alpha=32, learning rate 5e-5, 600 pasos y una epoca sobre 2.400 ejemplos, usando como base de entrenamiento `unsloth/Qwen3.8-27B-unsloth-bnb-4bit` en dos Kaggle T4. Los 512 tensores LoRA cubren las proyecciones de atencion y MLP, lo que explica los 79,7M de parametros entrenables.

El dataset combina 2.230 ejemplos japoneses de la familia llm-jp (magpie-sft-v1.0: 1.130; oasst2-33k-ja: 500; oasst1-21k-ja: 300; databricks-dolly-15k-ja: 300) mas 170 ejemplos de lastre FineTome. El filtrado mecanico exige presencia de hiragana, excluye caracteres chinos simplificados, impone un limite al ratio de caracteres latinos, aplica limites de longitud, una lista negra de temas del examen y eliminacion de solapamiento por n-gramas, ademas de deduplicacion contra datasets yetipure anteriores. Se descarto deliberadamente llm-jp-4.1-thinking-sft-data porque su formato de canales (analisis en ingles, respuesta final en japones) entra en conflicto con la plantilla de razonamiento de Qwen3.8. El autor verifico que la reconstruccion del dataset en el kernel era byte-identica al dataset validado localmente (SHA-256 `d29ad012…4799c`).

## Capacidades

- Generacion de texto conversacional y de instrucciones en japones, con salida que evita la mezcla de caracteres chinos simplificados.
- Razonamiento con plantilla de razonamiento de Qwen3.8 (etiquetas think), evaluado con `reasoning_effort` en nivel bajo.
- Respuesta a preguntas de examen y tareas de conocimiento general en japones, con mejora medida de +8 puntos sobre el base.
- Reduccion del ratio de caracteres latinos en respuestas a temperatura 0.8 (4,8% a 2,8%), lo que indica menor fuga de ingles en generacion libre.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (heredado del base, no verificado).
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo japones declarado; el resto de idiomas no se documenta.
- Vision o audio: no disponible.

## Casos de uso

- Atencion al cliente en japones: el adaptador mantiene conversaciones multi-turno con hasta 32.768 tokens de contexto y reduce la fuga de ingles en respuestas largas, lo que encaja en chatbots de soporte para mercado japones.
- Generacion de respuestas a examenes y tests de conocimiento: el autor lo valida explicitamente en un examen de 26 preguntas y 130 puntos, por lo que sirve para sistemas de practica o correccion automatica en japones.
- Redaccion de contenido en japones: la mejora del ratio latino a temperatura alta lo hace util para generacion creativa o marketing donde se quiere evitar mezcla de idiomas.
- Despliegue en hardware modesto: al ser un adaptador LoRA sobre un GGUF Q4_K_S, se puede servir con llama.cpp en configuraciones de dos T4, util para prototipos con presupuesto limitado.
- Investigacion sobre SFT en japones: la documentacion del filtrado del dataset y de las condiciones de evaluacion lo convierte en una referencia reproducible para estudiar mitigacion de mezcla de idiomas.
- Integracion en pipelines PEFT: al distribuirse como adaptador safetensors, se puede cargar sobre el base bnb-4bit en flujos de Hugging Face para experimentacion rapida.
- Evaluacion de calidad linguistica: el probe de 12 prompts y el detector externo langguard (tabla de 2.426 caracteres simplificados) permiten usarlo como banco de pruebas de contaminacion linguistica.

## Benchmarks y rendimiento

| Prueba | yetipure-qwen38-27b-ja-v1 | Base Qwen3.8-27B (UD-Q4_K_S) |
|---|---|---|
| Examen privado de adopcion (26 preguntas / 130 puntos) | 127 / 130 | 119 / 130 |
| Desglose M / L / K / C / R / I / P / S | 19 / 20 / 18 / 20 / 10 / 15 / 15 / 10 | 18 / 16 / 17 / 20 / 10 / 15 / 14 / 9 |
| Caracteres chinos simplificados en probe japones (12 prompts, temp 0 y 0.8) | 0 | 0 |
| Ratio de caracteres latinos a temp 0.8 | 2,8% | 4,8% |
| Ratio de caracteres latinos a temp 0 | 2,2% | 2,1% |

Condiciones de medicion: llama.cpp mainline (commit 7f6ead10), contexto 32.768, KV q8_0, temperatura 0, `reasoning_effort` bajo, mismo archivo GGUF base para ambas ejecuciones, reparto por capas en Kaggle T4 x2. Latencia de decodificacion mediana de 11,86 tok/s en la ejecucion con adaptador. Las respuestas limitadas por longitud (8 de 26) se repitieron con tope de 2.048 tokens y 6 de 8 terminaron limpiamente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0,3 GB en safetensors o 0,16 GB en GGUF; el modelo base Q4_K_S ronda los 15,4 GB en disco, por lo que la inferencia requiere al menos ~16 GB de VRAM o RAM unificada.
- GPU recomendadas: el autor valido en 2x Kaggle T4 (16 GB cada una) con `--split-mode layer`; una RTX 4090 (24 GB) o A100/H100 permiten cargar el base cuantizado con margen.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, 4090) usando el GGUF Q4_K_S; en 16 GB requiere reparto por capas o cuantizaciones mas agresivas no documentadas.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), PEFT sobre el base bnb-4bit; vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: mediana de 11,86 tok/s en decodificacion sobre 2x T4 con el adaptador aplicado; no se reportan cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yetipure-qwen38-27b-ja-v1-lora | 79,7M (adaptador) sobre base 27B | 32.768 | LoRA SFT japones | CC BY-SA 4.0 | Hugging Face (adaptador) |
| Qwen3.8-27B (base) | 27B (no confirmado en detalle) | no disponible | Modelo general | la del base | Hugging Face / Unsloth GGUF |
| llm-jp-4.1-thinking-sft-data | no disponible | no disponible | Dataset SFT japones | no disponible | Hugging Face |

No se dispone de informacion sobre otros adaptadores LoRA japoneses comparables ni sobre benchmarks estandar que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El examen de evaluacion es privado y no publicado; la mejora de +8 puntos no es verificable de forma independiente y se midio sobre 26 preguntas, una muestra muy pequena.
- El modelo solo declara soporte de japones; su comportamiento en castellano u otros idiomas no esta documentado y probablemente herede el del base sin garantias.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el ajuste sobre datos SFT conversacionales no elimina este riesgo.
- El adaptador no incluye los pesos del base; su uso esta sujeto a la licencia del modelo Qwen3.8-27B original, que debe consultarse por separado.
- La licencia CC BY-SA 4.0 del adaptador impone compartir-al-igual: los productos derivados deben distribuirse bajo la misma licencia, lo que puede ser incompatible con despliegues comerciales cerrados.
- Las respuestas en prompts abiertos se alargaron ligeramente tras el ajuste (finalizaciones por longitud 4 a 5 a temp 0 y 5 a 6 a temp 0.8), lo que puede afectar a costes de inferencia.
- Un prompt de autopresentacion no alcanzo respuesta final dentro del tope ni antes ni despues del ajuste.
- El autor reconoce que el base ya estaba limpio en el probe japones, por lo que no pudo medir una mejora de mezcla de idiomas, solo el mantenimiento de cero contaminacion.
- El GGUF fusionado Q4_K_M esta anunciado pero no incluido aun en el repositorio en el momento de la informacion disponible.
- El modelo tiene 37 descargas y 0 likes: no hay validacion de la comunidad ni reportes independientes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/nkmyeti-lab/yetipure-qwen38-27b-ja-v1-lora
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Base de entrenamiento bnb-4bit: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
- Dataset magpie-sft-v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset databricks-dolly-15k-ja: https://huggingface.co/datasets/databricks/databricks-dolly-15k-ja
- Dataset oasst1-21k-ja: https://huggingface.co/datasets/llm-jp/oasst1-21k-ja
- Dataset oasst2-33k-ja: https://huggingface.co/datasets/llm-jp/oasst2-33k-ja
- Dataset FineTome: https://huggingface.co/datasets/mlabonne/FineTome-100k
