# Nickyang/Hy3-Razor-154B-A18B-E96of192

## Resumen

Hy3-Razor-154B-A18B-E96of192 es una variante podada del modelo MoE Hy3 de Tencent, publicada por el usuario Nickyang (Mingyang Song) aplicando RAZOR, un metodo de poda de expertos sin entrenamiento. El modelo conserva 96 de los 192 expertos enrutados originales en cada una de las 80 capas MoE del decodificador, lo que reduce los parametros totales de 295B a 154B manteniendo intactos los parametros activos por token (~21B) y el top-k de 8 expertos. No se aplicaron actualizaciones de gradiente ni entrenamiento de recuperacion: los pesos retenidos son los originales del modelo base.

La relevancia de esta publicacion es metodologica: RAZOR propone seleccionar expertos por su capacidad de ser reemplazados funcionalmente por el resto de la mezcla, en lugar de por frecuencia de activacion o magnitud de pesos. Esto permite reducir el coste de almacenamiento y el pool de expertos sin degradar el computo por token, ya que la atencion, los expertos compartidos, el embedding y el LM head permanecen inalterados.

El modelo se distribuye en bfloat16 bajo licencia Apache-2.0, requiere una version de Transformers con implementacion nativa de la arquitectura `hy_v3` y esta pensado para evaluacion e investigacion sobre eficiencia de modelos MoE, no como sustituto directo de produccion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (decodificador, `hy_v3`) con expertos enrutados y compartidos |
| Parametros totales | 153.799.544.576 (~154B) |
| Parametros activos | ~21B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo base Hy3 es un transformer MoE con 80 capas de decodificador MoE, 192 expertos enrutados por capa y top-k de 8 expertos activos por token. Esta variante podada conserva 96 expertos enrutados por capa (50 % del pool), mantiene el top-k en 8 y no modifica la atencion, los expertos compartidos, el embedding ni el LM head. El resultado son 154B parametros totales frente a los 295B del base, con el mismo numero de parametros activos (~21B).

El proceso de poda RAZOR es training-free. Para cada token enrutado a un conjunto S con pesos normalizados, se calcula la mezcla enrutada y el residuo de consenso de cada experto; eliminar un experto provoca que el router promueva al siguiente candidato, y la variacion local exacta de la salida se formula como una funcion de los pesos, los residuos y la escala de salida enrutada. Las puntuaciones se agregan por raiz cuadrada media condicional sobre los tokens de calibracion asignados a cada experto, y se retienen los de mayor puntuacion por capa. La calibracion uso filas de 32.768 tokens del corpus RazorCal (2.048 muestras multdominio). No hubo RLHF, DPO ni recuperacion posterior; la seleccion depende del muestreo de calibracion, por lo que una ejecucion independiente reproduce el procedimiento pero no exactamente el mismo conjunto de expertos.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de codigo heredados del modelo base Hy3, sujetos a la perdida de fidelidad introducida por la poda.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial destacable: ninguna propia; el valor del checkpoint es la reduccion del pool de expertos, no una nueva capacidad funcional.

## Casos de uso

- Investigacion sobre poda de MoE: comparar la retencion de benchmarks de esta variante (96/192 expertos) con la variante de mayor presupuesto Hy3-RAZOR-226B-A21B-E144of192 y con el modelo base para validar la metodologia RAZOR.
- Despliegue en entornos con memoria limitada: al reducir el peso en disco y en VRAM de 295B a 154B parametros en bfloat16, permite servir el modelo en configuraciones multi-GPU mas ajustadas que el base, manteniendo el mismo computo por token.
- Reproduccion de experimentos: el manifiesto `kept_expert_indices.json` y los comandos `razor saliency`, `razor prune` y `razor verify` permiten auditar y replicar el proceso de seleccion de expertos.
- Evaluacion de robustez de generacion: util para estudiar como la poda afecta a diversidad, formato y terminacion de respuestas incluso cuando la precision en tareas se conserva.
- Fine-tuning posterior: al estar bajo Apache-2.0 y en safetensors, sirve como punto de partida para ajuste supervisado sobre dominios especificos con menor coste de almacenamiento que el base.
- Benchmarking de eficiencia: medir latencia y throughput de un MoE de 154B con 21B activos frente al base de 295B para cuantificar el ahorro real en inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de retencion numericas; solo menciona cualitativamente que la retencion de benchmarks y la fidelidad predictiva no garantizan una generacion estable.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 308 GB solo para pesos (153,8B parametros x 2 bytes), mas overhead de activaciones y cache KV; el tamano del repo es de 307,6 GB.
- Cuantizacion: no se publican pesos GGUF ni cuantizados; habria que generarlos a partir de los safetensors. En 8 bits los pesos rondarian los 154 GB; en 4 bits, unos 77 GB, aunque no hay validacion publicada de calidad tras cuantizar esta variante.
- GPU recomendadas: no cabe en GPUs de consumo individuales. Requiere multiples A100 80GB, H100 80GB o H200; en bfloat16 hacen falta al menos 4 x H100 80GB para los pesos, con margen adicional para activaciones y contexto.
- Opciones de despliegue: Transformers con soporte nativo de `hy_v3` (requisito explicito de la model card). vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Expertos por capa (top-k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy3-RAZOR-154B-A18B-E96of192 | ~154B | ~21B | 96 de 192 (8) | Apache-2.0 | Hugging Face |
| Hy3-RAZOR-226B-A21B-E144of192 | ~226B | ~21B | 144 de 192 (8) | Apache-2.0 | Hugging Face |
| Hy3 (base, tencent/Hy3) | ~295B | ~21B | 192 (8) | Apache-2.0 | Hugging Face |

Las tres variantes comparten arquitectura, top-k y parametros activos; difieren en el tamano del pool de expertos retenido y, por tanto, en huella de memoria. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos es con perdida: la retencion de benchmarks no garantiza una generacion estable. El paper reporta cambios en diversidad, formato y comportamiento de terminacion incluso cuando la precision en tareas se conserva en gran medida.
- El corpus de calibracion es multdominio pero finito; el comportamiento en dominios alejados de RazorCal no esta caracterizado por las mediciones publicadas.
- La seleccion de expertos depende del muestreo de calibracion: una ejecucion independiente reproduce el procedimiento, no el conjunto exacto de expertos de este checkpoint.
- No hay datos publicados sobre sesgos, tasas de alucinacion, cobertura idiomatica ni longitud de contexto para esta variante.
- Requiere una build de Transformers con implementacion nativa de `hy_v3`; el ecosistema de inferencia (vLLM, llama.cpp, Ollama) puede no soportar la arquitectura.
- El uso comercial esta permitido por Apache-2.0, pero conviene verificar los terminos upstream de los registros de RazorCal si se redistribuyen datos de calibracion.
- El modelo tiene muy baja adopcion (27 descargas, 1 like en el momento de la consulta); no hay validacion independiente de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nickyang/Hy3-Razor-154B-A18B-E96of192
- Variante con mayor presupuesto: https://huggingface.co/Nickyang/Hy3-RAZOR-226B-A21B-E144of192
- Modelo base: https://huggingface.co/tencent/Hy3
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Codigo RAZOR: https://github.com/nick7nlp/Razor
- Corpus de calibracion RazorCal: https://github.com/nick7nlp/Razor/tree/main/data
- Licencia de datos RazorCal: https://github.com/nick7nlp/Razor/blob/main/data/LICENSE-DATA
