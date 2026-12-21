# Xylolabs/Qwen2.5-14B-Instruct-tt-model

## Resumen

Qwen2.5-14B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen2.5-14B-Instruct sobre aceleradores Tenstorrent Blackhole (chips P150 y configuraciones p300/p300x2) mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo entrenado desde cero: es una adaptación de inferencia del Qwen2.5-14B-Instruct original, con pesos cuantizados en formato bfp8-packed (17,16 GB) y un servidor HTTP compatible con la API de OpenAI.

La relevancia de esta ficha radica en que ofrece una alternativa de hardware no NVIDIA para servir un modelo de 14.000 millones de parámetros en producción, con métricas de rendimiento publicadas por el autor en QuietBox 2 (hasta cuatro chips Blackhole p300c, 180 W TDP). El bundle incluye scripts de instalación, manifiesto y gestión de pesos mediante tt-model-manager, lo que simplifica el despliegue en entornos Linux x86_64.

El modelo base Qwen2.5-14B-Instruct es un transformer denso de 14B parámetros con licencia Apache 2.0, orientado a generación de texto, razonamiento, código y soporte de tool calling. Esta variante hereda esas capacidades, aunque con restricciones específicas del servidor: una sola secuencia concurrente y una longitud máxima de modelo de 4.224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-14B-Instruct) |
| Parametros totales | 14.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.224 tokens en el servidor incluido (max_model_len); el modelo base soporta hasta 131.072 tokens segun su model card original, no verificado en esta ficha |
| Tipos de cuantizacion | bfp8-packed (formato propio para Tenstorrent Blackhole) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (scripts y manifiesto); pesos bajo licencia Apache 2.0 del modelo base |
| Formato de pesos | bfp8-packed (17,16 GB), cargados desde Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix (revision ab1529390b41) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct, un transformer denso de 14.000 millones de parámetros desarrollado por Alibaba Qwen. Esta ficha no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card original de Qwen/Qwen2.5-14B-Instruct y se consideran no disponibles en la información proporcionada.

La innovación técnica de esta variante es la adaptación a hardware Tenstorrent Blackhole: los pesos se empaquetan en bfp8-packed y se ejecutan con tensix-runner y tensix-kernels sobre ttnn 0.83.0. El bundle expone un servidor HTTP compatible con OpenAI, con compilación de kernels TT-NN por longitud de prompt en la primera ejecución (caché `.tt-cache`). Los scripts y el manifiesto son Apache 2.0, con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.

## Capacidades

- Generación de texto en modo chat e instruct, heredada del Qwen2.5-14B-Instruct base.
- Razonamiento y matemáticas: capacidades del modelo base, no verificadas específicamente en esta variante.
- Generación de código: capacidades del modelo base, no verificadas específicamente en esta variante.
- Tool calling / function calling: el bundle incluye una comprobación explícita (`tt-model check --tools`), lo que indica soporte de herramientas en el servidor.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio en esta variante.
- Servidor HTTP compatible con OpenAI para integración directa con clientes existentes.

## Casos de uso

- Despliegue de un asistente conversacional en hardware Tenstorrent: el servidor OpenAI-compatible permite conectar clientes estándar (SDKs de OpenAI, LangChain, etc.) a un chip Blackhole P150 sin GPU NVIDIA, con un TTFT medido de 272,1 ms para ISL 512 y OSL 128 en un solo chip.
- Evaluación de alternativas de hardware para inferencia de 14B: útil para equipos que quieren comparar el rendimiento de Blackhole frente a GPU convencionales usando las métricas publicadas (pp 1.881,5 tok/s y tg 22,55 tok/s en p150).
- Prototipado de agentes con tool calling: el comando `tt-model check --tools` valida el soporte de herramientas, lo que permite probar flujos de function calling en entornos de desarrollo con hardware Tenstorrent.
- Inferencia en entornos de bajo consumo: la configuración p300x2 (cuatro chips, 180 W TDP) ofrece 42,06 tok/s de generación con 219,7 W, adecuada para despliegues donde el consumo energético es un criterio prioritario.
- Servicio de generación de texto de un solo usuario en laboratorio o edge: con `max_num_seqs = 1`, el servidor es adecuado para demos, pruebas internas y cargas de un único cliente concurrente.
- Integración en pipelines de CI/CD para validación de prompts: el servidor HTTP permite ejecutar pruebas automatizadas de calidad de respuestas sobre el modelo cuantizado en bfp8.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento del servidor (no benchmarks de calidad como MMLU o HumanEval) medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 272,1 | 1.881,5 | 22,55 | 70,3 | 2,996 | 1 chip bfp8-packed (d4096: 21,73) |
| p300 | 512 | 128 | 1 | 841,4 | 608,5 | 32,91 | 126,6 | 3,770 | 2 chips bfp8-packed (d4096: 30,23) |
| p300x2 | 512 | 128 | 1 | 138,0 | 3.709,4 | 42,06 | 219,7 | 5,061 | 4 chips bfp8-packed (d4096: 37,90) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix para divergencia KL y precisión de respuesta.

## Requisitos de hardware

- VRAM equivalente: pesos bfp8-packed de 17,16 GB; el modelo se ejecuta en memoria del chip Blackhole, no en VRAM de GPU.
- Hardware obligatorio: Linux x86_64, chip Tenstorrent Blackhole P150 (o configuraciones p300/p300x2 con dos o cuatro chips), TT-KMD >= 2.11.
- No cabe en GPU consumer: esta variante está diseñada exclusivamente para aceleradores Tenstorrent Blackhole; no se documenta ejecución en RTX 4090, A100 ni H100.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), con servidor HTTP compatible con OpenAI en el puerto 20000 por defecto.
- Instalación: `install.sh` aprovisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Latencia y throughput: TTFT de 138,0 ms (p300x2) a 841,4 ms (p300) para ISL 512 y OSL 128; throughput de generación de 22,55 a 42,06 tok/s según configuración.
- Primera ejecución: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-tt-model | 14B | 4.224 tokens (servidor) | Tenstorrent Blackhole (P150, p300, p300x2) | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen2.5-14B-Instruct | 14B | Hasta 131.072 tokens según model card original | GPU (CUDA) | Apache 2.0 | Hugging Face (Qwen) |
| Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix | 14B | No disponible | Tenstorrent Blackhole | Apache 2.0 | Hugging Face (Xylolabs) |

La comparativa con modelos de otros fabricantes (Llama 3.1 8B, Mistral 14B, etc.) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el backend de ejecución: esta variante sacrifica longitud de contexto (4.224 frente a 131.072 tokens) y concurrencia (una sola secuencia) a cambio de ejecutarse en hardware Tenstorrent.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente (`max_num_seqs = 1`): no apto para cargas multiusuario simultáneas sin escalado horizontal.
- Longitud máxima de modelo de 4.224 tokens en el servidor incluido, muy inferior al contexto nativo del modelo base.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que incrementa la latencia inicial.
- Requiere hardware Tenstorrent Blackhole específico (P150 o p300/p300x2) y TT-KMD >= 2.11; no es portable a GPU convencionales.
- Idiomas soportados no documentados en esta ficha; deben verificarse en la model card de Qwen2.5-14B-Instruct.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta variante; heredados del modelo base.
- Restricciones de licencia: scripts y manifiesto Apache 2.0; pesos bajo Apache 2.0 del modelo base, lo que permite uso comercial con atribución.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Solo 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, con soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
