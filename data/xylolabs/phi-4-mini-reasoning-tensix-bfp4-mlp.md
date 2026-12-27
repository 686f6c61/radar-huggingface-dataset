# Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tensix-BFP4-MLP es una exportación cuantizada del modelo de razonamiento microsoft/Phi-4-mini-reasoning, publicada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent. El artefacto emplea formato de bloque de coma flotante (block floating point) con empaquetado en tiles de Tensix: las capas MLP se almacenan en `bfloat4_b`, la atención en `bfloat8_b` y el resto en `bf16`. El repositorio ocupa 4,689 GB en la carpeta `bfp4-packed/`.

El objetivo no es ofrecer una versión genérica de Phi-4-mini-reasoning, sino una versión ejecutable sobre aceleradores Blackhole de Tenstorrent mediante el runtime `tensix-runner` (versión 0.2.0 o superior). La degradación medida respecto al modelo original es de un KL medio de 1,1629 sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano).

Es relevante ahora porque demuestra un flujo completo de cuantización a 4 y 8 bits por bloques para hardware no-GPU (NPU), con mediciones de rendimiento y consumo energético publicadas sobre chips Blackhole p300c: 117,64 tok/s en decodificación con un chip, 77,2 W y 0,653 J/token en el caso de un solo chip con `bfp4-packed`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de razonamiento (modelo base microsoft/Phi-4-mini-reasoning); cuantización block floating point con tiles de Tensix |
| Parámetros totales | No disponible en la información proporcionada |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`; empaquetado en tiles Tensix (`bfp4-packed/`); conversión a `bf16` mediante `python -m tensix_bfp.packed unpack` y GPTQ en el repositorio `tensix-bfp-gptq` |
| Idiomas soportados | Inglés (declarado en model card y tags); las mediciones de KL incluyen también coreano |
| Licencia | MIT |
| Formato de pesos | Safetensors empaquetados en la carpeta `bfp4-packed/` con layout de tiles Tensix; no es un GGUF estándar ni safetensors estándar de Transformers sin convertir |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `microsoft/Phi-4-mini-reasoning`, un transformer orientado a razonamiento multi-paso. Xylolabs no ha reentrenado el modelo: aplica una cuantización block-floating-point con GPTQ (proyecto `tensix-bfp-gptq`) y reempaqueta los pesos en el layout de tiles que consumen las NPU Tensix a través de `tt-metal`, `ttnn` y `tt-forge`. Los tensores de las capas MLP se guardan en `bfloat4_b` y los de atención en `bfloat8_b`; el resto de parámetros permanecen en `bf16`.

La carpeta pública incluye un `BENCHMARKS.md` con las tablas completas de fidelidad. En el fragmento de model card se reporta un KL medio de 1,1629 medido sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). También se documenta paridad de decodificación greedy 32/32 en un chip, y equivalencia entre modo eager y traced 32/32 con un PCC mínimo por capa de 0,999986 en configuraciones de 2 y 4 chips, sobre `ttnn 0.83.0`.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (etiquetas think) heredado del modelo base.
- Razonamiento multi-paso y matemático para tareas de tipo chain-of-thought, limitado por el contexto real del modelo base (no publicado en la información disponible).
- Generación de código y resolución de problemas algorítmicos, como capacidades del modelo base; no se reportan benchmarks específicos en este artefacto.
- Ejecución en NPU Tenstorrent Blackhole mediante `tensix-runner` y `ttnn`.
- Importación a Transformers tras desempaquetar a `bf16` con la herramienta `tensix_bfp.packed unpack`.
- No se documenta tool calling, function calling, agentes, visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Inferencia de razonamiento en NPU Tenstorrent para entornos experimentales: desplegar `tensix-runner run` sobre chips Blackhole p300c y obtener decodificación a 117,64 tok/s con un chip, 77,2 W y 0,653 J/token, adecuado para prototipos con presupuesto energético controlado.
- Evaluación de cuantización a 4 y 8 bits por bloques: usar el KL medio (1,1629 sobre 16.192 posiciones) como línea base y comparar contra futuras variantes de `bfloat4_b` / `bfloat8_b` con el mismo protocolo.
- Investigación en hardware alternativo a GPU: comparar rendimiento y consumo energético frente a implementaciones en GPU o CPU, explotando la escalabilidad de 1 a 4 chips documentada (117,64 → 135,20 tok/s en tg128).
- Servicio local de asistencia técnica en inglés con razonamiento explícito: aprovechar el modo think del modelo base para tareas de depuración o explicación de conceptos, siempre que el caso no exija más del contexto del modelo original.
- Banco de pruebas de pipelines `ttnn`/`tt-forge`: validar integraciones de modelos cuantizados en `ttnn 0.83.0` usando `bfp4-packed` como artefacto de referencia con paridad greedy verificada (32/32).
- Prototipado de flujos GPTQ para NPU: reutilizar `tensix-bfp-gptq` y `tensix_bfp.packed unpack` como plantilla para portar otros modelos de razonamiento a Tensix y medir pérdida de KL antes de publicación.

## Benchmarks y rendimiento

Rendimiento medido por Xylolabs en chips Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `--kernels` con trazado, `ttnn 0.83.0`). Los datos provienen del fragmento de model card:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Consumo (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Fidelidad:

| Métrica | Valor |
|---|---|
| KL medio (16.192 posiciones, inglés + coreano) | 1,1629 |
| Paridad greedy 1 chip | 32/32 |
| Paridad eager vs traced | 32/32 en 2 y 4 chips, PCC mínimo por capa 0,999986 |
| Tamaño de la carpeta `bfp4-packed/` | 4,689 GB |

En la información disponible no se incluyen resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) para este artefacto ni para el modelo base.

## Requisitos de hardware

- Hardware específico: chips Tenstorrent Blackhole (p300c). Los datos de rendimiento se midieron en TT-QuietBox 2.
- Software: `tensix-runner` v0.2.0 o superior; `ttnn 0.83.0`, `tt-metal`, `tt-forge`.
- Decodificación medida por chip: 117,64 tok/s (1 chip), 123,62 tok/s (2 chips), 135,20 tok/s (4 chips) en tg128 con `bfp4-packed`.
- Consumo medido: 77,2 W (1 chip), 130,7 W (2 chips), 209,9 W (4 chips).
- Eficiencia energética: 0,653 J/token con un chip; 1,242 J/token con cuatro chips.
- Despliegue en GPU/CPU: no está documentado en la información disponible; para usarlo en Transformers es obligatorio desempaquetar a `bf16` con `tensix_bfp.packed unpack`, lo que requiere reecoger la carpeta `bfp4-packed/` (4,689 GB) y espacio adicional en disco.
- VRAM estimada: no disponible en la información proporcionada. No se infiere a partir del tamaño del repositorio.
- Rendimiento y latencia en GPU convencional: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del artefacto | Licencia | Hardware objetivo | Rendimiento documentado |
|---|---|---:|---|---|---|
| Phi-4-mini-reasoning-Tensix-BFP4-MLP | Cuantizado (bfloat4_b/bfloat8_b, tiles Tensix) | 4,689 GB | MIT | NPU Tenstorrent Blackhole | 117,64 tok/s tg128 en 1 chip; KL 1,1629 |
| microsoft/Phi-4-mini-reasoning | Base en punto flotante | No disponible | MIT | GPU/CPU (Transformers) | No disponible en la información proporcionada |
| Alternativas cuantizadas (GPTQ/AWQ/GGUF) de Phi-4-mini-reasoning | Cuantizado genérico | No disponible | MIT | GPU/CPU | No disponible en la información proporcionada |

No se dispone de datos comparativos adicionales ni de otros modelos cuantizados específicos para Tensix en la información proporcionada.

## Limitaciones y advertencias

- La fidelidad relativa al modelo original es limitada: KL medio de 1,1629 sobre 16.192 posiciones. Antes de usarlo en producción conviene evaluar el impacto en tareas de razonamiento largas, no solo en perplejidad.
- Solo se declara inglés como idioma soportado en la model card, aunque las mediciones de KL incluyan coreano; no hay evaluación multilingüe publicada.
- El artefacto no es directamente ejecutable en GPU ni en Transformers sin desempaquetado a `bf16`; el requisito de `tensix-runner` v0.2.0+ y `ttnn 0.83.0` restringe su portabilidad.
- Los pesos están en layout de tiles Tensix, por lo que herramientas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI) no los consumen tal cual.
- Riesgo de alucinación inherente al modelo base y al modo de razonamiento; la cuantización puede aumentar errores en tareas sensibles a precisión numérica.
- El proyecto es independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero se debe citar a `microsoft/Phi-4-mini-reasoning` y mantener el `NOTICE` con los cambios.
- No se documentan longitudes de contexto, tool calling ni garantías de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks: `./BENCHMARKS.md` en el repositorio del modelo
