# OsamaAli313/genelens-qwen3-4b-promoter

## Resumen

GeneLens-Qwen es un adaptador LoRA sobre el modelo base Qwen3-4B-Base, desarrollado por OsamaAli313, especializado en una tarea muy concreta de genómica computacional: la clasificación binaria de ventanas de 70 pares de bases de ADN humano para determinar si corresponden a un promotor core. El modelo no es un asistente conversacional, sino un clasificador que emite un único token (`0` o `1`) y cuya puntuación se obtiene del softmax sobre los logits de esos dos tokens. Se distribuye tanto como adaptador PEFT (safetensors) como en formato GGUF Q5_K_M de 2,89 GB, lo que permite ejecutarlo en CPU de portátil sin GPU.

El modelo parte de Qwen3-4B-Base (4.022.468.096 parámetros totales) y se entrena con LoRA de rango 32 en bf16 usando Unsloth sobre 47.072 ventanas del conjunto GUE `prom_core_all`. Ofrece dos variantes: "spaced" (recomendada, con bases separadas por espacios) y "raw" (secuencia como cadena continua). La relevancia actual reside en que demuestra que un LLM de 4B parámetros puede alcanzar el rango alto de los modelos especialistas de ADN publicados (MCC 0,711 en test) ejecutándose de forma totalmente offline en hardware de consumo.

La licencia es Apache-2.0, aunque el autor advierte que la licencia de los datos GUE no está declarada y que el modelo es solo para investigación, no para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base) con adaptadores LoRA (r=32) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en la configuración de llama-server indicada; contexto nativo del base no especificado en la información |
| Tipos de cuantizacion | Q5_K_M (GGUF subido); el manifiesto lista cinco cuantizaciones construidas, solo Q5_K_M publicada |
| Idiomas soportados | en (la tarea es clasificación de secuencias de ADN, no generación de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (Q5_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA (r=32) sobre Qwen3-4B-Base, un transformer decoder-only de 4B parámetros. El entrenamiento se realizó con Unsloth en bf16 sobre Google Colab (GPUs L4 y A100), usando 47.072 ventanas de entrenamiento de 70 bp procedentes del conjunto GUE `prom_core_all`. La tarea se formula como clasificación de siguiente token: el prompt termina en `Label:` y el modelo debe emitir el token `0` (id 15) o `1` (id 16); la puntuación es el softmax sobre esos dos logits, que el autor describe explícitamente como una puntuación de preferencia, no una probabilidad calibrada.

La innovación principal es la representación "spaced" del ADN, con cada base separada por un espacio, que mejora la precisión frente a la variante "raw" (cadena continua). El formato de prompt es crítico: usar el formato equivocado para una variante destruye silenciosamente la precisión, por lo que la app de escritorio almacena el formato en un manifiesto junto a cada GGUF. No se menciona RLHF ni DPO; es un ajuste supervisado sobre una tarea de clasificación.

## Capacidades

- Clasificación binaria de ventanas de 70 bp de ADN humano: promotor core (`1`) o no promotor (`0`).
- Emisión de una puntuación de preferencia mediante softmax sobre dos logits (tokens 15 y 16).
- Dos variantes de entrada: "spaced" (recomendada) y "raw".
- Ejecución offline en CPU de portátil mediante GGUF y llama.cpp.
- Integración con app de escritorio GeneLens para Windows (importación de GGUF con verificación SHA-256 y lectura de manifiesto).
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre; es un clasificador de una sola salida.
- Capacidades multilingües: no aplica; la tarea es sobre secuencias de ADN.

## Casos de uso

- Anotación de promotores core en genomas: dado un genoma, deslizar ventanas de 70 bp y clasificar cada una para localizar regiones promotoras candidatas, aprovechando que el modelo corre en CPU y puede procesar grandes volúmenes sin GPU.
- Filtrado previo en pipelines de genómica: usar el modelo como primer filtro barato para reducir el espacio de búsqueda antes de análisis experimentales más costosos, dado su MCC de 0,711 en test.
- Investigación educativa y docencia: demostrar en un portátil, sin conexión, cómo un LLM ajustado con LoRA resuelve una tarea de biología computacional concreta.
- Validación de variantes: evaluar si una mutación en una ventana de 70 bp altera la puntuación de promotor, como señal exploratoria en estudios de regulación génica.
- Desarrollo de herramientas locales de bioinformática: integrar el GGUF en scripts o apps de escritorio que requieran privacidad total de los datos (las secuencias no salen del equipo).
- Reproducción de experimentos: el repositorio de GitHub incluye código, app, tests y ficheros de evidencia para replicar los resultados de MCC con tres semillas.

## Benchmarks y rendimiento

| Metrica | GeneLens-Qwen spaced | GeneLens-Qwen raw | Qwen3-4B-Base zero-shot |
|---|---|---|---|
| Test MCC (3 semillas) | 0,711 | 0,675 | 0,092 |

El autor sitúa el resultado en el extremo superior del rango publicado de MCC 64–73 para modelos especialistas de ADN, y advierte explícitamente que no está claramente por encima de ese rango. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje general, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el GGUF Q5_K_M (2,89 GB) se ejecuta en CPU.
- GPU recomendadas: no necesarias; el adaptador PEFT en bf16 puede cargarse en GPU (A100, L4) para entrenamiento o inferencia por lotes, pero no es requisito.
- Cabe en cualquier portátil consumer: aproximadamente 3–6 s por ventana en un Intel i5 de 6 hilos.
- Opciones de despliegue: llama.cpp (`llama-server`), app de escritorio GeneLens para Windows, PEFT + transformers para el adaptador.
- Latencia y throughput: 3–6 s por ventana en CPU de 6 hilos; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | MCC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GeneLens-Qwen (spaced) | 4B (LoRA) | 2.048 en config | Promotor core 70 bp | 0,711 | Apache-2.0 | HF + GGUF + app |
| GeneLens-Qwen (raw) | 4B (LoRA) | 2.048 en config | Promotor core 70 bp | 0,675 | Apache-2.0 | HF + GGUF |
| Qwen3-4B-Base zero-shot | 4B | no disponible | Promotor core 70 bp | 0,092 | Apache-2.0 | HF |
| Modelos especialistas de ADN publicados | no disponible | no disponible | Promotor core | rango 0,64–0,73 | variable | no disponible |

La información disponible no identifica por nombre modelos especialistas comparables concretos; solo se cita el rango agregado de MCC 64–73 de la literatura.

## Limitaciones y advertencias

- Solo para investigación; no es un dispositivo médico ni debe usarse para diagnóstico clínico.
- La puntuación es una preferencia (softmax sobre dos logits), no una probabilidad calibrada; no interpretar como confianza absoluta.
- El formato de prompt es estrictamente obligatorio: sin espacio ni salto de línea tras `Label:`, y con la variante correcta (spaced o raw); un formato incorrecto degrada la precisión de forma silenciosa.
- La licencia de los datos GUE no está declarada, lo que introduce incertidumbre sobre la redistribución y el uso comercial del modelo derivado.
- El modelo solo clasifica ventanas de 70 bp; no genera texto, no razona de forma general y no soporta tool calling ni agentes.
- Riesgo de alucinación en el sentido de emitir `0` o `1` con alta confianza en secuencias fuera de distribución; no se documentan análisis de sesgo ni de robustez fuera del conjunto GUE.
- El instalador de Windows no está firmado (SmartScreen advertirá); se debe verificar el SHA-256 en la página de releases.
- Idioma: solo inglés en metadatos; la tarea no es lingüística.

## Enlaces

- Hugging Face: https://huggingface.co/OsamaAli313/genelens-qwen3-4b-promoter
- GitHub (código, app, tests, benchmarks): https://github.com/Osamaali313/genelens-qwen
- Releases (instalador Windows v0.1.0): https://github.com/Osamaali313/genelens-qwen/releases/tag/v0.1.0
- Dataset GUE: https://huggingface.co/datasets/leannmlindsey/GUE
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
