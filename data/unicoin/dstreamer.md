# unicoin/dStreamer

## Resumen

DStreamer es un método de decodificación especulativa basado en difusión, desarrollado por Apple Machine Learning Research, que se distribuye como un adaptador (drafter) sobre el modelo objetivo Qwen/Qwen3-4B. El drafter lee la caché KV del modelo objetivo y propone una ventana completa de tokens en una sola pasada, por lo que no necesita mantener una caché KV propia de borrador. La salida es idéntica a la decodificación autoregresiva del modelo objetivo (decodificación sin pérdida).

El adaptador se entrena con inicialización por difusión, destilación por consistencia y aprendizaje por refuerzo alineado con la tasa de aceptación. Además de acelerar el serving, incluye una variante DStreamer++ que actualiza el drafter durante el entrenamiento con RLVR (reinforcement learning with verifiable rewards), manteniendo la aceleración aunque la política cambie.

Es relevante ahora porque el checkpoint está aceptado en ICLR 2027 y porque ofrece aceleraciones medidas de hasta 3,8× en throughput agregado con vLLM en GSM8K (concurrencias de 64 a 1024) y de 1,93–2,15× en entrenamiento RLVR sobre Qwen3-4B, 8B y 14B. El repositorio pesa 0,7 GB e incluye checkpoints para vLLM/PyTorch y para MLX en Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de decodificación especulativa por difusión sobre Qwen/Qwen3-4B (transformer base) |
| Parametros totales | No disponible (el adaptador es un componente adicional; el modelo objetivo es Qwen3-4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo objetivo Qwen3-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apple Machine Learning Research Model License (apple-amlr); el código del repositorio usa Apple Sample Code License |
| Formato de pesos | adapter.pt, head.pt, config.json (checkpoints PyTorch/MLX); el modelo objetivo en safetensors/GGUF según Qwen3-4B |

## Arquitectura y entrenamiento

DStreamer es un drafter de decodificación especulativa que funciona como adaptador sobre el modelo objetivo. En lugar de mantener una caché KV de borrador independiente, lee la caché KV del modelo objetivo y genera una ventana completa de tokens en una sola pasada mediante difusión. Esto elimina el coste de memoria y de cómputo asociado a una caché KV de borrador y mantiene la salida idéntica a la del modelo objetivo.

El entrenamiento combina tres técnicas: inicialización por difusión, destilación por consistencia y aprendizaje por refuerzo alineado con la aceptación (acceptance-aligned RL). Se publican dos checkpoints: `qwen3-4b-k4/` (adaptador de 8 capas, ventana de 4 tokens, para vLLM/PyTorch y RLVR) y `qwen3-4b-gru-k16/` (adaptador de 4 capas con cabeza GRU, ventana de 16 tokens, para MLX en Apple silicon). La variante DStreamer++ actualiza el drafter en línea durante el entrenamiento RLVR para preservar la aceleración cuando la política cambia.

## Capacidades

- Generación de texto y decodificación especulativa sin pérdida sobre Qwen3-4B (formato chat no-thinking).
- Aceleración de serving con vLLM en batching continuo (hasta 3,8× de throughput agregado en GSM8K).
- Aceleración de entrenamiento RLVR en línea (1,93–2,15× end-to-end en Qwen3-4B, 8B y 14B).
- Ejecución en Apple silicon mediante MLX (checkpoint con cabeza GRU y ventana de 16 tokens).
- Soporte de integración con PyTorch y vLLM para decodificación y RLVR (`--mode frozen` / `online`).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible (heredadas del modelo objetivo, no documentadas en la model card).

## Casos de uso

- Serving de alta concurrencia con vLLM: el adaptador se integra en el pipeline de vLLM con batching continuo y permite alcanzar hasta 3,8× el throughput agregado de la decodificación autoregresiva en GSM8K, manteniendo la misma salida del modelo objetivo.
- Entrenamiento RLVR con aceleración sostenida: DStreamer++ actualiza el drafter sobre los mismos rollouts, logrando 1,93–2,15× de aceleración end-to-end en Qwen3-4B, 8B y 14B sin degradar la calidad final de la política.
- Inferencia local en Apple silicon: el checkpoint `qwen3-4b-gru-k16` con MLX permite decodificación especulativa en equipos con chip Apple (demostrado en un M3 Max) sin necesidad de GPU dedicada.
- Evaluación de métodos de decodificación especulativa: el repositorio incluye scripts de benchmark (`benchmark_rnn_head.py`) y prompts de GSM8K para comparar DStreamer frente a EAGLE-3, DFlash y decodificación autoregresiva.
- Integración en pipelines de generación de código o matemáticas: al ser una decodificación sin pérdida sobre Qwen3-4B, se puede usar en tareas de razonamiento y matemáticas (GSM8K es el benchmark principal) con la misma calidad que el modelo base.
- Investigación en RL con recompensas verificables: el modo `online` permite mantener actualizado el drafter durante el entrenamiento, útil en entornos donde la política cambia frecuentemente.

## Benchmarks y rendimiento

| Benchmark / escenario | Resultado | Notas |
|---|---|---|
| Serving throughput (GSM8K, Qwen3-4B, vLLM, concurrencia 64–1024) | Hasta 3,8× throughput agregado frente a decodificación autoregresiva | A igual tasa por petición; sin caché KV de borrador; supera a EAGLE-3 y DFlash (bloques 4 y 16) |
| Entrenamiento RLVR (Qwen3-4B, 8B, 14B) | 1,93–2,15× de aceleración end-to-end | Calidad final de la política preservada |
| Precisión de salida | Idéntica a la decodificación del modelo objetivo | Decodificación sin pérdida |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo objetivo Qwen3-4B y de la cuantización elegida (no documentada).
- GPU recomendadas: no disponible; el checkpoint `qwen3-4b-k4` está pensado para vLLM con CUDA (se menciona `--cudagraphs`), lo que implica GPUs NVIDIA.
- Apple silicon: el checkpoint `qwen3-4b-gru-k16` está diseñado para MLX; se ha demostrado en un Apple M3 Max.
- Opciones de despliegue: vLLM (serving y RLVR), PyTorch para decodificación, MLX/MLX-LM en Apple silicon.
- Latencia y throughput: hasta 3,8× de throughput agregado en GSM8K con vLLM; 1,93–2,15× en RLVR. No se proporcionan cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DStreamer (Qwen3-4B) | Drafter de decodificación especulativa por difusión | No disponible | Hasta 3,8× throughput agregado; 1,93–2,15× en RLVR | Apple AML Research Model License | Hugging Face (`unicoin/dStreamer`), código en GitHub |
| EAGLE-3 | Drafter de decodificación especulativa | No disponible | Inferior a DStreamer en la frontera de serving evaluada | No disponible | No disponible |
| DFlash (bloques 4 y 16) | Drafter de decodificación especulativa | No disponible | Inferior a DStreamer en la frontera de serving evaluada | No disponible | No disponible |

La comparativa se basa en la información de la model card; no se dispone de datos detallados de parámetros, contexto ni licencia de los modelos alternativos.

## Limitaciones y advertencias

- El modelo es un adaptador específico para Qwen/Qwen3-4B en formato chat no-thinking; no es un modelo autónomo y requiere el modelo objetivo.
- La licencia Apple Machine Learning Research Model License puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- La decodificación es sin pérdida respecto al modelo objetivo, por lo que las limitaciones de calidad y alucinación heredan las de Qwen3-4B.
- Los benchmarks publicados se centran en throughput y aceleración de entrenamiento; no hay datos de precisión en tareas downstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el identificador de Hugging Face (`unicoin/dStreamer`) difiere del identificador usado en la model card (`apple/dStreamer`), lo que puede afectar a la descarga de checkpoints.
- No se especifican requisitos de VRAM ni cuantizaciones soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/unicoin/dStreamer
- Paper (arXiv): https://arxiv.org/abs/2612.04814
- Código (GitHub): https://github.com/apple-aiml-research/ml-dStreamer
- Blog interactivo: https://apple-aiml-research.github.io/ml-dStreamer/
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-4B
