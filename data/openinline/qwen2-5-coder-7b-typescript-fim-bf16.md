# OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16

## Resumen

OpenInline TypeScript FIM 7B BF16 es un modelo de generacion de codigo especializado en completado inline (fill-in-the-middle) para TypeScript y TSX, desarrollado por OpenInline. Se construye como un fine-tuning del modelo base Qwen/Qwen2.5-Coder-7B mediante un adaptador LoRA que se fusiona en FP32 y se redondea a BF16, dando lugar a un checkpoint autonomo que no requiere adaptador separado.

El modelo resuelve un problema concreto: la autocompletacion de codigo en editores como VS Code con baja latencia y sin depender de servicios en la nube. Para ello se entrena sobre el dataset OpenInline-FIM con marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), de modo que el modelo completa el hueco entre el prefijo y el sufijo que rodean al cursor.

Es relevante porque ofrece una alternativa local y con licencia Apache 2.0 para asistentes de codigo en TypeScript, con variantes publicadas en LoRA, BF16, MLX-8bit, MLX-4bit y GGUF, lo que facilita su despliegue en distintos entornos, incluidos equipos Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM, familia Qwen2.5-Coder) |
| Parametros totales | 7.615.616.512 (~7,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (este checkpoint); variantes publicadas en MLX-8bit, MLX-4bit y GGUF |
| Idiomas soportados | no disponible (especializado en codigo TypeScript y TSX) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, ~15,23 GB en total) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2ForCausalLM del base Qwen2.5-Coder-7B, un transformer decoder-only de ~7,6 mil millones de parametros. Sobre ese base se entrena un adaptador LoRA especifico para TypeScript y TSX con tareas de fill-in-the-middle, utilizando el dataset OpenInline/OpenInline-FIM. El adaptador se fusiona en FP32 y se redondea una sola vez a BF16 para producir este checkpoint autonomo.

El entrenamiento se orienta al completado inline en editor: el prompt se construye con los marcadores FIM nativos de Qwen, colocando el codigo previo al cursor en el prefijo y el codigo posterior en el sufijo. El autor publica ademas una evaluacion propia (OpenInline Quality Score, OQS) sobre 2.256 casos de desarrollo en TypeScript y TSX, y una comprobacion de formato con 720 prompts por build orientada a inserciones exactas, hechos soportados, identificadores ya existentes y hechos no disponibles. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo TypeScript y TSX con modo fill-in-the-middle mediante marcadores FIM nativos.
- Completado inline en editor: inserta el codigo que falta entre prefijo y sufijo alrededor del cursor.
- Generacion de texto conversacional (tag `conversational`), aunque el uso principal es FIM.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: no disponibles; el entrenamiento se centra en TypeScript/TSX.

## Casos de uso

- Autocompletado en VS Code: el modelo se sirve en un endpoint local compatible con `/v1/completions` que acepta prompts FIM sin formateo de chat; la extension OpenInline envia prefijo y sufijo y muestra la sugerencia inline, manteniendo el codigo en la maquina del desarrollador.
- Asistente de codigo offline para equipos con requisitos de privacidad: al ejecutarse en local (BF16, MLX o GGUF), ninguna peticion de completado sale de la infraestructura propia, lo que encaja en entornos regulados.
- Relleno de funciones y bloques en refactorizaciones: dado un prefijo con la firma y un sufijo con el cierre, el modelo genera el cuerpo intermedio, util para completar stubs o tests en TypeScript.
- Generacion de TSX en componentes React: la variante entrenada en TSX permite completar atributos, props y logica dentro de componentes, configurando el modelo para `typescriptreact` en el editor.
- Integracion en pipelines de generacion de codigo: al exponer una API compatible con OpenAI/text-generation-inference, puede conectarse a herramientas internas que necesiten completar fragmentos de TypeScript de forma programatica.
- Evaluacion y ajuste de asistentes de codigo: el checkpoint sirve como referencia para medir calidad de completado con la metrica OQS del autor y comparar contra el base Qwen2.5-Coder.

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias (no benchmarks estandar como MMLU o HumanEval). La primera es una comprobacion de formato con 720 prompts por build:

| Run | Natural /240 | Supported facts /160 | Intact /96 | Existing name /48 | Missing /80 |
|---|---:|---:|---:|---:|---:|
| Base | 76 | 42 | 68 | 38 | 0 |
| BF16 | 88 | 69 | 85 | 38 | 5 |

La segunda es la comparativa de desarrollo en MLX 8-bit sobre 2.256 casos TypeScript/TSX, con OpenInline Quality Score (OQS, 0-100) y OQS-250 (decisiones correctas en menos de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 51.9 | 46.4 |
| TypeScript v0.1.0 | 60.0 | 53.9 |

El autor indica que, en un panel fresco independiente, la mejora ponderada fue de 2,85 puntos (intervalo de confianza del 95 %: 0,09 a 5,71). No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 24 GB o mas.
- Variantes cuantizadas: MLX-8bit y MLX-4bit reducen el consumo para equipos Apple Silicon; GGUF permite cuantizaciones adicionales para CPU y GPU consumer.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; en consumer de 12-16 GB conviene usar cuantizacion.
- Cabe en consumer GPU: si, en RTX 4090 con BF16; en GPUs de 12-16 GB mediante cuantizacion (GGUF o MLX).
- Opciones de despliegue: transformers (ejemplo oficial con `Qwen2ForCausalLM`), text-generation-inference y endpoints compatibles con `/v1/completions`; variantes MLX para Apple Silicon y GGUF para llama.cpp/Ollama.
- Latencia y throughput: no se publican cifras absolutas; el autor reporta OQS-250 (decisiones correctas en menos de 250 ms) como referencia de latencia para el caso de uso de editor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline TypeScript FIM 7B BF16 | ~7,6 B | no disponible | FIM en TypeScript/TSX | Apache 2.0 | Hugging Face (BF16, LoRA, MLX, GGUF) |
| Qwen/Qwen2.5-Coder-7B (base) | ~7,6 B | no disponible | Generacion de codigo general | Apache 2.0 | Hugging Face |
| OpenInline TypeScript FIM 7B LoRA | ~7,6 B (base + adaptador) | no disponible | FIM en TypeScript/TSX | Apache 2.0 | Hugging Face |

La comparativa directa disponible es frente al base Qwen2.5-Coder-7B: el fine-tuning mejora el OQS de 51,9 a 60,0 y OQS-250 de 46,4 a 53,9 en la evaluacion del autor. No se dispone de datos comparativos con otros modelos de completado de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion cuando falta informacion: el autor advierte que el modelo tiende a adivinar cuando el dato necesario no esta en el contexto o aparece despues del cursor (solo 5 de 80 casos "Missing" resueltos correctamente en BF16).
- Errores de formato: puede devolver un objeto en lugar de un literal en comprobaciones de transferencia JavaScript, y puede insertar texto extra antes de un identificador ya existente.
- Espacios e indentacion: el decodificador streaming MLX usado en las pruebas omitia a veces un espacio inicial; conviene verificar la indentacion con el runtime propio.
- Especializacion estrecha: el modelo esta orientado a TypeScript y TSX; su rendimiento en otros lenguajes no esta documentado.
- Contexto e idiomas: no se especifica la longitud de contexto ni el soporte multilingue en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar avisos y atribucion; el modelo base tambien es Apache 2.0.
- Version temprana (v0.1.0) con 0 descargas y 0 likes en el Hub en el momento de la consulta; validar en produccion antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Contrato de API compatible: https://docs.openinline.dev/providers/compatible/#api-contract
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de la metrica OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
