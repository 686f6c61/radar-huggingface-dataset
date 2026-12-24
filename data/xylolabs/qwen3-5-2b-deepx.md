# Xylolabs/Qwen3.5-2B-DEEPX

## Resumen

Xylolabs/Qwen3.5-2B-DEEPX es una conversión cuantizada de Qwen/Qwen3.5-2B orientada a la NPU DEEPX DX-M1. El autor, Xylolabs, publica grafos DXNN compilados para dicha aceleradora junto con el runtime de código abierto dx-open-runtime, de modo que el modelo pueda ejecutarse en hardware de borde (edge) con bajo consumo y latencia controlada.

El paquete incluye grafos de 6 bits para las capas feed-forward y la cabeza LM, proyecciones de atención y DeltaNet en INT8, grafos de prefill de 16 tokens y un codificador de visión INT8 de 99 grafos a 448x448 (323 MiB). El host se encarga de embeddings, normalizaciones, recurrencia DeltaNet, atención y muestreo.

Es relevante porque demuestra que un modelo vision-language de 2B parámetros puede desplegarse en una NPU M.2 de bajo perfil con tasas de decodificación de ~21 tok/s y TTFT de 747 ms, manteniendo una fidelidad alta respecto al modelo original (KL ~0.01 sobre WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con DeltaNet (recurrencia lineal) y atención, más codificador de visión; grafos DXNN para NPU DX-M1 |
| Parametros totales | no disponible (modelo base Qwen3.5-2B, ~2B parámetros por nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 en benchmarks (soporta `--ctx 1024` en el ejemplo de uso) |
| Tipos de cuantizacion | 6 bits (FFN y LM head), INT8 (atención, proyecciones DeltaNet y codificador de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Grafos DXNN propietarios (dxrt / dxnn) para DX-M1; tokenizer.json y packs de texto |
| Compatibilidad de hardware | DEEPX DX-M1 (M.2, PCIe 3.0 x4) |
| Libreria | dxrt / dx-open-runtime |

## Arquitectura y entrenamiento

El modelo reutiliza los pesos de Qwen/Qwen3.5-2B (commit 15852e8c1636), un transformer híbrido que combina capas de atención con capas de recurrencia lineal DeltaNet. La conversión a DXNN mantiene las capas de atención y DeltaNet en el host o en INT8 según el componente, mientras que las capas feed-forward y la cabeza LM se cuantizan a 6 bits para la NPU, equilibrando precisión y ocupación de memoria.

No se dispone de información sobre el proceso de entrenamiento del modelo base dentro de la información proporcionada: no se especifican tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones adicionales más allá de la cuantización. El paquete incluye un codificador de visión INT8 de 99 grafos a 448x448 (323 MiB), consistente entre 0.962 y 0.970 de similitud coseno frente a PyTorch FP32.

## Capacidades

- Generación de texto autoregresiva con decodificación en NPU.
- Comprensión de imágenes y texto (pipeline image-text-to-text): descripción de imagen, VQA y tareas multimodales.
- Razonamiento y generación de código según las capacidades heredadas de Qwen3.5-2B (no detalladas en la model card).
- Prefill de 16 tokens por grafo y contexto configurable hasta 1024 tokens.
- Soporte de cuantización agresiva (6 bits en FFN y LM head) con pérdida mínima (KL ~0.01).
- Ejecución en edge/NPU con runtime C/Rust (dx-open-runtime).
- Soporte de imágenes vía `--splice-token 248056` para insertar salidas del codificador de visión.

## Casos de uso

- Asistentes en dispositivos de borde con NPU DX-M1: despliegue de un VLM de 2B en hardware de bajo consumo con 21 tok/s de decodificación y TTFT subsegundo.
- Inspección visual en industria: clasificación o descripción de imágenes a 448x448 con latencia de 190 ms en NPU, adecuada para líneas de producción.
- Aplicaciones de accesibilidad offline: transcripción y descripción de escenas en dispositivos sin conexión a la nube.
- Prototipado de asistentes multimodales en robótica embebida donde el consumo energético y la latencia importan.
- Evaluación de modelos en entornos air-gapped: ejecución local con runtime de código abierto y pesos Apache-2.0.
- Investigación sobre cuantización 6 bits y precisión de grafos DXNN frente a referencia BF16 (benchmark de fidelidad KL/top-1).
- Integración en pipelines de visión artificial donde el coste por inferencia en cloud es prohibitivo y el modelo cabe en 2.72 GiB de grafos NPU.

## Benchmarks y rendimiento

Plataforma: DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, dxm1-open 3.2.2, <= 70 °C. Configuración: prompt WikiText-2 de 128 tokens + 128 tokens greedy, `--ctx 512`, firmware 2.8.1, dx-open-runtime v0.5.0 (TTFT con v0.7.0).

| Metrica | Valor |
|---|---:|
| Decodificacion | 21.3 tok/s (47.01 ms/tok) |
| TTFT (mediana de 4 ejecuciones) | 747 ms |
| Memoria en grafos NPU | 2.72 GiB (104 grafos decode, 96 prompt) |
| WikiText-2 KL / top-1 | 0.0102 / 94.8% |
| Chat KL / top-1 | 0.0077 / 96.8% |
| Answer check | 21/33 (BF16: 21/33, sin pérdidas) |
| Codificador de vision (448x448) | 190 ms en NPU / 1.27 s wall; 323 MiB; cos 0.962-0.970 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2 PCIe 3.0 x4.
- Memoria de grafos NPU: 2.72 GiB para el modelo de lenguaje; 323 MiB adicionales para el codificador de visión.
- Host: se requiere un CPU capaz de ejecutar embeddings, normalizaciones, DeltaNet, atención y muestreo (el benchmark usa un Ryzen 5 9600X).
- No cabe en GPU de consumo en este formato: los pesos publicados son grafos DXNN, no safetensors/GGUF.
- Driver y firmware: dxm1-open (driver), firmware 2.8.1 en benchmark, dx-open-runtime v0.5.0/v0.7.0, dxm1-open 3.2.2.
- No hay despliegue con vLLM, llama.cpp, Ollama o TGI en la información disponible: el único runtime documentado es dx_open_vlm (Rust) sobre dx-open-runtime.
- Latencia/throughput: 47.01 ms por token, TTFT 747 ms, 190 ms por imagen en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-DEEPX | ~2B (base Qwen3.5-2B) | 512 en benchmark (hasta 1024 en ejemplo) | 21.3 tok/s en DX-M1; KL 0.0102 | Apache-2.0 | Solo hardware DX-M1 |
| Qwen/Qwen3.5-2B (original) | ~2B | no disponible en esta ficha | Referencia BF16 | Apache-2.0 | GPU/CPU estándar |
| Otros VLM 2B en edge (p. ej. familia Qwen2-VL-2B) | ~2B | no disponible | no disponible | Apache-2.0 | GPU/CPU/NPU según runtime |

La comparativa con alternativas específicas del mismo nicho (VLM 2B compilados para NPUs edge) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está especializado para DX-M1; no puede cargarse directamente en GPUs NVIDIA/AMD ni en runtimes estándar (vLLM, llama.cpp).
- El contexto probado en benchmarks es de 512 tokens; valores superiores (`--ctx 1024`) son posibles pero no están validados en la model card.
- La cuantización 6 bits introduce degradación, aunque pequeña (KL 0.0102 WikiText-2), que puede afectar a tareas sensibles.
- No se especifican idiomas soportados; la herencia de Qwen3.5-2B sugiere multilingüismo, pero no está documentado.
- El proyecto es comunitario y no está afiliado a DEEPX Co., Ltd.; la disponibilidad de soporte depende del repositorio dx-open-runtime.
- El codificador de visión tiene 99 grafos y consume 323 MiB adicionales; en dispositivos con memoria NPU ajustada puede no caber junto al modelo de lenguaje.
- El uso comercial está permitido por Apache-2.0, pero hay que respetar el NOTICE del repositorio.
- Riesgo de alucinación inherente a modelos de ~2B; no se documentan mitigaciones específicas.
- La inferencia requiere compilar dx_open_vlm desde fuente (Rust) con dxm1-open, lo que añade fricción de despliegue.
- En el usuario se ejecuta parte del cómputo (DeltaNet, atención, muestreo), por lo que el rendimiento real depende del CPU host.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio relacionado (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
