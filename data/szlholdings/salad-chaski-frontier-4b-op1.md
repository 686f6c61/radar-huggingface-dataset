# SZLHOLDINGS/salad-chaski-frontier-4b-op1

## Resumen

salad-chaski-frontier-4b-op1 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-4B, orientado a generacion de texto. No es un modelo completo: el repositorio (0,1 GB, 42 archivos, 4 archivos de pesos) contiene unicamente los pesos del adaptador, que deben combinarse con el modelo base para poder ejecutarse. La model card lo marca explicitamente como un artefacto historico y reemplazado ("historical/superseded frontier artifact") dentro de la linea frontier del autor.

El adaptador se entreno con 25.047 filas de datos y 350 pasos de optimizador, y la propia model card documenta una verificacion de carga y generacion en CPU con fecha 2026-12-08 (recibo lap108). El modelo hereda la arquitectura, la ventana de contexto y los idiomas del Qwen3.5-4B, aunque la informacion disponible no detalla esos valores para el adaptador.

Su relevancia actual es limitada: no tiene descargas ni likes publicos, y la evaluacion medida que reporta el propio autor muestra que rinde por debajo de su modelo base en los dos conjuntos de prueba ejecutados (v1 abstention: 0,8750 frente a 1,0000; v2 open problems: 0,7293 frente a 0,8664). Es, por tanto, util como caso de estudio de trazabilidad y gobierno de artefactos, no como modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre Qwen/Qwen3.5-4B (arquitectura del base no disponible en la informacion) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el base se denomina 4B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base se carga aparte en bfloat16 |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT que se inyecta sobre Qwen/Qwen3.5-4B mediante `peft.PeftModel`. Los archivos del adaptador no estan en la raiz del repositorio, sino en las subcarpetas `final/`, `ckpt/step_175/`, `ckpt/step_262/` y `ckpt/step_87/`, por lo que es obligatorio indicar `subfolder` al cargar; una llamada sobre la raiz del repo falla. El cargador de la model card menciona Qwen/Qwen3.5-9B en un ejemplo, pero el campo `base_model` del repositorio y el quickstart verificado apuntan a Qwen/Qwen3.5-4B.

El entrenamiento consta de 350 pasos de optimizador sobre 25.047 filas, con hash sha256 del adaptador `072b8e347f59c336` (registrado en `final/train_receipt.json`). No se especifican en la informacion disponible la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas. El autor indica que se escanearon todos los archivos de texto y el historial git completo en busca de secretos, con cero coincidencias.

## Capacidades

- Generacion de texto autorregresiva en modo base, con salida de ejemplo del recibo ("Thinking Process:" seguido de una lista numerada), lo que sugiere formato de razonamiento paso a paso del modelo base.
- Hereda del Qwen3.5-4B las capacidades del modelo base, que no estan documentadas en la informacion disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible; el unico indicio es el formato de salida de razonamiento.

## Casos de uso

- Evaluacion de trazabilidad de artefactos: util como ejemplo reproducible de un adaptador con recibos de auditoria (receipt de entrenamiento, scaneo de secretos, verificacion de carga en CPU) para disenar pipelines de gobierno de modelos en una organizacion.
- Pruebas de carga de adaptadores PEFT en formaciones: permite practicar el patron `PeftModel.from_pretrained(..., subfolder="final")` y entender por que falla la carga si se omite la subcarpeta.
- Comparacion base frente a adaptador: los dos conjuntos de prueba reportados (v1 y v2) sirven como plantilla para montar evaluaciones controladas que detecten adaptadores que degradan al modelo base.
- Investigacion sobre truncacion en evaluaciones: los propios datos del autor muestran que el 25/46 de las respuestas del base en v1 y 66/78 en v2 alcanzaron el limite de 200 tokens, lo que convierte el artefacto en un caso didactico sobre confundidores de truncacion.
- Reproduccion minima en CPU: al haberse verificado la carga y generacion en CPU el 2026-12-08, sirve para validar entornos de inferencia sin GPU y comprobar que la tuberia de carga funciona.
- Prototipado interno de formato de razonamiento: la salida "Thinking Process" indica que el adaptador puede usarse para experimentar con plantillas de razonamiento, siempre que se acepte que el rendimiento medido es inferior al base.

## Benchmarks y rendimiento

Evaluacion medida reportada por el autor (receipt `eval/frontier-v1/receipt.json`, finalizada el 2026-11-21; respuestas limitadas a 200 tokens nuevos):

| Prueba held-out (puntuacion equilibrada) | Base | Este adaptador |
|---|---|---|
| v1 abstention, held out | 1,0000 | 0,8750 |
| v2 open problems, held out | 0,8664 | 0,7293 |
| v3 (no ejecutada) | No disponible | NOT_MEASURED |

Advertencias del propio autor sobre estas cifras: el adaptador puntua por debajo del base en v1 y v2; los prompts que alcanzaron el limite de 200 tokens fueron 25/46 en base frente a 5/46 en el adaptador en v1, y 66/78 frente a 5/78 en v2, por lo que la comparacion esta confundida por truncacion; la rubrica es de palabras clave y determinista, y se equivoca en ambas direcciones. El estado del recibo es "evaluation MEASURED, promotion HOLD, signature UNSIGNED, energy NOT_MEASURED".

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el requisito real lo marca Qwen/Qwen3.5-4B, cargado en bfloat16 segun el quickstart. Con 4B parametros en bfloat16 se estiman aproximadamente 8 GB de VRAM, aunque la informacion disponible no publica cifras medidas.
- La verificacion del autor se ejecuto en CPU, por lo que es viable sin GPU con latencia alta.
- GPU recomendadas: no disponible en la informacion. Por tamano del base (4B), serian previsibles tarjetas de 16-24 GB de VRAM (por ejemplo, RTX 4090 o A100) si se usara bfloat16, pero esto es una estimacion no confirmada por el autor.
- Opciones de despliegue: `transformers` + `peft` (unico metodo documentado y verificado). No hay informacion sobre vLLM, llama.cpp, Ollama ni TGI, ni sobre pesos GGUF.
- Latencia y throughput: no disponibles; solo consta que la generacion se ejecuto en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-4b-op1 | Adaptador PEFT sobre 4B (0,1 GB) | No disponible | v1 0,8750 / v2 0,7293 (evaluacion propia) | Apache 2.0 | HF, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | v1 1,0000 / v2 0,8664 en la misma evaluacion | No disponible | HF (referenciado como `base_model`) |
| Qwen/Qwen3.5-9B (base alternativo citado en la card) | 9B | No disponible | No disponible | No disponible | HF (referenciado en un ejemplo de carga) |

## Limitaciones y advertencias

- El adaptador degrada el rendimiento frente a su propio modelo base en las dos pruebas medidas (v1: -0,1250; v2: -0,1371), y el recibo de evaluacion figura en estado "promotion HOLD".
- Requiere cargar por subcarpeta (`final/`, `ckpt/step_175/`, `ckpt/step_262/` o `ckpt/step_87/`); la carga sobre la raiz del repositorio falla.
- La model card mezcla dos identificadores de base (`Qwen/Qwen3.5-4B` en los metadatos y el quickstart; `Qwen/Qwen3.5-9B` en un ejemplo posterior), lo que puede provocar cargas erroneas si no se consulta `adapter_config.json`.
- No es un modelo completo: sin el modelo base no hay inferencia posible.
- La comparacion con el base esta confundida por truncacion a 200 tokens nuevos (25/46 y 66/78 prompts cortados en el base), y el v3 no se ejecuto.
- Las puntuaciones provienen de una rubrica determinista de palabras clave, no de evaluacion humana ni de un juez modelo.
- Riesgo de alucinacion, sesgos, idiomas y limites de contexto: no disponibles; no hay evaluacion al respecto en la informacion proporcionada.
- El artefacto figura como historico y reemplazado por la linea frontier actual del autor, con 0 descargas publicas.
- Estado de gobierno del propio autor: evaluacion MEASURED, promocion HOLD, firma UNSIGNED y energia NOT_MEASURED.
- Licencia Apache 2.0 en el adaptador; no consta la licencia del modelo base para uso comercial, que debe verificarse en su propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-4b-op1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Recibos de auditoria citados: SZLHOLDINGS/wave-logs (lap105 model audit, lap108 public-flip)
- Recibos en el repositorio: `final/train_receipt.json`, `eval/frontier-v1/receipt.json`, `eval/frontier-v1/summary.json`, `eval/frontier-v1/generations_*.jsonl`, `eval/frontier-v1/run_log.txt`, `DONE.json`
