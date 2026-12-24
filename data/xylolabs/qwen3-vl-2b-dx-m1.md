# Xylolabs/Qwen3-VL-2B-DX-M1

## Resumen

Xylolabs/Qwen3-VL-2B-DX-M1 es una compilación del decodificador de texto de Qwen/Qwen3-VL-2B-Instruct para la NPU DEEPX DX-M1, un acelerador de borde con interfaz M.2 PCIe 3.0 x4. El repositorio lo publica Xylolabs como proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd. Su propósito es ejecutar un modelo de visión-lenguaje de 2.000 millones de parámetros sobre hardware de bajo consumo en lugar de GPU.

La particularidad técnica es que solo el decodificador de texto se despliega en la NPU, con grafos de pesos de 4, 6 y 8 bits (5,49 bits por peso de media) y grafos INT8 para el prefill. El host gestiona embeddings, normalizaciones, atención, los 8 mayores valores de entrada de la proyección `down` en 13 capas y el muestreo. El tower de visión se distribuye por separado en Qwen3-VL-2B-Vision-DEEPX.

Es relevante porque demuestra cuantización mixta de precisión sobre NPU de borde con pérdida de calidad muy contenida frente a BF16 (KL de 0,0332 en WikiText-2, acierto de respuesta 30/33, idéntico a BF16), y porque publica tiempos medidos reales: 22,6 tok/s de decodificación y 617 ms de TTFT sobre un DX-M1 M.2 con Ryzen 5 9600X.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de texto de Qwen3-VL-2B-Instruct compilado a grafos DXNN para NPU) |
| Parámetros totales | 2B (heredados del modelo base Qwen3-VL-2B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `--ctx 1024`) |
| Tipos de cuantización | Pesos de 4, 6 y 8 bits en grafos NPU (5,49 bits por peso de media); grafos de prompt en INT8; outliers en BF16 en el host |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-2B-Instruct) |
| Formato de pesos | Grafos DXNN empaquetados en `pack/` y `graphs/` (formato propietario de DXRT); no se usa safetensors ni GGUF |

Otros datos del repositorio: tamaño total 3,9 GB, librería `dxrt`, 116 grafos de decodificación y 112 de prompt que ocupan 2,43 GiB en la NPU.

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una recompilación del decodificador de texto de Qwen3-VL-2B-Instruct hacia el formato de ejecución DXNN de DEEPX. La descripción menciona grafos con pesos de 4, 6 y 8 bits (media de 5,49 bits por peso) y grafos de prompt en INT8. El reparto host/NPU es asimétrico: la NPU ejecuta los grafos de pesos y de prompt, mientras el host calcula embeddings, normas, atención, el muestreo y los 8 mayores valores de entrada de la proyección `down` por token en las 13 capas que no tienen grafo de feed-forward fusionado (fichero `pack/outliers_wt.bf16`).

No se dispone de datos sobre el volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que el repositorio no documenta el entrenamiento del modelo base. La innovación técnica declarada es la estrategia de cuantización mixta y la separación de outliers hacia el host para preservar la calidad; la model card reporta una pérdida de calidad mínima frente a BF16 (mismo resultado en la prueba de respuesta, 30/33).

## Capacidades

- Generación de texto y decodificación autoregresiva con el decodificador de Qwen3-VL-2B.
- Comprensión de imágenes, siempre que se combine con el repositorio hermano Qwen3-VL-2B-Vision-DEEPX.
- Razonamiento y respuestas en conversación, como hereda del modelo base Instruct.
- Ejecución en NPU de borde DX-M1 con librería `dxrt` / `dx-open-runtime`.
- Prefill acelerado con grafos INT8 y decodificación con grafos cuantizados.
- Muestreo gestionado en host, con opción de decodificación voraz (greedy).

No se documentan en la información disponible soporte de tool calling, modo agente, capacidades multilingües concretas ni modo de razonamiento extendido.

## Casos de uso

- Inferencia visual en dispositivos de borde: con el tower de visión hermano, permite describir o analizar imágenes en equipos sin GPU mediante la NPU DX-M1, útil en cámaras inteligentes o sistemas embebidos.
- Asistentes locales de bajo consumo: la decodificación a 22,6 tok/s con TTFT de 617 ms permite chatbots interactivos en dispositivos con restricciones térmicas y de potencia.
- Procesamiento de documentos en estaciones de trabajo compactas: clasificación de texto o preguntas sobre contenido extraído, ejecutando en NPU y liberando la CPU para el pipeline de OCR.
- Prototipos de edge AI en formato M.2: integración en mini-PC o placas industriales que ya dispongan de ranura M.2 PCIe 3.0 x4.
- Evaluación de modelos cuantizados sin GPU: investigadores que quieran medir calidad KL y top-1 frente a BF16 en un entorno NPU.
- Aplicaciones offline con privacidad: al correr localmente sin nube, es apto para tareas de texto o imagen con datos sensibles.
- Automatización industrial de inspección con texto e imagen: combinado con el vision tower para generar informes breves sobre capturas.

## Benchmarks y rendimiento

Datos publicados en la model card (DX-M1 M.2 PCIe 3.0 x4, Ryzen 5 9600X, firmware 2.8.1, `dx-open-runtime` v0.5.0; prompt de 128 tokens de WikiText-2 y 128 tokens de salida greedy, media de 6 ejecuciones):

| Métrica | Valor |
|---|---:|
| Decodificación | 22,6 tok/s (44,18 ms/tok) |
| TTFT (`dx-open-runtime` v0.7.0, mediana de 4 ejecuciones) | 617 ms |
| Memoria de grafos NPU (116 decode, 112 prompt) | 2,43 GiB |
| WikiText-2 KL / top-1 | 0,0332 / 90,2 % |
| Chat KL / top-1 | 0,0325 / 97,3 % |
| Answer check | 30/33 (BF16: 30/33; 0 perdidos, 1 casi empate) |

La model card indica que existen comparativas con llama.cpp `Q4_K_M` y con cifras publicadas por DEEPX en el fichero BENCHMARKS.md del repositorio, pero esos valores no están incluidos en la información proporcionada. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con PCIe 3.0 x4 (los grafos ocupan 2,43 GiB de memoria de dispositivo).
- CPU host con 6 hilos recomendados en el ejemplo de uso (`--threads 6`), en el benchmark Ryzen 5 9600X.
- No cabe en GPU de consumo: el artefacto es específico del compilador DXNN y no hay pesos en safetensors ni GGUF.
- Driver y entorno: Linux con `dxm1-open` (repositorio `dx-open-driver`), runtime `dx-open-runtime` v0.7.0 compilado con Cargo, tokenizador desde `pack/tokenizer.json` (requiere `tokenizers<1`).
- Despliegue: binario `dx_open_vlm` con flags `--pack`, `--graphs`, `--ctx`, `--max-new`, `--prefill`, `--outliers`, `--fast` y `--spin-us`.
- Latencia y throughput medidos: TTFT de 617 ms y 22,6 tok/s de decodificación; no se ofrecen datos con `vLLM`, `llama.cpp`, `Ollama` ni `TGI`, ya que son incompatibles con este formato de grafos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-DX-M1 | 2B | No disponible | 22,6 tok/s y TTFT 617 ms en DX-M1; KL 0,0332 WikiText-2 | Apache 2.0 | Hugging Face, formato DXNN para NPU DX-M1 |
| Qwen/Qwen3-VL-2B-Instruct (modelo base) | 2B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face, pesos estándar para GPU/CPU |
| Qwen3-VL-2B-Vision-DEEPX | Tower de visión | No disponible | No disponible | Apache 2.0 | Hugging Face, complementario |
| llama.cpp Q4_K_M del modelo base | 2B aprox. | No disponible | Referenciado en BENCHMARKS.md, sin datos en esta información | Apache 2.0 | Repositorio llama.cpp |

Los modelos comparables de otros fabricantes no están documentados en la información disponible.

## Limitaciones y advertencias

- El uso requiere hardware DEEPX DX-M1; no es ejecutable en GPU estándar ni con runtimes convencionales como vLLM o Ollama.
- La arquitectura se reparte entre NPU y host; imponer un contexto mayor aumenta la carga de atención en el host y no se documenta el límite máximo soportado.
- El tower de visión está en otro repositorio, por lo que este artefacto solo no da capacidad multimodal completa.
- No se han publicado idiomas soportados, sesgos ni tasas de alucinación del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE del modelo base y respetarse las marcas de DEEPX.
- El proyecto es comunitario y no está respaldado por DEEPX; la compatibilidad con firmwares y enlazados del runtime puede cambiar entre versiones (los benchmarks se obtuvieron con firmware 2.8.1, runtime v0.5.0 y v0.7.0).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de actualización es 2026-12-23; la soporte a la comunidad es escaso.
- No hay garantía de calidad para tareas de producción; el answer check de 30/33 indica un caso de casi empate, pero no se documentan evaluaciones con datos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Tower de visión: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DEEPX
- Runtime DX: https://github.com/XylolabsInc/dx-open-runtime
- Driver DX-M1: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativas: BENCHMARKS.md (referenciado en la model card, no incluido en la información proporcionada)
