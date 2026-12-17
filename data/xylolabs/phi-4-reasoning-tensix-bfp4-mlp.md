# Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tensix-BFP4-MLP es una cuantización de los pesos de microsoft/Phi-4-reasoning preparada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El paquete no es un modelo nuevo: mantiene la arquitectura y el comportamiento del Phi-4-reasoning original, pero reempaqueta los pesos en tiles Tensix con cuantización de bloque (block floating point) en `bfp4-packed/`, donde las capas MLP usan `bfloat4_b`, la atención usa `bfloat8_b` y el resto permanece en `bf16`.

El objetivo es ejecutar un modelo de razonamiento de la familia Phi-4 sobre NPUs Tenstorrent con el stack tt-metal/ttnn/tt-forge, reduciendo el peso empaquetado a 11,042 GB y manteniendo una divergencia media de KL de 0,01581 respecto a BF16 sobre 14.528 posiciones de texto en inglés y coreano. Incluye métricas de rendimiento y consumo en Blackhole (TT-QuietBox 2) con 1, 2 y 4 chips, lo que lo hace relevante para quienes despliegan inferencia local sobre hardware Tenstorrent en lugar de GPU.

La ficha se centra en el artefacto cuantizado y en su uso con `tensix-runner`; los datos de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/Phi-4-reasoning; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`; empaquetado en tiles Tensix |
| Idiomas soportados | Inglés (etiqueta `language: [en]`); la evaluación KL incluye texto en coreano |
| Licencia | MIT (igual que el modelo base) |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/`; convertible a BF16 con `tensix-bfp-gptq`; repo con safetensors y librería transformers |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento (GPTQ con block floating point, según el nombre del repositorio `tensix-bfp-gptq`) del modelo base microsoft/Phi-4-reasoning. La arquitectura subyacente es la del Phi-4-reasoning original; esta ficha no dispone de detalles sobre número de capas, dimensión oculta, mecanismo de atención ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta es el esquema de cuantización: las capas MLP se almacenan en `bfloat4_b`, las capas de atención en `bfloat8_b` y el resto de pesos en `bf16`, todo empaquetado como tiles Tensix para su ejecución en Wormhole y Blackhole mediante tt-metal/ttnn/tt-forge.

La validación de la cuantización se realiza con divergencia KL frente a BF16 sobre 14.528 posiciones de WikiText-2 test y Wikipedia en coreano, con una KL media de 0,01581. Además, la decodificación greedy de 32 tokens coincide con transformers (32/32) y la PCC por capa es >= 0,999992. El paquete incluye una herramienta de desempaquetado a BF16 (`python -m tensix_bfp.packed unpack`) para inspección o conversión.

## Capacidades

- Generación de texto y razonamiento multi-paso heredados de Phi-4-reasoning (modo de razonamiento del modelo base; no se detallan mecanismos específicos en la información disponible).
- Ejecución nativa en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels`.
- Decodificación trazada (traced decode) con MTP desactivado en las mediciones publicadas; el modelo base podría soportar otras estrategias, pero no se documentan aquí.
- Soporte de cuantización de bloque `bfloat4_b`/`bfloat8_b` con empaquetado en tiles Tensix.
- Conversión a BF16 para uso fuera de Tenstorrent mediante `tensix-bfp-gptq`.
- Capacidades multilingües: la etiqueta oficial es solo inglés; la evaluación KL incluye coreano, pero no se garantiza calidad multilingüe.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking explícito para este artefacto.

## Casos de uso

- Inferencia local en Tenstorrent Blackhole (TT-QuietBox 2): el paquete está optimizado para ejecutarse con `tensix-runner` sobre 1, 2 o 4 chips, con throughput de decodificación de 38,85 a 78,86 tok/s según configuración, lo que permite desplegar razonamiento de texto sin GPU.
- Evaluación de cuantización BFP4 en NPUs: investigadores que comparan `bfloat4_b`/`bfloat8_b` frente a BF16 pueden usar la métrica KL publicada (0,01581 sobre 14.528 posiciones) como referencia reproducible.
- Prototipado de pipelines de razonamiento en entornos de bajo consumo: con 91,2 W y 2,194 J/tok en un chip Blackhole, es adecuado para cargas sostenidas donde el consumo energético es crítico.
- Despliegue en clústeres Tenstorrent multi-chip: la escalabilidad documentada (1→4 chips, prefill de 1.587 a 4.198 tok/s) permite servir lotes pequeños con baja latencia en infraestructura Tensix.
- Conversión y auditoría de pesos: el comando de desempaquetado a BF16 permite inspeccionar los pesos cuantizados, validar la fidelidad frente al modelo base o reempaquetar para otros runtimes.
- Investigación sobre block floating point: el repositorio `tensix-bfp-gptq` y las métricas de KL sirven como base para estudiar el impacto de BFP4 en capas MLP de modelos de razonamiento.
- Integración en flujos con transformers: al estar etiquetado con la librería transformers y safetensors, puede cargarse en entornos Python estándar tras desempaquetar a BF16, aunque el rendimiento óptimo requiere Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W por placa, batch 1, decodificación trazada sin MTP, `tensix-runner` `ce67aea`/`f80b900` y `tensix-kernels` `02d7470` sobre TT-NN 0.83.0):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Calidad de la cuantización: KL media de 0,01581 frente a BF16 sobre 14.528 posiciones (WikiText-2 test y Wikipedia en coreano); coincidencia greedy 32/32 con transformers y PCC por capa >= 0,999992.

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este artefacto ni para el modelo base.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c, TT-QuietBox 2).
- Tamaño empaquetado: 11,042 GB en `bfp4-packed/`; el repo completo ocupa 11,0 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole con límite de 180 W por placa.
- VRAM en GPU: no aplica de forma nativa; para ejecutar en GPU sería necesario desempaquetar a BF16 con `tensix-bfp-gptq`, y el requisito de memoria resultante no está documentado en la información disponible.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Throughput y latencia: ver tabla de benchmarks (prefill 1.587–4.198 tok/s; decode 38,85–78,86 tok/s según número de chips).
- Eficiencia energética: 2,194 J/tok con 1 chip; 3,285 J/tok con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP | No disponible | No disponible | Tiles Tensix BFP4/BFP8 (Wormhole, Blackhole) | MIT | Hugging Face, 123 descargas |
| microsoft/Phi-4-reasoning (base) | No disponible en esta ficha | No disponible | Safetensors BF16, GPU/CPU estándar | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning (GPTQ/AWQ/GGUF) | No disponible | No disponible | GPU/CPU | MIT (heredada) | No verificado en la información disponible |

La comparativa se limita al modelo base y a cuantizaciones genéricas; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto específico de hardware: los pesos están empaquetados como tiles Tensix y no son directamente utilizables en GPU o CPU sin desempaquetar a BF16.
- La cuantización BFP4 en MLP introduce una divergencia media de KL de 0,01581 frente a BF16; en tareas sensibles a precisión puede degradar la calidad respecto al modelo base.
- Idioma: la etiqueta oficial es solo inglés; aunque la evaluación KL incluye coreano, no hay garantía de calidad multilingüe.
- No se documentan datos de sesgos, alucinación, contexto máximo ni restricciones de uso comercial más allá de la licencia MIT.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo ni los requisitos de VRAM a partir de él.
- Las métricas de rendimiento corresponden a configuraciones concretas (batch 1, decodificación trazada sin MTP, versiones específicas de `tensix-runner` y `tensix-kernels`); otros entornos pueden variar.
- Las modificaciones respecto al modelo base se documentan en `NOTICE`; es necesario citar microsoft/Phi-4-reasoning.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio de Hugging Face
