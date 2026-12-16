# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-id-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino obtenido mediante SFT con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de preference tuning nativo centrado en indonesio (`id`). Se trata de un artefacto de investigacion: el modelo base es un transformer decoder-only de 3B parametros de Meta y el ajuste se ha realizado sobre el conjunto `sanggusti/gsm8k-id-rft` (807 filas), una version en indonesio del benchmark GSM8K orientada a razonamiento aritmetico.

Su relevancia es acotada y experimental: sirve para medir como responde el modelo base a tecnicas de RFT-SFT (rejection fine-tuning con LoRA) en un idioma de bajos recursos, con una evaluacion declarada de 0,6657 de exactitud en el split de 1319 ejemplos. No es un modelo de proposito general ni una release de produccion; es un punto de datos dentro de una serie de experimentos reproducible (config `s01c_language_medium`, semilla 66).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3B (heredados del modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base, no declarada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | indonesio (`id`) segun la model card; el base soporta multilingue, no detallado |
| Licencia | MIT (segun frontmatter de la model card; el campo de licencia de HF figura como no disponible) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`. La arquitectura subyacente es un transformer decoder-only con atencion causal, propio de la familia Llama 3.2, sin modificaciones estructurales documentadas. El ajuste se aplica en todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) con rango LoRA 16, alpha 32 y dropout 0,05.

El entrenamiento usa SFT con LoRA sobre 807 filas de `sanggusti/gsm8k-id-rft` (revision `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 3 epocas, batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0 y `train_on_inputs=True`. No se documenta RLHF ni DPO en este checkpoint; el prefijo RFT sugiere rejection fine-tuning, pero el procedimiento de generacion de candidatos no se detalla. La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y max tokens 2048, lo que indica un pipeline orientado a respuestas numericas exactas.

## Capacidades

- Generacion de texto en indonesio, con foco en problemas aritmeticos de estilo GSM8K.
- Razonamiento matematico de varios pasos (el dataset de entrenamiento es GSM8K traducido).
- Capacidad multilingue heredada del base Llama 3.2 3B Instruct, aunque el ajuste se centra en `id`.
- Soporte de instrucciones conversacionales (el base es Instruct y el SFT preserva el formato de chat).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Evaluacion de tecnicas RFT-SFT en indonesio: usar el checkpoint como referencia reproducible para comparar el efecto de LoRA sobre el modelo base en tareas aritmeticas, fijando semilla 66 y el split de 1319 ejemplos.
- Investigacion sobre idiomas de bajos recursos: medir la degradacion o mejora de un modelo multilingue al ajustarlo con datos traducidos de GSM8K, con exactitud reportada de 0,6657.
- Generacion de soluciones paso a paso a problemas de matematicas escolares en indonesio, en un entorno de laboratorio con temperatura 0 para respuestas deterministas.
- Banco de pruebas para pipelines de evaluacion numerica: el scorer `numeric_match_locale` y la configuracion de decodificacion permiten validar herramientas de scoring en un caso real.
- Estudio de ablaciones de hiperparametros LoRA: el checkpoint documenta rango, alpha, dropout y modulos objetivo, util como punto de comparacion en barridos de hiperparametros.
- Prototipado docente o de tesis: ejemplo completo de lineage (config de serie, revisiones de dataset, ledger de experimentos) para ensenar reproducibilidad en ajuste fino.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6657 [0,640, 0,691] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |

La model card reporta intervalos de Wilson al 95% y deja los valores de base y delta sin publicar (`?`). No hay resultados de MMLU, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo ocupa 6,5 GB en safetensors y el modelo base es de 3B parametros, por lo que en fp16 rondaria los 6-7 GB de pesos mas overhead de contexto.
- GPU recomendadas: no documentadas. Por tamano del base, cabria en GPUs consumer de 8-12 GB en cuantizacion de 8 o 4 bits, y en A100/H100 sin problema; esto es una estimacion por tamano del base, no un dato del repo.
- Cabe en GPU consumer: previsiblemente si en RTX 3060 12 GB, RTX 4070 y superiores, sujeto a cuantizacion; no confirmado en la informacion proporcionada.
- Opciones de despliegue: `transformers` (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI; al ser safetensors con arquitectura Llama, serian compatibles en principio, pero no esta verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B + LoRA RFT-SFT) | 3B | no disponible | 0,6657 en `gsm8k-id` (n=1319) | MIT segun model card | Hugging Face, 108 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | no disponible en la informacion | no reportado en la informacion | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3B para matematicas en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Evaluacion incompleta: los valores de base y delta en la tabla de evaluacion figuran como `?`, por lo que no se puede cuantificar la mejora frente al base.
- Sesgos conocidos: no documentados; al entrenarse sobre GSM8K traducido, puede heredar sesgos del dataset y del proceso de traduccion.
- Riesgo de alulcinacion: no evaluado en la informacion disponible; el ajuste sobre 807 filas es pequeno y puede sobreajustar al formato de respuesta numerica.
- Limitaciones de idioma: el ajuste se centra en indonesio y no se reporta cobertura de otros idiomas tras el SFT.
- Licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible y el modelo base tiene su propia licencia (Llama 3.2 Community License) cuyos terminos pueden condicionar el uso comercial del derivado.
- Caveat de produccion: sin datos de contexto, cuantizacion, latencia ni despliegue, no se recomienda su uso en produccion sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
