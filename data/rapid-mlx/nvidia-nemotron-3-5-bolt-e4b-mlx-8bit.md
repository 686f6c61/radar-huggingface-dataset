# rapid-mlx/NVIDIA-Nemotron-3.5-Bolt-E4B-MLX-8bit

## Resumen

NVIDIA Nemotron 3.5 Bolt E4B es un modelo de lenguaje de tipo texto desarrollado por NVIDIA, distribuido originalmente en BF16 bajo el identificador `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`. La versión aquí descrita es una conversión comunitaria realizada por Rapid-MLX a cuantización afín de 8 bits con grupos de 64, empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo base deriva de la arquitectura Google Gemma 4 (según los tags del repositorio), e incorpora controles explícitos de razonamiento ("thinking controls") además de soporte para chat y tool calling.

El artefacto cuenta con 7.463.013.376 parámetros totales según los tensores safetensors, una ventana de contexto de 65.536 tokens y un tamaño de repositorio de 8,0 GB. La conversión elimina los tensores de visión y audio, así como el sidecar de KV compartida congelado no utilizado, por lo que se trata de un modelo estrictamente de texto. No se incluye el drafter DFlash para decodificación especulativa.

La relevancia de esta ficha radica en que permite ejecutar en un Mac con chip Apple Silicon un modelo de NVIDIA con plantilla de chat, tokenizador y configuración de generación preservados del original, manteniendo la licencia OpenMDW 1.1 del modelo NVIDIA y la Apache 2.0 del modelo Gemma subyacente. Es una opción práctica para prototipado local y agentes de código en entornos macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Google Gemma 4 (según tags del repo); detalles internos no disponibles |
| Parametros totales | 7.463.013.376 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Afín 8-bit con grupos de 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (modelo NVIDIA); Apache 2.0 para el modelo Gemma 4 subyacente |
| Formato de pesos | safetensors (MLX), 8-bit |
| Libreria | mlx-lm 0.31.3 / MLX 0.32.4 |
| Tamano del repositorio | 8,0 GB |
| Modalidad | Solo texto (visión y audio excluidos) |
| Revision del modelo fuente | 625857316b2a8b12022378a2cb2469a03cd72295 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su filiación a la familia Gemma 4 de Google, sobre la que NVIDIA construye el modelo Nemotron 3.5 Bolt E4B. Los tags del repositorio indican `gemma4` como arquitectura, y la model card menciona la exclusión de un "sidecar de KV compartida congelado no utilizado", lo que sugiere algún mecanismo de atención con KV compartida entre capas en el modelo original. No se especifican número de capas, dimensión oculta, número de cabezas de atención ni si se trata de un modelo denso o de mezcla de expertos.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La model card sí menciona "controles explícitos de razonamiento" (thinking controls), lo que implica que el modelo fue entrenado para alternar entre modos de respuesta directa y razonamiento extendido. La conversión a MLX preserva tokenizador, plantilla de chat y configuración de generación del modelo original, y se realizó en GPU con mlx-lm 0.31.3 y MLX 0.32.4.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat preservada del modelo original.
- Tool calling / function calling: la model card lo califica explícitamente como apto para ello.
- Controles explícitos de razonamiento: permite activar o desactivar el modo de pensamiento extendido.
- Uso como backend de agentes de código: la model card menciona compatibilidad con "coding agents" a través del servidor compatible con OpenAI y Anthropic de Rapid-MLX.
- Ventana de contexto de 65.536 tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin capacidades de visión ni audio (tensores excluidos en la conversión).
- Sin decodificación especulativa DFlash (drafter no incluido).

## Casos de uso

- Asistente de chat local en Mac: mediante `rapid-mlx chat nemotron-3.5-bolt-e4b-8bit` se puede mantener una conversación multi-turno en terminal aprovechando los 65.536 tokens de contexto para arrastrar historial extenso sin truncamientos frecuentes.
- Backend para agentes de código en macOS: arrancando el servidor compatible con OpenAI y Anthropic (`rapid-mlx serve`), se puede conectar a herramientas de desarrollo que consuman la API, con soporte de tool calling para ejecutar comandos y editar ficheros.
- Automatización de tareas con function calling: integrable en pipelines que requieran que el modelo decida qué herramienta invocar (consultas a bases de datos, APIs internas) gracias a su soporte explícito de tool calling.
- Razonamiento con control de coste: el modo de pensamiento explícito permite activar razonamiento extendido solo en consultas complejas y desactivarlo en consultas simples, reduciendo latencia y tokens generados.
- Análisis de documentos largos: con 65.536 tokens de contexto se pueden procesar contratos, informes o hilos de correo completos en una sola pasada para resumen y extracción de datos.
- Prototipado offline y privado: al ejecutarse íntegramente en Apple Silicon sin llamadas a la nube, es adecuado para entornos con requisitos de confidencialidad donde no se permite enviar datos a APIs externas.
- Evaluación comparativa de modelos en local: útil para investigadores que quieran contrastar el comportamiento de un modelo NVIDIA frente a alternativas en hardware de consumo antes de escalar a GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 8,0 GB en 8-bit, por lo que se recomienda un mínimo de 10-12 GB de memoria unificada para inferencia con margen para el contexto.
- Hardware objetivo: Apple Silicon (MLX). La model card indica ejecución en Mac; no se mencionan GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo Apple: sí, en chips con 16 GB o más de memoria unificada (M1/M2/M3/M4 en configuraciones superiores). En configuraciones de 8 GB el margen es insuficiente para contexto largo.
- Despliegue: Rapid-MLX 0.16.9 o superior, con modos `chat` y `serve` (servidor compatible con OpenAI y Anthropic). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Bolt E4B MLX 8-bit (este) | 7,46 B | 65.536 | MLX safetensors 8-bit | OpenMDW 1.1 | Hugging Face, 161 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | no disponible | no disponible | BF16 | OpenMDW 1.1 | Hugging Face (modelo base) |
| Alternativas de ~7-8 B en MLX | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría con datos verificables de rendimiento, por lo que la comparativa cuantitativa se limita al modelo base del que deriva esta conversión.

## Limitaciones y advertencias

- Solo texto: la conversión excluye tensores de visión y audio, por lo que no puede procesar imágenes ni audio aunque el modelo original los soportara.
- Sin decodificación especulativa: el drafter DFlash no está incluido, de modo que no se aprovecha la aceleración por speculative decoding.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano u otros idiomas sin evaluación previa.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta conversión.
- Sesgos: no se documentan en la información disponible; se recomienda evaluar antes de uso en producción.
- Licencia OpenMDW 1.1: es una licencia "other" con términos propios (enlace en la model card); deben revisarse las condiciones de uso comercial antes de desplegar. El modelo Gemma 4 subyacente está bajo Apache 2.0.
- Cuantización de 8 bits: puede degradar ligeramente la calidad frente al BF16 original; no se han publicado comparativas de rendimiento entre ambas versiones.
- Dependencia de Rapid-MLX: el flujo de ejecución documentado requiere la herramienta Rapid-MLX 0.16.9 o superior, lo que limita la portabilidad a otros runners.
- Repositorio comunitario: 0 likes y 161 descargas en la fecha de consulta; menor validación comunitaria que el modelo base oficial.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rapid-mlx/NVIDIA-Nemotron-3.5-Bolt-E4B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio Rapid-MLX: https://github.com/raullenchai/Rapid-MLX
- Instalador Rapid-MLX: https://rapidmlx.com/install.sh
