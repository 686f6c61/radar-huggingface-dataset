# Nicolassuez/MiniCPM5-15B-A2.5B-W4A16

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) disperso desarrollado por OpenBMB dentro de la familia MiniCPM5, disenado especificamente para agentes que se ejecutan en dispositivo (on-device). El repositorio que nos ocupa, Nicolassuez/MiniCPM5-15B-A2.5B-W4A16, es una copia cuantizada en AWQ de 4 bits (grupo de 128, con `lm_head` en bf16) del modelo original publicado por OpenBMB, con licencia Apache-2.0.

El modelo combina 15.000 millones de parametros totales con aproximadamente 2.500 millones de parametros activos por token, lo que le permite ofrecer una relacion capacidad/eficiencia muy alta en hardware limitado. Segun la model card, supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y alcanza velocidad de decodificacion de 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria.

Es relevante ahora porque representa la tendencia de modelos de agente locales: soporte de tool calling, contexto largo y razonamiento matematico de nivel de medalla de oro en olimpiadas (CMO 2026 e IMO 2026), todo ello ejecutable en telefonos y PCs sin enviar datos privados a la nube. La cuantizacion W4A16 reduce el peso del repositorio a 8,6 GB, lo que facilita su despliegue en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (minicpm5_moe) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.5B (A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ 4-bit W4A16, grupo de 128, `lm_head` en bf16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos dispersa con 15B parametros totales y unos 2.5B activos por token. La model card menciona que construye sobre LES 1.0 e introduce un entrenamiento nativo de prefetch-routing, que mejora la precision de prediccion del prefetch de expertos en aproximadamente un 11% de media. Esta tecnica esta orientada a la inferencia en dispositivo, donde el ancho de banda de memoria es el cuello de botella: precargar los expertos que se van a activar permite mantener velocidades de decodificacion altas con un uso de memoria reducido (unos 3 GB para alcanzar 30 tokens/s en un iPhone 18 Pro Max).

El entrenamiento utilizo datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT de agentes y de RL sugiere etapas de ajuste supervisado orientadas a tareas de agente y un refinamiento por aprendizaje por refuerzo. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion porcentual del corpus.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en la final del CMO 2026 (123/126) y puntuacion de 32 en autoevaluacion del IMO 2026, por encima del corte de medalla de oro (29).
- Capacidades de agente de codigo y de trabajo general: compatible con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (etiqueta `tool-calling` en el repositorio).
- Razonamiento multi-paso y uso en pipelines de agente.
- Capacidad de contexto largo (etiqueta `long-context`; longitud exacta no disponible).
- Optimizado para inferencia en dispositivo (telefonos y PCs) con bajo consumo de memoria.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Agente de codigo local: el modelo puede integrarse en arneses como Claude Code o Codex para asistir en tareas de programacion directamente en el portatil del desarrollador, manteniendo el codigo y los datos privados en el dispositivo gracias a su naturaleza on-device.
- Asistente personal en movil: con unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y tareas de agente (calendario, correo, busquedas) sin enviar datos a la nube.
- Razonamiento matematico y tutorizacion: su rendimiento de nivel olimpico (CMO 2026, IMO 2026) lo hace adecuado para resolver problemas de matematicas competitivas y explicar soluciones paso a paso.
- Automatizacion de flujos de trabajo con tool calling: puede invocar APIs y funciones externas en pipelines de agentes de trabajo general, encadenando llamadas a herramientas para completar tareas administrativas o de extraccion de datos.
- Procesamiento de documentos largos en local: la ventana de contexto largo permite resumir y consultar documentacion extensa en un PC de sobremesa sin depender de servicios en la nube.
- Despliegue en edge para privacidad: empresas que manejan datos sensibles pueden ejecutar el modelo en hardware propio (PCs o dispositivos moviles) con la cuantizacion W4A16, que reduce el peso a 8,6 GB.
- Prototipado rapido en investigacion: la licencia Apache-2.0 y el formato safetensors compatible con transformers facilitan la experimentacion y el ajuste fino por parte de investigadores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20B |
| CMO 2026 (final oficial) | 123/126 | Certificacion oficial de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de medalla de oro (29) |
| Velocidad de decodificacion (iPhone 18 Pro Max, sin limite de memoria) | 52 tokens/s | Dato de la model card |
| Velocidad de decodificacion (iPhone 18 Pro Max, ~3 GB) | 30 tokens/s | Dato de la model card |

La model card afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales. No se han publicado en la informacion disponible resultados numericos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio W4A16 pesa 8,6 GB, por lo que se necesita del orden de 9-10 GB de VRAM para cargar los pesos completos en GPU, mas el espacio para el contexto y el estado de activaciones.
- GPU recomendadas: A100, H100 o RTX 4090 para despliegue en servidor o estacion de trabajo; en consumer GPU, una RTX 4090 (24 GB) o RTX 4080 (16 GB) pueden alojar el modelo cuantizado con holgura.
- Cabe en consumer GPU: si, en tarjetas con 12 GB o mas de VRAM en cuantizacion W4A16; con cuantizaciones GGUF mas agresivas (Q4_K_M o Q5) podria ajustarse en GPUs de 8-10 GB.
- Opciones de despliegue: transformers (formato nativo del repositorio), llama.cpp/Ollama si se generan pesos GGUF, y servidores de inferencia compatibles con endpoints (el repositorio incluye la etiqueta `endpoints_compatible`). No se confirma soporte nativo de vLLM o TGI en la informacion disponible.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restriccion de memoria y 30 tokens/s con ~3 GB de uso; no se dispone de cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | ~2.5B | no disponible | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B | ~3B | no disponible | no disponible | no disponible |
| Gemma-4-26B-A4B-it | 26B | ~4B | no disponible | no disponible | no disponible |
| LFM2.5-24B-A2B | 24B | ~2B | no disponible | no disponible | no disponible |

Segun la model card, MiniCPM5-15B-A2.5B supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y ocupa el primer puesto en AA-Index entre modelos de menos de 20B. Los datos de contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de agente donde el modelo invoca herramientas externas.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad publicadas.
- La longitud de contexto no esta especificada en la informacion disponible, lo que dificulta planificar despliegues con documentos muy largos.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones de los datasets de entrenamiento (UltraData) para usos comerciales especificos.
- El repositorio es una copia no oficial de un modelo de OpenBMB; para produccion se recomienda contrastar con el repositorio original y su revision.
- Las cifras de rendimiento (52 tokens/s, 30 tokens/s) corresponden a un dispositivo concreto (iPhone 18 Pro Max) y no son extrapolables a otro hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nicolassuez/MiniCPM5-15B-A2.5B-W4A16
- Modelo original (GPTQ): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GPTQ
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
