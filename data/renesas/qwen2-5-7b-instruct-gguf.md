# Renesas/Qwen2.5-7B-Instruct-GGUF

## Resumen

Renesas publica este repositorio como punto de referencia para ejecutar Qwen2.5-7B-Instruct en el NPU NPX6 del SoC R-Car X5H mediante NPX_Toolkit, un SDK derivado de llama.cpp con backend específico para NPU. El repositorio no contiene pesos: enlaza el GGUF en FP16 de bartowski (commit concreto verificado por SHA-256) y documenta un flujo para construir una variante W8A8 con escalado por filas a partir de ese fichero.

El modelo base es Qwen2.5-7B-Instruct de Qwen, un transformer denso de aproximadamente 7.600 millones de parámetros con contexto nativo de 128.000 tokens (ampliable a 32.768 tokens en configuraciones heredadas), orientado a generación de texto, razonamiento, código y soporte de tool calling. Su relevancia aquí no está en la arquitectura, sino en la validación de despliegue en hardware embebido de automoción e industrial: Renesas publica cifras medidas de decodificación y prefill en un NPX6 de 12 núcleos a 1066 MHz.

La ficha es útil para desarrolladores que necesiten evaluar la viabilidad de inferencia LLM local en el R-Car X5H: incluye comandos de cuantización, SHAs de los artefactos y métricas de divergencia KL frente a CPU en F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5); el repositorio añade backend NPU NPX6 vía NPX_Toolkit sobre llama.cpp |
| Parametros totales | 7.600 millones (modelo base Qwen/Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; 4.096 tokens en los comandos de ejemplo del SDK (`-c 4096`) |
| Tipos de cuantizacion | GGUF FP16 (referencia del repositorio) y W8A8 con Q8_0 row-scale construido con `llama-quantize --q8-0-row-scale` |
| Idiomas soportados | No disponible en la información proporcionada (el modelo base Qwen2.5 cubre decenas de idiomas, incluido castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repositorio); el repositorio no aloja pesos |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención completa y RoPE, perteneciente a la generación Qwen2.5 de Alibaba. El ajuste de instrucciones del modelo base combina datos de instrucciones de alta calidad con optimización por preferencias (fase de alineación post-entrenamiento); los detalles exactos de volumen de tokens de entrenamiento, composición del dataset y método de alineación no se detallan en la información proporcionada.

Lo específico de este repositorio es la capa de ejecución orientada a NPU: NPX_Toolkit expone `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench` sobre el backend NPX6, e incluye una ruta de cuantización W8A8 con cuantización por filas (`--q8-0-row-scale`), que reduce el tamaño de los tensores y permite activar la ruta de 8 bits en el NPU (`NPX_W8A8=1`). Los comandos de ejemplo fuerzan `-at f16` para el KV cache y `-fa on` para atención flash. No se documenta ninguna innovación propia del modelo (decodificación especulativa o atención lineal) en esta información.

## Capacidades

- Generación de texto instructiva con seguimiento de instrucciones multi-turno.
- Razonamiento matemático y lógico de nivel medio-alto para su tamaño (capcidades del modelo base Qwen2.5).
- Generación y edición de código en múltiples lenguajes.
- Soporte de tool calling y function calling estructurado (JSON Schema) en el modelo base.
- Capacidad de agente multi-paso con razonamiento encadenado.
- Capacidades multilingües amplias, incluidas lenguas europeas y asiáticas (sin listado confirmado aquí).
- Servidor compatible con la API de OpenAI mediante `llama-server`, lo que permite integrarlo en clientes existentes.
- Inferencia en NPU NPX6 con dos rutas de precisión: FP16 y W8A8 con cuantización por filas.

## Casos de uso

- Asistente de cabina o centro de información vehicular en el R-Car X5H: el modelo se ejecuta en el NPU con 4,7 tok/s en FP16, suficiente para respuestas conversacionales cortas con guiones predecibles y sin salida a la nube, manteniendo privacidad de datos.
- Copiloto de diagnóstico embebido: con soporte de tool calling, el modelo puede invocar funciones que consultan señales del vehículo o del bus CAN y devolver resúmenes en lenguaje natural.
- Automatización documental en el propio dispositivo: resumen y extracción de entidades de manuales técnicos y partes de trabajo usando los 4.096 tokens de contexto configurados en los ejemplos del SDK.
- Servidor de desarrollo interno con API OpenAI-compatible: `llama-server` en el R-Car permite prototipar aplicaciones sin depender de infraestructura en la nube, útil en equipos de prototipado con acceso limitado a red.
- Evaluación de viabilidad en hardware embebido: `llama-bench` con `pp512` y `tg64` permite trazar curvas de latencia y determinar si el NPX6 cumple los presupuestos de tiempo real antes de portar el modelo a producción.
- Referencia de cuantización para automatización de CI: los SHAs y los comandos de `llama-quantize` permiten reproducir exactamente el artefacto W8A8 medido e integrarlo en un pipeline de validación de regresión de precisión.

## Benchmarks y rendimiento

Rendimiento medido en un NPX6 (12 núcleos, 1066 MHz), batch 1, proporcionado por el autor del repositorio:

| SDK | Precision | Decode (tok/s) | Prefill 512 tok (tok/s) | KL vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,70 | 267 | 5,4e-05 | 99,7 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 7,00 | 276 | 0,014 | 94,9 % |
| FP16, 2048 tok en caché | FP16 | 4,15 | 219 | no disponible | no disponible |
| W8A8, 2048 tok en caché | W8A8 | 5,84 | 230 | no disponible | no disponible |

Las métricas de precisión se obtuvieron con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 conjuntos de 256 tokens). No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware de referencia: SoC Renesas R-Car X5H con NPU NPX6 (12 núcleos a 1066 MHz); SDK probado con xOS v4.32.
- Memoria del NPU: los comandos de ejemplo reservan `NPX_MEMORY_MB=18432`, es decir, 18 GB de memoria para el NPU, coherente con el GGUF FP16 de un modelo de 7.600 millones de parámetros.
- GPU de consumo: no aplica ni está validado; el repositorio se centra en el NPU NPX6. No se proporcionan cifras para GPUs dedicadas (A100, H100, RTX 4090).
- Opciones de despliegue: NPX_Toolkit (`llama-cli`, `llama-server`, `llama-bench`) con backend NPX; el GGUF también es compatible con llama.cpp estándar fuera del NPU, aunque no se documentan métricas en esta información.
- Latencia: 4,70 tok/s en decodificación FP16 y 7,00 tok/s en W8A8 con batch 1; prefill de 267 y 276 tok/s respectivamente para 512 tokens de entrada.
- Tamaño del artefacto: el repositorio indica que el SDK completo se distribuye como tarball `npx-llm-b001-1.0-rc5.tgz` con SHA-256 publicado.
- Acceso: la descarga del SDK requiere cuenta myRenesas y acceso al portal seguro Gen5 R-Car X5x SW AI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision evaluada | Licencia | Despliegue |
|---|---|---|---|---|---|
| Renesas/Qwen2.5-7B-Instruct-GGUF | 7.600 millones | 128.000 (4.096 en ejemplos) | FP16, W8A8 | Apache 2.0 | NPX6 NPU en R-Car X5H |
| Qwen/Qwen2.5-7B-Instruct | 7.600 millones | 128.000 | BF16/F16 original | Qwen (Apache 2.0 para la mayoría de variantes) | GPU/CPU, vLLM, TGI |
| bartowski/Qwen2.5-7B-Instruct-GGUF | 7.600 millones | 128.000 | FP16, Q8_0, Q4_K_M, etc. | Apache 2.0 | llama.cpp en CPU/GPU |
| Llama 3.1 8B Instruct (referencia) | 8.000 millones | 128.000 | BF16 | Llama Community License | llama.cpp, vLLM |

Los dos primeros son el mismo modelo en repositorios distintos: el de Renesas añade la validación en NPU NPX6 y los artefactos de cuantización W8A8 con SHA. No hay datos de benchmarks comparativos estándar en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: hay que descargar el GGUF FP16 de bartowski en la revisión `8911e8a` y verificar el SHA-256, o el modelo no será el que se midió.
- El SDK NPX_Toolkit no es de descarga libre: requiere cuenta myRenesas y se distribuye por portal seguro; el acceso puede retrasar la evaluación.
- La cuantización W8A8 reduce la fidelidad: KL frente a CPU F32 pasa de 5,4e-05 a 0,014 y el porcentaje de coincidencia de top token baja del 99,7 % al 94,9 %, lo que puede degradar tareas sensibles a la precisión numérica.
- La decodificación a 4,70-7,00 tok/s limita el uso a respuestas cortas; no es adecuada para generación larga o razonamiento extenso en tiempo real sin optimizar la ventana de contexto.
- El rendimiento empeora con el caché lleno: con 2.048 tokens en caché la decodificación baja a 4,15 y 5,84 tok/s.
- Se requiere cargar el driver del NPU antes de ejecutar; los comandos de ejemplo asumen permisos de root en la placa.
- Riesgo de alucinación estándar de un modelo instructivo de 7B sin búsqueda externa; en entornos embebidos conviene validar salidas con reglas o esquemas.
- No se documentan en la información disponible sesgos específicos, limitaciones idiomáticas del modelo base ni evaluaciones de seguridad.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el uso del SDK y del hardware está sujeto a los términos de Renesas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- GGUF FP16 de bartowski (revisión medida): https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-GGUF/blob/8911e8a47f92bac19d6f5c64a2e2095bd2f7d031/Qwen2.5-7B-Instruct-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI (SDK NPX_Toolkit): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Web de Renesas: https://www.renesas.com/en
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
