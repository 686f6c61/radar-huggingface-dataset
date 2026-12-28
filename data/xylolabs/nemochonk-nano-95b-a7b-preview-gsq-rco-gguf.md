# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF es una distribucion de pesos GGUF en precision mixta del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, generada por Xylolabs para su uso con llama.cpp. El modelo original es un Mixture-of-Experts (MoE) de 95.192 millones de parametros totales con 6.7B parametros activos, desarrollado por Mistral AI en colaboracion con NVIDIA mediante la Nemotron Coalition, y pensado para ofrecer capacidad de nivel frontera con una huella de servidor reducida.

El paquete de Xylolabs aplica cuantizacion GSQ-RCO en varias precisiones (de MXFP4_MOE a IQ2_XXS), lo que permite servir el modelo desde 28,2 GB hasta 53,4 GB de pesos, con contextos declarados de hasta 256K en las configuraciones recomendadas por el autor de la cuantizacion. La ficha de Mistral indica una ventana de contexto de 1M tokens para el modelo base, y el motivo principal de adoptar esta distribucion es poder ejecutar un MoE de 95B en una sola GPU de 48 GB u 80 GB con perdidas de calidad medidas y documentadas.

La relevancia actual reside en la combinacion de coste de inferencia bajo (6.7B activos), soporte multimodal texto-imagen, esfuerzo de razonamiento configurable (low/high/max) y licencia de pesos abiertos Mistral 5 Ecosystem Open-Weight, que facilita despliegues de produccion de alto volumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer, base Mistral (arquitectura en llama.cpp: NEMOCHONK) |
| Parametros totales | 95.192.439.439 (95.2B) |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens en el modelo base; los archivos cuantizados de esta distribucion se documentan con 256K |
| Tipos de cuantizacion | GGUF mixta GSQ-RCO: MXFP4_MOE, Q3_K_XL, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | Aproximadamente 50 idiomas segun la model card del modelo base; lista detallada no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (etiqueta Hub: license:other) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95.2B parametros totales y 6.7B activos, con tokenizador n4-v6 de aproximadamente 262.000 entradas de vocabulario, precision nativa MXFP4 y entrada multimodal de texto e imagen con salida de texto. Segun la model card del modelo base, Mistral 5 Nano Preview es el primer modelo preentrenado de forma conjunta con NVIDIA a traves de la Nemotron Coalition. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La distribucion de Xylolabs no reentrena el modelo: produce pesos cuantizados con asignacion mixta de precision por tensor (los archivos de asignacion estan en `tensor-allocation/`) y publica curvas de fidelidad frente a la referencia BF16 + OCP MXFP4. Las validaciones se realizaron en NVIDIA H200 con llama.cpp, usando `-ngl 99 -fa on -fit off` sobre WikiText-2 (80x512), Mistral v15 chat (39x512) y texto reservado (40x512). Destaca la configuracion MXFP4_MOE por su fidelidad practicamente identica a la referencia: 0.001924 de KL media y 98.24% de acuerdo top-1.

## Capacidades

- Generacion de texto conversacional y razonamiento con esfuerzo configurable (`reasoning_effort`: `low`, `high` o `max`; por defecto `high`). No existe un modo sin pensamiento: el valor `none` equivale a `low`; si la model card menciona etiquetas think, el modelo siempre las emplea internamente.
- Capacidad multimodal de entrada: texto e imagen, con salida solo de texto.
- Generacion y asistencia de codigo, segun el uso previsto declarado por Mistral.
- Resumen, traduccion y tareas multilingues en aproximadamente 50 idiomas.
- Flujos agenticos de varios pasos y documentos largos gracias a la ventana de contexto extendida.
- Integracion con llama.cpp via `llama-server`, con plantilla de chat incluida en todos los archivos GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Soporte de function calling / tool calling: no disponible de forma explicita en la informacion proporcionada, aunque el caso de uso de agentes se menciona en la model card del modelo base.

## Casos de uso

- Asistencia de codigo en produccion: integrado en llama.cpp o un servidor compatible con endpoints, el modelo puede autocompletar y explicar codigo en pipelines de desarrollo; sus 6.7B parametros activos mantienen el coste de tokens bajo en volumen alto.
- Copilotos y chat de alto volumen: para atencion al cliente automatizada con conversaciones multi-turno, la combinacion de ventana grande y esfuerzo de razonamiento `low` reduce latencia por peticion.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre contratos o informes extensos aprovechando la ventana de contexto de hasta 256K en los archivos aqui distribuidos (1M en el modelo base).
- Traduccion multilingue: traduccion tecnica entre los aproximadamente 50 idiomas soportados, con ajuste del esfuerzo de razonamiento segun el texto.
- Analisis de imagenes en aplicaciones de productividad: descripcion de capturas, diagramas o imagenes de documentos con salida textual, en el modelo base multimodal.
- Sesiones agenticas de varios pasos: ejecucion de agentes que mantienen estado durante largas secuencias de herramientas y levantamiento de contexto gracias a la ventana ampliada.
- Investigacion y fine-tuning local: los archivos IQ2_XXS (28,2 GB) e IQ3_S (44,2 GB) permiten ejecutar y estudiar un modelo frontera en hardware de 32-48 GB.
- Despliegue en un unico H100/H200: la configuracion MXFP4_MOE (53,4 GB) ofrece la mejor fidelidad para entornos de produccion con una sola GPU.

## Benchmarks y rendimiento

Fidelidad de las cuantizaciones GSQ-RCO frente a la referencia BF16 + OCP MXFP4, medida en NVIDIA H200 con llama.cpp:

| Cuantizacion | Tamano | KL media | Acuerdo top-1 |
|---|---:|---:|---:|
| Xylolabs GSQ-RCO MXFP4_MOE | 53.383 GB | 0.001924 | 98.24% |
| Xylolabs GSQ-RCO Q3_K_XL | 49.795 GB | 0.008345 | 96.32% |
| Xylolabs GSQ-RCO IQ3_S | 44.171 GB | 0.017898 | 94.88% |
| Xylolabs GSQ-RCO IQ3_XXS | 41.375 GB | 0.022269 | 94.24% |
| Xylolabs GSQ-RCO IQ2_M | 37.031 GB | 0.037705 | 92.68% |
| Xylolabs GSQ-RCO IQ2_S | 34.049 GB | 0.053759 | 91.15% |
| Xylolabs GSQ-RCO IQ2_XS | 32.437 GB | 0.117698 | 88.34% |
| Xylolabs GSQ-RCO IQ2_XXS | 28.207 GB | 0.165587 | 85.60% |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: de 28,2 GB (IQ2_XXS) a 53,4 GB (MXFP4_MOE) de pesos, mas cache KV y 1 GB de buffers segun la tabla del autor.
- Configuraciones recomendadas por el autor: 32 GB con `IQ2_XXS` (28,2 GB) y contexto de 256K; 48 GB con `IQ3_S` (44,2 GB) y 256K; 80 GB (H100) o superior con `MXFP4_MOE` (53,4 GB) y 256K.
- GPU recomendadas: una H100 o H200 en FP8 para el modelo base; para los GGUF, desde GPUs de 32-48 GB hasta H100/H200.
- GPU de consumo: no disponible de forma explicita; 28,2 GB de pesos minimos superan la VRAM de tarjetas consumer habituales de 24 GB (RTX 4090), por lo que no cabe integro sin offload a CPU o memoria unificada.
- Opciones de despliegue: llama.cpp (version b13445 o posterior, via `llama-server`), con `-ngl 99 -fa on -c 8192` en el ejemplo de inicio rapido; llama.cpp tambien puede apuntar al primer archivo del directorio `MXFP4_MOE/`. Otros runtimes no aparecen documentados.
- Latencia y throughput: no disponibles; solo se reporta que la cifra de parametros activos (6.7B) mantiene bajo el coste de inferencia a alto volumen.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formatos |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95.2B | 6.7B | 256K en estos archivos (1M en el base) | Mistral 5 Ecosystem Open Weight | GGUF mixto GSQ-RCO |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.2B | 6.7B | 1M | Mistral 5 Ecosystem Open Weight | Safetensors (MXFP4/BF16) |

No se dispone de datos sobre otros modelos MoE comparables en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Las cuantizaciones IQ2_XXS e IQ2_XS degradan la fidelidad de forma notable (KL media de 0,166 y 0,118; acuerdo top-1 de 85,6% y 88,3%), por lo que no son recomendables para tareas sensibles a precision.
- La model card del modelo base declara que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- El modelo siempre emplea razonamiento interno; no hay modo sin pensamiento, lo que anade coste y latencia cuando no se necesita.
- Los archivos GGUF se publicaron inicialmente sin plantilla de chat y varios se reemplazaron por mejoras de KL entre el 25 y el 28 de diciembre de 2026: es necesario descargar la version actual para evitar comportamiento degenerado.
- La cuantizacion GGUF anade una capa de perdida no presente en el modelo base; las cifras de calidad en tareas especificas no estan verificadas.
- La licencia Mistral 5 Ecosystem Open Weight tiene condiciones propias (`LICENSE.md`); no se detallan aqui sus restricciones de uso comercial, por lo que deben revisarse antes de desplegar.
- Idiomas: se declaran aproximadamente 50, pero no hay lista ni evaluaciones por idioma.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/accuracy-by-size.csv
- Grafica KL media: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica acuerdo top-1: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/resolve/main/accuracy-top1-dark.png
- Plantilla de chat: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/chat_template.jinja
