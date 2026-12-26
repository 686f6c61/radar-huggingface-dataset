# Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tensix-BFP4-MLP es una cuantización del modelo de razonamiento microsoft/Phi-4-reasoning realizada por Xylolabs, empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo entrenado desde cero: se trata de una adaptación de pesos del Phi-4-reasoning original a formatos de bloque de punto flotante (block-floating-point) propietarios del ecosistema tt-metal/ttnn, con especial énfasis en comprimir las capas MLP a `bfloat4_b` y la atención a `bfloat8_b`, dejando el resto en `bf16`.

El problema que resuelve es la ejecución eficiente de un modelo de razonamiento de gran tamaño sobre aceleradores Tenstorrent sin GPU convencionales, mediante tiles empaquetados del fabricante (`bfp4-packed/`) y una cadena de herramientas propia (`tensix-runner`, `tensix-kernels`, `tensix-bfp-gptq`). El repo ocupa 11,0 GB en formato empaquetado y reporta una divergencia media KL de 0,01581 respecto a BF16 sobre 14.528 posiciones de evaluación.

Es relevante ahora porque amplía el soporte de modelos de razonamiento de última generación fuera del ecosistema CUDA, con datos de rendimiento medidos en Blackhole (1.587 tok/s de prefill y 38,85 tok/s de decode con un chip) y una licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Phi-4-reasoning) con cuantizacion block-floating-point para Tensix; MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16 |
| Parametros totales | No disponible en la informacion proporcionada (repo de 11,0 GB empaquetado) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP) y BFP8 (bfloat8_b en atencion), resto bf16; formato empaquetado `bfp4-packed/` con opcion de desempaquetado a BF16 |
| Idiomas soportados | Ingles (declarado `en` en la model card; la evaluacion KL incluye texto en coreano e ingles) |
| Licencia | MIT |
| Formato de pesos | Tensix packed tiles (`bfp4-packed/`) y BF16 tras desempaquetado; safetensors en el repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base microsoft/Phi-4-reasoning, un transformer denso orientado a razonamiento. La contribución de Xylolabs no es de entrenamiento desde cero, sino de cuantización: aplica esquemas block-floating-point propietarios inspirados en GPTQ (`tensix-bfp-gptq`) para mapear los pesos a los formatos numéricos nativos de los cores Tensix. En concreto, las capas MLP se almacenan como `bfloat4_b`, las de atención como `bfloat8_b` y el resto permanece en `bf16`, lo que reduce el peso empaquetado a 11,042 GB.

La model card reporta una divergencia media de KL de 0,01581 frente a BF16, medida sobre 14.528 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), y confirma que la decodificación greedy de 32 tokens coincide con transformers (32/32, PCC por capa >= 0,999992). No se documentan detalles sobre datos de entrenamiento, RLHF/DPO ni innovaciones de arquitectura más allá de la cuantización, ya que estos corresponden al modelo base y no se describen en la información disponible.

## Capacidades

- Generación de texto con razonamiento multi-paso, heredada del modelo base Phi-4-reasoning.
- Razonamiento matemático y de sentido común (capacidad esperada del modelo base; no se detallan benchmarks en la información disponible).
- Generación y análisis de código (capacidad esperada del modelo base).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: declarado solo inglés; la evaluación incluye texto en coreano pero no se declara soporte oficial.
- Capacidad especial: formato cuantizado optimizado para NPU Tenstorrent Tensix (Wormhole, Blackhole), con tiles empaquetados y kernels específicos.

## Casos de uso

- **Inferencia en hardware Tenstorrent en producción**: desplegar Phi-4-reasoning sobre TT-QuietBox 2 (Blackhole) usando `tensix-runner` y los tiles `bfp4-packed/`, con throughput medido de hasta 78,86 tok/s de decode con 4 chips.
- **Razonamiento en entornos sin GPU CUDA**: organizaciones con aceleradores Tenstorrent que necesitan ejecutar un modelo de razonamiento de última generación sin depender de NVIDIA.
- **Evaluación de cuantización block-floating-point**: investigadores que comparan el impacto de BFP4/BFP8 frente a BF16 usando la métrica KL reportada y los scripts de `tensix-bfp-gptq`.
- **Asistentes de razonamiento en inglés de baja latencia energética**: con 2,194 J/tok en un chip Blackhole, adecuado para cargas donde la eficiencia energética es crítica.
- **Prototipado con agentes de código**: la model card incluye un flujo de "quickstart with agents" para que un agente de programación descargue y ejecute el modelo con `tensix-runner`.
- **Desempaquetado a BF16 para pipelines estándar**: usar `tensix-bfp-gptq` para obtener pesos BF16 y ejecutarlos en transformers, vLLM u otros runners convencionales.
- **Investigación en formatos numéricos de bajo bit**: análisis de cómo se comporta un modelo de razonamiento con MLP en 4 bits de bloque y atención en 8 bits.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decode trazado simple (MTP desactivado), según la model card:

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,01581 |
| Posiciones evaluadas | 14.528 (WikiText-2 test y Wikipedia en coreano) |
| Coincidencia greedy-32 | 32/32 (PCC por capa >= 0,999992) |
| Tamano empaquetado | 11,042 GB |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Hardware objetivo**: NPU Tenstorrent Tensix, modelos Wormhole y Blackhole (TT-QuietBox 2), con límite de placa de 180 W en Blackhole p300c.
- **Tamaño de pesos**: 11,0 GB empaquetado (BFP4 MLP, BFP8 atención, resto bf16); el tamaño tras desempaquetado a BF16 no está indicado en la información disponible.
- **VRAM**: no aplica directamente al ser ejecución sobre NPU Tensix; no se proporciona estimación de memoria para GPU convencional.
- **GPU consumer**: no disponible; el paquete está diseñado para NPUs Tenstorrent, no para GPU escalables.
- **Opciones de despliegue**: `tensix-runner` + `tensix-kernels` sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq` para ejecutar en transformers u otros runners.
- **Latencia y throughput**: ver tabla de benchmarks (38,85 a 78,86 tok/s de decode según número de chips; 1.587 a 4.198 tok/s de prefill).
- **Requisitos de software**: versión de `tensix-runner` posterior a 2026-12-16 (para 2 y 4 chips) y `tensix-kernels` posterior a 2026-12-14.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP | No disponible | No disponible | 38,85-78,86 tok/s decode en Blackhole; KL 0,01581 vs BF16 | MIT | Hugging Face, solo Tensix |
| microsoft/Phi-4-reasoning (base) | No disponible | No disponible | Referencia BF16; no se publican cifras en esta ficha | MIT | Hugging Face, transformers |
| Otras cuantizaciones de Phi-4-reasoning (GPTQ/AWQ/GGUF) | No disponible | No disponible | No disponible en esta información | Variable | No disponible en esta información |

La información disponible no permite comparar con alternativas cuantizadas de forma cuantitativa; el único dato objetivo es el rendimiento en hardware Blackhole y la divergencia KL frente al base.

## Limitaciones y advertencias

- **Alcance de hardware restringido**: los tiles `bfp4-packed/` solo se ejecutan en NPU Tensix (Wormhole/Blackhole) con `tensix-runner` y `tensix-kernels`; no son directamente usables en GPU o CPU sin desempaquetar a BF16.
- **Idioma**: el modelo se declara solo para inglés (`language: [en]`); aunque la evaluación KL incluye texto coreano, no hay garantía de calidad multilingüe.
- **Pérdida de fidelidad por cuantización**: KL media de 0,01581 frente a BF16, con MLP a 4 bits de bloque, implica degradación frente al modelo original; no se publican benchmarks de tarea para cuantificar el impacto en razonamiento o código.
- **Riesgo de alucinación**: heredado del modelo base Phi-4-reasoning; no se documenta mitigación específica en la información disponible.
- **Sesgos**: no se documentan sesgos específicos en la model card.
- **Longitud de contexto y vocabulario**: no disponibles en la información proporcionada, lo que impide verificar compatibilidad con casos que requieran contexto largo.
- **Proyecto comunitario**: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- **Licencia MIT**: permite uso comercial, pero se recomienda revisar `NOTICE` por las modificaciones introducidas y citar microsoft/Phi-4-reasoning.
- **Versiones de software sensibles**: el rendimiento y la coincidencia 32/32 se midieron con versiones concretas de `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0; otras versiones pueden cambiar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/phi-4-reasoning-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Modelo alternativo citado en quickstart: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
