# Xylolabs/InternVL3.5-8B-tt-model

## Resumen

InternVL3.5-8B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo multimodal OpenGVLab/InternVL3_5-8B sobre aceleradores Tenstorrent Blackhole (chip P150) mediante el stack tensix-runner, tensix-kernels y ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo entrenado desde cero, sino de una conversión y empaquetado del modelo base de 8.000 millones de parámetros en pesos cuantizados a bfp4 (block floating point de 4 bits), con un tamaño en disco de 6,41 GB, orientado a inferencia de texto en hardware no-GPU.

El interés de esta ficha radica en que documenta una alternativa de despliegue sobre ASIC de Tenstorrent, con métricas de rendimiento medidas en un QuietBox 2 (cuatro chips Blackhole p300c a 180 W TDP). El bundle se distribuye como artefacto de tt-model-manager y depende de Linux x86_64, TT-KMD 2.11 o superior y el runtime SFPI 7.96.0. La licencia del bundle es Apache-2.0 y los pesos heredan la licencia Apache-2.0 del modelo base.

Es relevante ahora porque muestra la maduración del ecosistema de inferencia de Tenstorrent con soporte de cuantización de 4 bits y servidor compatible con OpenAI, si bien con restricciones severas de concurrencia (una sola secuencia simultánea) y longitud de contexto limitada a 4.224 tokens en la configuración servida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base InternVL3_5-8B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 8B (según el identificador del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens en la configuración servida (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits, empaquetado como `text-bfp4-packed`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | Pesos empaquetados bfp4 en el repositorio Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix (6,41 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es OpenGVLab/InternVL3_5-8B, un modelo de la familia InternVL 3.5 de 8.000 millones de parámetros. La información proporcionada no detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención ni módulo de visión), por lo que esos datos deben consultarse en la model card del repositorio original.

El artefacto de Xylolabs no incluye entrenamiento adicional: es una conversión de pesos a formato bfp4 empaquetado para su ejecución en el backend tensix-runner sobre ttnn 0.83.0. La innovación técnica destacable es la cuantización a 4 bits en formato block floating point, que reduce el peso del modelo a 6,41 GB y permite ejecutarlo en un único chip Blackhole P150, con escalado a dos y cuatro chips (perfiles p300 y p300x2). El servidor HTTP es compatible con OpenAI y el bundle se instala mediante tt-model-manager, que provisiona SFPI 7.96.0 en el entorno virtual del paquete.

## Capacidades

- Generación de texto autoregresiva mediante servidor HTTP compatible con OpenAI.
- Soporte de tool calling: el README incluye una comprobación específica con `tt-model check --tools`.
- El modelo base InternVL3_5-8B es multimodal (visión-lenguaje), pero la información proporcionada solo describe la ejecución del componente de texto (`text-bfp4-packed`) y etiqueta el pipeline como `text-generation`; no se confirma soporte de visión en este bundle.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Ejecución en hardware Tenstorrent Blackhole con perfiles de 1, 2 y 4 chips.

## Casos de uso

- Inferencia de texto en entornos con aceleradores Tenstorrent: el bundle permite servir el modelo en un chip Blackhole P150 con un TTFT de 122,6 ms para ISL 512 y OSL 128, lo que encaja en prototipos y pruebas de concepto sobre hardware no-GPU.
- Asistentes conversacionales de baja concurrencia: con `max_num_seqs = 1` y 4.224 tokens de contexto, es adecuado para demos interactivas o uso personal donde no se requiere paralelismo.
- Integración en pipelines compatibles con la API de OpenAI: al exponer un endpoint OpenAI-compatible, puede conectarse a clientes y frameworks existentes sin adaptadores propios.
- Evaluación de cuantización bfp4: útil para investigadores que quieran medir el impacto de la cuantización de 4 bits en calidad (el repositorio de pesos publica datos de divergencia KL y precisión de verificación de respuestas).
- Automatización con tool calling: la comprobación `tt-model check --tools` sugiere uso en flujos donde el modelo invoca funciones externas, aunque limitado a una petición simultánea.
- Despliegue en borde o laboratorio con restricciones de consumo: el perfil p150 consume 83,0 W y el p300 141,8 W, cifras relevantes para entornos con presupuesto energético ajustado.
- Benchmarking de hardware Tenstorrent: los perfiles p150, p300 y p300x2 permiten comparar escalado de throughput (77,74, 118,38 y 114,95 tokens/s respectivamente).

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las métricas de inferencia medidas en un QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL 512, OSL 128 y 1 usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 122,6 | 4.176,8 | 77,74 | 83,0 | 0,997 | text-bfp4-packed (d4096: 67,74) |
| p300 | 2 | 87,0 | 5.881,9 | 118,38 | 141,8 | 1,115 | text-bfp4-packed (d4096: 101,30) |
| p300x2 | 4 | 64,9 | 7.892,1 | 114,95 | 228,6 | 1,852 | text-bfp4-packed (d4096: 101,45) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El README remite al repositorio Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix para datos de divergencia KL y precisión de verificación de respuestas.

## Requisitos de hardware

- VRAM equivalente: los pesos bfp4 empaquetados ocupan 6,41 GB, por lo que el modelo cabe en la memoria de un único chip Blackhole P150.
- GPU recomendadas: no aplica; el bundle está diseñado para ASIC Tenstorrent Blackhole (P150, p300c). No se menciona soporte para GPU NVIDIA o AMD.
- Hardware mínimo: Linux x86_64, un chip Blackhole P150, TT-KMD >= 2.11 y tt-model-manager; SFPI 7.96.0 se provisiona automáticamente.
- Configuraciones escaladas: perfiles p300 (2 chips) y p300x2 (4 chips), medidos en QuietBox 2 con 4x Blackhole p300c a 180 W TDP.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo: 20000). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: TTFT de 122,6 ms (p150), 87,0 ms (p300) y 64,9 ms (p300x2); generación de 77,74, 118,38 y 114,95 tokens/s respectivamente, con 1 usuario.
- Primera ejecución: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada para enfrentar este bundle con alternativas equivalentes (por ejemplo, otras conversiones de InternVL3_5-8B para GPU o para otros aceleradores). La tabla siguiente recoge únicamente lo conocido del propio artefacto y del modelo base:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/InternVL3.5-8B-tt-model | 8B | 4.224 tokens (servido) | bfp4 | Apache-2.0 | Tenstorrent Blackhole |
| OpenGVLab/InternVL3_5-8B | 8B | No disponible en la información | No disponible | Apache-2.0 | GPU (no especificado) |
| Alternativas de 8B en GPU | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`), lo que impide servir cargas concurrentes en producción.
- Longitud de contexto limitada a 4.224 tokens (`max_model_len = 4224`), inferior a la del modelo base completo.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, con el coste de tiempo asociado.
- El bundle solo cubre el componente de texto (`text-bfp4-packed`); no se confirma que las capacidades de visión del modelo base estén operativas en esta conversión.
- Dependencia de hardware y software específicos: Blackhole P150, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 y Linux x86_64.
- La cuantización bfp4 puede degradar la calidad respecto al modelo en precisión completa; el README remite a métricas de divergencia KL y precisión de verificación en el repositorio de pesos.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; deben evaluarse según el modelo base.
- Licencia Apache-2.0 en bundle y pesos, permisiva para uso comercial, pero sujeta a las condiciones del modelo base.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/InternVL3.5-8B-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
