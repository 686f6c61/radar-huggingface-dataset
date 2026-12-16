# ryugyosoft/onwx

## Resumen

onwx es un motor de inferencia y aplicación de escritorio desarrollado por ryugyosoft que ejecuta modelos de lenguaje (LLM) íntegramente en la NPU XDNA2 de los procesadores AMD Ryzen AI. A diferencia de otras soluciones que reparten la carga entre CPU, GPU y NPU, onwx ejecuta toda la computación de un token (operaciones matriciales, capas DeltaNet, atención y cabeza LM) sobre la NPU, dejando a la CPU únicamente la búsqueda de vocabulario y la selección del siguiente token.

El repositorio no contiene pesos de un modelo propio, sino el motor de inferencia, los programas compilados específicos para NPU de cada modelo soportado y la aplicación (servidor compatible con la API de OpenAI, interfaz de chat en navegador y aplicación de bandeja del sistema). Soporta modelos como Qwen3.5 9B, Qwen4 35B-A3B, Qwen3.5 4B, Ternary Bonsai, llm-jp, Qwen3.6 e Inkling.

Su relevancia radica en el rendimiento en la fase de precarga de prompt (time-to-first-token) y en la generación con decodificación especulativa (MTP), donde supera a FastFlowLM 1.0.15 en pruebas comparativas sobre Ryzen AI Max+ 395. La licencia es Apache 2.0 y los idiomas declarados son japonés e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de inferencia para NPU AMD XDNA2; soporta modelos con DeltaNet, atención y MTP (multi-token prediction) |
| Parámetros totales | No disponible (depende del modelo cargado; el repo no incluye pesos) |
| Parámetros activos | No disponible (Qwen4 35B-A3B es MoE con ~3B activos según la model card) |
| Longitud de contexto | Hasta 32K tokens en los benchmarks publicados |
| Tipos de cuantización | No disponible explícitamente; se menciona Qwen4 35B-A3B en formato Q4 |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Programas NPU precompilados por modelo; los pesos se descargan desde la aplicación |

## Arquitectura y entrenamiento

onwx no es un modelo entrenado, sino un motor de inferencia especializado. Ejecuta la totalidad del cálculo por token en la NPU XDNA2: operaciones matriciales, capas DeltaNet, mecanismo de atención y cabeza de lenguaje. Los programas para NPU se compilan por modelo, de modo que el usuario no espera compilación en su equipo.

Incluye decodificación especulativa mediante MTP (multi-token prediction), activada por defecto en la interfaz de chat y en la API. El MTP realiza una preparación al final de la precarga (cálculo de las capas MTP sobre los últimos 128 tokens del prompt) y puede desactivarse con `ONWX_MTP=0`. La aplicación se distribuye con instaladores para Windows 11 y Ubuntu (este último experimental, probado en Ubuntu 26.04), e incluye servidor compatible con la API de OpenAI, chat web y aplicación de bandeja.

## Capacidades

- Ejecución de LLM completamente sobre NPU AMD XDNA2 (Ryzen AI 300 / Ryzen AI Max).
- Servidor compatible con la API de OpenAI para integración con clientes existentes.
- Interfaz de chat en navegador y aplicación de bandeja del sistema con descarga y cambio de modelos.
- Decodificación especulativa (MTP) para acelerar la generación.
- Soporte de múltiples modelos: Qwen3.5 9B, Qwen4 35B-A3B, Qwen3.5 4B, Ternary Bonsai, llm-jp, Qwen3.6 e Inkling.
- Capacidades heredadas del modelo cargado (razonamiento, código, etc.); no son propias del motor.
- No se declara soporte de tool calling, agentes ni visión a nivel de motor en la información disponible.

## Casos de uso

- Asistente local en portátiles con Ryzen AI: ejecutar un LLM de 9B o 35B-A3B sin GPU dedicada, aprovechando la NPU para reducir consumo y liberar CPU/GPU.
- Integración con herramientas existentes vía API OpenAI-compatible: apuntar clientes (editores, frameworks de agentes, scripts) al servidor local de onwx sin cambiar código.
- Procesamiento de documentos largos: la precarga rápida (hasta 32K tokens) permite resumir o consultar contratos, informes o código extenso con baja latencia inicial.
- Chat de escritorio para usuarios finales: la aplicación de bandeja con descarga y cambio de modelos simplifica el uso sin conocimientos técnicos.
- Desarrollo y pruebas offline: ejecutar inferencias en entornos sin conexión o con requisitos de privacidad, manteniendo los datos en el equipo.
- Evaluación comparativa de motores NPU: usar los benchmarks publicados (precarga y generación frente a FastFlowLM) como referencia para decidir el motor en despliegues Ryzen AI.
- Investigación en japonés e inglés: emplear modelos como llm-jp para tareas en japonés sobre hardware AMD.

## Benchmarks y rendimiento

Datos comparativos publicados en la model card (Ryzen AI Max+ 395, onwx 2.1.1 frente a FastFlowLM 1.0.15, prompts de 1K a 32K tokens):

| Modelo | Métrica | onwx 2.1.1 | FLM 1.0.15 | Mejora |
|---|---|---|---|---|
| Qwen3.5 9B (Windows) | Precarga (tok/s) | 1021–1264 | 429–474 | 2.3–2.7x |
| Qwen3.5 9B (Ubuntu) | Precarga (tok/s) | 1029–1290 | 398–456 | 2.4–2.9x |
| Qwen4 35B-A3B (Windows) | Precarga (tok/s) | 567–731 | 479–581 | 1.1–1.5x |
| Qwen4 35B-A3B (Ubuntu) | Precarga (tok/s) | 608–804 | 634–749 | 0.96–1.2x |
| Qwen3.5 9B (Windows) | Generación con MTP (tok/s) | 9.3–15.2 | 6.7–9.2 | superior |
| Qwen3.5 9B (Windows) | Generación sin MTP (tok/s) | 9.2–11.8 | 6.7–9.2 | +29–37% |
| Qwen4 35B-A3B (Windows) | Generación con MTP (tok/s) | 13.8–16.6 | 14.1–15.0 | variable |
| Qwen4 35B-A3B (Windows) | Generación sin MTP (tok/s) | 13.2–15.2 | 14.1–15.0 | similar |

Notas: en Qwen3.5 9B con 32K tokens, el primer token tarda 30 s en onwx frente a 71 s en FLM (Windows). En Qwen4 35B-A3B sin MTP, FLM es ligeramente más rápido a partir de 4K tokens en Windows (32K: 13.2 frente a 14.1 tok/s).

## Requisitos de hardware

- NPU XDNA2 en procesadores AMD Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370) o Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395).
- Windows 11 con driver NPU de AMD (32.0.203 o posterior) o Ubuntu 26.04 (experimental) con driver amdxdna y runtime XRT (pyxrt).
- Memoria RAM: 16 GB mínimo (Ternary Bonsai 2 27B usa ~8.8 GB).
- En Ubuntu, límite de memlock superior a 8 MB (`* - memlock unlimited`).
- No requiere GPU dedicada; la inferencia es íntegramente en NPU.
- Despliegue: instalador PowerShell (Windows) o script bash (Ubuntu); servidor API OpenAI-compatible incluido. No se mencionan vLLM, llama.cpp ni Ollama.
- Throughput y latencia: ver tabla de benchmarks (precarga hasta ~1290 tok/s en 9B; generación ~9–17 tok/s según modelo y MTP).

## Comparativa con modelos similares

| Aspecto | onwx | FastFlowLM (FLM) 1.0.15 | onw (Intel NPU) |
|---|---|---|---|
| Plataforma | NPU AMD XDNA2 | NPU AMD XDNA2 | NPU Intel Core Ultra |
| Precarga (9B, Windows) | 1021–1264 tok/s | 429–474 tok/s | No disponible |
| Generación (9B, MTP) | 9.3–15.2 tok/s | 6.7–9.2 tok/s | No disponible |
| Modelos soportados | Qwen3.5/4, Bonsai, llm-jp, etc. | No disponible | Distintos a onwx |
| Licencia | Apache 2.0 | No disponible | No disponible |
| API OpenAI-compatible | Sí | No disponible | No disponible |

## Limitaciones y advertencias

- Exclusivo para NPU AMD XDNA2; no funciona en Intel NPU (requiere la app hermana onw) ni en GPUs.
- Los modelos y programas NPU son específicos de onwx; no son intercambiables con onw.
- Soporte de Ubuntu experimental (solo reportado en 26.04) y requiere XRT y ajuste de memlock.
- El repositorio no contiene pesos de modelo; el tamaño del repo es 0.0 GB.
- Idiomas declarados limitados a japonés e inglés.
- No se declaran capacidades de tool calling, agentes ni visión a nivel de motor.
- Riesgo de alucinación y sesgos heredados del modelo cargado, no evaluados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero los modelos subyacentes pueden tener licencias propias que deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/ryugyosoft/onwx
- App hermana para Intel NPU (onw): https://huggingface.co/ryugyosoft/onw
- FastFlowLM (comparativa): https://github.com/FastFlowLM/FastFlowLM
- PPA de Lemonade (XRT en Ubuntu): https://launchpad.net/~lemonade-team/+archive/ubuntu/stable
- Driver XDNA de AMD: https://github.com/amd/xdna-driver
