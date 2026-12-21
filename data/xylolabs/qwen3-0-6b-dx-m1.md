# Xylolabs/Qwen3-0.6B-DX-M1

## Resumen

Qwen3-0.6B-DX-M1 es un empaquetado cuantizado en INT8 del modelo Qwen/Qwen3-0.6B, publicado por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime (formato DXNN v9). No es un modelo entrenado desde cero, sino una conversión del checkpoint base de Qwen3 de 0,6B parámetros a un pack de grafos optimizado para inferencia en hardware de borde, con 243 grafos de decode y prefill que corren en la NPU y el resto de operaciones (embeddings, norms, RoPE, atención y muestreo) en la CPU del host.

El interés de esta ficha radica en que muestra una ruta concreta de despliegue de un LLM pequeño en aceleradores de borde: el pack ocupa 0,56 GiB en decode (0,97 GiB con prefill S=16), alcanza 42,26 tok/s de decodificación en un DX-M1 M.2 con PCIe 3.0 x4 y mantiene una fidelidad alta frente al modelo FP32 (KL de 0,01499 en WikiText-2, top-1 del 93,32 %). Es relevante para desarrolladores que necesitan ejecutar un modelo de razonamiento ligero en placas NPU de bajo consumo en lugar de GPU.

La licencia es Apache 2.0, heredada del modelo base Qwen3-0.6B, y el proyecto se declara comunidad independiente sin afiliación con DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B), cuantizado a INT8 y empaquetado en grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el ejemplo de uso del pack (contexto máximo del modelo base no indicado en la información disponible) |
| Tipos de cuantizacion | INT8 (pack DXNN v9); el modelo base Qwen3-0.6B dispone de BF16/FP32 como referencia |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-0.6B, no listados en la información proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack DXNN v9 (grafos de decode/prefill) + tokenizer.json; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only de 0,6B parámetros desarrollado por el equipo Qwen (Alibaba). Sobre ese checkpoint, Xylolabs aplica una cuantización INT8 y genera 243 grafos DXNN v9 que cubren las operaciones de decode y prefill ejecutables en la NPU DX-M1; el host se encarga de embeddings, normalizaciones, RoPE, atención y muestreo. El pack incluye además un directorio de prefill con S=16 y un tokenizer.json propio.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de este artefacto no está en el entrenamiento sino en el despliegue: la partición NPU/host, el uso de 243 grafos precompilados y la opción `--fast --fast-math` del runtime dx_open_llm para reducir latencia. El pack reporta métricas de fidelidad frente a FP32 (KL 0,01499 en WikiText-2 y 0,03602 en chat; top-1 del 93,32 % y 92,95 % respectivamente) y una comprobación de respuestas greedy de 22/33, superior al BF16 (21/33).

## Capacidades

- Generación de texto autoregresiva con el modelo base Qwen3-0.6B.
- Razonamiento de cadena de pensamiento y modo "thinking" heredado de Qwen3 (etiquetas think en el modelo base; no se detalla su manejo en el pack).
- Generación de código y matemáticas básicas propias de un modelo de 0,6B.
- Ejecución de inferencia en NPU de borde (DEEPX DX-M1) con el runtime dx_open_llm.
- Prefill y decode acelerados por NPU (grafos DXNN v9), con atención y muestreo en CPU.
- Soporte de decodificación greedy y parámetros de contexto configurables (`--ctx 512`, `--max-new 128` en el ejemplo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles (el modelo base es solo texto).

## Casos de uso

- Inferencia en dispositivos de borde con NPU DEEPX DX-M1: el pack está diseñado para correr en un DX-M1 M.2 (PCIe 3.0 x4, fw 2.7.6) con 0,56 GiB de huella en decode, lo que permite desplegar un LLM de 0,6B en placas de bajo consumo sin GPU.
- Asistentes locales de texto en kioscos o terminales industriales: con 42,26 tok/s de decodificación y 308,6 ms de TTFT para 128 tokens de prompt, es adecuado para respuestas cortas en entornos con presupuesto térmico y energético reducido.
- Clasificación y extracción de información en flujos de documentos: el modelo puede procesar prompts de hasta 512 tokens en el ejemplo del pack para etiquetar, resumir o extraer campos, ejecutándose íntegramente en el host con NPU.
- Prototipado de pipelines de IA en hardware DEEPX: el repositorio dx-open-runtime y el binario dx_open_llm permiten compilar y ejecutar el pack con comandos reproducibles, útil para validar latencias antes de pasar a producción.
- Evaluación de cuantización INT8 frente a FP32/BF16: el pack publica métricas de KL y top-1, por lo que sirve como referencia para medir la pérdida de calidad de una cuantización INT8 en un modelo pequeño.
- Automatización de tareas de generación de texto en entornos air-gapped: al ser un pack local con runtime open source (Apache 2.0), puede ejecutarse sin conexión a servicios en la nube.
- Generación de código asistida en entornos de desarrollo con recursos limitados: el modelo base Qwen3-0.6B tiene capacidades de código; el pack permite ejecutarlo en NPU para autocompletado o explicación de fragmentos cortos.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a DX-M1 M.2 (PCIe 3.0 x4, fw 2.7.6), Ryzen 5 9600X, `dx_open_llm`, `dxm1-open 3.2.2`, con prompt de 128 tokens y 128 tokens greedy (mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Huella de pesos | 0,56 GiB decode / 0,97 GiB con prefill S=16 |
| TTFT de prefill (128 tokens) | 308,6 ms |
| Velocidad de decode (dxm1-open 3.2.2, pack de 243 grafos) | 42,26 tok/s (23,66 ms TPOT) |
| KL / top-1 en WikiText-2 frente a FP32 (4.088 filas) | 0,01499 / 93,32 % |
| KL / top-1 en chat frente a FP32 (312 filas) | 0,03602 / 92,95 % |
| Comprobación de respuesta greedy | 22/33 (BF16: 21/33) |

Datos adicionales de la model card: en `dxm1-open 3.1.0` este pack de 243 grafos decodificaba a 39,44 tok/s; el build INT8 fusionado `dxcc mega` alcanza 46,43 tok/s con 171,2 ms de TTFT en `dxm1-open 3.2.2`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/huella de pesos: 0,56 GiB en decode y 0,97 GiB con prefill S=16 (pack INT8 DXNN v9).
- Acelerador objetivo: NPU DEEPX DX-M1 (probado en formato M.2, PCIe 3.0 x4, firmware 2.7.6).
- CPU host: el ejemplo usa un Ryzen 5 9600X con `--threads 6`; el host ejecuta embeddings, norms, RoPE, atención y muestreo.
- GPU: no aplica; el pack está orientado a NPU DX-M1, no a CUDA.
- Cabe en GPU de consumo: no disponible (el artefacto no está pensado para GPU; el modelo base Qwen3-0.6B sí puede ejecutarse en GPU de consumo, pero este pack concreto requiere DX-M1).
- Opciones de despliegue: dx-open-runtime con el binario `dx_open_llm` (Rust, compilado con `cargo build --release`), versión `c0595df` o posterior; runtime `dxm1-open 3.2.2` para los benchmarks.
- Latencia y throughput: TTFT de 308,6 ms para 128 tokens de prompt; 42,26 tok/s de decode (23,66 ms por token) en el pack de 243 grafos; 46,43 tok/s con el build `dxcc mega`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-DX-M1 | 0,6B (INT8) | 512 tokens en ejemplo | 42,26 tok/s en DX-M1; KL 0,01499 vs FP32 | Apache 2.0 | Hugging Face + dx-open-runtime |
| Qwen/Qwen3-0.6B (base) | 0,6B (BF16/FP32) | no disponible en la información | Referencia FP32/BF16; 21/33 en comprobación greedy | Apache 2.0 | Hugging Face |
| Modelos de 0,5-1B en NPU de borde (p. ej. packs INT8 para otras NPU) | ~0,5-1B | no disponible | no disponible | variable | no disponible |

La comparativa directa con alternativas de la misma categoría (packs cuantizados para NPU de borde) no está disponible en la información proporcionada; el único punto de comparación documentado es el propio modelo base Qwen3-0.6B en FP32/BF16, frente al cual el pack INT8 mantiene un top-1 del 93,32 % en WikiText-2 y mejora la comprobación greedy (22/33 frente a 21/33 en BF16).

## Limitaciones y advertencias

- El pack está atado a hardware DEEPX DX-M1 y al runtime dx-open-runtime; no es portable a GPU, CPU genérica ni a otros aceleradores sin reconversión.
- La cuantización INT8 introduce pérdida de calidad frente a FP32 (KL de 0,01499 en WikiText-2 y 0,03602 en chat), aceptable para tareas cortas pero no despreciable en generación larga.
- El ejemplo de uso fija `--ctx 512`; el contexto máximo real del modelo base no se detalla en la información disponible, por lo que no debe asumirse una ventana mayor sin verificar.
- Modelo de 0,6B parámetros: capacidad limitada de razonamiento, matemáticas y código en comparación con modelos de mayor tamaño; riesgo de alucinación inherente a modelos pequeños.
- No se documentan sesgos conocidos ni evaluación multilingüe en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto se declara comunidad independiente y no afiliado a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La comprobación de respuestas greedy es de 22/33, es decir, un tercio de las respuestas evaluadas no coinciden con la referencia; conviene validar en el caso de uso concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1/blob/main/BENCHMARKS.md
- Licencia Apache 2.0 (referenciada): https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1/blob/main/LICENSE
- NOTICE (referenciado): https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1/blob/main/NOTICE
