# Xylolabs/Pebble-10M-Chat-Tenstorrent-Tensix

## Resumen

Pebble-10M-Chat-Tenstorrent-Tensix es una exportación cuantizada en formatos de bloque Tenstorrent Tensix (`bfloat8_b` y `bfloat4_b`) del modelo de chat basically-ai/Pebble-10M-Chat, un modelo autorregresivo híbrido de arquitectura Mamba2/Transformer de aproximadamente 10 millones de parámetros (11M según el empaquetado). Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y su propósito es ofrecer pesos empaquetados por tiles listos para el stack Tensix (Blackhole/Wormhole) sin perder fidelidad respecto al checkpoint original.

El modelo base combina bloques Mamba2 con bloques de atención en un patrón repetido 3:1 (6 capas Mamba2 y 2 de atención, 8 capas en total, dimensión oculta 384) y fue preentrenado con unos 25.000 millones de tokens y ajustado con SFT sobre 250 millones de tokens de smol-smoltalk. Su contexto es de solo 512 tokens y su vocabulario de 2.048 tokens (BPE a nivel de byte personalizado), lo que lo sitúa como un modelo experimental de escala muy reducida, útil para validar pipelines de cuantización y despliegue en hardware, no para tareas de producción generales.

La relevancia de esta ficha radica en que documenta un caso concreto de cuantización por bloques para aceleradores Tensix con métricas de paridad de pesos medidas (PCC mínimo de 0,999930 en bfp8 y 0,992567 en bfp4), además de servir como referencia de cómo se empaquetan matrices lineales alineadas a tiles de 32 elementos y qué capas quedan sin cuantizar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención) |
| Parámetros totales | ~10M en el modelo base; 11M según el empaquetado Tensix |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | `bfloat8_b` (`bfp8-packed/`, 28,82 MB) y `bfloat4_b` (`bfp4-packed/`, 26,17 MB), empaquetado por tiles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados por tiles Tensix; el modelo base usa safetensors con código de arquitectura personalizado |

Datos adicionales del modelo base: dimensión oculta 384, 8 capas (6 Mamba2 y 2 de atención), vocabulario de 2.048 tokens con BPE a nivel de byte personalizado, precisión fp32 en pesos maestros con autocast bf16.

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que intercala bloques de espacio de estados Mamba2 con bloques de atención en una proporción 3:1. Esta combinación busca la eficiencia de los modelos de espacio de estados en el procesamiento secuencial junto con la capacidad de recuperación de los mecanismos de atención. El entrenamiento utilizó un esquema de optimizadores dividido: Muon para los pesos ocultos bidimensionales y AdamW para embeddings, normas y escalares, con pesos maestros en fp32 y autocast en bf16.

El preentrenamiento consumió aproximadamente 25.000 millones de tokens distribuidos en seis fuentes: FineWeb-Edu (7,50 mil millones, 30%), DCLM (5,00 mil millones, 20%), Cosmopedia-v2 (3,75 mil millones, 15%), FineMath-4+ (3,75 mil millones, 15%), FinePhrase (3,00 mil millones, 12%) y NPset (2,00 mil millones, 8%). Posteriormente se aplicó SFT con 250 millones de tokens procedentes de smol-smoltalk.

La variante Tensix de Xylolabs cuantiza 14 matrices lineales de Mamba2 y atención alineadas a tiles de 32 elementos, dejando sin cuantizar los embeddings (`wte`, `lm_head`), las normas, los pesos de conv1d y las capas `in_proj` de Mamba2 no alineadas a 32. La paridad de pesos medida en CPU con PyTorch 2.15.0 frente al checkpoint original es de PCC mínimo 0,999930 y PCC medio 0,999969 con error relativo L2 medio de 0,00773 en bfp8; en bfp4, PCC mínimo 0,992567, PCC medio 0,993568 y error relativo L2 medio de 0,11316.

## Capacidades

- Generación de texto autorregresiva en modo chat, con ajuste SFT sobre smol-smoltalk.
- Razonamiento básico y respuesta a preguntas de opción múltiple en formato zero-shot.
- Aritmética elemental limitada (evaluada en ArithMark-2.0 y ArithMark-3.0).
- Capacidad multilingüe: no disponible; el vocabulario de 2.048 tokens y el dataset mayoritariamente en inglés sugieren un alcance muy restringido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución en aceleradores Tenstorrent Tensix mediante pesos empaquetados en bfp8 y bfp4.

## Casos de uso

- Validación de pipelines de cuantización Tensix: el modelo sirve como banco de pruebas de bajo coste para verificar el empaquetado por tiles, el desempaquetado con `tensix-bfp-gptq` y la paridad de pesos frente al checkpoint original antes de aplicar el mismo flujo a modelos mayores.
- Pruebas de integración en hardware Blackhole/Wormhole: con 28,82 MB en bfp8 y 26,17 MB en bfp4, cabe holgadamente en la memoria local de un núcleo Tensix y permite iterar rápidamente sobre kernels y drivers sin consumir recursos de modelos grandes.
- Investigación sobre arquitecturas híbridas Mamba2/atención: al ser un modelo de 10M con código de arquitectura abierto y licencia Apache-2.0, es adecuado para experimentos académicos sobre proporciones de bloques SSM frente a atención en escalas pequeñas.
- Evaluación comparativa de formatos de bloque (`bfloat8_b` frente a `bfloat4_b`): las métricas publicadas de PCC y error L2 permiten medir el impacto real de bajar de 8 a 4,5 bits por peso en un modelo completo y decidir el formato para modelos mayores.
- Generación de texto de dominio muy acotado con contexto corto: para tareas de completado o chat con prompts de menos de 512 tokens y vocabulario limitado, el modelo puede ejecutarse en GPUs de gama de entrada o en CPU para pruebas de humo.
- Docencia y formación en despliegue de modelos: su tamaño reducido y su dependencia de `trust_remote_code=True`, `causal-conv1d` y `mamba-ssm` lo convierten en un ejemplo práctico para enseñar carga de modelos con arquitecturas personalizadas y requisitos de kernels CUDA/Triton.

## Benchmarks y rendimiento

Resultados del modelo base Pebble-10M-Chat en evaluación zero-shot de opción múltiple:

| Benchmark | Precisión | Línea base aleatoria |
|---|---|---|
| PIQA | 51,41% | 50,00% |
| ARC-Easy | 26,09% | 25,00% |
| ARC-Challenge | 20,22% | 25,00% |
| HellaSwag | 25,30% | 25,00% |
| ArithMark-2.0 | 27,28% | 25,00% |
| ArithMark-3.0 | 27,50% | 25,00% |

Notas de evaluación: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en el split de entrenamiento por falta de un test adecuado. Los resultados se obtuvieron con evaluación zero-shot de opción múltiple y el modelo fue además ajustado con SFT.

Paridad de pesos de la variante Tensix frente al checkpoint upstream (14 matrices lineales empaquetadas, medida en CPU con PyTorch 2.15.0):

| Carpeta | Tamaño | Matrices empaquetadas | PCC mínimo de pesos | PCC medio de pesos | Error L2 relativo medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 28,82 MB | 14 | 0,999930 | 0,999969 | 0,00773 |
| `bfp4-packed/` | 26,17 MB | 14 | 0,992567 | 0,993568 | 0,11316 |

No se han publicado resultados de benchmarks de tarea (PIQA, ARC, etc.) para la variante cuantizada Tensix; solo se reporta paridad de pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cualquiera de los dos formatos empaquetados (28,82 MB en bfp8 y 26,17 MB en bfp4), más el overhead de activaciones y del runtime; el modelo base en bf16 ocupa aproximadamente 20-25 MB de pesos.
- GPU recomendadas: el modelo base requiere GPU con CUDA y kernels Triton para la implementación Mamba2; se recomienda Ampere o superior (RTX 30xx, A100, H100). La variante Tensix está pensada para aceleradores Tenstorrent Tensix (Blackhole/Wormhole).
- Cabe en cualquier GPU consumer con soporte CUDA Ampere o posterior; también es viable en CPU para verificación de pesos y pruebas de humo.
- Opciones de despliegue: el modelo base se carga con `transformers` usando `trust_remote_code=True` y requiere `causal-conv1d` y `mamba-ssm`. La variante Tensix se verifica y desempaqueta con `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify` y `unpack`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-10M-Chat-Tenstorrent-Tensix (esta ficha) | ~10-11M | 512 | Híbrida Mamba2/Transformer 3:1 | Apache-2.0 | Hugging Face, pesos Tensix bfp8/bfp4 |
| basically-ai/Pebble-10M-Chat | ~10M | 512 | Híbrida Mamba2/Transformer 3:1 | Apache-2.0 | Hugging Face, safetensors con código remoto |
| Modelos de ~10M en la familia Pythia (p. ej. pythia-14m) | ~14M | 2.048 | Transformer denso | Apache-2.0 | Hugging Face |
| Modelos de ~10M en la familia SmolLM | no disponible en el mismo rango | no disponible | Transformer denso | Apache-2.0 | Hugging Face |

La comparativa con alternativas concretas de la misma categoría no está respaldada por datos de benchmarks en la información proporcionada; las filas de Pythia y SmolLM se incluyen solo como referencia de familia y no deben interpretarse como una comparación medida.

## Limitaciones y advertencias

- Rendimiento muy cercano a la línea base aleatoria en todos los benchmarks publicados (PIQA 51,41% frente a 50,00%; HellaSwag 25,30% frente a 25,00%; ARC-Challenge 20,22% por debajo del 25,00% aleatorio), lo que indica una capacidad de razonamiento y conocimiento muy limitada.
- Riesgo alto de alucinación y de respuestas incoherentes en preguntas abiertas; no es adecuado para producción sin validación humana.
- Contexto de solo 512 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Vocabulario de 2.048 tokens con BPE a nivel de byte propio, lo que limita la cobertura multilingüe y la eficiencia en textos no ingleses.
- ArithMark-2.0 y ArithMark-3.0 se evaluaron en el split de entrenamiento, por lo que sus cifras pueden estar sesgadas al alza.
- La variante Tensix solo cuantiza 14 matrices lineales; embeddings, normas, conv1d y capas `in_proj` no alineadas a 32 permanecen sin cuantizar, lo que reduce el ahorro real de memoria frente al modelo base.
- El formato `bfloat4_b` introduce un error relativo L2 medio de 0,11316, sustancialmente mayor que el 0,00773 de `bfloat8_b`; conviene validar la calidad de salida antes de usarlo.
- El modelo base requiere `trust_remote_code=True` y kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`), lo que añade riesgo de seguridad y dependencias específicas de GPU.
- Licencia Apache-2.0 permisiva para uso comercial, pero el proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al estar entrenado mayoritariamente con datos en inglés, es previsible un sesgo hacia ese idioma y su cultura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pebble-10M-Chat-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-10M-Chat
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/basically-ai/Pebble-10M-Chat/tree/112b13b067bfeb37cd8d3cb0d108135aa8071bc2
- Repositorio de la herramienta de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Documentos internos del repo citados en la model card: `BENCHMARKS.md`, `quant_report.json`, `MANIFEST`, `LICENSE`, `NOTICE` (disponibles en la raíz del repositorio de Hugging Face)
