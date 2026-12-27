# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix es una exportación cuantizada del modelo microsoft/Phi-4-mini-reasoning, adaptada por Xylolabs para su ejecución en aceleradores NPU de Tenstorrent con arquitectura Tensix. Se trata de un paquete de pesos con formato block-floating-point (bfloat4_b y bfloat8_b) empaquetado en tiles compatibles con tt-metal, ttnn y tt-forge, que requiere el runtime tensix-runner v0.2.0 o superior para funcionar.

El modelo base, Phi-4-mini-reasoning, es un modelo de razonamiento de la familia Phi-4 de Microsoft, orientado a tareas que requieren cadenas de razonamiento explícitas. Esta versión comprimida traslada esas capacidades al hardware de Xylolabs/Tenstorrent: la carpeta bfp4-packed almacena las capas MLP en bfloat4_b, las capas de atención en bfloat8_b y el resto en bf16, todo con empaquetado en mosaicos Tensix.

La relevancia de esta ficha reside en que representa un caso concreto de cuantización de precisión mixta específica para hardware no-GPU, con métricas de degradación (KL medio de 1,1629 sobre 16.192 posiciones en inglés y coreano) y benchmarks de rendimiento medidos en chips Blackhole p300c. El repositorio ocupa 4,7 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de microsoft/Phi-4-mini-reasoning); empaquetado en tiles Tensix con block-floating-point |
| Parametros totales | No disponible (no se especifica el recuento en la model card; el modelo base es Phi-4-mini) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLP en bfloat4_b, atención en bfloat8_b, resto en bf16 (block-floating-point con tiles Tensix); exportable a bf16 |
| Idiomas soportados | Inglés (etiqueta `en`); la evaluación KL incluye coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (formato tensix-runner, desempacable a bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de microsoft/Phi-4-mini-reasoning, un transformer de la familia Phi-4 orientado a tareas de razonamiento. Sobre esa base, Xylolabs aplica una cuantización GPTQ con formato block-floating-point específico para el acelerador Tensix de Tenstorrent. La carpeta `bfp4-packed/` contiene los pesos ya empaquetados en mosaicos Tensix: las capas MLP se guardan en bfloat4_b, las de atención en bfloat8_b y el resto de parámetros en bf16.

No se documenta el proceso de entrenamiento del modelo base en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). La model card tampoco describe innovaciones de decodificación especulativa ni atención lineal para esta exportación. El proceso de cuantización sí se documenta parcialmente mediante la métrica KL: 1,1629 de KL medio sobre 16.192 posiciones de WikiText-2 y Wikipedia en coreano, según el archivo BENCHMARKS.md referenciado.

## Capacidades

- Generación de texto en inglés con foco en tareas de razonamiento (modelo base Phi-4-mini-reasoning).
- Razonamiento multi-paso mediante cadenas de pensamiento (capacidad heredada del modelo base).
- Generación de código y matemáticas (capacidad típica de la familia Phi-4-mini-reasoning, no cuantificada en esta ficha).
- Ejecución en NPUs Tenstorrent (Tensix) mediante el runtime tensix-runner v0.2.0 o superior.
- Desempaquetado a bf16 para uso con Transformers mediante `python -m tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq.
- Paridad greedy verificada 32/32 en 1 chip y min layer PCC 0,999986 en configuraciones de 2 y 4 chips.

## Casos de uso

- Inferencia de razonamiento sobre NPU Tenstorrent: desplegar Phi-4-mini-reasoning en hardware Tensix (Blackhole p300c o superior) usando tensix-runner, aprovechando el bajo consumo energético medido (77,2 W a 117,64 tok/s en 1 chip).
- Evaluación de cuantización block-floating-point: usar este paquete para medir la degradación (KL 1,1629) frente al modelo base en dominios inglés y coreano.
- Integración en pipelines de agentes: la model card incluye un prompt de arranque rápido para agentes de código que ejecutan el modelo vía tensix-runner, útil en entornos automatizados de evaluación.
- Prototipado de inferencia en hardware alternativo a GPU: escenarios donde no hay GPU disponible pero sí TT-QuietBox 2 o nodos con chips Blackhole.
- Benchmarking de energía por token: el formato empaquetado permite medir J/tok (0,653 en 1 chip, 0,736 en 2, 1,242 en 4) en informes de eficiencia energética.
- Conversión y reempaquetado: usar el repositorio tensix-bfp-gptq para desempacar a bf16 y volver a ejecutar en Transformers, útil para validar resultados antes de desplegar en NPU.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| bfp4-packed/ | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| bfp4-packed/ | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Calidad de cuantización: KL medio de 1,1629 sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia coreana). Paridad greedy 32/32 en 1 chip; eager == traced 32/32 y min layer PCC 0,999986 en 2 y 4 chips. No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: no se especifica una cifra de memoria; el repositorio ocupa 4,7 GB en disco (carpeta `bfp4-packed/` de 4,689 GB).
- Hardware recomendado: chips Tenstorrent Blackhole p300c (benchmarks medidos en TT-QuietBox 2). Se menciona también Wormhole como marca registrada de Tenstorrent, aunque los resultados publicados son sobre Blackhole.
- No cabe en GPU de consumo en su formato nativo: los pesos están empaquetados para Tensix; para uso en GPU hay que desempacar a bf16 con tensix_bfp.
- Opciones de despliegue: tensix-runner v0.2.0 o superior; tt-metal, ttnn y tt-forge para integración a bajo nivel; Transformers tras desempacar a bf16.
- Latencia y throughput medidos: ver tabla de benchmarks arriba. 2 y 4 chips reducen el throughput de prefill (pp512) frente a 1 chip, pero incrementan el de decodificación (tg128 de 123,62 y 135,20 tok/s respectivamente).
- Energía: 77,2 W en 1 chip a batch 1 en decodificación; 0,653 J/tok como referencia de eficiencia.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix | microsoft/Phi-4-mini-reasoning | no disponible | no disponible | NPU Tenstorrent Tensix | MIT | Hugging Face + tensix-runner v0.2.0 |
| microsoft/Phi-4-mini-reasoning | original | no disponible en la información | no disponible en la información | GPU/CPU (Transformers) | MIT | Hugging Face |
| Otros paquetes Tenstorrent Tensix de Xylolabs | distintos modelos base | no disponible | no disponible | NPU Tenstorrent Tensix | MIT | repositorio de model zoo |

Nota: la información proporcionada no incluye datos completos de modelos comparables de la misma categoría fuera del modelo base. Los datos de parámetros y contexto del propio Phi-4-mini-reasoning no aparecen en la ficha aquí disponible.

## Limitaciones y advertencias

- La evaluación de calidad de la cuantización se limita a 16.192 posiciones en inglés y coreano; no hay evidencia de que la precisión mixta bfloat4_b/bfloat8_b mantenga calidad en otras lenguas, dominios o tareas de razonamiento complejas.
- El modelo solo acepta y genera en inglés según la etiqueta `language: en`; no se garantiza el uso en castellano ni en otros idiomas.
- No es un modelo generalista de propósito múltiple en esta forma: es una exportación de un modelo base de razonamiento y no documenta capacidades de visión, audio, tool calling ni agentes en la información disponible.
- Requiere las versiones mínimas de software (tensix-runner v0.2.0+, ttnn 0.83.0 en los benchmarks); no es ejecutable en GPU/CPU sin desempacar los pesos a bf16.
- Los benchmarks se han medido en un entorno concreto (Blackhole p300c, batch 1, kernels trazados); el rendimiento en otras configuraciones (lotes mayores, cuantizaciones distintas, número de chips diferente) no está publicado.
- Riesgo de alucinación: no se documenta en la ficha; debe evaluarse empíricamente antes de usar en producción.
- Sesgos: no se documentan; el modelo base de Microsoft puede contener sesgos habituales en modelos entrenados en grandes corpora en inglés.
- Licencia MIT: permite uso comercial, pero no conlleva garantías; se cita explícitamente al modelo base microsoft/Phi-4-mini-reasoning y se recuerda que las marcas Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc., sin afiliación con el proyecto.
- Aviso de marca: este es un proyecto comunitario independiente de Xylolabs, no afiliado ni patrocinado por Tenstorrent Inc.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Model Zoo / guía de ejecución: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: BENCHMARKS.md dentro del repositorio del modelo (ruta relativa no resuelta en la información disponible)
