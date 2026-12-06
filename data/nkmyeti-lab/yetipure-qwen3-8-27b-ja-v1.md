# nkmyeti-lab/yetipure-qwen3.8-27b-ja-v1

## Resumen

yetipure-qwen3.8-27b-ja-v1 es un adaptador LoRA (PEFT) que ajusta el modelo Qwen3.8-27B para mejorar su comportamiento en japones mediante SFT (supervised fine-tuning) sobre datos de instruccion en ese idioma. Lo desarrolla el usuario nkmyeti-lab y sigue un enfoque explicito de "corregir la debilidad en japones con SFT en japones" en lugar de recurrir a trucos de temperatura o prompts. El repositorio contiene unicamente los pesos del adaptador, no los del modelo base.

El adaptador se entrena con QLoRA (r=16, alpha=32) sobre la version cuantizada a 4 bits del modelo base distribuida por Unsloth, con 2.400 ejemplos (2.230 de datos japoneses de la familia llm-jp mas 170 de lastre FineTome). Los pesos entrenables suman 79.691.776 parametros repartidos en 512 tensores LoRA que cubren las proyecciones de atencion y MLP. Se distribuye tanto en safetensors PEFT como en un GGUF LoRA para aplicarlo directamente sobre el GGUF base con llama.cpp.

La relevancia del proyecto es acotada pero concreta: el autor reporta una mejora de +8 puntos (119 a 127 sobre 130) en un examen privado de adopcion de 26 preguntas, manteniendo cero mezcla de caracteres chinos simplificados en las pruebas de sondeo en japones. Es un ejemplo de adaptacion linguistica de bajo coste (entrenado en Kaggle T4 x2) sobre un modelo grande ya existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; 512 tensores LoRA en proyecciones de atencion y MLP |
| Parametros totales | 79.691.776 (solo pesos del adaptador; el modelo base no se incluye) |
| Parametros activos | no disponible (el modelo base no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (contexto usado en la evaluacion; el maximo del base no se especifica) |
| Tipos de cuantizacion | Adaptador GGUF LoRA aplicable sobre base UD-Q4_K_S; base de entrenamiento en bnb-4bit; KV cache q8_0 en la evaluacion |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 (adaptador); el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA clasico de rango 16 con alpha 32, learning rate 5e-5, 600 pasos y una epoca sobre 2.400 ejemplos. Se entrena con QLoRA sobre `unsloth/Qwen3.8-27B-unsloth-bnb-4bit` en Kaggle T4 x2. Los 512 tensores LoRA cubren las proyecciones de atencion y MLP, sumando 79,7 M de parametros entrenables. El modelo base es un transformer de la familia Qwen3.8 con plantilla de razonamiento propia (el autor menciona `reasoning_effort` como parametro de control).

Los datos de entrenamiento son 2.230 ejemplos japoneses de la familia llm-jp: magpie-sft-v1.0 (1.130), oasst2-33k-ja (500), oasst1-21k-ja (300) y databricks-dolly-15k-ja (300), mas 170 ejemplos de lastre FineTome. El filtrado es mecanico: se exige presencia de hiragana, se excluyen caracteres chinos simplificados, se limita la proporcion de caracteres latinos y la longitud, se aplica una lista negra de temas del examen y se elimina solapamiento por n-gramas y duplicados frente a datasets previos del autor. Se descarto deliberadamente `llm-jp-4.1-thinking-sft-data` por conflicto entre su formato de canales (analisis en ingles, respuesta final en japones) y la plantilla de razonamiento de Qwen3.8. La reconstruccion del dataset en el kernel se verifico byte a byte contra la version local validada (SHA-256 `d29ad012…4799c`).

## Capacidades

- Generacion de texto conversacional y de instrucciones en japones, con razonamiento segun la plantilla del modelo base (etiquetas think).
- Redaccion de respuestas extensas en japones con menor proporcion de caracteres latinos a temperatura 0.8 (4,8% a 2,8%).
- Mantenimiento de cero caracteres chinos simplificados en contenido y razonamiento, tanto a temperatura 0 como 0.8.
- Razonamiento controlable mediante `reasoning_effort` (nivel bajo usado en la evaluacion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al japones segun la model card; el comportamiento en otros idiomas no se documenta.
- Capacidad especial: ninguno adicional mas alla del ajuste linguistico; no hay vision ni audio documentados.

## Casos de uso

- Atencion al cliente en japones: el adaptador reduce la mezcla de caracteres latinos y simplificados en respuestas generadas, lo que mejora la naturalidad de conversaciones multi-turno con contexto de hasta 32.768 tokens.
- Generacion de contenido editorial en japones: util para redactar borradores y respuestas largas donde el modelo base ya era correcto pero introducia ocasionalmente terminos en ingles; el ajuste rebaja esa proporcion a temperatura 0.8.
- Asistentes de estudio y preparacion de examenes: el modelo fue evaluado en un examen de adopcion de 26 preguntas, por lo que encaja en tareas de respuesta razonada con formato de examen en japones.
- Despliegue en hardware modesto: al ser un adaptador LoRA aplicable sobre un GGUF UD-Q4_K_S, permite servir el modelo en configuraciones con GPU de consumo o incluso en CPU con llama.cpp, sin reentrenar el base.
- Localizacion de documentacion tecnica: traduccion y adaptacion de material al japones manteniendo terminologia consistente, apoyandose en el contexto largo para documentos extensos.
- Prototipado rapido de asistentes japoneses: el LoRA GGUF se aplica con `--lora` sobre el base en llama.cpp, lo que permite comparar con y sin adaptador sin cambiar de infraestructura.
- Investigacion sobre SFT linguistico: sirve como referencia reproducible de un pipeline de filtrado de datos japoneses y evaluacion con examen privado, reutilizable para otros idiomas o modelos base.

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion privada del autor (26 preguntas, 130 puntos) y un sondeo de japones de 12 prompts propios.

| Metrica | Base Qwen3.8-27B (UD-Q4_K_S) | yetipure-qwen38-27b-ja-v1 |
|---|---|---|
| Examen privado (26 preguntas / 130 puntos) | 119 / 130 | 127 / 130 |
| Desglose M / L / K / C / R / I / P / S | 18 / 16 / 17 / 20 / 10 / 15 / 14 / 9 | 19 / 20 / 18 / 20 / 10 / 15 / 15 / 10 |
| Caracteres chinos simplificados (temp 0 y 0.8) | cero | cero |
| Proporcion de caracteres latinos (temp 0.8) | 4,8% | 2,8% |
| Proporcion de caracteres latinos (temp 0) | 2,1% | 2,2% |

Condiciones de medida: llama.cpp mainline (commit 7f6ead10), contexto 32.768, KV q8_0, temperatura 0, `reasoning_effort` bajo, mismo fichero GGUF base en ambas ejecuciones, reparto por capas en Kaggle T4 x2. Velocidad de decodificacion mediana de 11,86 tok/s en la ejecucion con adaptador. Las respuestas limitadas por longitud (8 de 26) se repitieron con tope de 2.048 tokens bajo el protocolo fijo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. Con el GGUF UD-Q4_K_S (15.358.213.024 bytes, unos 14,3 GiB) mas el LoRA GGUF (159.419.200 bytes, unos 152 MiB) y KV cache q8_0 a 32.768 tokens, se necesita un margen adicional sobre los 14,3 GiB; el autor lo ejecuto en Kaggle T4 x2 (32 GiB en total) con `--split-mode layer`.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el base cuantizado a Q4; el adaptador en si apenas anade VRAM.
- Cabe en GPU de consumo: si, con el base en Q4_K_S o cuantizaciones menores en GPUs de 24 GB; en 16 GB seria necesario bajar a cuantizaciones mas agresivas del base.
- Opciones de despliegue: llama.cpp / llama-server con `--lora` (documentado), PEFT con safetensors sobre el base bnb-4bit; vLLM, TGI u Ollama no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: 11,86 tok/s de mediana en decodificacion sobre Kaggle T4 x2 con contexto 32.768; no hay datos de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yetipure-qwen3.8-27b-ja-v1 | 79,7 M (adaptador LoRA) | 32.768 (usado en evaluacion) | SFT japones sobre Qwen3.8-27B | CC BY-SA 4.0 | Hugging Face (adaptador) |
| Base Qwen3.8-27B (unsloth GGUF) | 27 B (modelo completo) | no disponible | Modelo generalista | la del modelo base | Hugging Face |
| Adaptadores japoneses de la familia llm-jp | no disponible | no disponible | SFT japones | varía | Hugging Face |

La comparativa con alternativas directas no esta disponible en la informacion proporcionada: no se documentan otros adaptadores LoRA japoneses comparables ni resultados de benchmarks comunes con los que contrastar el examen privado del autor.

## Limitaciones y advertencias

- El examen de evaluacion es privado y no publicado; sus 127/130 no son comparables con benchmarks publicos y el tamano de muestra (26 preguntas) es reducido.
- El sondeo de japones consta de 12 prompts propios; el propio autor reconoce que el base ya estaba limpio en esa prueba, por lo que no se pudo medir una mejora en mezcla de idiomas, solo el mantenimiento de cero simplificados.
- Las respuestas a prompts abiertos se alargan ligeramente (finalizaciones por longitud 4 a 5 a temperatura 0 y 5 a 6 a temperatura 0.8).
- Un prompt de autopresentacion no llego a respuesta final dentro del limite en ninguna de las dos configuraciones, antes y despues del ajuste.
- Licencia CC BY-SA 4.0 en el adaptador: obliga a compartir bajo la misma licencia las obras derivadas; el modelo base mantiene sus propios terminos, que deben revisarse antes de uso comercial.
- El adaptador solo cubre japones; su comportamiento en castellano u otros idiomas no esta documentado y podria degradarse respecto al base.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; los datos de entrenamiento provienen de datasets de instruccion con sus propios sesgos.
- El repositorio no incluye los pesos del modelo base; es necesario descargarlos por separado y respetar su licencia.
- No hay datos publicados de tool calling, agentes ni rendimiento en produccion mas alla de la prueba en Kaggle T4 x2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkmyeti-lab/yetipure-qwen3.8-27b-ja-v1
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Base de entrenamiento bnb-4bit: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
- Dataset magpie-sft-v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset databricks-dolly-15k-ja: https://huggingface.co/datasets/databricks/databricks-dolly-15k-ja
- Dataset oasst1-21k-ja: https://huggingface.co/datasets/llm-jp/oasst1-21k-ja
- Dataset oasst2-33k-ja: https://huggingface.co/datasets/llm-jp/oasst2-33k-ja
- Dataset FineTome: https://huggingface.co/datasets/mlabonne/FineTome-100k
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio PEFT: https://github.com/huggingface/peft
