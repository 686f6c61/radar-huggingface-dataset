# xbill9/gemma-4-E2B-it-qat-decision-lora

## Resumen

`xbill9/gemma-4-E2B-it-qat-decision-lora` es un adaptador LoRA (formato PEFT) entrenado sobre el modelo base `google/gemma-4-E2B-it-qat-q4_0-unquantized` de Google. Su proposito no es generar texto libre, sino convertir a Gemma 4 E2B en un clasificador de decisiones tipificadas: preguntas de si/no, de elegir una opcion entre varias (hasta 26) o de puntuar en una escala, devolviendo una distribucion de probabilidad sobre las opciones a partir de un unico token de respuesta.

El adaptador se entreno con QLoRA sobre una unica GPU consumer (RTX 3050 OEM de 8 GB, 2,7 horas) usando 10.000 filas (3,97 millones de tokens) del dataset `jgeuter/DecisionBank`. Su aportacion principal es la calibracion: el error de calibracion (ECE) baja de 0,229 a 0,090 en la suite publica Nimble (3.880 registros) y la precision sube de 64,9% a 67,4%. Es relevante porque demuestra que un ajuste fino muy barato puede convertir un modelo pequeno cuantizado en Q4_0 en un componente fiable de enrutamiento y toma de decisiones con probabilidades utilizables, desplegable en llama.cpp con `--lora`.

El repositorio pesa 0,1 GB e incluye el adaptador en safetensors (PEFT) y una version GGUF en f16 para llama.cpp. La licencia declarada es Apache-2.0, aunque el modelo base remite a la licencia de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 4 E2B) |
| Parametros totales | No disponible para el adaptador; 24.158.208 parametros entrenables (LoRA r=16, alpha=32) |
| Parametros activos | No disponible |
| Longitud de contexto | Entrenado con entradas de hasta 1.536 tokens; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | Base en Q4_0 (GGUF exacto del QAT); LoRA en f16 (GGUF) y safetensors; entrenamiento en 4-bit NF4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google para el modelo base) |
| Formato de pesos | `adapter_model.safetensors` (PEFT), `gemma-4-E2B-it-decision-lora-qat-f16.gguf` (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32, sin dropout, sobre las proyecciones q/k/v/o/gate/up/down de todas las capas del decoder de Gemma 4 E2B. El modelo base se cargo cuantizado en 4-bit NF4 para el entrenamiento (QLoRA). La perdida es entropia cruzada entre las probabilidades de las letras de las opciones y la distribucion objetivo de cada fila; las opciones de pick-one y si/no se barajaron. Se optimizo con AdamW, learning rate 2e-4, 5% de warm-up seguido de coseno, batch de 16 filas, 1 epoca (625 pasos) y semilla 0.

Los datos provienen de `jgeuter/DecisionBank` (commit `fbeee677`): 10.000 filas (4.500 pick-one, 3.000 si/no, 2.500 de escala; 3,97 millones de tokens). Se filtraron solo fuentes con licencia abierta, se eliminaron todas las fuentes de las que bebe la suite Nimble y cualquier fila que compartiera una secuencia de 13 palabras con una entrada de test. Las licencias de las filas de entrenamiento se reparten entre Apache-2.0 (3.766), CC BY-SA 4.0 (3.126), CC BY 4.0 (1.631), MIT (941), CC BY-SA 3.0 (195), CDLA-Sharing-1.0 (179) y CC BY 3.0 (162). El prompt lista las opciones con letras y la respuesta es la probabilidad de cada letra como siguiente token.

## Capacidades

- Clasificacion de decisiones tipificadas: preguntas de si/no, eleccion unica entre hasta 26 opciones y puntuacion en escala.
- Salida calibrada: devuelve probabilidades por opcion (ECE de 0,090 en Nimble y 0,118 en OpenDecisions, sin ajuste de temperatura).
- Enrutamiento y etiquetado con una sola pasada de inferencia (un token de respuesta por pregunta).
- Funciona sobre el GGUF Q4_0 exacto del QAT en llama.cpp mediante `--lora`, y tambien como adaptador PEFT con Transformers.
- Control de fuerza del adaptador por peticion (`"lora": [{"id": 0, "scale": 1.0}]`; escala 0 equivale al modelo base).
- No se ha medido el comportamiento en chat, generacion libre ni uso de herramientas con este adaptador.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo de la model card clasifica un ticket entre equipos (facturacion, tecnico, cuenta) con probabilidades; en un portatil con Intel Iris Xe el adaptador proceso 48 tickets (144 preguntas) en 2,19 s de mediana por ticket.
- Triage de incidencias en CI/CD: etiquetar automaticamente errores o logs como bug, regresion o configuracion antes de abrir un issue, usando la probabilidad como umbral de confianza.
- Moderacion y clasificacion de contenido: preguntas si/no sobre texto (por ejemplo, categorias de seguridad de Aegis2) con probabilidades calibradas para decidir si se escala a revision humana.
- Evaluacion de consistencia y relevancia en pipelines de datos: los subsets de Summeval (consistencia y relevancia) son el tipo de pregunta para el que se entreno; util para filtrar pares texto-resumen.
- Encuestas y formularios estructurados: convertir respuestas abiertas en una opcion de una lista cerrada o una puntuacion en escala, con distribucion de probabilidad para detectar casos ambiguos.
- Clasificacion de documentos legales o administrativos: elegir entre un conjunto acotado de categorias (hasta 26) con coste de inferencia minimo en GPU consumer o incluso en iGPU.
- Enrutamiento de consultas en asistentes: decidir si una consulta va a un agente humano, a una herramienta o a un modelo mayor, usando la probabilidad de la opcion como senal de confianza.

## Benchmarks y rendimiento

Resultados publicados en la model card (E2B Q4_0 solo frente a E2B + adaptador, mismo prompt de letras, llama-server en RTX 3050 OEM 8 GB; "fitted" divide las puntuaciones por una temperatura por tipo de pregunta ajustada en 896 filas de fuentes excluidas del entrenamiento):

| Test | Metrica | E2B | + adaptador |
|---|---|---:|---:|
| Nimble suite, 3.880 registros | aciertos | 2.519 (64,9%) | 2.616 (67,4%) |
| | ECE bruto / ajustado | 0,229 / 0,073 | 0,090 / 0,035 |
| OpenDecisions, 2.352 items | aciertos | 1.441 (61,3%) | 1.544 (65,6%) |
| | ECE bruto / ajustado | 0,249 / 0,101 | 0,118 / 0,070 |
| 48 tickets de soporte, 144 preguntas | aciertos | 123 | 126 |
| | ECE bruto / ajustado | 0,101 / 0,073 | 0,071 / 0,061 |

Pruebas exactas pareadas (McNemar, dos colas) del adaptador frente a E2B solo: Nimble 439 aciertos solo del adaptador frente a 342 solo de E2B (p = 0,0006); OpenDecisions 275 frente a 172 (p = 1,3e-06); tickets 10 frente a 7 (p = 0,63).

Temperaturas ajustadas: choice 1,326; si/no 1,288; score 1,25. En la iGPU Intel Iris Xe (Core i5-1340P, Vulkan), 48 tickets a 2,19 s de mediana por ticket con adaptador frente a 1,32 s sin el; las respuestas con probabilidad igual o superior a 0,7 fueron correctas en 110 de 116 con adaptador frente a 123 de 141 sin el.

## Requisitos de hardware

- El adaptador pesa 0,1 GB (repo completo); el modelo base es Gemma 4 E2B cuantizado en Q4_0, que cabe holgadamente en 8 GB de VRAM.
- Entrenado en una RTX 3050 OEM de 8 GB en 2,7 horas; inferencia medida en la misma GPU y en una iGPU Intel Iris Xe con Vulkan.
- Cabe en GPU consumer de gama baja (RTX 3050, iGPU con Vulkan); no se han publicado medidas en A100, H100 ni RTX 4090.
- Despliegue: llama.cpp (`llama-server -m gemma-4-E2B-it-q4_0-exact.gguf -ngl 99 -c 16384 --lora gemma-4-E2B-it-decision-lora-qat-f16.gguf`) y PEFT con Transformers (`Gemma4ForConditionalGeneration` + `PeftModel`).
- Latencia: 2,19 s de mediana por ticket (3 preguntas) en iGPU Iris Xe; sin cifras de throughput publicadas para GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Nimble | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E2B Q4_0 + este adaptador | Adaptador de 24,2 M sobre base E2B | 1.536 tokens de entrenamiento | 67,4%, ECE 0,090 | Apache-2.0 (base con licencia Gemma 4) | Hugging Face (0 descargas) |
| Gemma 4 E2B-it Q4_0 sin adaptador | Base E2B | No disponible | 64,9%, ECE 0,229 | Licencia Gemma 4 | Hugging Face (Google) |
| TypeSafe Jev (referencia citada en la card) | No disponible | No disponible | 77,3% (publicado) | No disponible | No disponible |

## Limitaciones y advertencias

- La mejora en la suite Nimble procede en gran medida de un unico subset: `summeval-consistency` pasa de 10 a 81 aciertos de 144. Sin ese subset la suite queda igualada (2.509 frente a 2.535 de 3.736, p = 0,34).
- Algunos subsets empeoran: `summeval-relevance` baja de 107 a 64 de 240 y `aegis2` de 206 a 195 de 250.
- El prompt importa tanto como el adaptador: con otro prompt de letras, E2B en bf16 sin adaptador alcanza 68,3% en la misma suite (vLLM en TPU). Hay que comparar sobre datos etiquetados propios.
- Usar el prompt de entrenamiento (`code/dprompt.py`); no se han medido otros prompts, chat ni uso de herramientas.
- Limites operativos: hasta 26 opciones y entradas de como maximo 1.536 tokens en entrenamiento.
- Los datos de entrenamiento incluyen preguntas medicas, de discurso de odio y biografias; no se evaluo el modelo para tomar decisiones sobre personas.
- Las puntuaciones publicadas provienen del GGUF en llama.cpp; el archivo PEFT no fue evaluado.
- El modelo base esta sujeto a la licencia de Gemma 4 de Google, ademas de la Apache-2.0 declarada en el adaptador; revisar terminos para uso comercial.
- Riesgo de alucinacion en el sentido de que las probabilidades pueden estar mal calibradas fuera de la distribucion de DecisionBank; no se han publicado evaluaciones en otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xbill9/gemma-4-E2B-it-qat-decision-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- GGUF exacto del QAT: https://huggingface.co/xbill9/gemma-4-E2B-it-qat-q4_0-exact-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/jgeuter/DecisionBank
- Repositorio con codigo, logs y benchmarks: https://github.com/xbill9/gemma4-dev/tree/main/local-llamacpp-3050oem-2b-q4_0/benchmarks/runs/2026-12-18-decision-lora-e2b-3050oem
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
