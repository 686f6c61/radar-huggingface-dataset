# sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1

## Resumen
`sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1` es un checkpoint experimental de ajuste fino (LoRA) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` dentro de un estudio de "native-preference-tuning" (configuracion `s01a_language_medium`). El modelo se ha entrenado con el metodo RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning, aplicado mediante adaptadores LoRA) sobre datos de GSM8K en idioma min (minangkabau), una lengua regional de Indonesia, lo que lo convierte en una pieza orientada a investigacion en razonamiento matematico de bajos recursos.

El modelo resuelve la tarea concreta de responder problemas aritmeticos de estilo GSM8K en minangkabau, evaluados con un scorer de coincidencia numerica sensible a la configuracion regional (`numeric_match_locale`). Su relevancia actual es limitada pero clara para la comunidad de investigacion: es un checkpoint de desarrollo (pilot/smoke run) que documenta resultados con intervalos de confianza Wilson 95% sobre 1319 ejemplos en min y en ingles, y forma parte de una serie comparativa de metodos (SFT, DPO, KTO, RFT-SFT) sobre el mismo modelo base.

El modelo base subyacente, Qwen3.5-2B, es un transformer de aproximadamente 2B parametros; sin embargo, la model card no detalla la arquitectura, la ventana de contexto ni los datos de entrenamiento especificos de esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B (transformer; arquitectura detallada no disponible en el repo) |
| Parametros totales | ~2B en el modelo base; adaptador LoRA con r=16 y alpha=32 (total exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | min (minangkabau) declarado; evaluaciones en min y en |
| Licencia | MIT |
| Formato de pesos | Safetensors (transformers); tamano del repo 3.9 GB |

## Arquitectura y entrenamiento
El modelo es un ajuste fino con LoRA sobre `Qwen/Qwen3.5-2B`. Segun la configuracion del adaptador registrada en la model card, se aplican adaptadores de rango 16 y alpha 32 con dropout 0.05 sobre practicamente todos los modulos lineales del transformer: proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones MLP (`up_proj`, `down_proj`, `gate_proj`) y proyecciones del bloque de atencion lineal o de estado (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`).

El metodo de entrenamiento es RFT-SFT (Rejection Fine-Tuning combinado con SFT): se generan candidatos con el modelo base, se filtran por recompensa o coincidencia numerica correcta y se ajusta el modelo sobre esos datos filtrados. La model card indica explicitamente que los datos de entrenamiento no estan registrados en el repositorio para esta ejecucion y que no se documentan hiperparametros adicionales mas alla de la configuracion del adaptador. La evaluacion se realiza sobre `sanggusti/gsm8k-min@d468efb6` y `sanggusti/gsm8k-en@7b1298ef` con 1319 ejemplos por idioma y un scorer de coincidencia exacta numerica, con intervalos de confianza Wilson 95%. No hay referencia de modelo base en la matriz de evaluacion (marcados como "?" y delta "?").

## Capacidades
- Generacion de texto y razonamiento aritmetico de multiples pasos al estilo GSM8K.
- Resolucion de problemas matematicos escolares en minangkabau (`min`), idioma objetivo del ajuste.
- Respuesta a problemas en ingles: la evaluacion sobre el conjunto en ingles obtiene 0.7635 de precision, lo que indica transferencia parcial del ajuste.
- Formato conversacional (etiqueta `conversational` en los tags).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking.
- No se documentan capacidades multilingues adicionales fuera de min e ingles.

## Casos de uso
- Investigacion comparativa de metodos de ajuste: sirve como punto de comparacion dentro de la serie `s01a_language_medium` frente a las variantes DPO, KTO y SFT del mismo base Qwen3.5-2B para evaluar el efecto de RFT frente a preference tuning.
- Benchmark de razonamiento aritmetico en lenguas minoritarias: permite medir la precision de un modelo de 2B en minangkabau (0.3616) frente a ingles (0.7635) y analizar la brecha de idioma.
- Experimentos de LoRA en modelos pequenos: la configuracion registrada (r=16, alpha=32, target modules completos) sirve como receta reproducible para ajustar Qwen3.5-2B con recursos modestos.
- Base para ajustes adicionales: al ser un modelo de 2B en safetensors y licencia MIT, es adecuado como punto de partida para nuevos ciclos de fine-tuning en otras lenguas regionales de Indonesia.
- Evaluacion de estabilidad con intervalos de confianza: sus resultados con Wilson 95% y n=1319 son utiles como referencia metodologica para disenar evaluaciones de modelos pequenos en datos reducidos.
- Prototipado en entornos academicos con una unica GPU consumer, al tratarse de un modelo de aproximadamente 2B parametros y pesos en safetensors de 3.9 GB en el repo.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0.3616 [0.336, 0.388] | 1319 | ? | ? |
| en | dev eval (fuera de la matriz) | 0.7635 [0.740, 0.786] | 1319 | ? | ? |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. Los datos mostrados corresponden al scorer `numeric_match_locale` y a conjuntos de evaluacion `sanggusti/gsm8k-min@d468efb6` y `sanggusti/gsm8k-en@7b1298ef`.

## Requisitos de hardware
- VRAM estimada: el repo pesa 3.9 GB en safetensors; para un modelo de ~2B en bfloat16 se estiman aproximadamente 4-5 GB de VRAM para pesos, mas overhead de activaciones y context (cifra exacta no disponible).
- GPU recomendadas: no disponible en la informacion; por tamano, encajaria en una RTX 3090, RTX 4090, A10G o A100 40GB, aunque no hay confirmacion del autor.
- GPU consumer: un modelo de ~2B en bf16 o fp16 cabe previsiblemente en GPUs consumer con 8-12 GB de VRAM; no disponible confirmacion.
- Opciones de despliegue: transformers (libreria declarada); no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con inference endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1` | ~2B (base Qwen3.5-2B) | No disponible | 0.7635 (n=1319) | MIT | Hugging Face |
| `sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1` | 2B | No disponible | No disponible | No disponible | Hugging Face (encontrado en busqueda) |
| `sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` | 2B | No disponible | No disponible | No disponible | Hugging Face (encontrado en busqueda) |
| `sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1` | 2B | No disponible | No disponible | No disponible | Hugging Face (encontrado en busqueda) |

Los modelos comparables identificados pertenecen a la misma serie del autor y comparten el base Qwen3.5-2B, pero no se dispone de sus resultados numericos en la informacion proporcionada. No se dispone de datos para comparar con alternativas de otros autores.

## Limitaciones y advertencias
- Es un checkpoint de desarrollo (pilot/smoke run), segun la propia model card; no debe tratarse como modelo final de produccion.
- Precision baja en el idioma objetivo: 0.3616 en min frente a 0.7635 en ingles, lo que evidencia una fuerte brecha de transferencia entre idiomas.
- Los datos de entrenamiento no estan registrados en el repo; no es posible auditar composicion, sesgos ni procedencia de los datos.
- No hay referencia del modelo base en la evaluacion (Base = "?" y Delta = "?"), por lo que no se conoce la mejora real atribuible al ajuste.
- Hiperparametros de entrenamiento incompletos: solo se documenta la configuracion del adaptador LoRA.
- Riesgo de alucinacion en razonamiento aritmetico no documentado; con precision de ~0.36 en min es esperable un porcentaje alto de respuestas incorrectas.
- Licencia MIT, permisiva para uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse antes de uso comercial.
- No se documentan capacidades de contexto largo, tool calling ni multilingues adicionales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluacion min: `sanggusti/gsm8k-min@d468efb6` (referenciado en la model card)
- Conjunto de evaluacion en: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card)
- Modelos relacionados encontrados en la busqueda web: https://huggingface.co/models?other=indonesian-languages
- Modelos de generacion de texto relacionados: https://huggingface.co/models?pipeline_tag=text-generation
