# Xylolabs/Qwen3.5-0.8B-DEEPX

## Resumen

Qwen3.5-0.8B-DEEPX es una exportación del modelo vision-language Qwen3.5-0.8B de Qwen (Alibaba) preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. No se distribuyen pesos en formato convencional: el repositorio contiene grafos DXNN cuantizados (6 bits en las capas feed-forward, 4 bits en la cabeza LM, INT8 en atención y proyecciones DeltaNet) más un codificador de visión INT8 de 51 grafos a 448x448 (99 MiB).

El paquete está pensado para inferencia en el borde (edge) sobre aceleradores DX-M1 en formato M.2, con una carga de NPU de 1,42 GiB para los grafos y decodificación de 45,5 tok/s en una configuración de referencia (Ryzen 5 9600X, PCIe 3.0 x4). El host ejecuta embeddings, normalizaciones, recurrencia DeltaNet, atención y muestreo, mientras la NPU se encarga de las partes intensivas en cómputo.

Es relevante porque demuestra que un modelo híbrido vision-language de menos de mil millones de parámetros puede desplegarse en hardware NPU de bajo consumo con cuantización agresiva mixta (4/6/8 bits), manteniendo una fidelidad razonable frente a BF16 según las métricas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida basada en Qwen3.5-0.8B (atención + DeltaNet recurrente), exportada como grafos DXNN |
| Parametros totales | 0,8B (según el modelo base Qwen3.5-0.8B); no disponible el desglose exacto |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | No fijada en el repo; el ejemplo de uso emplea `--ctx 1024` |
| Tipos de cuantizacion | 6 bits (feed-forward), 4 bits (LM head), INT8 (atención, proyecciones DeltaNet y codificador de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (librería dxrt) + `pack/tokenizer.json`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, que combina mecanismos de atención con capas DeltaNet de estado recurrente; el exportador divide la ejecución entre NPU (grafos DXNN para feed-forward, cabeza LM, atención y proyecciones) y host (embeddings, normas, recurrencia DeltaNet, atención y muestreo). Los grafos prefill están separados en dos conjuntos: uno de 128 tokens y otro de 16 tokens, más 104 grafos de decodificación; el codificador de visión se compone de 51 grafos a resolución 448x448.

No se detalla en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO ni fine-tuning adicional por parte de Xylolabs). La cuantización aplicada es mixta y específica por tipo de capa, con 6 bits en feed-forward, 4 bits en la cabeza LM e INT8 en atención, proyecciones DeltaNet y visión.

## Capacidades

- Generación de texto y razonamiento en un modelo de 0,8B (heredadas de Qwen3.5-0.8B).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de visión INT8 a 448x448.
- Modo "thinking" opcional: la model card menciona comprobaciones con thinking activado (2/7 frente a 0/7 en BF16).
- Ejecución en NPU DX-M1 mediante dx-open-runtime; el host completa las operaciones no portadas.
- Prefill por bloques de 128 tokens y colas inferiores a 64 tokens mediante un segundo conjunto de grafos.
- Generación incremental con decodificación 4/6 bits y cabeza LM en 4 bits.
- No consta soporte explícito de tool calling ni de flujos de agentes en la información disponible.

## Casos de uso

- Asistentes de visión en dispositivos de borde: el codificador 448x448 (57,1 ms en NPU) permite describir o responder preguntas sobre imágenes en hardware DX-M1 sin GPU dedicada.
- Procesamiento documental en cámara o kiosco: OCR asistido y resumen de capturas en local, con 1,42 GiB de NPU y sin salida a la nube.
- Automatización industrial con inspección visual: preguntas y respuestas sobre imágenes de línea de producción usando NPU de bajo consumo y latencia de decodificación de 21,99 ms/token.
- Generación de texto en tiempo real en dispositivos empotrados: con TTFT de 115 ms en prompts cortos de chat y 45,5 tok/s de decodificación, es apto para interacción conversacional ágil en local.
- Chat de contexto medio (hasta ~1.024 tokens): el ejemplo de uso admite `--ctx 1024` con prefill optimizado en bloques de 128, adecuado para resúmenes y preguntas sobre fragmentos cortos.
- Prototipado de modelos Qwen3.5 sobre NPU DEEPX: sirve como referencia técnica de despliegue (pack de tokenizer, grafos prefill/decode, integración con `dx_open_vlm`) para equipos que quieran portar variantes mayores.
- Análisis de imagen con thinking activado: útil en tareas que se benefician de razonamiento explícito antes de responder, según la evaluación cualitativa publicada (2/7 aciertos con thinking frente a 0/7 en BF16).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, <= 70 °C, prompt WikiText-2 de 128 tokens + 128 tokens greedy (media de 6 ejecuciones, firmware 2.8.1, `dx-open-runtime` v0.5.0):

| Metric | Value |
|---|---:|
| Decode | 45,5 tok/s (21,99 ms/tok) |
| TTFT (128-tok, `dx-open-runtime` v0.7.0, mediana de 4 ejecuciones) | 243 ms |
| TTFT (25-tok chat, `f9a0909`, firmware 2.7.6) | 115 ms |
| Grafos NPU | 1,42 GiB (104 decode, 72 + 96 prompt) |
| WikiText-2 KL / top-1 | 0,0201 / 91,9 % |
| Chat KL / top-1 | 0,0174 / 96,8 % |
| Answer check | 20/33 (BF16: 22/33, ninguna perdida); 2/7 con thinking activado (BF16: 0/7) |
| Codificador de visión (448x448, `vision/`, 51 grafos) | 57,1 ms NPU / 435-452 ms extremo a extremo (99 MiB, coseno 0,974-0,993) |

## Requisitos de hardware

- Acelerador NPU DEEPX DX-M1 (formato M.2, PCIe 3.0 x4) con firmware 2.7.6 o superior (los benchmarks usan 2.8.1).
- Carga en NPU: 1,42 GiB para los grafos de lenguaje y 99 MiB para el codificador de visión.
- Host Linux con `dxm1-open` y `dx-open-runtime >= f9a0909` (v0.7.0 recomendada para la funcionalidad de prefill 128).
- CPU de referencia en benchmarks: Ryzen 5 9600X; no se documenta un mínimo de CPU, RAM ni VRAM.
- Opciones de despliegue: binario `dx_open_vlm` de `dx-open-runtime` (Rust); no constan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento observado: 45,5 tok/s de decodificación y TTFT de 243 ms para 128 tokens; 115 ms en chat corto; visión 57,1 ms en NPU.
- No utilizable en GPU consumer convencional: el artefacto está empaquetado como grafos DXNN específicos de DX-M1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-DEEPX (este) | 0,8B | No fijado (ejemplo con 1.024) | Decode 45,5 tok/s en DX-M1; KL 0,0201 en WikiText-2 | Apache 2.0 | HF + dx-open-runtime |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | BF16 como referencia (answer check 22/33) | Apache 2.0 | Hugging Face |
| Otros modelos VLM de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo documentado es el modelo base Qwen/Qwen3.5-0.8B en BF16, que sirve como referencia de calidad (el exportado afirma conservar los aciertos con 20/33 frente a 22/33).

## Limitaciones y advertencias

- Cuantización agresiva (4 bits en la cabeza LM y 6 bits en feed-forward): aunque la pérdida de calidad es pequeña en las métricas publicadas (KL 0,0174-0,0201), existe riesgo de alucinación y de degradación en dominios sensibles.
- El modo thinking obtiene 2/7 aciertos (mejora frente a BF16, 0/7), lo que indica una capacidad de razonamiento limitada por el tamaño de 0,8B.
- Requiere hardware DEEPX DX-M1 y runtime específico; no es portable a GPU ni a otras NPU sin reexportación.
- Idiomas soportados no documentados; no se garantiza buen rendimiento en castellano ni en otros idiomas distintos del inglés.
- Contexto de ejemplo limitado a 1.024 tokens; no se especifica la ventana máxima real del modelo base.
- Compatibilidad de versiones estricta: los benchmarks dependen de firmware, runtime y commit concretos; el uso con versiones distintas puede cambiar prestaciones y calidad.
- Proyecto comunitario independiente: no está afiliado, avalado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de esta empresa.
- No se documenta soporte de tool calling, agentes ni licencias adicionales más allá de Apache 2.0 (ver NOTICE para atribuciones).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Entrada base con commit: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DEEPX/blob/main/LICENSE
- Avisos legales: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DEEPX/blob/main/NOTICE
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DEEPX/blob/main/BENCHMARKS.md
