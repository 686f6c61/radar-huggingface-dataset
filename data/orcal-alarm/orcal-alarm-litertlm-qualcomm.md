# orcal-alarm/orcal-alarm-litertlm-qualcomm

## Resumen

Orcal Alarm LiteRT-LM Qualcomm es un repositorio de paquetes `.litertlm` precompilados en formato AOT (ahead-of-time) para la NPU Qualcomm Hexagon HTP, orientados a la ejecucion de modelos de lenguaje en dispositivos Android. Lo publica el proyecto Orcal Alarm y contiene dos familias de artefactos: Qwen3-1.7B (cuantizado `a16w8` con calibracion SRQ de 32 prompts) y Gemma 4 E2B IT (derivado de `litert-community/gemma-4-E2B-it-litert-lm`). Cada artefacto esta compilado especificamente para una plataforma Snapdragon concreta, de modo que el binario se ajusta al nivel de HTP del SoC objetivo.

El problema que resuelve es la friccion de desplegar LLM en movil: en lugar de exportar y compilar en el dispositivo, el autor entrega binarios ya compilados para SM8550 (Snapdragon 8 Gen 2, HTP v73), SM8650 (Snapdragon 8 Gen 3, HTP v75), SM8750 (Snapdragon 8 Elite, HTP v79) y SM8850 (Snapdragon 8 Elite Gen 5, HTP v81). Se ejecutan sobre el runtime `litertlm-android:0.20.1` con QAIRT 2.52.0 y aprovechan el backend NPU Hexagon, con fallback automatico a GPU/CPU si la NPU no esta disponible.

Es relevante ahora porque la inferencia local en telefonos de gama alta con aceleracion NPU es una via practica para asistentes privados y de baja latencia. El repo pesa 19.9 GB porque incluye los ocho binarios por SoC, aunque cada artefacto individual ronda entre 1.9 y 3.6 GiB. La licencia declarada es Apache-2.0, con la salvedad de que los artefactos Gemma heredan los terminos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B y Gemma 4 E2B IT), compilado AOT para Qualcomm Hexagon HTP |
| Parametros totales | 1.7B (Qwen3-1.7B); no disponible para Gemma 4 E2B IT |
| Parametros activos | no disponible (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `a16w8` (activaciones 16 bits, pesos 8 bits) en Qwen3; no disponible para Gemma 4 E2B IT |
| Idiomas soportados | Calibracion SRQ en `en` + `zh` para Qwen3; idiomas de inferencia no disponibles |
| Licencia | Apache-2.0 (Gemma sujeta a Gemma Terms of Use) |
| Formato de pesos | `.litertlm` (LiteRT-LM, pesos inline) |
| Runtime | `com.google.ai.edge.litertlm:litertlm-android:0.20.1`, QAIRT 2.52.0 |
| Toolchain | `ai-edge-litert==2.1.2a2`, `ai-edge-litert-sdk-qualcomm==0.1.0`, `litert_lm_builder==0.20.1` |
| SoCs objetivo | SM8550, SM8650, SM8750, SM8850 |
| Tamano del repo | 19.9 GB (ocho artefactos) |

## Arquitectura y entrenamiento

Los modelos subyacentes son transformers densos: Qwen3-1.7B, de la familia Qwen3, y Gemma 4 E2B IT, un modelo instructivo de la familia Gemma 4. El repositorio no entrena modelos nuevos, sino que empaqueta y compila artefactos ya existentes para la NPU Hexagon. La innovacion tecnica esta en el pipeline de compilacion: Qwen3-1.7B se convierte con `litert-torch` y `tfl_converter`, se calibra con SRQ (static range quantization) sobre 32 prompts de dominio en ingles y chino, y se compila AOT por SoC con `dsp_optimization_strategy: SUSTAINED_HIGH_PERFORMANCE` y pesos inline. Gemma 4 E2B IT parte de `gemma-4-E2B-it_NPU_Uncompiled.litertlm` y se recompila por SoC con 12 secciones inline y cero secciones externas `TFLiteWeights` para compatibilidad con `litertlm-android:0.20.1`.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO en la informacion disponible. La calibracion SRQ es el unico proceso de ajuste descrito y afecta solo a los rangos de cuantizacion, no a los pesos del modelo.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Qwen3-1.7B y Gemma 4 E2B IT.
- Inferencia en dispositivo sobre NPU Hexagon con fallback automatico a GPU/CPU.
- Ejecucion AOT por SoC, sin compilacion en el dispositivo.
- Soporte de calibracion bilingue (ingles y chino) en Qwen3-1.7B.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues mas alla de `en`/`zh`: no disponibles.

## Casos de uso

- Asistentes de voz en Android: el paquete `qwen3_1_7b_qualcomm_SM8750.litertlm` se integra en una app que ejecuta el modelo sobre la NPU Hexagon, con fallback a CPU si la NPU no inicializa, ofreciendo respuestas locales sin enviar audio a la nube.
- Traduccion y resumen offline en ingles y chino: la calibracion SRQ de Qwen3-1.7B esta hecha sobre prompts en `en` y `zh`, lo que lo hace adecuado para tareas de traduccion y resumen en esos idiomas en movilidad.
- Procesamiento de texto en dispositivos de gama alta sin conexion: los binarios para SM8550 y SM8650 cubren Snapdragon 8 Gen 2 y 8 Gen 3, lo que permite desplegar en telefonos de 2022-2023 con NPU HTP v73/v75.
- Prototipado de apps LiteRT-LM: el repo sirve como referencia de integracion con `litertlm-android:0.20.1` y QAIRT 2.52.0, con artefactos listos para usar en lugar de tener que compilar.
- Evaluacion de rendimiento NPU por generacion de SoC: al incluir binarios para cuatro plataformas, permite comparar latencia y throughput entre HTP v73, v75, v79 y v81 con el mismo modelo.
- Asistentes privados en el dispositivo: al ejecutarse localmente sobre la NPU, el texto no sale del telefono, lo que encaja en escenarios de salud, finanzas personales o notas privadas.
- Fallback en produccion: la app puede intentar NPU, luego GPU y luego CPU, lo que facilita desplegar en un parque heterogeneo de dispositivos Snapdragon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los artefactos Qwen3-1.7B pesan entre 1975.9 y 1977.0 MiB; los de Gemma 4 E2B IT entre 2494.4 y 3592.6 MiB, segun SoC.
- GPU recomendadas: no aplica; el objetivo es la NPU Hexagon HTP de los SoC SM8550, SM8650, SM8750 y SM8850.
- Compatibilidad consumer: si, en telefonos con Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite o 8 Elite Gen 5. No se documenta soporte para otras GPU o NPU.
- Opciones de despliegue: runtime `litertlm-android:0.20.1` con QAIRT 2.52.0; fallback a GPU/CPU dentro de Orcal Alarm. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orcal Alarm LiteRT-LM Qualcomm (Qwen3-1.7B) | 1.7B | no disponible | `.litertlm` AOT por SoC | Apache-2.0 | Hugging Face |
| Orcal Alarm LiteRT-LM Qualcomm (Gemma 4 E2B IT) | no disponible | no disponible | `.litertlm` AOT por SoC | Gemma Terms of Use | Hugging Face |
| Qwen/Qwen3-1.7B (upstream) | 1.7B | no disponible | safetensors | Apache-2.0 | Hugging Face |
| litert-community/gemma-4-E2B-it-litert-lm (upstream) | no disponible | no disponible | `.litertlm` | Gemma Terms of Use | Hugging Face |

## Limitaciones y advertencias

- El repositorio no entrena modelos; cualquier sesgo o limitacion de Qwen3-1.7B y Gemma 4 E2B IT se hereda sin cambios.
- Riesgo de alucinacion propio de modelos de 1.7B y de la familia Gemma 4 E2B, sin mitigaciones adicionales documentadas.
- Los binarios estan atados a SoC concretos: un `.litertlm` para SM8550 no esta garantizado en SM8650 ni en otras plataformas.
- La calibracion SRQ de Qwen3 se hizo con 32 prompts en `en` y `zh`; el rendimiento en otros idiomas puede degradarse.
- Los artefactos Gemma 4 E2B IT estan sujetos a Gemma Terms of Use, no solo a Apache-2.0; el uso comercial debe revisarse contra esos terminos.
- El fallback a GPU/CPU lo gestiona la app Orcal Alarm, no el propio paquete; sin esa logica, un fallo de NPU puede impedir la inferencia.
- No se documentan contexto maximo, licencia de pesos para Gemma 4 E2B IT ni idiomas de inferencia soportados.
- El repo pesa 19.9 GB por incluir ocho artefactos; conviene descargar solo el binario del SoC objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/orcal-alarm/orcal-alarm-litertlm-qualcomm
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Gemma 4 E2B IT LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Repositorio Orcal Alarm: https://github.com/orcal-alarm
