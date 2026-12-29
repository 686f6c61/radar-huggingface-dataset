# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi es una cuantizacion de pesos publicada por Xylolabs del modelo multimodal Mistral 5 Nano NemoChonk 95B Preview, un transformer de tipo mezcla de expertos (MoE) desarrollado conjuntamente por Mistral y NVIDIA mediante el consorcio Nemotron Coalition. El modelo base combina 95,2B de parametros totales con solo 6,7B activos por token, lo que reduce el coste de inferencia a pesar del tamano del checkpoint, y anade entrada de imagen y texto con salida de texto.

La version Sushi, de 52,61 GB, es un empaquetado cuantizado pensado para inferencia en Apple Silicon mediante la herramienta sushi (macOS 26.2 o superior, Mac de 64 GB de RAM unificada). Segun el autor, presenta un KL medio de 0,0032 frente a los pesos MXFP4 y BF16 del modelo base en WikiText-2, chats de Mistral v15 y texto en ingles y coreano, con una tasa de coincidencia top-1 del 97,8 % y un 33,9 % menos de KL que otro pack publico de tamano practicamente identico.

Su relevancia radica en que los pesos cuantizados en formatos alternativos (Sushi, GGUF, NVFP4, MLX de 2, 3 y 4 bits, Strata y Sushi-STQ-1.75bpw) permiten desplegar un modelo de 95B de parametros totales con contexto de 1M tokens y capacidades multimodales en hardware de consumo como un Mac de 64 GB, algo que el checkpoint original en MXFP4 no permite sin GPU de clase H100 o H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) derivado de Mistral 5 Nano NemoChonk |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Sushi (empaquetado propietario de Xylolabs), ademas de GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit, Strata y Sushi-STQ-1.75bpw |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card del modelo base de Mistral); conjunto exacto no detallado |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license_name) |
| Formato de pesos | Paquete Sushi (52,61 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95,2B de parametros totales con 6,7B activos por token, tokenizer n4-v6 de aproximadamente 262k entradas de vocabulario y ventana de contexto de 1M tokens. Es un modelo multimodal de entrada texto e imagen y salida texto, con niveles de esfuerzo de razonamiento configurables (low, high por defecto, max) que permiten intercambiar latencia por precision por peticion. Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente por Mistral y NVIDIA a traves del Nemotron Coalition.

La versión Sushi no modifica la arquitectura del modelo base: es un empaquetado cuantizado de los pesos MXFP4 originales. Xylolabs reporta haber reducido la divergencia KL media frente al modelo base a 0,0032 (0,0029 en WikiText-2, 0,0023 en chats de Mistral v15, 0,0043 en texto reservado en ingles y coreano) con una concordancia top-1 del 97,8 %, lo que sugiere una degradacion de precision muy limitada. No se detallan en la informacion disponible los procedimientos de entrenamiento posteriores (RLHF, DPO) ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max); el nivel por defecto es high.
- Entrada multimodal: texto e imagen, con salida exclusivamente de texto.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos y sesiones de agente prolongadas.
- Capacidades multilingues en aproximadamente 50 idiomas.
- Aplicaciones de codigo y copilotos, segun los usos previstos declarados por Mistral.
- Soporte de tool calling, function calling y flujos agenticos multi-paso: la model card incluida no los detalla explicitamente, aunque si menciona flujos agenticos y recomienda descomponer tareas en pasos explicitos; considerese no confirmado en la documentacion proporcionada.
- Modo de razonamiento por niveles (equivalente practico a un modo de pensamiento estructurado).

## Casos de uso

- **Asistente en Mac de 64 GB sin GPU de datacenter**: el paquete Sushi de 52,61 GB se sirve con `sushi serve` en macOS 26.2 o superior, lo que permite ejecutar un MoE de 95,2B en un portatil o sobremesa Apple Silicon para prototipado y desarrollo local.
- **Analisis de documentos largos**: la ventana de 1M tokens permite procesar libros completos, expedientes o repositorios en una sola pasada sin troceado, con esfuerzo de razonamiento alto o max para tareas de sintesis compleja.
- **Automatizacion agentica de multiples pasos**: con el nivel max de razonamiento y la ventana extensa, el modelo puede mantener estado de tarea en flujos de agente, aunque la integracion de herramientas debe validarse empiricamente por lo indicado en la seccion anterior.
- **Procesamiento multimodal de imagenes en servidor**: el pipeline `image-text-to-text` permite auditar capturas, pantallas o diagramas y generar texto derivado en pipelines documentales.
- **Traduccion automatica multilingue**: aproximadamente 50 idiomas soportados, con esfuerzo low para volumen alto y latencia reducida.
- **Generacion de codigo en entorno controlado**: el modelo base se presenta para copilotos y generacion de codigo; integrarselo en CI/CD exige validar la calidad de codigo mediante pruebas propias, ya que no hay benchmarks de codigo en la informacion disponible.
- **Estudios de cuantizacion e investigacion**: el pack incluye imagenes de KL y top-1 por tamano de cuantizacion, util para comparar el efecto de la cuantizacion en modelos MoE de gran tamano.

## Benchmarks y rendimiento

Datos publicados por el autor sobre fidelidad de la cuantizacion frente al modelo base (MXFP4 y BF16):

| Metrica | Valor |
|---|---|
| Tamano de pesos | 52,61 GB |
| WikiText-2 KL | 0,0029 |
| Chat KL | 0,0023 |
| Held-out KL | 0,0043 |
| Mean KL | 0,0032 |
| Mean Top-1 | 97,8 % |
| Reduccion de Mean KL frente a otro pack de 52,62 GB | 33,9 % |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este modelo base ni para el paquete cuantizado. No se inventan numeros.

## Requisitos de hardware

- **Entorno previsto por el autor**: Mac Apple Silicon con 64 GB de memoria unificada, macOS 26.2 o superior, proceso `sushi serve` (sushi v1.11+). No cubre consumer NVIDIA relevante con este paquete concreto.
- **VRAM/almacenamiento**: 52,61 GB de pesos en disco y espacio comparable en memoria durante la carga. No se detalla huella de activaciones ni de contexto de 1M tokens.
- **Hardware recomendado para el modelo base**: 1x H100 o 1x H200 segun especificacion del modelo de Mistral en FP8; el checkpoint original MXFP4 se sirve en una sola GPU.
- **Alternativas de despliegue del mismo modelo**: packs GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit, Strata y Sushi-STQ-1.75bpw publicados por Xylolabs; GGUF permite llama.cpp o similares, MLX las herramientas de GPU de Apple, NVFP4 GPUs NVIDIA compatibles.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi | 95,2B totales / 6,7B activos | 1M | Texto e imagen -> texto | Mistral 5 Ecosystem Open-Weight License | HF, paquete Sushi 52,61 GB |
| NemoChonk-Nano-95B-A7B-Preview (base Mistral) | 95,2B totales / 6,7B activos | 1M | Texto e imagen -> texto | Mistral 5 Ecosystem Open-Weight License | HF, MXFP4 |
| Version GGUF de Xylolabs | 95,2B totales / 6,7B activos | 1M | Texto e imagen -> texto | Mistral 5 Ecosystem Open-Weight License | HF |
| Version MLX-4bit/3bit/2bit de Xylolabs | 95,2B totales / 6,7B activos | 1M | Texto e imagen -> texto | Mistral 5 Ecosystem Open-Weight License | HF |

Todas las variantes comparten arquitectura, contexto y licencia; solo cambian formato, tamano y publicadores. No se dispone de comparativas con otros modelos de distinto origen en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos conocidos en la informacion proporcionada; cualquier uso sensible exige evaluacion propia.
- **Riesgo de alucinacion**: no se aportan tasas de alucinacion; el nombre "Preview" sugiere estado preeliminar del modelo base. La model card advierte explicitamente que no se use para diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana.
- **Herramientas y agentes**: la model card citada incluye la mencion a flujos agenticos y recomendaciones de descomposicion de tareas, pero no hay documentacion explicita sobre tool calling en los datos disponibles; validar antes de produccion.
- **Idiomas**: la model card del base declara aproximadamente 50 idiomas, pero no se detalla la lista; el texto reservado evaluado fue en ingles y coreano.
- **Licencia**: Mistral 5 Ecosystem Open-Weight License con atribucion en NOTICE. No es una licencia open-source clasica; revisar su texto (LICENSE.md) antes de uso comercial, especialmente por condiciones de atribucion y de despliegue.
- **Hardware**: el paquete Sushi esta pensado para Apple Silicon con sushi v1.11+ y macOS 26.2 o superior; no es portable a otros entornos sin usar otra de las versiones publicadas. La ventana de 1M tokens no tiene estimacion publicada de memoria por contexto.
- **Madurez**: el modelo base es "Preview"; fijar versiones y crear tests de regresion propios antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Modelo base de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Version NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Version MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Version MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Version MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Version Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Version Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-sushi/
- Repositorio sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq de Xylolabs (activos): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE.md en el repositorio del modelo
- Atribucion: NOTICE en el repositorio del modelo
- Metodologia de benchmarks comparados: BENCHMARKS.md en el repositorio del modelo
