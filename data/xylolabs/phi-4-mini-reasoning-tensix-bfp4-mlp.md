# Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tensix-BFP4-MLP es una exportación cuantizada de microsoft/Phi-4-mini-reasoning preparada por Xylolabs para aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura y los pesos del original, pero reorganiza los tensores en "tiles" y aplica cuantización en bloque de punto flotante (block-floating-point): el bloque MLP en `bfloat4_b`, la atención en `bfloat8_b` y el resto en `bf16`.

El objetivo no es mejorar al modelo base, sino hacerlo ejecutable en NPUs de Tenstorrent mediante el runtime tensix-runner (v0.2.0 o posterior). El repositorio publica un único paquete `bfp4-packed/` de 4,689 GB, frente a los 4,7 GB del repo completo, con una divergencia media de KL de 1,1629 medida sobre 16.192 posiciones de texto en inglés y coreano.

Es relevante porque ofrece una alternativa de inferencia en hardware no GPU (Blackhole p300c, 180 W TDP) con cifras concretas: 5.876 tok/s de prefill y 117,64 tok/s de decodificación en un solo chip, y 135,20 tok/s en cuatro chips. La licencia es MIT, igual que el modelo base, y el proyecto es una iniciativa comunitaria sin afiliación con Tenstorrent Inc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base microsoft/Phi-4-mini-reasoning, con pesos empaquetados en tiles Tensix y cuantización block-floating-point |
| Parámetros totales | No disponible (recuento sin verificar; no inferir tamaño a partir de él) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` (tiles Tensix) |
| Idiomas soportados | `en` (según etiquetas y model card; los benchmarks KL incluyen también coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors, tile-packed (`bfp4-packed/`) para tensix-runner; desprecintable a `bf16` para Transformers |

## Arquitectura y entrenamiento

La ficha corresponde a una conversión de pesos, no a un entrenamiento nuevo. Se parte de microsoft/Phi-4-mini-reasoning y se reorganizan los tensores en el formato de tiles que esperan las unidades Tensix de Tenstorrent. La cuantización es por bloques en punto flotante: el bloque MLP se almacena en `bfloat4_b`, las proyecciones de atención en `bfloat8_b` y el resto de parámetros en `bf16`. No se han publicado detalles en la información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base usó RLHF o DPO.

Los artefactos se verificaron con paridad greedy de 32/32 en un chip, con coincidencia total entre modo eager y trazado en 2 y 4 chips, y un PCC mínimo por capa de 0,999986 en configuraciones 2c/4c. El paquete se ejecuta con tensix-runner v0.2.0 o superior y puede descomprimirse a `bf16` mediante `python -m tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq.

## Capacidades

- Generación de texto en inglés, con modo de razonamiento heredado del modelo base Phi-4-mini-reasoning (etiquetas think en la model card del original).
- Razonamiento y matemáticas de carácter encadenado, compatibles con el entrenamiento de razonamiento del modelo base.
- Generación de código, heredada de la familia Phi-4-mini.
- Despliegue en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner.
- Soporte de paralelismo tensorial TP2 y TP4 en Blackhole.
- Compatibilidad opcional con Transformers tras descomprimir a `bf16`.
- No se han publicado datos sobre tool calling, function calling, uso de agentes, visión o audio en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en NPU: ejecutar el modelo en chips Blackhole p300c de 180 W TDP, alcanzando 0,653 J/token en un solo chip, adecuado para entornos con restricciones energéticas.
- Servidores con aceleradores Tenstorrent: desplegar Phi-4-mini-reasoning sobre TT-QuietBox 2 con TP2 o TP4, escalando la decodificación de 117,64 a 135,20 tok/s.
- Prototipado de razonamiento local: usar el modo de razonamiento del modelo base para tareas de matemáticas o lógica en entornos aislados sin GPU.
- Evaluación de cuantización block-floating-point: medir el impacto de `bfloat4_b`/`bfloat8_b` frente a `bf16` con el KL de 1,1629 como referencia reproducible en WikiText-2 y Wikipedia en coreano.
- Investigación en hardware abierto: comparar el rendimiento de inferencia en Tensix frente a otras plataformas usando las métricas publicadas de prefill, decode y energía.
- Integración en pipelines de Transformers: descomprimir el paquete a `bf16` para reutilizar los pesos en entornos con transformers y validar la paridad con la versión empaquetada.
- Evaluación de despliegue multichip: comprobar cómo escala el throughput y el consumo con TP2 y TP4, incluyendo el aumento de energía por token (de 0,653 a 1,242 J/token).

## Benchmarks y rendimiento

| Folder | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Power (W) | Energy (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Mediciones sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode simple, kernels trazados, ttnn 0.83.0). Divergencia media de KL del paquete `bfp4-packed/`: 1,1629 sobre 16.192 posiciones de WikiText-2 y Wikipedia en coreano. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c; se menciona compatibilidad con Wormhole en las etiquetas), no GPUs convencionales.
- Repo de 4,7 GB; paquete `bfp4-packed/` de 4,689 GB. Tamaño de VRAM equivalente no disponible.
- Configuraciones validadas: 1, 2 (TP2) y 4 (TP4) chips Blackhole.
- Consumo medido: 77,2 W con 1 chip, 130,7 W con 2 y 209,9 W con 4.
- Runtime: tensix-runner v0.2.0 o superior; descarga con `hf download` y comando `tensix-runner run`.
- Despliegue alternativo: descomprimir a `bf16` con tensix-bfp-gptq y cargar con Transformers (requisitos de GPU no especificados).
- No cabe en GPU de consumo: no hay soporte documentado para CUDA ni ggml/GGUF.
- Latencia y throughput: ver tabla de benchmarks (5.876 tok/s de prefill en 1 chip; 117,64 a 135,20 tok/s de decode según número de chips).

## Comparativa con modelos similares

| Modelo | Formato / destino | Cuantización | Licencia | Throughput publicado |
|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP | Tile-packed safetensors para tensix-runner | `bfloat4_b` MLP, `bfloat8_b` atención, `bf16` resto | MIT | 5.876 tok/s prefill (1 chip), 117,64–135,20 tok/s decode |
| microsoft/Phi-4-mini-reasoning | Safetensors para Transformers/PyTorch | `bf16` (base) | MIT | No disponible en esta ficha |
| Otras cuantizaciones estándar de Phi-4-mini-reasoning (GPTQ, AWQ, GGUF) | GGUF / cuantizada para GPU o CPU | 4–8 bits (no verificado aquí) | MIT (heredada) | No disponible |

La comparativa detallada con otros modelos de la misma categoría no está disponible en la información proporcionada. La diferencia clave de esta variante es su destino de ejecución: Tensix en lugar de CUDA o CPU, y una cuantización block-floating-point propia del ecosistema tt-metal/ttnn.

## Limitaciones y advertencias

- La cuantización agresiva (`bfloat4_b` en el MLP) introduce divergencia: KL medio de 1,1629, lo que puede degradar la calidad respecto al modelo `bf16` original.
- Idiomas: la tarjeta etiqueta solo inglés; aunque los benchmarks de KL incluyen coreano, no hay declaración de soporte multilingüe general.
- No hay datos sobre tool calling, agentes, visión ni audio; no asumir estas capacidades.
- Longitud de contexto no disponible en esta ficha.
- El proyecto es comunitario y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El uso está restringido al runtime tensix-runner; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- La licencia MIT permite uso comercial, pero conviene citar microsoft/Phi-4-mini-reasoning y revisar LICENSE y NOTICE del repositorio.
- El modelo base puede presentar sesgos y alucinaciones habituales en modelos de razonamiento; no hay evaluación de seguridad publicada en esta información.
- El repo se actualizó el 2026-12-12 eliminando versiones previas y conservando solo `bfp4-packed/`; versiones anteriores no están disponibles.
- El ejemplo de descarga de la model card usa el nombre `Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix`, que no coincide con el ID del repositorio (`Phi-4-mini-reasoning-Tensix-BFP4-MLP`); hay que verificar la ruta real antes de ejecutar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks del repositorio: `BENCHMARKS.md` (relativo a la raíz del repo)
- Licencia y avisos: `LICENSE` y `NOTICE` en el repositorio
