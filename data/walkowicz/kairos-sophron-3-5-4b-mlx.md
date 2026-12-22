# Walkowicz/kairos-sophron-3.5-4b-mlx

## Resumen

Kairos Sophron 3.5 · 4B (MLX) es un ajuste fino de 4.000 millones de parametros derivado de `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16`, publicado por el usuario Walkowicz. El modelo esta especializado en ingenieria de software: edicion de codigo, aplicacion de codigo limpio y verificacion de cambios, con un enfoque declarado en la model card de "Zero-Distillation Pipeline" que combina SFT bimodal, DPO de alto contraste y GRPO con RLVR verificado por siete verificadores.

Esta distribucion concreta es la edicion oficial para Apple Silicon en formato MLX, con pesos en `bf16`, 8 bits y 5 bits, optimizada para memoria unificada de Metal en chips M1, M2, M3 y M4. Es un modelo bilingue ingles y portugues (brasileno), con un pipeline de `text-generation` y licencia OpenMDW 1.1.

Su relevancia practica es acotada pero clara: ofrece un modelo pequeno de 4B orientado a tareas de codigo y verificacion que puede ejecutarse localmente en portatiles Apple sin GPU dedicada, con cuantizaciones de 3,18 GB (5 bits) y 4,54 GB (8 bits) segun los datos de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16) |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8 bits, 5 bits (MLX) |
| Idiomas soportados | Ingles (en), portugues (pt) |
| Licencia | other / openmdw-1.1 |
| Formato de pesos | safetensors (MLX); existe edicion GGUF/Ollama en repo separado |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo en la informacion disponible. Se sabe que parte de `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16` como modelo base y que el ajuste se realizo mediante un pipeline de tres etapas denominado "Zero-Distillation Pipeline": SFT bimodal, DPO de alto contraste y GRPO con RLVR verificado por siete verificadores. La model card menciona las etiquetas think como parte del modo dual del modelo, aunque no se describe su funcionamiento en detalle.

Los datos de entrenamiento (numero de tokens, composicion del dataset) no estan disponibles en la informacion proporcionada; la model card remite a un archivo `DATASET_CARD.md` en el repositorio para la trazabilidad completa. Tampoco se especifican innovaciones tecnicas de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles y portugues.
- Edicion de codigo y aplicacion de principios de codigo limpio (etiquetas `clean-code`, `code-editing`).
- Verificacion de cambios de codigo, con entrenamiento especifico mediante RLVR y verificadores.
- Modo dual con etiquetas think, segun la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni matematicas avanzadas en la informacion disponible.

## Casos de uso

- Revision de pull requests en local: el modelo puede evaluar diffs y senalar problemas de estilo o correccion en un portatil Apple, sin enviar codigo a servicios externos, gracias a su tamano de 4B y a las cuantizaciones de 3,18 GB (5 bits) y 4,54 GB (8 bits).
- Asistente de refactorizacion en el editor: integrado via MLX en herramientas de desarrollo para macOS, puede proponer ediciones de codigo limpio en ingles o portugues.
- Verificacion automatizada de cambios: el entrenamiento con RLVR y siete verificadores lo hace adecuado para comprobar que una modificacion cumple criterios definidos antes de aceptarla.
- Documentacion tecnica bilingue: generacion de comentarios y documentacion en ingles y portugues para equipos mixtos.
- Prototipado offline en entornos sin conectividad: al ejecutarse con MLX sobre memoria unificada, permite asistencia de codigo en escenarios aislados.
- Formacion y experimentacion en RLVR: el pipeline SFT + DPO + GRPO documentado sirve como referencia reproducible para investigadores que quieran replicar el metodo en modelos de 4B.

## Benchmarks y rendimiento

La model card incluye resultados de su evaluacion propia de codigo limpio (`suite_v1`) y de paridad de cuantizacion, pero no benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Resultado |
|---|---|
| Clean-Code Gate (`suite_v1`) | 26 / 40 (65,0%) |
| Clean-Code Gate, held-out | 16 / 20 (80,0%), referencia BF16 |
| Paridad MLX 8 bits | coseno 0,999973 (minimo 0,999965), 4,54 GB |
| Paridad MLX 5 bits | coseno 0,998951 (minimo 0,998430), 3,18 GB |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,54 GB en 8 bits y 3,18 GB en 5 bits; el tamano del repo es de 15,7 GB porque incluye las tres variantes.
- Disenado especificamente para Apple Silicon (M1, M2, M3, M4) con aceleracion Metal.
- Cabe en cualquier Mac con al menos 8 GB de memoria unificada en la variante de 5 bits; no se documenta soporte para GPU NVIDIA o AMD en esta edicion.
- Despliegue: libreria MLX; existe una edicion GGUF/Ollama en `Walkowicz/kairos-sophron-3.5-4b` para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kairos Sophron 3.5 4B (MLX) | 4B | no disponible | openmdw-1.1 | Hugging Face, formato MLX y GGUF |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | 4B | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de 4B para codigo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo cubre ingles y portugues; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica, lo que dificulta planificar tareas con ventanas largas.
- El modelo esta orientado a ingenieria de software; su rendimiento en tareas generales de razonamiento o conocimiento no esta evaluado con benchmarks estandar.
- Riesgo de alucinacion en codigo no cuantificado; se recomienda verificar las salidas en produccion.
- La licencia OpenMDW 1.1 impone condiciones propias; conviene revisar el texto completo antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La edicion MLX solo es utilizable en Apple Silicon; para otros entornos hay que recurrir a la version GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b-mlx
- Edicion GGUF/Ollama: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b
- Benchmarks: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b-mlx/blob/main/BENCHMARK.md
- Dataset card: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b-mlx/blob/main/DATASET_CARD.md
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper referenciado en tags: https://arxiv.org/abs/2312.12450
