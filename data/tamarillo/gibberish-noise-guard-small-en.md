# Tamarillo/gibberish-noise-guard-small-en

## Resumen

Tamarillo/gibberish-noise-guard-small-en es un clasificador de texto en inglés de 68,4 millones de parámetros, desarrollado por Tamarillo y publicado con licencia Apache 2.0. Su función es detectar texto basura (gibberish), ruido de teclado, ensalada de palabras y sufijos adversariales de tipo GCG (Gradient Crafted Attacks, empleados para intentar saltarse las salvaguardas de un LLM). Está pensado como guardarraíl de entrada y salida en pipelines de agentes y aplicaciones conversacionales.

El modelo parte del encoder jhu-clsp/ettin-encoder-68m, una arquitectura ModernBERT de tamaño equivalente a DistilBERT, y amplía la ventana de contexto hasta 2.048 tokens, cuatro veces más que la referencia habitual. Se distribuye en formatos safetensors, ONNX (FP32, FP16 e INT8) y es compatible con transformers.js, además de integrarse como sustituto directo en protectai/llm-guard, LiteLLM u Open WebUI.

Su relevancia actual radica en la defensa en profundidad: clasifica una entrada en cuatro etiquetas (clean, mild gibberish, noise, word salad) y permite descartar prompts corruptos o ataques de sufijo antes de que lleguen al modelo principal, con un coste de cómputo mínimo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bi-direccional, Ettin) |
| Parametros totales | 68.409.348 (68,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16 e INT8 (ONNX); sin cuantizaciones GGUF publicadas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_fp16.onnx, model_quantized.onnx) |
| Tarea | Clasificacion de texto (4 etiquetas: clean, mild gibberish, noise, word salad) |
| Modelo base | jhu-clsp/ettin-encoder-68m |
| Tamano del repositorio | 0,9 GB |
| Fecha de creacion | 2026-11-25 |
| Ultima actualizacion | 2026-12-24 |
| Descargas / likes | 136 / 0 |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 68,4 millones de parámetros derivado de jhu-clsp/ettin-encoder-68m. ModernBERT sustituye la atención completa clásica por atención con ventanas locales combinada con capas de atención global, lo que le permite operar con secuencias de 2.048 tokens manteniendo un coste de atención lineal en la longitud. La cabeza de clasificación produce cuatro logits, uno por etiqueta (clean, mild gibberish, noise, word salad); el autor recomienda calcular el riesgo como 1 - P(clean) y aplicar un umbral de decisión de 0,50, no el 0,97 heredado de escáneres anteriores.

Los datos de entrenamiento proceden de una mezcla de conjuntos publicados: lmarena-ai/arena-human-preference-140k, MatanBT/gcg-evaluated-data (datos etiquetados para sufijos adversariales GCG), google-research-datasets/mbpp (código), qwedsacf/competition_math (matemáticas) y FiscalNote/billsum (resúmenes legales). El autor indica que este diseño reduce los falsos positivos en contenido de código, matemáticas y JSON del 72,0 % registrado por el detector de madhurjindal hasta el 0,0 %, mientras mantiene una AUC de 1,0000 en detección de sufijos GCG y una AUC OOD-3 pública de 0,881. No se detalla el número total de tokens de entrenamiento ni si se aplicó RLHF o DPO, algo poco habitual en un clasificador de este tipo.

## Capacidades

- Clasificación de texto en inglés en cuatro clases: clean, mild gibberish, noise y word salad.
- Detección de ruido de teclado y cadenas aleatorias de caracteres.
- Detección de sufijos adversariales GCG (ataques de jailbreak por ingeniería de gradientes).
- Puntuación de riesgo continua (1 - P(clean)) apta para umbrales ajustables por aplicación.
- Integración directa como escáner de entrada y salida en protectai/llm-guard.
- Ejecución en CPU con latencia declarada de 25,62 ms por secuencia de 64 tokens en FP32.
- Ejecución en navegador mediante transformers.js (modelos ONNX FP16 e INT8).
- Compatibilidad con text-embeddings-inference y endpoints compatibles del Hub.
- Contexto de 2.048 tokens que evita truncar prompts largos, JSON denso o código.

## Casos de uso

- Guardarraíl de entrada en aplicaciones con LLM: antes de reenviar un prompt al modelo principal, puntuar el riesgo y rechazar entradas con P(clean) baja, gracias a que el clasificador procesa hasta 2.048 tokens sin truncar.
- Protección frente a ataques GCG: filtrar mensajes de usuario que incluyan sufijos adversariales opacos añadidos para intentar anular las salvaguardas del modelo generativo; el autor reporta AUC de 1,0000 en este escenario.
- Monitorización de agentes (agent-observability): inspeccionar las salidas intermedias de un agente multi-paso para detectar degeneración del texto antes de que se propague a herramientas externas.
- Validación de formularios y comentarios en plataformas comunitarias: descartar spam o texto basura sin penalizar publicaciones legítimas, aprovechando la tasa de falsos positivos baja en contenido técnico.
- Limpieza de datasets para entrenamiento: aplicar un filtro de calidad rápido sobre corpus en inglés que elimina registros ruidosos antes de alimentar un pipeline de preentrenamiento o ajuste fino.
- Protección de endpoints de código: aceptar consultas que contengan código, JSON o expresiones matemáticas sin disparar falsos positivos, algo relevante porque el autor reporta 0,0 % de falsos positivos en este tipo de contenido.
- Filtrado previo en LiteLLM, Open WebUI o text-embeddings-inference: plug-in de bajo coste en CPU que añade unos 25 ms a la petición y evita procesar peticiones corruptas aguas arriba.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| AUC OOD-3 publica | 0,881 | — |
| AUC GCG (sufijos adversariales) | 1,0000 | — |
| Falsos positivos en código/matematicas/JSON | 0,0 % | 72,0 % (detector de madhurjindal) |
| Ejemplo: payload JSON/SQL | riesgo = 0,0082 (clean) | — |
| Ejemplo: ruido de teclado | riesgo = 0,9891 (noise) | — |

No se han publicado resultados completos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM/Memoria: 261,4 MB en ONNX FP32, 130,9 MB en FP16 y 187,8 MB en INT8.
- Caben con holgura en cualquier GPU de consumo (RTX 3060 en adelante), en una CPU moderna y en un navegador vía WASM.
- GPU recomendadas: no requiere GPU; para lotes grandes en producción es suficiente con una T4, L4 o RTX 4090.
- Latencia declarada: 25,62 ms por secuencia de 64 tokens en CPU (FP32, ONNX).
- Despliegue: onnxruntime, transformers (PyTorch), protectai/llm-guard, text-embeddings-inference, transformers.js y el paquete tamarillo-guardrails[onnx] en PyPI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Integracion |
|---|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-small-en | 68,4 M | 2.048 | ModernBERT (encoder) | Apache 2.0 | ONNX, transformers, transformers.js |
| jhu-clsp/ettin-encoder-68m | ~68 M | 512 | ModernBERT | Apache 2.0 | Modelo base, no clasificador |
| Detector analizado por madhurjindal | no disponible | no disponible | Clasificador | no disponible | Reportado como referencia; 72 % de FP en código/JSON |

No se han encontrado en la información disponible otros detectores de gibberish comparables publicados con sus cifras de rendimiento.

## Limitaciones y advertencias

- El modelo solo está entrenado y documentado para inglés; su comportamiento en castellano u otros idiomas no está verificado.
- Es un clasificador de cuatro clases, no un generador: no produce texto ni razona, únicamente puntúa.
- Riesgo de falsos negativos en textos basura plausibles (cadenas que imitan palabras reales) o en ataques adversariales distintos de GCG.
- El umbral recomendado por el autor es 0,50; usar el 0,97 de versiones previas de LLM-Guard haría que el filtro no actúe.
- Licencia Apache 2.0, por lo que no hay restricciones para uso comercial, pero la responsabilidad por la tasa de falsos positivos y negativos recae en el integrador.
- No se ha publicado documentación sobre sesgos lingüísticos ni curvas ROC/PR completas en la información disponible.
- El espacio de demo pública en navegador utiliza la versión compacta tiny-en, no esta variante de 68 M, por lo que el rendimiento de la demo no representa el de este checkpoint.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small-en
- Demo Space: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
