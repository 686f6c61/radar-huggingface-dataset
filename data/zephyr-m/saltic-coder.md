# Zephyr-M/saltic-coder

## Resumen

Saltic Coder es un ajuste fino (finetune) de Gemma 4 E2B, identificado en Hugging Face como `Zephyr-M/saltic-coder`, especializado en generar código en Saltic, un lenguaje de programación compilado a código nativo del procesador. El modelo parte de `unsloth/gemma-4-E2B-it` (aproximadamente 2 000 millones de parámetros) y se entrena con QLoRA mediante Unsloth, seguido de rondas de autoaprendizaje con GRPO. Su objetivo es que el conocimiento del lenguaje resida en los pesos y no en el contexto, de modo que el usuario no tenga que incluir documentación ni ejemplos para obtener programas válidos.

La relevancia del modelo radica en que Saltic es un lenguaje con muy pocos datos públicos: la mayor parte del conocimiento se ha tenido que inyectar con una combinación de supervisión (unas 200 000 líneas de código, 4 466 ejemplos) y refuerzo con compilador real. La versión v0.7 alcanza un 73,2 % de pass@1 en la primera etapa de su benchmark (14 tareas) y un 42 % sobre las 50 tareas totales, con un 89,3 % de compilación correcta declarada. Los pesos se distribuyen en formato GGUF BF16 (8,7 GB) y como adaptador LoRA de rango 64.

El proyecto está en desarrollo activo (v0.1 a v0.7 en el repositorio, con versiones etiquetadas) y se publica bajo licencia Apache 2.0, lo que permite uso comercial. Está orientado a desarrolladores e investigadores que quieran generar, evaluar o extender Soporte de un DSL propio con un modelo de tamaño reducido que quepa en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (base `unsloth/gemma-4-E2B-it`), ajustada con QLoRA y GRPO; no se especifica variante exacta |
| Parametros totales | Aproximadamente 2 000 millones de parámetros de trabajo según la model card (recuento sin verificar por Hugging Face; no se infiere del tamaño de los pesos) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en BF16 (precisión nativa de Gemma, 8,7 GB); el autor indica que la cuantización agresiva degrada el conocimiento de Saltic y que otras cuantizaciones deben generarse con `llama-quantize` desde BF16 |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) y adaptador LoRA en safetensors (`saltic-coder-gemma4-e2b-v0.7-lora/`, rango 64) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Gemma 4 E2B mediante QLoRA con Unsloth. El adaptador LoRA tiene rango 64 en la versión v0.7 (en v0.1 a v0.4 fue de rango 16; la versión v0.4-r64-sft se entrenó desde la base con aproximadamente 96 millones de parámetros de adaptador frente a unos 24 millones en rango 16). La v0.7 se describe como un "доучивание" (continuación de entrenamiento) de la versión de Kaggle 21 con `--practice --grpo-minutes 180 --lr 5e-6`.

El entrenamiento combinó dos fases. La primera fue supervisada, con aproximadamente 200 000 líneas de código Saltic y 4 466 ejemplos de tipo archivo y habilidad; la segunda fue GRPO con el compilador real de Saltic como verificador (reward) y repetición de ejemplos antiguos para mitigar el olvido catastrófico. Las versiones v0.3, v0.4 y v0.5 usan rondas de autoaprendizaje de 2,5 horas. No se han publicado detalles sobre la composición lingüística del dataset, el número exacto de tokens vistos ni sobre si hubo etapas adicionales de DPO o RLHF fuera del GRPO descrito. Todas las cifras del benchmark declaradas por el autor están marcadas como no verificadas (`verified: false`).

## Capacidades

- Generación de código en Saltic, orientada a programas completos y funciones con entrada/salida vía `io.show`.
- Generación de texto conversacional en ruso e inglés, heredada del modelo base `gemma-4-E2B-it`.
- Autoaprendizaje guiado por compilador: el flujo de entrenamiento usa errores reales del compilador Saltic como señal de refuerzo.
- Razonamiento sobre el dominio específico del lenguaje: el autor declara que no es necesario incluir documentación o ejemplos en el contexto.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con `llama.cpp` al distribuirse en GGUF.
- Soporte de tool calling, function calling y uso como agente: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo thinking explícito: no disponible.

## Casos de uso

- Generación de código Saltic en el editor: el modelo produce programas que se compilan con el compilador oficial, por lo que se integra en un plugin de editor que envía la especificación y recibe código validado.
- Aprendizaje y demostración del lenguaje: al no requerir documentación en el contexto, sirve para herramientas de introducción a Saltic que explican ejemplos y los ejecutan.
- Generación de tests y funciones auxiliares: el modelo puede emplearse para completar cuerpos de funciones cuyos tests ya existen y se ejecutan en CI con el compilador Saltic.
- Evaluación comparativa de futuros modelos de código: el propio autor libera el banco `saltic-bench-r1` (14 tareas de la etapa 1 y 36 de la etapa 2), por lo que cualquier investigador puede reutilizarlo como suite de validación de modelos de código de dominio específico.
- Filtrado o traducción de código entre lenguajes: usar el modelo como componente que reescribe fragmentos de código en Saltic para migraciones o para construir datasets de entrenamiento.
- Investigación sobre autoaprendizaje con recompensas programáticas: el repositorio incluye gráficos de recompensa y comparativas entre versiones, lo que facilita reproducir experimentos de GRPO con verificador sintáctico.
- Despliegue en microservicio de generación de código en ruso: al soportar ru y en, encaja en asistentes internos de desarrollo en entornos rusohablantes.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el `model-index` y en la model card (cifras no verificadas):

| Evaluación | Métrica | Valor |
|---|---|---|
| saltic-bench-r1, etapa 1 (14 tareas) | pass@1 | 73,2 % |
| saltic-bench-r1, etapa 1 (14 tareas) | pass@4 | 78,6 % |
| saltic-bench-r1, etapa 1 (14 tareas) | Tasa de compilación (`compile_rate`) | 89,3 % |

Comparativa de versiones publicada por el autor (pass@1 sobre 50 tareas totales):

| Versión | pass@1 (etapa 1) | pass@1 (50 tareas) | Compilación |
|---|---|---|---|
| v0.7 | 73 % | 42 % | 89,3 % |
| v0.6 | 79 % | 40 % | Sin dato exacto |
| v0.5 | 79 % | 44 % | 95 % |
| v0.4 | 64 % | 41 % | 82 % |
| v0.4-r64-sft | 68 % | Sin dato | 89 % |
| v0.3 | 57 % | Sin dato | 86 % |
| v0.2 | 50 % | Sin dato | 73 % |
| v0.1 | 0 % | Sin dato | 39 % |
| Base Gemma 4 E2B sin entrenar | 0 % | Sin dato | 0 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal GGUF BF16 pesa 8,7 GB, por lo que se puede ejecutar en GPU con 12 GB o más de VRAM (reservando margen para el contexto activo). El autor advierte que cuantizar a 4 bits degrada el conocimiento de Saltic, por lo que no se recomienda por debajo de BF16.
- GPU recomendadas para entrenamiento: el autor entrenó en T4 gratuita de Kaggle, así que un T4, L4 o RTX 3060 con 16 GB es suficiente para replicar QLoRA.
- GPU para inferencia: A100, H100, L40S, RTX 4090 o RTX 3090 pueden servir el modelo en BF16 sin problemas; RTX 4060 Ti de 16 GB o RTX 4070 con 12 GB también son viables si el contexto es moderado.
- Opciones de despliegue: llama.cpp y derivados (la librería declarada es `gguf`); el adaptador LoRA se puede cargar sobre la base con bibliotecas que soporten LoRA. Servidores concretos como vLLM, Ollama o TGI no están declarados en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en benchmarks estándar para comparar directamente con alternativas. La comparación más fiable es con la versión base y con versiones anteriores del propio proyecto, según las cifras declaradas por el autor:

| Modelo | Parámetros (aprox.) | Contexto | pass@1 (saltic-bench-r1, etapa 1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saltic-coder v0.7 | ~2 000 M | No disponible | 73,2 % | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| saltic-coder v0.5 | ~2 000 M | No disponible | 79 % (sobre 50 tareas: 44 %) | Apache 2.0 | Tag `v0.5` |
| saltic-coder v0.4 | ~2 000 M | No disponible | 64 % | Apache 2.0 | Tag `v0.4` |
| Gemma 4 E2B sin entrenar | ~2 000 M | No disponible | 0 % | Apache 2.0 | Hugging Face (`unsloth/gemma-4-E2B-it`) |

No hay modelos comparables de terceros para un lenguaje propietario como Saltic; los modelos generales de código no pueden generar Saltic sin entrenamiento adicional.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en Saltic: los resultados en código convencional (Python, C++, etc.) no están medidos ni declarados.
- La cuantización a 4 bits rompe el conocimiento del lenguaje según el autor, así que no debe usarse GGUF Q4 para generación de código.
- El rendimiento sobre las 50 tareas totales es del 42 % de pass@1 en v0.7, frente al 73 % en la etapa 1; la etapa 2 (36 tareas) es significativamente más difícil y no se supera con fiabilidad.
- Existe olvido regresivo entre versiones: en v0.7 empeoran tareas como `reverse`, `primes`, `overlap-count`, `rotate-string`, `tribonacci`, `battery`, `median` y `rps` respecto de v0.6.
- Las cifras de benchmark están marcadas como no verificadas por Hugging Face (`verified: false`) y proceden del propio autor.
- Todos los datos de idioma se limitan a ruso e inglés; no se declara soporte de español ni de otros idiomas.
- La documentación de la model card está en ruso y las instrucciones y errores del compilador pueden aparecer en ese idioma, lo que afecta a la precisión de salida en contextos hispanohablantes.
- No se informa de la longitud de contexto soportada; ello impide determinar el tamaño máximo de programa o prompt en producción.
- Riesgo de alucinación sintáctica: el autor documenta que las primeras versiones inventaban sintaxis, y aunque v0.7 alcanza un 89,3 % de compilación, todavía existe una tasa no despreciable de código inválido.
- Licencia Apache 2.0: permite uso comercial con atribución; no se indican restricciones adicionales de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Zephyr-M/saltic-coder
- Repositorio del lenguaje Saltic: https://github.com/zephyr-m/saltic
- Base del modelo: https://huggingface.co/unsloth/gemma-4-E2B-it
- Versión v0.6: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.6
- Versión v0.5: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.5
- Versión v0.4: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.4
- Versión v0.4-r64-sft: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.4-r64-sft
- Versión v0.3: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.3
- Versión v0.2: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.2
- Gráfico de entrenamiento v0.7: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.7.png
- Gráfico de entrenamiento v0.4: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.4.png
- Gráfico de entrenamiento v0.3: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.3.png
- Gráfico de entrenamiento v0.2: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.2.png
