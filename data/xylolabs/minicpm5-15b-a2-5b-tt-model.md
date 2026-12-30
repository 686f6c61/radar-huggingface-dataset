# Xylolabs/MiniCPM5-15B-A2.5B-tt-model

## Resumen

MiniCPM5-15B-A2.5B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo MoE openbmb/MiniCPM5-15B-A2.5B sobre un chip Tenstorrent Blackhole en formato bfp8. No se trata de un modelo entrenado desde cero, sino de una exportación cuantizada y empaquetada para el stack Tenstorrent (TT-NN, tensix-runner, tt-model-manager), con un servidor de chat de un solo chip listo para usar.

El modelo base es un MoE de 15B parámetros totales y 2,5B activos, de ahí el sufijo A2.5B. El paquete incluye el export bfp8 procedente de Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix, un gestor de arranque (`tt-model serve`) y soporte de modo thinking desactivado por defecto, activable mediante `chat_template_kwargs.enable_thinking`. La licencia es Apache-2.0 tanto para el código del bundle como para los pesos.

Es relevante ahora porque permite desplegar un MoE de 15B en hardware acelerador no-GPU (Blackhole P150) con un flujo reproducible vía tt-model-manager, sin necesidad de reescribir el pipeline de inferencia. Para desarrolladores que evalúan alternativas a CUDA o buscan hardware de bajo consumo, este paquete es un punto de entrada concreto, aunque con requisitos muy específicos de plataforma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; no se detalla en la información disponible |
| Parámetros totales | 15B (según nombre del modelo base) |
| Parámetros activos | 2,5B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfp8 (block floating point 8 bits) para el chip Blackhole |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | bfp8 export para Tenstorrent; safetensors/GGUF originales del modelo base no confirmados en esta ficha |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-15B-A2.5B es un transformer con arquitectura Mixture of Experts: 15B parámetros totales con 2,5B activos por token. El paquete de Xylolabs no reentrena el modelo; toma el export bfp8 desde el repositorio Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix (commit `108be9d5bd69`) y lo integra en un servidor de chat de un solo chip mediante tensix-runner y tensix-kernels.

La cuantización bfp8 es un formato de bloque de punto flotante de 8 bits diseñado para los núcleos Tensix del chip Blackhole. El servidor carga las capas de expertos enrutados al arrancar; antes de enviar la primera petición hay que esperar a que el endpoint `/health` esté disponible. No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF/DPO, ya que esa información no está incluida en la model card de este paquete.

Hay que destacar que en 2026-12-30 se publicó un changelog con cambios en el manejo de argumentos de tool calls (se preservan tipos), streaming de listas y ocultación de stop strings, además de reportar puertos ocupados antes de cargar el modelo.

## Capacidades

- Generación de texto en modo chat (pipeline text-generation).
- Modo thinking opcional: desactivado por defecto, se activa con `{"chat_template_kwargs": {"enable_thinking": true}}` en la petición.
- Tool calling / function calling con preservación de tipos de argumentos en las llamadas.
- Streaming de respuestas con listas y ocultación correcta de stop strings.
- Preguntas de razonamiento simple verificadas en quickstart (ejemplo: `tt-model check --no-tools "What is 17 * 24?"`).
- Multi-turno y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: el paquete está pensado para ejecutar un MoE de 15B (2,5B activos) en un único chip P150 sin GPU NVIDIA, usando `tt-model serve` en x86-64 Linux.
- Servidor de chat interno de baja latencia: el modelo activa solo 2,5B parámetros por token, lo que reduce el coste computacional por token en entornos donde el rendimiento por vatio importa.
- Asistente de razonamiento con modo thinking: para problemas de matemáticas o lógica, se puede activar `enable_thinking=true` en la petición y consumir la cadena de razonamiento intermedia.
- Integración en pipelines con tool calling: el servidor preserva tipos de argumentos en las llamadas a herramientas, adecuado para agentes que invocan APIs externas con JSON tipado.
- Evaluación y benchmarking de hardware no-GPU: el paquete permite medir throughput y latencia reales de un MoE en Blackhole frente a GPU, útil para decidir migraciones de inferencia.
- Prototipado en entornos aislados: al ser un bundle autocontenido con `install.sh` que fija TT-NN 0.83.0 y SFPI 7.96.0, se puede reproducir un entorno exacto para pruebas de regresión.
- Atención al cliente multilingüe: no recomendable hasta confirmar idiomas soportados, ya que la model card no los declara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Ni la model card del paquete de Xylolabs ni los metadatos de Hugging Face incluyen puntuaciones MMLU, HumanEval, GSM8K u otras. Tampoco hay cifras de throughput o latencia medidas para el servidor en Blackhole.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole (P150), sistema x86-64 Linux. No es compatible con GPU NVIDIA ni Apple Silicon según lo indicado en la model card.
- Dependencias del entorno: TT-NN 0.83.0 y SFPI 7.96.0, instaladas automáticamente por `install.sh`.
- VRAM en GPU: no aplica; el despliegue es sobre chip Blackhole, no sobre GPU.
- Consumer GPU: no soportado en este bundle. El modelo base en formato original podría ejecutarse en GPU, pero esta ficha cubre solo el paquete para Blackhole.
- Despliegue: `tt-model pull ... --with-weights` y `tt-model serve ... --port 20000` mediante tt-model-manager. vLLM, llama.cpp, Ollama o TGI no son compatibles con este bundle específico.
- Latencia y throughput estimados: no disponible. Hay que esperar a que `/health` responda tras cargar las capas de expertos enrutados.
- Verificación rápida: `tt-model check --no-tools "What is 17 * 24?"` desde una segunda terminal.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Xylolabs/MiniCPM5-15B-A2.5B-tt-model | 15B / 2,5B | no disponible | Apache-2.0 | Tenstorrent Blackhole (bfp8) |
| openbmb/MiniCPM5-15B-A2.5B | 15B / 2,5B | no disponible | Apache-2.0 (base) | GPU / CPU genérica |
| Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix | 15B / 2,5B | no disponible | Apache-2.0 | Tenstorrent (export bfp8) |

Comparativa con otros modelos MoE del mismo rango (tipo Mixtral 8x7B o Qwen MoE 14B) no disponible en la información proporcionada. La principal diferencia frente al modelo base es el formato bfp8 y el runtime Tensix; el paquete de Xylolabs es, en esencia, una capa de despliegue, no un modelo nuevo.

## Limitaciones y advertencias

- Dependencia de plataforma: solo funciona en x86-64 Linux con chip Blackhole; no hay fallback a GPU ni a Apple Silicon.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B por si tiene términos adicionales de atribución.
- Proyecto comunitario: la propia model card aclara que no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Blackhole, Tensix y Wormhole pertenecen a Tenstorrent.
- Sin benchmarks publicados: no hay evidencia pública de rendimiento del modelo ni del servidor en Blackhole; no se recomienda desplegar en producción sin medir latencia, throughput y calidad de salida.
- Modo thinking desactivado por defecto: si tu caso de uso requiere razonamiento explícito, hay que activarlo por petición; de lo contrario, el modelo responde en modo directo.
- Riesgo de alucinación y sesgos: no hay datos publicados sobre evaluación de sesgos ni tasas de alucinación del modelo base.
- Idiomas soportados sin declarar: no se conoce la cobertura multiidioma; evaluar antes de usar en entornos con requisitos lingüísticos específicos.
- Changelog reciente: se han corregido comportamiento de streaming, tool calls y detección de puertos ocupados; conviene usar la última versión del bundle y comprobar la compatibilidad de los clientes con los cambios de formato.
- Latencia inicial: el servidor tarda en cargar las capas de expertos enrutados; es necesario esperar a `/health` antes de la primera petición, algo crítico en despliegues automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-tt-model
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Export bfp8 (Tenstorrent/Tensix): https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/tree/108be9d5bd69bbae77579dc89aae896cb739ea3e/bfp8
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-tt-model/
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
