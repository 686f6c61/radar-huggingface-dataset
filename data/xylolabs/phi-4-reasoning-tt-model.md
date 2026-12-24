# Xylolabs/Phi-4-reasoning-tt-model

## Resumen

Phi-4-reasoning-tt-model es un paquete de despliegue, publicado por Xylolabs, que permite ejecutar el modelo de razonamiento microsoft/Phi-4-reasoning sobre aceleradores Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero, sino de una adaptación del checkpoint oficial de Microsoft cuantizado en formato bfp4-packed (11,04 GB) y empaquetado con un servidor HTTP compatible con OpenAI para su ejecución en hardware Tenstorrent mediante ttnn 0.83.0.

El paquete resuelve un problema de portabilidad: llevar un modelo de razonamiento de tamaño medio (la familia Phi-4) a tarjetas de aceleración Tenstorrent, que hasta ahora cuentan con soporte de software más limitado que NVIDIA o AMD. La integración utiliza tensix-runner, tensix-kernels y tt-model-manager, con pesos cargados desde Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix.

Su relevancia radica en que ofrece una alternativa de inferencia no-NVIDIA con cifras medidas en un QuietBox 2 de 4 chips Blackhole p300c: hasta 78,86 tokens/s de generación y 122 ms de TTFT en configuración de 4 chips. La licencia es MIT para los pesos y Apache-2.0 para los scripts del bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/Phi-4-reasoning); despliegue sobre Tenstorrent Blackhole con ttnn |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4224 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantizacion | bfp4-packed (11,04 GB de pesos) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp4-packed (directorio bfp4-packed/) |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/Phi-4-reasoning, un transformer denso especializado en razonamiento de la familia Phi-4 de Microsoft. Xylolabs no entrena un modelo nuevo: cuantiza los pesos a bfp4-packed y genera kernels y scripts para ejecutarlos sobre la unidad Tensix de los chips Blackhole mediante la pila ttnn (versión 0.83.0). El paquete incluye un servidor HTTP compatible con OpenAI, con max_num_seqs = 1 y max_model_len = 4224.

La innovación técnica está en la capa de despliegue: kernels precompilados por longitud de prompt que se almacenan en `.tt-cache` durante el primer arranque, y carga de pesos desde el repositorio Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix (commit b5f083d6780b). No se proporcionan datos de entrenamiento ni detalles de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto con modo de razonamiento (heredado de Phi-4-reasoning, que emplea etiquetas think para el razonamiento explícito).
- Razonamiento matemático y de sentido común, según las capacidades del modelo base.
- Generación y análisis de código, según el modelo base.
- Servidor HTTP compatible con la API de OpenAI (endpoint de chat completions).
- Inferencia en aceleradores Tenstorrent Blackhole p150, p300 y configuraciones multi-chip (p300x2).
- No se documentan capacidades de tool calling, visión, audio ni agentes en la información disponible.

## Casos de uso

- Despliegue en entornos sin GPU NVIDIA: el paquete permite servir Phi-4-reasoning en un QuietBox 2 con chips Blackhole, útil para organizaciones que ya invierten en hardware Tenstorrent.
- Inferencia de razonamiento en un solo chip: la configuración p150 ofrece 322,6 ms de TTFT y 38,85 tokens/s, adecuada para prototipos y pruebas de concepto de razonamiento con prompts de hasta 4224 tokens.
- Escalado a 4 chips: la configuración p300x2 alcanza 78,86 tokens/s y 122 ms de TTFT, apropiada para cargas de razonamiento con SLA de latencia más estricto.
- Evaluación de precisión de cuantización: el repositorio de pesos incluye mediciones de divergencia KL y precisión de respuestas, útil para validar bfp4 frente al checkpoint original.
- Investigación en hardware alternativo: investigadores que comparan throughput y consumo energético (J/token) entre plataformas pueden usar las métricas publicadas (2,194 J/token en p150, 3,285 J/token en p300x2).
- Integración con herramientas compatibles con OpenAI: al exponer la API estándar, clientes existentes (SDKs de OpenAI, frameworks de orquestación) pueden apuntar al servidor local sin cambios de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Si se documentan métricas de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Profile | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 322.6 | 1587.1 | 38.85 | 91.2 | 2.194 |
| p300 | 512 | 128 | 1 | 149.5 | 3425.9 | 65.48 | 165.2 | 2.351 |
| p300x2 | 512 | 128 | 1 | 122.0 | 4198.0 | 78.86 | 248.9 | 3.285 |

Además se reportan latencias a d4096: 35,96 (p150), 58,80 (p300) y 65,37 (p300x2).

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole (P150, P300 o configuraciones multi-chip p300x2). No hay soporte para GPU NVIDIA/AMD en este paquete.
- Sistema operativo: Linux x86_64.
- Controlador: TT-KMD >= 2.11.
- Software: ttnn == 0.83.0, tt-model-manager, tensix-runner y tensix-kernels (commits fijados en install.sh); SFPI 7.96.0 aprovisionado en el venv del bundle.
- Almacenamiento: pesos bfp4-packed de 11,04 GB más caché de kernels `.tt-cache` que crece con las longitudes de prompt compiladas.
- No cabe en GPU de consumo: no hay soporte para consumer GPU; el despliegue depende de hardware Tenstorrent.
- Consumo medido: 91,2 W (p150), 165,2 W (p300) y 248,9 W (p300x2) durante la prueba.
- Throughput y latencia estimados: ver tabla de benchmarks (TTFT de 122 a 322 ms, generación de 38,85 a 78,86 tokens/s con un usuario).

## Comparativa con modelos similares

| Aspecto | Phi-4-reasoning-tt-model | microsoft/Phi-4-reasoning (original) | Phi-4-reasoning en vLLM/GPU |
|---|---|---|---|
| Desarrollador | Xylolabs (port) | Microsoft | Terceros/comunidad |
| Hardware objetivo | Tenstorrent Blackhole | GPU NVIDIA/AMD o CPU | GPU NVIDIA/AMD |
| Contexto | 4224 tokens (servidor) | Según model card del base | Según configuración |
| Formato de pesos | bfp4-packed (11,04 GB) | Safetensors (no confirmado aquí) | Cuantizaciones GGUF/AWQ/etc. |
| Licencia | MIT (pesos) / Apache-2.0 (scripts) | MIT | Varía |
| Rendimiento medido | 38,85–78,86 tok/s (p150–p300x2) | No disponible | Depende de GPU |

No se dispone de datos comparativos de benchmarks de calidad con modelos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (max_num_seqs = 1): no apto para serving concurrente.
- Longitud máxima de modelo limitada a 4224 tokens, inferior a la ventana nativa del modelo base.
- Primer arranque lento: compila kernels TT-NN por longitud de prompt en `.tt-cache`; las longitudes no compiladas provocan recompilación.
- Requiere hardware Tenstorrent específico y versiones exactas de software (ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0); la incompatibilidad de versiones es un riesgo operativo.
- Cuantización bfp4: puede degradar la precisión frente al checkpoint en fp16/bf16; se recomienda revisar las métricas de divergencia KL y precisión del repo de pesos.
- Riesgo de alucinación y sesgos inherentes al modelo base Phi-4-reasoning; no se documentan mitigaciones específicas en este paquete.
- Idiomas soportados no documentados en la ficha; consultar la model card de microsoft/Phi-4-reasoning.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia MIT permite uso comercial, pero los scripts del bundle son Apache-2.0; verificar cumplimiento de avisos (LICENSE, NOTICE).

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Xylolabs/Phi-4-reasoning-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
