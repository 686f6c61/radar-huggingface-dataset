# Xylolabs/Phi-4-mini-instruct-MLX-4bit

## Resumen
Phi-4-mini-instruct-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y orientada a inferencia en Apple Silicon (macOS). El modelo base es un transformer decoder-only de la familia Phi-4-mini de Microsoft, afinado para instrucciones y conversación (text-generation, conversational). Esta variante no introduce una arquitectura nueva: empaqueta los pesos en MLX con cuantización mixta 4-bit/6-bit/8-bit y precisión BF16 en normas, escalas y sesgos, de modo que el conjunto ocupa unos 2,55 GB y cabe en Mac equipados con 16 GB de memoria unificada.

Su relevancia inmediata es práctica: permite ejecutar un modelo de lenguaje instructivo de contexto 32K en portátiles y equipos de escritorio Apple sin GPU dedicada, usando la librería ml-explore/mlx-lm. Frente a la variante MLX 8-bit del mismo autor (4,08 GB), sacrifica algo de fidelidad respecto a la referencia BF16 a cambio de reducir el tamaño a casi la mitad. La licencia MIT declarada y la disponibilidad en Hugging Face facilitan su integración en herramientas locales de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (campo `architectures` del modelo base, familia phi3 según los tags); pesos cuantizados en MLX |
| Parametros totales | no disponible (el recuento de parámetros de la ficha de Hugging Face no está verificado; el modelo base es Phi-4-mini-instruct de Microsoft) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixta 4-bit/6-bit/8-bit con grupos afines de tamaño 64 (g=64) y normas, escalas y sesgos en BF16; variante hermana en 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,6 GB; tamaño efectivo declarado en la model card: 2,55 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantización del checkpoint microsoft/Phi-4-mini-instruct (referencia `cfbefacb`), perteneciente a la familia de transformers decoder-only de Phi, etiquetada como `phi3` en Hugging Face y con pipeline `text-generation`. No se ha publicado en la información disponible ningún detalle sobre el entrenamiento del modelo base: ni volumen de tokens, ni composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El tamaño del repo (2,6 GB) es el de la conversión MLX, no el del checkpoint original en precisión completa.

La innovación técnica de esta ficha concreta está en el proceso de cuantización: el autor aplica cuantización mixta (4, 6 y 8 bits) con método OBS, agrupación afin de 64 elementos y mantiene las normas, escalas y sesgos en BF16 para limitar la degradación. La model card reporta métricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out). El despliegue se realiza con ml-explore/mlx-lm mediante el comando `mlx_lm.generate`.

## Capacidades
- Generación de texto conversacional e instrucciones multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Contexto de hasta 32K tokens, según la tabla de hardware del autor.
- Compatibilidad con la librería MLX y su CLI `mlx_lm` para ejecución local en Apple Silicon.
- Uso complementario como pareja de la variante 8-bit del mismo autor (`Xylolabs/Phi-4-mini-instruct-MLX-8bit`) para comparar calidad y huella de memoria.
- Soporte de tool calling, function calling, modos de razonamiento o visión: no disponible en la información proporcionada.

## Casos de uso
- Asistentes locales en macOS: ejecutar un modelo instructivo de 32K de contexto en un MacBook Air de 16 GB de memoria unificada, sin GPU dedicada ni conexión a internet, gracias al tamaño de 2,55 GB del artefacto.
- Prototipado de aplicaciones conversacionales con `mlx_lm`: generar respuestas con el CLI sobre prompts propios y medir latencia en hardware Apple antes de migrar a un servidor.
- Herramientas de edición y resumen de documentos largos: el contexto de 32K permite cargar artículos, informes o transcripciones extensas y pedir resúmenes o extractos locales.
- Evaluación de calidad de cuantización en pipelines propios: usar este 4-bit y su hermano 8-bit para comparar KL y acuerdo top-1 frente a la referencia BF16 y decidir el compromiso memoria/calidad.
- Aplicaciones de desarrollo integradas en macOS (editores, extensiones de VS Code o integraciones de escritorio): al ser safetensors sobre MLX, puede cargarse desde procesos Python que usen la librería MLX sin dependencias de CUDA.
- Entornos educativos y de investigación sin acceso a GPUs: demostrar conceptos de cuantización y despliegue LLM en hardware de consumo con una licencia MIT permisiva.

## Benchmarks y rendimiento
La model card proporciona métricas de fidelidad respecto a la referencia BF16 (divergencia KL media y acuerdo top-1), no resultados de benchmarks de tarea.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (4/6/8-bit OBS, g=64, BF16 normas/escalas/sesgos) | 2,55 GB | 0,106258 | 83,59 % | 0,139254 | 81,32 % |
| Xylolabs MLX 8-bit | 4,08 GB | 0,0775788840056476 | 86,05392156862746 % | 0,11291085372879531 | 83,13725490196079 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Memoria unificada mínima recomendada: 16 GB en Apple Silicon; el propio autor lista como compatibles MacBook Air/Mac mini (16 GB), MacBook Pro/mini (24, 36 y 48 GB), MacBook Pro/Mac Studio (64 GB), Mac Studio (128 GB) y Mac Studio Ultra (256 GB), todos con contexto de 32K.
- Tamaño del artefacto en disco: 2,6 GB de repositorio (2,55 GB declarados para los pesos cuantizados).
- GPU compatibles: Apple Silicon (M-series) mediante MLX; no se mencionan NVIDIA, AMD ni CUDA en la información disponible.
- Opciones de despliegue: `mlx_lm.generate` de ml-explore/mlx-lm y la guía de Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- No cabe en GPU de consumo con arquitectura CUDA según esta variante, que está pensada específicamente para MLX.

## Comparativa con modelos similares

| Modelo | Tamano | Memoria de referencia | Cuantizacion | Contexto | Licencia |
|---|---:|---|---|---:|---|
| Xylolabs Phi-4-mini-instruct-MLX-4bit | 2,55 GB (repo 2,6 GB) | Apple Silicon desde 16 GB | 4-bit mixta OBS | 32K | MIT |
| Xylolabs Phi-4-mini-instruct-MLX-8bit | 4,08 GB | Apple Silicon | 8-bit | 32K (no detallado en la información disponible) | MIT (según la información disponible) |
| microsoft/Phi-4-mini-instruct | no disponible | no disponible | BF16 (referencia) | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias
- La cuantización 4-bit introduce pérdida de fidelidad frente a la referencia BF16: 0,106258 de KL en WikiText-2 y 83,59 % de acuerdo top-1, inferior a la variante 8-bit.
- No hay resultados de benchmarks de tarea publicados para esta variante, por lo que su comportamiento en razonamiento, código o matemáticas no está documentado en la información disponible.
- Los idiomas soportados no están declarados; debe verificarse en el modelo base antes de asumir cobertura multilingüe.
- La licencia MIT se declara para esta conversión; las condiciones del modelo base de Microsoft no se detallan en la información proporcionada.
- Está diseñado para MLX en Apple Silicon: no hay soporte oficial declarado para CUDA, vLLM o llama.cpp.
- Riesgo de alucinación y sesgos del modelo base: no disponible; deben evaluarse antes de producción.
- El recuento de parámetros de la ficha de Hugging Face no está verificado, por lo que no debe usarse para estimar tamaño de pesos ni VRAM.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-mlx-4bit/
- ml-explore/mlx-lm (GitHub): https://github.com/ml-explore/mlx-lm
