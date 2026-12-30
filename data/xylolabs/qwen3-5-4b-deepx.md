# Xylolabs/Qwen3.5-4B-DEEPX

## Resumen

Xylolabs/Qwen3.5-4B-DEEPX es una compilación de grafos DXNN del modelo multimodal Qwen/Qwen3.5-4B, preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. No es un modelo entrenado desde cero: se trata de una cuantización concreta (decodificador de texto en 6 bits y codificador visual en 8 bits) del checkpoint base de Qwen, empaquetada como 128 grafos de decodificación y 99 grafos para el codificador de visión de 448x448.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo vision-language de 4.000 millones de parámetros íntegramente en una NPU de borde con solo 2,96 GiB de DRAM asignada en el dispositivo. El resultado publicado es de 10,85 tokens por segundo en generación de texto y unos 190 ms de latencia de NPU para codificar una imagen de 448x448, con una degradación muy contenida frente a FP32 (KL de 0,0100 y 96,4 % de coincidencia top-1 sobre WikiText-2).

La ficha está orientada a desarrolladores que evalúan despliegue en hardware de borde. El modelo mantiene la licencia Apache 2.0 del original y se publica como proyecto comunitario independiente, sin afiliación con DEEPX Co., Ltd.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto y codificador de visión) del modelo base Qwen/Qwen3.5-4B, compilado a grafos DXNN para NPU DX-M1 |
| Parametros totales | 4B (según el identificador y la referencia al modelo base Qwen3.5-4B; el desglose exacto entre texto y visión no está publicado en la model card) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible como límite máximo; los ejemplos y benchmarks usan ventanas de 128 a 512 tokens |
| Tipos de cuantizacion | Decodificador de texto en 6 bits; codificador de visión en 8 bits (grafos DXNN) |
| Idiomas soportados | No declarados en la metadata (`language` no disponible); la model card cita evaluación en inglés y coreano (33 ítems EN/KO) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | Grafos DXNN empaquetados para `dx-open-runtime` (repositorio de 7,5 GB, directorios `pack/`, `graphs/` y `vision/`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint Qwen/Qwen3.5-4B en su revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, convertido a grafos DXNN ejecutables sobre la NPU DX-M1. El decodificador de texto se reparte en 128 grafos cuantizados a 6 bits que caben en 2,96 GiB de DRAM en la NPU (2,98 GiB cuando se habilita `--prefill`). El codificador de visión se reparte en 99 grafos cuantizados a 8 bits para entradas de 448x448 y ocupa 322 MiB. El proyecto procede del repositorio `XylolabsInc/tensix-bfp-gptq`, lo que apunta a una pipeline de cuantización GPTQ sobre el modelo base.

Los datos de entrenamiento no aplican a esta publicación, al ser una conversión de un modelo ya entrenado por Qwen. La model card no detalla el corpus original ni el proceso de alineación del base. En cuanto a innovación técnica, la aportación real es el pipeline de compilación a DXNN y el soporte de decodificación con `--prefill` y `--embeds` en el runtime: la codificación de imagen se integra en la decodificación de texto mediante `--splice-token 248056`, inyectando los embeddings del codificador de visión en la secuencia del decodificador.

## Capacidades

- Generación de texto en el decodificador cuantizado a 6 bits, con una calidad muy cercana a FP32 en la evaluación publicada.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): el modelo recibe una imagen de 448x448 junto con un prompt de texto.
- Soporte de prompts con etiquetas think: el quickstart incluye el segmento de etiquetas think en la plantilla de chat y la evaluación de respuestas se hace sobre la salida final.
- Multiproceso en CPU con `--threads` y uso de `--fast-math` para acelerar la inferencia.
- Ejecución íntegra en NPU DX-M1, sin requerir GPU en el host.
- No se declaran capacidades de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- Cobertura multilingüe evaluada en inglés y coreano (33 ítems); no consta una lista oficial de idiomas soportados.

## Casos de uso

- Inferencia de visión-lenguaje en dispositivos de borde: el modelo cabe en 2,96 GiB de DRAM del DX-M1 y en 322 MiB para el codificador visual, lo que permite describir o responder preguntas sobre imágenes directamente en una NPU de bajo consumo sin servidor remoto.
- Clasificación y etiquetado de imágenes en línea de producción: la codificación de una imagen de 448x448 consume 190 ms de NPU, un coste compatible con inspección visual automatizada en cadena de montaje.
- Asistentes de texto en terminal con ventana corta: con prompts de 128 a 512 tokens y 10,85 tok/s, encaja en tareas de resumen, extracción de campos o respuesta a preguntas sobre documentos breves.
- Prototipado en entornos con restricciones de presupuesto eléctrico: la inferencia en DX-M1 evita GPU dedicada y permite desplegar en mini-PC o cajas industriales con slot M.2 PCIe 3.0 x4 (configuración usada en los benchmarks).
- Validación de modelos cuantizados en pipelines internos: los datos de KL (0,0100) y top-1 (96,4 %) permiten usar el paquete como referencia para comprobar que la cuantización de un modelo base no degrada las respuestas antes de llevar la variante a producción.
- Investigación sobre cuantización post-entrenamiento en NPUs: el repositorio `tensix-bfp-gptq` y el runtime público permiten reproducir el proceso de compilación de Qwen a 6 y 8 bits y medir impacto frente a FP32.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificación de texto | 10,85 tok/s (92,2 ms/tok) | DX-M1 M.2, PCIe 3.0 x4, Ryzen 5 9600X, `dxm1-open 3.2.2`, prompt WikiText-2 de 128 tokens + 32 tokens codiciosos, `--fast --spin-us 2000 --fast-math`, mediana de 5 ejecuciones en frío |
| Primer token con `--prefill` | 1.583 ms | `dxm1-open 3.2.3`, firmware 2.8.1, mediana de 2 ejecuciones, 128 tokens de prompt |
| Primer token sin `--prefill` | 10.476 ms | Comparativa publicada en la model card |
| Primer token (referencia DEEPX) | 1.113 ms | Valor de referencia externo citado por la model card |
| Huella del decodificador en NPU | 2,96 GiB (128 grafos); 2,98 GiB con `--prefill` | Medición de DRAM del dispositivo |
| Calidad frente a PyTorch FP32 (WikiText-2) | KL 0,0100 / top-1 96,4 % / top-5 99,5 % | 6 ventanas de WikiText-2, 512 tokens de prompt + 32 de continuación |
| Acierto en tareas de respuesta | 29/33 ítems (EN/KO), 29/33 en FP32, sin pérdida | Comparación directa con FP32 |
| Codificador de visión (448x448) | 190 ms en NPU / 1,27 s de pared, 322 MiB, coseno 0,986-0,988 | 99 grafos en `vision/` |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Dispositivo objetivo obligatorio: NPU DEEPX DX-M1, ejecutada como módulo M.2 con enlace PCIe 3.0 x4.
- Memoria en NPU: 2,96 GiB para los 128 grafos del decodificador de texto (2,98 GiB con `--prefill`) y 322 MiB para el codificador visual, que pueden repartirse en distintos instantes de ejecución.
- Sistema operativo: Ubuntu 26.04 x86-64 con soporte AVX2/FMA y `dxm1-open` (la model card cita `dxm1-open 3.2.2` y `3.2.3`, firmware 2.8.1).
- CPU del host: el benchmark se hizo con un Ryzen 5 9600X; el runtime acepta `--threads 4` en el ejemplo de inicio rápido.
- No es un modelo desplegable en GPU consumer ni en CPU aislada: los artefactos son grafos DXNN exclusivos para la NPU y no hay peso estándar ni GGUF en el repositorio.
- Opciones de despliegue: `dx-open-runtime` v0.7.4 (disponible como instalación precompilada) y el paquete `hf download` de Hugging Face Hub; no consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 10,85 tok/s de decodificación de texto, 1.583 ms hasta el primer token con prellenado y 190 ms de NPU por imagen 448x448.
- Aviso de versión: uno de los benchmarks se midió con una compilación de desarrollo de `dx-open-runtime` v0.1.0, no con la versión release v0.7.4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-DEEPX | 4B | no disponible (evaluado a 128-512 tokens) | Apache 2.0 | NPU DEEPX DX-M1, `dx-open-runtime` | Grafos DXNN a 6 bits (texto) y 8 bits (visión); 10,85 tok/s en DX-M1 |
| Qwen/Qwen3.5-4B | 4B | no disponible | Apache 2.0 | GPU, CPU, cuantizaciones estándar (safetensors) | Modelo base original; referencia FP32 usada en la evaluación (KL 0,0100 frente a la versión DXNN) |
| Versiones cuantizadas genéricas del mismo base (GGUF, AWQ, GPTQ) | 4B | dependen del runtime | Apache 2.0 | llama.cpp, vLLM, TGI, Ollama | No se dispone de una comparación publicada con esta variante en la información proporcionada |

No hay comparativas de rendimiento publicadas frente a otros modelos de la misma categoría beyond la referencia FP32 del propio base.

## Limitaciones y advertencias

- Canal de despliegue cerrado: los artefactos solo funcionan en NPU DEEPX DX-M1 mediante `dx-open-runtime`; no son compatibles con CUDA, ROCm ni con runtimes estándar de la comunidad.
- El repositorio tiene 7,5 GB, pero es un conjunto de grafos, no de pesos en safetensors: no se puede cargar con `transformers`, `llama.cpp` ni cargadores genéricos.
- La ventana de contexto máxima no está documentada; los ejemplos de la model card usan 128 y 512 tokens, por lo que no conviene asumir ventanas largas.
- Los idiomas no están declarados oficialmente; la evaluación multilingüe se limita a 33 ítems en inglés y coreano, lo que no garantiza cobertura del castellano.
- La cuantización a 6 bits del decodificador introduce una degradación medible frente a FP32 (KL 0,0100), pequeña pero explícita, y no hay una evaluación de tareas complejas de razonamiento o código.
- El modelo vision-language usa una entrada fija de 448x448; las imágenes se reescalan y pueden perder detalle en tareas que requieran lectura de texto pequeño.
- Uno de los benchmarks se midió con una compilación de desarrollo de `dx-open-runtime` v0.1.0, distinta de la release v0.7.4 del quickstart; los tiempos pueden variar.
- El firmware y la versión de `dxm1-open` son dependencias sensibles (se citan 2.8.1, 3.2.2 y 3.2.3 en distintos resultados).
- Riesgo de alucinación inherente al modelo base; no se publica tasas de veracidad ni filtros de seguridad.
- Licencia Apache 2.0, compatible con uso comercial siempre que se conserve la atribución y el NOTICE correspondiente.
- Proyecto comunitario independiente: no está respaldado por DEEPX Co., Ltd., cuyas marcas se mencionan únicamente a título descriptivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-DEEPX
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación v0.7.4: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia comunitaria DEEPX sobre prellenado: https://community.deepx.ai/t/88
- Documento de comparativas y layout completo: BENCHMARKS.md (incluido en el repositorio de la model card)
