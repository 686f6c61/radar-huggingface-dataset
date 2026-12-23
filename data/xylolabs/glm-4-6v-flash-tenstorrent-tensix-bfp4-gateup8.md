# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 es una cuantización de los pesos del decodificador de texto del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el runtime tensix-runner. El paquete contiene únicamente los pesos del decodificador de texto y la cabeza LM en formato tile-packed para Tensix, no el modelo completo con torre de visión.

La cuantización emplea block floating point (BFP) con precisión mixta: atención y proyecciones down del MLP en `bfloat4_b` (con `bfloat8_b` en las capas 0-2), gate/up del MLP en `bfloat8_b` y el resto en `bf16`. El repositorio ocupa 9,4 GB y reporta una degradación media de KL de 0,02167 y un Top-1 del 92,8 % frente al modelo original en 16.256 posiciones de evaluación en inglés y coreano.

Su relevancia radica en que habilita la inferencia de un modelo vision-language en hardware Tenstorrent con un consumo medido de 50 W en una única chip Blackhole p300c, lo que lo convierte en una alternativa de bajo consumo para despliegues en el borde o en entornos con restricciones energéticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: zai-org/GLM-4.6V-Flash, multimodal image-text-to-text; este paquete solo incluye el decodificador de texto y la cabeza LM) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atención y MLP down, capas 0-2 en `bfloat8_b`), `bfloat8_b` (MLP gate/up), `bf16` (resto) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors tile-packed para Tenstorrent Tensix (`bfp4-mix-packed/`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base GLM-4.6V-Flash (número de capas, dimensión oculta, mecanismo de atención ni datos de entrenamiento). El paquete aquí descrito es una cuantización post-entrenamiento (GPTQ con block floating point) de los pesos del decodificador de texto y la cabeza LM, empaquetados en tiles nativos de Tensix para su carga directa en el runtime tensix-runner (v0.2.0 o superior).

La técnica de cuantización es BFP con precisión mixta: las proyecciones de atención y las proyecciones down del MLP se almacenan en `bfloat4_b` (con `bfloat8_b` en las tres primeras capas para preservar precisión), las proyecciones gate y up del MLP en `bfloat8_b`, y el resto de pesos en `bf16`. El proceso de cuantización se implementa en el repositorio tensix-bfp-gptq, que también permite desempaquetar a `bf16` para su uso con Transformers.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline declarado: image-text-to-text), aunque este paquete solo contiene los pesos del decodificador de texto y la cabeza LM, no la torre de visión.
- Capacidades multilingües en chino e inglés.
- Razonamiento multimodal heredado del modelo base GLM-4.6V-Flash (no verificable con los datos disponibles).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Ejecución en aceleradores Tenstorrent Tensix mediante tensix-runner, con paridad greedy 32/32 verificada frente al modelo de referencia en la ruta de texto.

## Casos de uso

- Inferencia de bajo consumo en el borde: el modelo se ejecuta en una única chip Tenstorrent Blackhole p300c con 50 W de consumo medido y 3,931 J/token, adecuado para despliegues donde la eficiencia energética es prioritaria.
- Servicio de chat de texto en inglés y chino: el decodificador de texto cuantizado mantiene un Top-1 del 92,8 % y KL medio de 0,02167 frente al original, suficiente para asistentes conversacionales en esos dos idiomas.
- Evaluación e investigación en hardware Tenstorrent: el paquete permite reproducir benchmarks de inferencia (pp512 de 3.934 tok/s, tg128 de 11,57 tok/s) en Blackhole y comparar configuraciones de cuantización BFP.
- Prototipado de pipelines multimodal en entornos con Transformers: desempaquetando los pesos a `bf16` con `tensix_bfp.packed unpack` se puede integrar el decodificador en un flujo estándar de Hugging Face para experimentar con el modelo base.
- Despliegue en clústeres TT-QuietBox 2: el modelo está empaquetado para tensix-runner v0.2.0+, lo que facilita su integración en nodos de inferencia Tenstorrent con múltiples chips.
- Generación de texto en contextos con ventana larga: los benchmarks muestran rendimiento estable entre d0 y d4096 (11,57 frente a 11,58 tok/s), lo que indica que la cuantización no degrada el throughput al aumentar la longitud de contexto evaluada.

## Benchmarks y rendimiento

Calidad de la cuantización (KL sobre 16.256 posiciones en inglés y coreano, WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mix-packed/` | Atención y MLP down `bfloat4_b` (`bfloat8_b` en capas 0-2); MLP gate/up `bfloat8_b`; resto `bf16` | 9,430 | 0,02167 | 92,8 |

Rendimiento en una chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación eager, ttnn 0.83.0, paridad greedy 32/32 en la ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-mix-packed/` | 1 | 3.934 | 11,57 | 11,58 | 50,0 | 3,931 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c y Wormhole), mediante el runtime tensix-runner v0.2.0 o superior.
- Tamaño del repositorio: 9,4 GB, correspondiente a los pesos empaquetados en `bfp4-mix-packed/`. No se dispone de estimación de VRAM porque el formato está diseñado para memoria de chip Tensix, no para GPU convencional.
- Consumo medido: 50 W en una chip Blackhole p300c (TDP de 180 W en el TT-QuietBox 2), con 3,931 J por token generado.
- Throughput medido: 3.934 tok/s en prefill (pp512) y 11,57-11,58 tok/s en generación (tg128) con una sola chip.
- Despliegue: tensix-runner (comando `tensix-runner run`) para ejecución nativa en Tensix; para Transformers es necesario desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; el paquete está empaquetado para Tensix y no está pensado para CUDA.
- Opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI): no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 (este) | No disponible | No disponible | MIT | Tenstorrent Tensix | Hugging Face, 40 descargas |
| zai-org/GLM-4.6V-Flash (modelo base) | No disponible | No disponible | MIT (según la model card) | GPU/CPU convencionales | Hugging Face |
| Otras cuantizaciones BFP para Tensix de Xylolabs | No disponible | No disponible | MIT | Tenstorrent Tensix | Model Zoo de Xylolabs |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Este paquete solo contiene los pesos del decodificador de texto y la cabeza LM; no incluye la torre de visión, por lo que no puede realizar tareas de imagen-a-texto de extremo a extremo sin el resto del modelo base.
- La cuantización introduce una degradación medible: KL medio de 0,02167 y Top-1 del 92,8 % frente al modelo original, evaluado únicamente en inglés y coreano.
- Los idiomas soportados declarados son chino e inglés; el resto de idiomas no está verificado.
- El modelo está empaquetado específicamente para Tenstorrent Tensix y requiere tensix-runner v0.2.0+; no es directamente utilizable en GPU NVIDIA o AMD sin desempaquetar a `bf16`.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; deben evaluarse con el modelo base zai-org/GLM-4.6V-Flash.
- La licencia MIT se hereda del modelo base según la model card original; los cambios de la cuantización se documentan en el archivo NOTICE.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.6v-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/BENCHMARKS.md (referenciado como ./BENCHMARKS.md en la model card)
