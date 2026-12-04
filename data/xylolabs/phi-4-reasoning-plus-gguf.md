# Xylolabs/Phi-4-reasoning-plus-GGUF

## Resumen

Phi-4-reasoning-plus-GGUF es una colección de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) desarrollado por Microsoft, especializado en razonamiento multi-paso y generación de cadenas de pensamiento. Esta versión GGUF no altera la arquitectura ni los pesos originales: se limita a comprimirlos en distintos niveles de precisión para hacer viable su ejecución en hardware de consumo.

El interés de esta publicación radica en que ofrece una escalera completa de cuantizaciones, desde Q2_K (5,92 GB) hasta Q8_0 (15,58 GB), calibradas con imatrix y evaluadas frente a una referencia BF16 mediante divergencia KL y acuerdo top-1. Esto permite a desarrolladores e investigadores elegir el equilibrio entre tamaño, fidelidad numérica y requisitos de memoria, desde GPUs de consumo de 24 GB hasta estaciones de trabajo con 96 GB o Apple Silicon con memoria unificada de 128 GB.

La licencia MIT del repositorio facilita su integración en productos comerciales, aunque conviene verificar las condiciones del modelo base de Microsoft. El contexto declarado en la model card es de 32K tokens para todos los perfiles de hardware listados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-reasoning-plus de Microsoft) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (según model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT (repositorio GGUF); condiciones del modelo base no especificadas en la información disponible |
| Formato de pesos | GGUF (llama.cpp); referencia BF16 usada para evaluación |

## Arquitectura y entrenamiento

El modelo base Phi-4-reasoning-plus es un transformer denso de aproximadamente 14,7 mil millones de parámetros desarrollado por Microsoft, orientado a tareas de razonamiento. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería a la documentación del modelo original de Microsoft, que no se incluye en la información proporcionada.

La contribución técnica de esta publicación es la cuantización GGUF con calibración mediante imatrix, que ajusta los parámetros de cuantización según la importancia de cada peso estimada a partir de datos de calibración. La model card reporta métricas de fidelidad frente a una referencia BF16 en WikiText-2 y en prosa reservada (held-out), lo que permite cuantificar la degradación introducida por cada nivel de compresión. No se mencionan innovaciones arquitectónicas adicionales en esta versión, ya que se trata de una conversión de formato, no de un modelo nuevo.

## Capacidades

- Generación de texto conversacional y de razonamiento multi-paso, al heredar las capacidades del modelo base Phi-4-reasoning-plus.
- Razonamiento explícito mediante cadenas de pensamiento (el modelo base emplea etiquetas think para delimitar el razonamiento interno).
- Ejecución local con llama.cpp, lo que permite inferencia offline y sin dependencia de servicios en la nube.
- Compatibilidad con endpoints (tag endpoints_compatible) para su despliegue en infraestructuras compatibles con la API de llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling, agentes o visión: no disponible en la información proporcionada para esta cuantización.

## Casos de uso

- Razonamiento local en estación de trabajo: con la cuantización Q8_0 (15,58 GB) y una GPU de 24 GB como la RTX 4090, se puede ejecutar el modelo a 32K de contexto para tareas de análisis y resolución de problemas sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de pipelines de razonamiento: la escalera de cuantizaciones permite comparar el comportamiento del modelo a distintas precisiones (por ejemplo, Q4_K_M frente a Q8_0) usando las métricas KL y top-1 reportadas, lo que facilita decidir el nivel de compresión aceptable antes de desplegar.
- Despliegue en Apple Silicon: con un Mac Studio de 128 GB de memoria unificada se puede ejecutar Q8_0 a 32K de contexto, lo que habilita flujos de trabajo de investigación en máquinas de escritorio sin GPU dedicada.
- Evaluación de fidelidad de cuantizaciones: los datos de divergencia KL y acuerdo top-1 por cuantización sirven como referencia para equipos que necesiten auditar la degradación de un modelo antes de integrarlo en producción.
- Asistencia técnica y análisis documental: el contexto de 32K tokens permite procesar documentos extensos y mantener conversaciones multi-turno, siempre que el hardware elegido soporte la cuantización correspondiente.
- Integración en herramientas de línea de comandos: mediante `llama-cli -hf Xylolabs/Phi-4-reasoning-plus-GGUF:Q4_K_M` se puede incorporar el modelo en scripts y utilidades de desarrollo para tareas de razonamiento y generación de texto.
- Investigación sobre razonamiento: al ser una versión cuantizada del modelo de razonamiento de Microsoft, permite estudiar el comportamiento de las cadenas de pensamiento en entornos locales y con recursos limitados.

## Benchmarks y rendimiento

La model card no reporta resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,143677 | 83,69% | 0,130583 | 84,62% |
| Q3_K_M | 7,37 GB | 0,039850 | 90,81% | 0,034512 | 91,94% |
| IQ4_XS | 8,19 GB | 0,016618 | 93,95% | 0,013888 | 94,66% |
| Q4_K_S | 8,46 GB | 0,017551 | 93,71% | 0,012843 | 94,75% |
| Q4_K_M | 9,06 GB | 0,014306 | 94,41% | 0,010237 | 95,28% |
| Q5_K_M | 10,50 GB | 0,004569 | 96,86% | 0,003716 | 97,20% |
| Q6_K | 12,03 GB | 0,001739 | 97,81% | 0,002206 | 98,25% |
| Q8_0 | 15,58 GB | 0,000406 | 99,05% | 0,000282 | 99,28% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,92 GB (Q2_K) y 15,58 GB (Q8_0) solo para los pesos; hay que sumar la memoria para el contexto KV, que crece con la ventana de 32K tokens.
- GPU recomendadas según la model card: RTX 4090 / 3090 (24 GB) con Q8_0 a 32K de contexto; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB).
- Cabe en GPU de consumo: sí, con cuantizaciones intermedias (Q4_K_M, 9,06 GB) en GPUs de 12-16 GB, y con Q8_0 en GPUs de 24 GB o más.
- Apple Silicon: Mac Studio M5 Max (128 GB de memoria unificada) con Q8_0 a 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad del modelo base en la información proporcionada, por lo que la comparación se limita a parámetros y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---:|---|---|---|
| Phi-4-reasoning-plus-GGUF (esta ficha) | 14,66B | 32K | MIT (repo GGUF) | GGUF |
| microsoft/Phi-4-reasoning-plus (base) | 14,66B | No disponible | No disponible en la información | Safetensors (presumiblemente) |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación consultada.

## Limitaciones y advertencias

- La cuantización introduce degradación numérica: incluso Q8_0 presenta un KL de 0,000406 y un acuerdo top-1 del 99,05% frente a BF16, por lo que no es idéntico al modelo original.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) muestran una fidelidad notablemente inferior (top-1 del 83,69% y 90,81% en WikiText-2), lo que puede afectar a tareas de razonamiento sensibles a la precisión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingüe del modelo base antes de usarlo en producción en castellano.
- Licencia: el repositorio GGUF declara MIT, pero las condiciones del modelo base de Microsoft no se detallan en la información disponible; es responsabilidad del usuario verificar los términos aplicables al uso comercial.
- El contexto de 32K tokens implica un consumo de memoria KV considerable; en GPUs de 24 GB con Q8_0 puede ser necesario ajustar el tamaño de contexto o usar cuantización KV.
- No se han publicado benchmarks de capacidad, por lo que no se puede garantizar el rendimiento en tareas específicas sin evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
