# vaibhav-4-ai/codemix-nlu

## Resumen

codemix-nlu es un modelo de comprensión del lenguaje natural (NLU) para clasificación conjunta de intención y extracción de slots (slot filling), diseñado específicamente para medir y mitigar el coste de precisión que introduce el code-mixing romanizado hindi-inglés (hinglish). Lo desarrolla el autor independiente vaibhav-4-ai y se construye sobre el backbone `l3cube-pune/hing-mbert`, un encoder BERT multilingüe adaptado al hindi romanizado.

El modelo resuelve un problema concreto y bien documentado: los sistemas NLU entrenados solo con hindi en escritura devanagari pierden aproximadamente 34 puntos de precisión en intención cuando reciben la misma petición en hinglish romanizado. La receta "fixed" del autor, que incorpora datos romanizados y palabras en inglés durante el entrenamiento, recupera esa caída hasta dejarla en unos 0,4 puntos respecto al devanagari.

La relevancia práctica está en el despliegue: se sirve como un único fichero ONNX cuantizado a int8 de 178 MB, ejecutable con onnxruntime sin PyTorch, lo que lo hace viable en CPU y en entornos de baja latencia. El repositorio incluye además 18 ejecuciones de entrenamiento con métricas, curvas, predicciones y estudios de calibración y transferencia, lo que lo convierte en un artefacto reproducible más que en un modelo aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo BERT (backbone hing-mbert) con cabeza de intención sobre `[CLS]` y cabeza BIO de slots por palabra |
| Parametros totales | no disponible (el checkpoint servido pesa 178 MB en int8 ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone hing-mbert; no se especifica) |
| Tipos de cuantizacion | int8 (ONNX); pesos PyTorch completos en `runs_v2/fixed_hing-mbert_seed*/model.pt` |
| Idiomas soportados | hindi (devanagari) e inglés; evaluación específica en hinglish romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX int8 (`model.int8.onnx`), `labels.json`, `tokenizer/`; pesos completos en PyTorch (`.pt`, no es un checkpoint de `transformers`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer con dos cabezas: una de clasificación de intención aplicada al token `[CLS]` y otra de etiquetado de secuencia con esquema BIO aplicada a cada palabra. El backbone es `l3cube-pune/hing-mbert`, un BERT multilingüe adaptado al hindi romanizado. El tokenizador se usa con `is_pretokenized=True`, es decir, se tokeniza a nivel de palabra ya segmentada, lo que encaja con la cabeza de slots.

El entrenamiento se organiza en torno a cinco recetas sobre hing-mbert más una receta fija sobre MuRIL, con tres semillas cada una (18 ejecuciones en total). Los datos provienen de MASSIVE (AmazonScience/massive) y de un conjunto emparejado hinglish-devanagari (vaibhav-4-ai/hinglish-massive-paired). La innovación principal no es arquitectónica sino metodológica: comparar sistemáticamente un modelo entrenado solo con devanagari frente a uno entrenado con datos romanizados e inglés, sobre las mismas peticiones emparejadas, y publicar curvas, calibración y predicciones con probabilidades. Se incluye además un estudio de Optuna con 12 trials para fijar hiperparámetros.

## Capacidades

- Clasificación de intención sobre un conjunto cerrado de 60 intenciones de MASSIVE.
- Extracción de slots con etiquetado BIO por palabra (55 tipos de slot en el conjunto de entrenamiento).
- Predicción conjunta intención + slots en una sola pasada del encoder.
- Manejo de texto code-mixed hindi-inglés en escritura romanizada (hinglish) además de devanagari e inglés.
- Salida de logits de intención y de slots, con probabilidades de intención por predicción en las ejecuciones publicadas.
- Inferencia sin PyTorch mediante onnxruntime (entradas `input_ids` y `attention_mask`; salidas `intent_logits` y `slot_logits`).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz y chatbots para usuarios indios que escriben en hinglish: el modelo clasifica la intención y extrae entidades (fechas, nombres, lugares) en la misma petición romanizada, evitando la caída de ~34 puntos que sufre un modelo solo devanagari.
- Enrutado de peticiones en centros de soporte: con 60 intenciones cerradas y una ventana de contexto suficiente para una frase de usuario, sirve para dirigir tickets al departamento correcto en CPU.
- Preprocesado de pipelines RAG o de agentes: usar la intención y los slots como señales estructuradas antes de invocar un LLM mayor, reduciendo coste y latencia en la capa de comprensión.
- Despliegue en dispositivos y edge: el fichero int8 ONNX de 178 MB se ejecuta con onnxruntime en CPU, sin dependencia de PyTorch ni de GPU.
- Evaluación comparativa de modelos NLU en code-mixing: el paquete `codemix-nlu` permite ejecutar `benchmark-inputs` y `benchmark` sobre el conjunto emparejado para medir otros modelos con la misma metodología.
- Investigación sobre robustez lingüística: las 18 ejecuciones con métricas, curvas de calibración y transferencia entre backbones sirven como base reproducible para estudiar el efecto del code-mixing en NLU.
- Filtrado y normalización de consultas en buscadores internos: la combinación de intención y slots permite reescribir la consulta del usuario antes de pasarla al motor de búsqueda.

## Benchmarks y rendimiento

Resultados publicados en la model card (3 semillas agrupadas, 557 peticiones de test emparejadas, rangos al 95%):

| Modelo | Devanagari | Hinglish (mismas peticiones) | Test hindi (2.974) |
|---|---|---|---|
| plain (solo devanagari) | 82,0% intención | 48,3% (44,8–51,7) | 82,9% |
| fixed (+ romanizado + inglés) | 85,4% | 85,8% (83,2–88,4) | 84,7% |
| served int8 (fixed, semilla 13) | 82,7% | 83,2% | no disponible |

En Hinglish-TOP de Google (4.262 peticiones humanas, 17 intenciones mapeadas), el modelo int8 servido obtiene 89,1% (88,2–90,0) en inglés y 85,3% (84,3–86,3) en hinglish, con macro-F1 de 83,8 y 79,2 respectivamente.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el checkpoint int8 ONNX ocupa 178 MB y se ejecuta en CPU con onnxruntime.
- GPU recomendadas: no disponibles ni necesarias para el modelo servido; los pesos PyTorch completos en `runs_v2/` se usaron para entrenamiento, sin especificar hardware.
- Cabe en cualquier GPU consumer y en CPU de portátil; el cuello de botella es el backbone BERT, no el tamaño de las cabezas.
- Opciones de despliegue: onnxruntime con `model.int8.onnx` y el tokenizador de `tokenizers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento hinglish | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codemix-nlu (int8) | no disponible (178 MB int8) | no disponible | 85,3% Hinglish-TOP; 83,2% test emparejado | Apache 2.0 | Hugging Face, ONNX |
| Baseline plain (solo devanagari) | mismo backbone | no disponible | 48,3% test emparejado | Apache 2.0 | en el mismo repo |
| Receta fixed sobre MuRIL | no disponible | no disponible | incluida en `runs_v2/` sin cifra agregada en la card | Apache 2.0 | en el mismo repo |
| hing-mbert (backbone) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparación con modelos NLU de terceros en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test hinglish emparejado fue redactado por un modelo de IA y revisado automáticamente y por una segunda pasada de IA (4 de 100 corregidos), no por un hablante nativo; el resultado en Hinglish-TOP actúa como contraste con escritores reales.
- En hinglish sin palabras en inglés, el modelo fixed sigue siendo 10,5 puntos peor que en devanagari (rango 3,1 a 18,5).
- 59 de los 560 pares difieren en contenido (marcados por una pasada de IA); sin ellos la caída es de 34,1 en lugar de 33,7.
- El baseline plain no se ajustó por separado, por lo que un baseline tuneado podría perder algo menos.
- La cuantización int8 cuesta unos 3 puntos de intención frente al modelo completo; la página de demo muestra confianza sin calibrar.
- Los tipos de slot raros en entrenamiento (19 de 55) se detectan mucho menos: PR-AUC de slot 0,48 frente a 0,78 para tipos comunes en el test hindi.
- Solo cubre 60 intenciones de MASSIVE y solo inglés/hindi; el autor lo declara para investigación y demos, no para producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea fuera de la distribución de las 60 intenciones.
- Licencia Apache 2.0 para código y modelos; MASSIVE es CC BY 4.0 (© Amazon) y Hinglish-TOP es Apache-2.0 (© Google), con obligación de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaibhav-4-ai/codemix-nlu
- Repositorio del proyecto: https://github.com/vaibhav-4-ai/codemix-nlu
- Demo en vivo: https://deferral-curve.onrender.com/codemix
- Ejemplo de inferencia (deferral-curve): https://github.com/vaibhav-4-ai/deferral-curve
- Backbone: https://huggingface.co/l3cube-pune/hing-mbert
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset emparejado hinglish: https://huggingface.co/datasets/vaibhav-4-ai/hinglish-massive-paired
