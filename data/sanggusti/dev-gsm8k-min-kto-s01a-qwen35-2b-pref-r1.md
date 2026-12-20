# sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1

## Resumen

`dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación publicado por el usuario sanggusti en Hugging Face. Consiste en un adaptador LoRA entrenado con KTO (Kahneman-Tversky Optimization), una técnica de ajuste por preferencias, sobre el modelo base Qwen/Qwen3.5-2B. El objetivo declarado del estudio es el ajuste por preferencias en un idioma de bajos recursos: el minangkabau (`min`), una lengua de Indonesia.

El modelo está orientado a tareas de razonamiento aritmético evaluadas con GSM8K, tanto en minangkabau como en inglés. Según la model card, se trata de un checkpoint de desarrollo (pilot/smoke run), no de un modelo de producción. Su relevancia es metodológica: documenta un experimento reproducible de preference tuning sobre una arquitectura Qwen3.5 de 2B con un adaptador LoRA de rango 16.

La información disponible es limitada: la model card no registra los datos de entrenamiento, los hiperparámetros completos ni resultados de benchmarks comparativos frente al modelo base. El repositorio ocupa 3,9 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tipo `qwen3_5_text`, transformer de texto) |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; adaptador LoRA con r=16) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Minangkabau (`min`) y ingles (segun evaluacion); lista oficial de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste por preferencias del base Qwen/Qwen3.5-2B mediante un adaptador LoRA. La configuracion del adaptador registrada en la model card incluye `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05`, con modulos objetivo que cubren proyecciones de atencion y MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, y proyecciones especificas de la arquitectura Qwen3.5 como `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`.

El metodo de entrenamiento es KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias que no requiere pares de respuestas emparejadas. El estudio se identifica como `s01a_language_medium`, con idioma de entrenamiento `min` (minangkabau). La model card indica explicitamente que los datos de entrenamiento no estan registrados en el repositorio para esta ejecucion, y que los hiperparametros mas alla de la configuracion del adaptador tampoco se recogen. No se dispone de informacion sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO adicional.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento aritmetico evaluado con GSM8K (problemas de matematicas de nivel escolar).
- Capacidad multilingue limitada a minangkabau e ingles segun la evaluacion disponible.
- Ajuste por preferencias (KTO) orientado a alinear respuestas en un idioma de bajos recursos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre preference tuning en idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar como KTO afecta al rendimiento en minangkabau frente a ingles, usando GSM8K como banco de pruebas controlado.
- Evaluacion comparativa de adaptadores LoRA: al ser un adaptador de rango 16 sobre Qwen/Qwen3.5-2B, permite medir el impacto de distintos metodos de ajuste sobre el mismo base sin reentrenar el modelo completo.
- Experimentos de razonamiento aritmetico multilingue: util para analizar la brecha de rendimiento entre ingles (0,7945 de precision) y minangkabau (0,2798) en tareas GSM8K.
- Prototipado de asistentes conversacionales en minangkabau: aunque es un checkpoint de desarrollo, puede emplearse en pruebas de concepto de generacion de texto en ese idioma.
- Base para estudios de transferencia entre idiomas: permite investigar cuanto conocimiento aritmetico en ingles se transfiere al minangkabau tras el ajuste por preferencias.
- Referencia metodologica en publicaciones: el checkpoint documenta la configuracion de LoRA y el metodo KTO, util como linea base en articulos sobre alineacion de modelos pequenos.

## Benchmarks y rendimiento

La model card reporta evaluaciones con el scorer `numeric_match_locale` (metrica principal) e intervalos de confianza de Wilson al 95%. No hay referencia del modelo base disponible (las evaluaciones de desarrollo quedan fuera de la matriz).

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2798 [0,256; 0,305] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7945 [0,772; 0,815] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3,9 GB, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la libreria `transformers` y esta marcado como `endpoints_compatible`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): no esta pensado para uso en produccion.
- Datos de entrenamiento no registrados en el repositorio: no es posible auditar la composicion del dataset ni reproducir el entrenamiento completo.
- Hiperparametros incompletos: solo se documenta la configuracion del adaptador LoRA; el resto no aparece en el repositorio.
- Brecha de rendimiento entre idiomas: 0,2798 en minangkabau frente a 0,7945 en ingles, lo que indica una capacidad muy limitada en el idioma de bajos recursos.
- Sin referencia del modelo base: no se puede medir el delta de mejora o degradacion respecto a Qwen/Qwen3.5-2B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero al ser un checkpoint de investigacion conviene verificar el cumplimiento de la licencia del modelo base Qwen/Qwen3.5-2B.
- Contexto maximo y cuantizaciones: no disponibles, lo que limita la planificacion de despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
