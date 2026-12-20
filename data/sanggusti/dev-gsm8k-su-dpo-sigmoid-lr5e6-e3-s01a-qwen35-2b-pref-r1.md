# sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint experimental de ajuste fino por preferencias (DPO con funcion sigmoide, learning rate 5e-6, epoca 3) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario sanggusti como parte de un estudio de "native preference tuning" sobre tareas de razonamiento matematico en el benchmark GSM8K, con enfasis en el idioma `su` (sunda) dentro de una linea de trabajo sobre lenguas indonesias de bajos recursos.

El modelo se distribuye como adaptador LoRA fusionado o checkpoint de transformers en formato safetensors, con licencia MIT. Su relevancia es acotada: se trata de un checkpoint de desarrollo (pilot/smoke run) cuyo interes principal es metodologico, ya que documenta una receta concreta de preferencia (DPO sigmoide) y proporciona evaluaciones comparadas en `su` y `en` sobre GSM8K.

No es un modelo de proposito general para produccion: es una pieza de investigacion reproducible dentro de una matriz de experimentos, con hiperparametros de entrenamiento incompletos y sin datos de entrenamiento registrados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen3_5_text`); adaptador LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (el recuento del hub figura como no verificado; no se infiere tamano a partir de el) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | `su` (sunda) declarado en la model card; evaluado tambien en `en` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0.05 sobre un conjunto amplio de modulos: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de proyeccion del bloque lineal/SSM (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). La presencia de estos ultimos indica que el backbone Qwen3.5 incorpora componentes de atencion lineal o hibridos ademas de la atencion clasica.

El metodo de ajuste es DPO con funcion de perdida sigmoide, learning rate 5e-6 y 3 epocas, segun el nombre del run. El estudio se enmarca en una matriz de experimentos (`s01a_language_medium`) sobre GSM8K con datos en `su`. La model card indica explicitamente que los datos de entrenamiento no estan registrados en el repositorio para este run y que los hiperparametros mas alla de la configuracion del adaptador tampoco se documentan. No se reporta numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF adicional.

## Capacidades

- Generacion de texto conversacional en el formato de la familia Qwen3.5.
- Razonamiento matematico de nivel escolar (GSM8K), con evaluacion especifica en `su` y `en`.
- Capacidad multilingue limitada: el idioma objetivo del ajuste es el sunda (`su`), con transferencia observada al ingles.
- Ajuste por preferencias orientado a alinear respuestas en tareas de aritmetica con solucion paso a paso.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigacion reproducible en ajuste por preferencias: el checkpoint sirve como punto de partida para replicar la receta DPO sigmoide con LoRA r=16 sobre Qwen3.5-2B y comparar curvas de aprendizaje en GSM8K.
- Evaluacion de transferencia multilingue: permite medir cuanto de la mejora en razonamiento matematico en sunda (`su`) transfiere al ingles (`en`) usando el mismo scorer `numeric_match_locale`.
- Linea base para estudios de lenguas de bajos recursos: util para comparar tecnicas de preferencia (DPO, ORPO, KTO) sobre un backbone de 2B en un idioma con pocos datos.
- Prototipado de tutoria matematica en sunda: el modelo puede generar explicaciones paso a paso de problemas aritmeticos escolares, aunque la precision observada (0.3093 en `su`) limita su uso a demos controladas.
- Banco de pruebas de pipelines de evaluacion: el checkpoint y sus exports de evaluacion (`logs/<series>/<benchmark>/<lang>/<condition>/`) sirven para validar scorers numericos con intervalos de Wilson.
- Analisis de alineacion en modelos pequenos: util para estudiar el efecto de DPO sobre modelos de 2B y detectar regresiones en tareas fuera de dominio.

## Benchmarks y rendimiento

Evaluaciones reportadas en la model card con scorer `numeric_match_locale` e intervalos de confianza de Wilson al 95 %:

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| su | dev eval (fuera de la matriz) | 0.3093 [0.285, 0.335] | 1319 | no disponible | no disponible |
| en | dev eval (fuera de la matriz) | 0.8089 [0.787, 0.829] | 1319 | no disponible | no disponible |

No se proporcionan resultados de MMLU, HumanEval ni otros benchmarks. Tampoco hay referencia del modelo base en la matriz de evaluacion, por lo que no es posible cuantificar la ganancia atribuible al ajuste DPO.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 3.9 GB en safetensors, lo que da una cota superior del espacio en disco de los pesos; la VRAM real depende del formato de carga y del backbone Qwen3.5-2B.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del backbone (2B) y el peso del repositorio, es razonable esperar que quepa en GPUs de consumo con 8-12 GB en cuantizacion de 8 o 4 bits, pero esto no esta confirmado por el autor.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: transformers (libreria declarada). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados del hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DPO sigmoide sobre Qwen3.5-2B) | no disponible (base 2B) | no disponible | 0.3093 (su) / 0.8089 (en) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas de 2B ajustadas a matematicas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada, mas alla de la referencia al base `Qwen/Qwen3.5-2B`, cuyos resultados no se incluyen.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): no esta pensado para produccion.
- Datos de entrenamiento no registrados en el repositorio; los hiperparametros mas alla del adaptador LoRA no estan documentados.
- Precision baja en el idioma objetivo: 0.3093 en `su` frente a 0.8089 en `en`, lo que indica una brecha multilingue sustancial.
- Sin referencia del modelo base en la matriz de evaluacion, por lo que no se puede verificar que el ajuste DPO mejore al base.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un dataset de matematicas escolar, es probable que degrade capacidades fuera de dominio.
- Riesgo de alucinacion en razonamiento aritmetico no evaluado formalmente; el scorer `numeric_match_locale` solo mide coincidencia numerica, no calidad del razonamiento.
- Licencia MIT permite uso comercial, pero el estado experimental del checkpoint desaconseja su despliegue sin validacion adicional.
- No se documentan restricciones de contexto ni longitud maxima de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion en sunda: https://huggingface.co/datasets/sanggusti/gsm8k-su (revision `f1708e79`)
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
