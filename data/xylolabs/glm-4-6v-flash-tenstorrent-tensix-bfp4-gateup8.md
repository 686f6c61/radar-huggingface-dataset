# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 es una cuantización en bloque de punto flotante (block floating point) de los pesos del decodificador de texto del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs y empaquetada específicamente para el hardware Tensix de Tenstorrent (tt-metal, ttnn, tt-forge). El repositorio no contiene el modelo original completo: incluye únicamente los pesos del decodificador de texto y de la cabeza LM en formato `bfp4-mix-packed/`, mientras que el codificador de visión se omite. El objetivo es ejecutar el modelo sobre aceleradores Tenstorrent Blackhole/Wormhole mediante el runtime `tensix-runner`.

La cuantización emplea una mezcla de precisiones: atención y down-projection del MLP en `bfloat4_b` (con `bfloat8_b` en las capas 0-2), gate/up del MLP en `bfloat8_b` y el resto en `bf16`, todo empaquetado en tiles Tensix. El repositorio ocupa 9,4 GB y se distribuye bajo licencia MIT, heredada del modelo base. Es relevante porque permite desplegar un modelo visión-lenguaje de la familia GLM-4.6V sobre hardware no-NVIDIA con benchmarks medidos en un chip Blackhole p300c.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto cuantizado; el codificador de visión se omite en este repo) |
| Parametros totales | no disponible (el recuento del Hub no está verificado y no debe inferirse el tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atención y MLP down, capas 0-2 en `bfloat8_b`), `bfloat8_b` (MLP gate/up), `bf16` (resto) |
| Idiomas soportados | zh, en (según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-mix-packed/`) |
| Modelo base | zai-org/GLM-4.6V-Flash |
| Pipeline | image-text-to-text |
| Tamaño del repo | 9,4 GB |
| Runtime objetivo | tensix-runner (commit `fc5416c` o posterior), ttnn 0.83.0 |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, Wormhole) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.6V-Flash es un modelo multimodal de la familia GLM-4.6V, orientado a tareas image-text-to-text. Esta publicación de Xylolabs no entrena el modelo: aplica una cuantización post-entrenamiento en formato block floating point (BFP) con precisión mixta y empaqueta los pesos en tiles Tensix para su ejecución sobre tt-metal/ttnn. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

La innovación técnica destacable es el esquema de cuantización mixta: se mantienen en `bfloat4_b` las proyecciones de atención y la down-projection del MLP, se elevan a `bfloat8_b` las capas 0-2 y las proyecciones gate/up del MLP, y se conserva `bf16` en el resto. Según la model card, esta configuración alcanza un KL medio de 0,02167 y un Top-1 del 92,8 % sobre 16.256 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). El repositorio también permite desempaquetar los pesos a `bf16` para usarlos con Transformers mediante `python -m tensix_bfp.packed unpack` del proyecto tensix-bfp-gptq.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (el pipeline declarado es image-text-to-text; el codificador de visión no está incluido en este repositorio, por lo que la inferencia multimodal completa requiere el modelo base).
- Procesamiento de texto en chino e inglés.
- Ejecución sobre aceleradores Tenstorrent Tensix mediante tensix-runner, con paridad greedy 32/32 verificada en la ruta de texto.
- Compatibilidad con Transformers tras desempaquetar los pesos a `bf16`.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia de texto sobre hardware Tenstorrent: desplegar el decodificador de texto de GLM-4.6V-Flash en un chip Blackhole p300c usando tensix-runner, aprovechando el bajo consumo medido (50 W en decode) para entornos con restricciones energéticas.
- Evaluación de cuantización BFP: usar el repositorio como referencia para medir el impacto de la cuantización mixta `bfloat4_b`/`bfloat8_b` frente al modelo base en `bf16`, con métricas KL y Top-1 ya publicadas.
- Investigación en hardware alternativo: comparar throughput y eficiencia energética (3,931 J/tok en decode) frente a GPUs NVIDIA en cargas de generación de texto.
- Integración en pipelines de Transformers: desempaquetar los pesos a `bf16` y cargar el modelo en entornos estándar para tareas de generación de texto en chino e inglés.
- Prototipado de aplicaciones multilingües zh/en: generar respuestas y resúmenes en ambos idiomas sobre el decodificador de texto.
- Benchmarking de prefill: medir pp512 (3.934 tok/s en Blackhole p300c) para dimensionar cargas de procesamiento de prompts largos en despliegues sobre Tensix.
- Base para experimentos de cuantización: reutilizar el esquema de precisión mixta (atención y MLP down en `bfloat4_b`, gate/up en `bfloat8_b`) como punto de partida para cuantizar otros modelos de la familia GLM.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode eager simple, ttnn 0.83.0; paridad greedy 32/32, ruta de texto):

| Metrica | Valor |
|---|---|
| pp512 (tok/s) | 3.934 |
| tg128 d0 (tok/s) | 11,57 |
| tg128 d4096 (tok/s) | 11,58 |
| Potencia (W) | 50,0 |
| Energía (J/tok) | 3,931 |

Calidad de la cuantización (carpeta `bfp4-mix-packed/`):

| Metrica | Valor |
|---|---|
| Mean KL | 0,02167 |
| Top-1 (%) | 92,8 |
| Cobertura KL | 16.256 posiciones en inglés y coreano (WikiText-2, Wikipedia en coreano) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en aceleradores Tenstorrent Tensix, no en GPU. El tamaño del repositorio es de 9,4 GB.
- GPU recomendadas: no disponible; el formato empaquetado en tiles Tensix no es directamente ejecutable en GPU. Para GPU habría que desempaquetar a `bf16` y usar el modelo base.
- Hardware validado: un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP).
- Opciones de despliegue: tensix-runner (commit `fc5416c` o posterior) sobre tt-metal/ttnn 0.83.0; Transformers tras desempaquetar con tensix-bfp-gptq.
- Latencia y throughput: pp512 de 3.934 tok/s; decode de 11,57 tok/s a d0 y 11,58 tok/s a d4096; 50,0 W y 3,931 J/tok en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 (este) | no disponible | no disponible | Tenstorrent Tensix | MIT | Hugging Face (Xylolabs) |
| zai-org/GLM-4.6V-Flash (base) | no disponible | no disponible | GPU/CPU estándar | MIT | Hugging Face (zai-org) |
| Otras cuantizaciones de GLM-4.6V-Flash | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es frente al modelo base zai-org/GLM-4.6V-Flash, del que este repositorio es una cuantización: la model card reporta un KL medio de 0,02167 y un Top-1 del 92,8 % respecto al base en `bf16`. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio omite el codificador de visión: no permite inferencia multimodal completa por sí solo, pese a declarar el pipeline image-text-to-text.
- Los pesos están empaquetados en tiles Tensix y no son cargables directamente en Transformers sin desempaquetar a `bf16`.
- La cuantización `bfloat4_b` introduce pérdida de calidad medible (KL medio 0,02167, Top-1 92,8 %); no es equivalente al modelo base en `bf16`.
- Los benchmarks de rendimiento solo cubren la ruta de texto y un único chip Blackhole p300c con batch 1; no hay datos de otros hardware ni de batch mayor.
- Idiomas soportados limitados a chino e inglés según la model card.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia MIT se hereda del modelo base; los cambios respecto al original se listan en `NOTICE`.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8/blob/main/NOTICE
