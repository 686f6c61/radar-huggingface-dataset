# Xylolabs/KORMo-Web-11B-MLX-4bit

## Resumen

KORMo-Web-11B-MLX-4bit es una cuantizacion a 4 bits en formato MLX de KORMo-Web-11B, un modelo de lenguaje de 10,76B parametros con arquitectura decoder al estilo Llama orientado a texto en coreano e ingles. Lo publica Xylolabs, que parte del modelo base KORMo-VL/KORMo-Web-11B y lo convierte a pesos de solo texto para su uso con la libreria `mlx-lm` en hardware Apple (Apple Silicon).

El problema que resuelve es el despliegue local eficiente de un modelo de 11B en Macs: con cuantizacion de 4 bits el repositorio ocupa 6,6 GB, lo que permite ejecutar inferencia en equipos con memoria unificada moderada sin recurrir a Pytorch ni a GPU dedicadas. Es relevante porque demuestra una alternativa concreta de cuantizacion para la suite MLX, con metricas de fidelidad frente a BF16 publicadas (KL de 0,048 en WikiText-2 y 90,31% de coincidencia top-1).

La ficha se centra en esta variante cuantizada; los detalles de arquitectura, entrenamiento y capacidades del modelo original no aparecen en la model card, por lo que se indica explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder al estilo Llama (segun la model card) |
| Parametros totales | 10,76B (segun la model card; el recuento de parametros de la ficha no esta verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (existe version 8-bit en un repo hermano) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (6,6 GB en disco) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un decoder de 10,76B parametros de estilo Llama. La variante publicada por Xylolabs es una cuantizacion a 4 bits en el formato de MLX, generada para la libreria `mlx-lm` con version declarada 0.32.2. El modelo base original es KORMo-VL/KORMo-Web-11B y, segun el autor, esta variante contiene unicamente pesos de lenguaje (solo texto), sin las partes multimodales que pudiera tener el modelo de referencia.

No se dispone de informacion en la model card sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas como decodificacion especulativa o atencion linear. El proceso de cuantizacion se documento mediante evaluaciones de fidelidad frente a BF16 (KL divergence y coincidencia top-1) en WikiText-2, chat y textos largos, lo que permite estimar el impacto de la perdida de precision.

## Capacidades

- Generacion de texto en coreano e ingles (pipeline `text-generation`).
- Uso conversacional (tag `conversational` en la ficha de Hugging Face).
- Compatible con inferencia y chat mediante `mlx-lm` en Apple Silicon.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles segun la informacion proporcionada; la model card no documenta ninguna.
- Soporte multilingue limitado a los idiomas declarados (ko, en).
- Modo de razonamiento explicito o etiquetas think: no disponible en la informacion.

## Casos de uso

- Ejecucion local en Mac para prototipado: permite probar un modelo de 11B en un Apple Silicon con 6,6 GB de pesos y la libreria `mlx-lm`, sin depender de servicios en la nube.
- Asistente de texto en coreano para aplicaciones internas: puede integrarse en scripts y herramientas CLI mediante `mlx_lm.generate` o `mlx_lm.chat` para tareas de redaccion, resumen o traduccion ko-en.
- Experimentacion con cuantizacion en la nube privada: util para equipos que quieren evaluar la fidelidad de MLX 4-bit frente a BF16 antes de desplegar el modelo base en produccion.
- Evaluacion comparativa de frameworks de cuantizacion: el modelo publica metricas KL y top-1 frente a BF16, lo que sirve como punto de referencia al comparar MLX con otras tecnicas de cuantizacion.
- Desarrollo de aplicaciones conversacionales orientadas a contenido coreano/ingles: el tag conversational y la ventana no documentada requieren validar la longitud de contexto real antes de usar en produccion.
- Formacion tecnica y demostraciones: por su tamano y licencia Apache 2.0, sirve para talleres sobre inferencia local con MLX en entornos Apple.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a BF16 publicadas en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Texto largo KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 6,56 GB | 0,04817 | 90,31% | 0,10159 | 90,06% | 0,03763 | 91,11% |
| Xylolabs MLX 8-bit | 11,43 GB | 0,00065 | 98,74% | 0,00123 | 98,80% | 0,00059 | 98,90% |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo pesa 6,6 GB (4-bit); debe anadirse la memoria del runtime de MLX y el margen para KV cache, no documentado oficialmente.
- GPU recomendadas: Apple Silicon (familias M1/M2/M3/M4 y superiores) con memoria unificada suficiente para cargar ~6,6 GB de pesos.
- Cabe en equipos consumer Apple: si existe suficiente memoria unificada; no se especifica el minimo requerido en la model card.
- Opciones de despliegue: `mlx-lm` (version documentada 0.32.2) con `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Contexto | Licencia | Acceso |
|---|---|---:|---:|---|---|---|
| Xylolabs/KORMo-Web-11B-MLX-4bit | 10,76B | 4-bit MLX | 6,56 GB | no disponible | Apache 2.0 | MLX / mlx-lm (Apple) |
| Xylolabs/KORMo-Web-11B-MLX-8bit | 10,76B | 8-bit MLX | 11,43 GB | no disponible | Apache 2.0 | MLX / mlx-lm (Apple) |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B | BF16 (original) | no disponible | no disponible | Apache 2.0 | Repo HF del autor original |

La model card menciona "rivals" y un BENCHMARKS.md adicional, pero no se han encontrado en la informacion proporcionada los nombres ni los datos de esos modelos rivales.

## Limitaciones y advertencias

- La perdida de precision del 4-bit reduce la fidelidad frente a BF16 (KL de 0,048 en WikiText-2 y 0,10 en chat), por lo que no es recomendable para tareas que exijan maxima exactitud sin validar.
- Solo disponible el modelo de texto: la variante original (KORMo-VL/KORMo-Web-11B) parece tener componente de vision, pero esta cuantizacion no la incluye.
- Idiomas limitados a coreano e ingles: el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no confirmada: debe verificarse en la configuracion del modelo antes de produccion.
- El repo tiene pocas descargas (538) y 0 likes en el momento de la ficha; conviene validar comunidad y soporte.
- La model card menciona un cambio de pesos el 2026-12-02; verificar la integridad de los ficheros y la version de `mlx-lm` utilizada.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los terminos del modelo base original KORMo-VL/KORMo-Web-11B por si existen avisos adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Repo hermano 8-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/kormo-web-11b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
