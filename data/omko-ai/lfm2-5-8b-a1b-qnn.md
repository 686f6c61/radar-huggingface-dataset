# omko-ai/LFM2.5-8B-A1B-QNN

## Resumen

LFM2.5-8B-A1B-QNN es una cuantización y empaquetado del modelo LFM2.5-8B-A1B de Liquid AI, publicado por omko-ai (Focsle AI Ltd.) para ejecutarse en la NPU Hexagon de los SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850). El modelo base es un MoE de 8.000 millones de parámetros totales con aproximadamente 1.000 millones de parámetros activos por token, orientado a generación de texto conversacional y razonamiento en diez idiomas.

La aportación del empaquetado no es el modelo en sí, sino la receta de cuantización y despliegue: un artefacto de 2,73 GB que se ejecuta en la NPU a 114 tokens por segundo, frente a los 54,3 tokens por segundo de la cuantización Q4_0 de Liquid AI sobre llama.cpp en la misma NPU. El autor mide además una reducción de memoria pico en teléfono de 5,6 GB a 2,7 GB.

Es relevante porque demuestra que un MoE de 8B puede ser viable en inferencia local sobre móvil con aceleración NPU real, manteniendo una divergencia KL de 0,163 respecto a BF16 y una tasa de coincidencia top-1 del 86,56 %. No obstante, la longitud de contexto efectiva del build queda limitada a 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base LFM2.5-8B-A1B, empaquetado para NPU Qualcomm Hexagon (QNN / QAIRT 2.50.40) |
| Parametros totales | 8B (según nombre del modelo base) |
| Parametros activos | 1B (A1B, según nombre del modelo base) |
| Longitud de contexto | 2.048 tokens (según la model card del build) |
| Tipos de cuantizacion | Cuantización propia del empaquetado Omko (receta "Omko Fit v1"); tamaño de pesos 2,73 GB. No se detalla el esquema exacto de bits |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | OOML (license_name: ooml, license_link: LICENSE); el modelo base LiquidAI/LFM2.5-8B-A1B tiene licencia propia distinta |
| Formato de pesos | Artefacto QNN para NPU (programa NPU + fichero de pesos) y paquete `omko` en wheel (`omko-0.5.2-py3-none-any.whl`). Tamaño del repo: 2,8 GB |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B está desarrollado por Liquid AI y es una mezcla de expertos con 8.000 millones de parámetros totales y en torno a 1.000 millones activos por token. La model card del empaquetado no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos no están disponibles.

El build de omko-ai no modifica la arquitectura: cuantiza los pesos y compila el grafo para la NPU Hexagon del SM8850 usando QAIRT 2.50.40. La receta de optimización ("Omko Fit v1") reduce la lectura de pesos por token a 550 MB, frente a 1.021 MB de Q4_0, y el coste fijo por token fuera de la lectura de pesos a 1,5 ms, frente a 4,9 ms en Q4_0. Según el autor, la salida en NPU es bit-idéntica a la medida y la fidelidad frente a la referencia en CPU es equivalente a la variación entre dos ejecuciones en CPU (divergencia KL de 0,0021 y coincidencia top-1 del 98,4 %).

## Capacidades

- Generación de texto conversacional en modo chat, con etiquetas think según la model card del modelo base.
- Razonamiento y generación de texto en diez idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués e italiano.
- Inferencia local en dispositivo sobre NPU Qualcomm Hexagon (SM8850), sin depender de la CPU ni de la GPU del teléfono.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): mencionado en las etiquetas del modelo base, sin detalles de configuración en la model card del build.

## Casos de uso

- Asistentes conversacionales en móvil sin conexión: el build ocupa 2,73 GB y consume 2,7 GB de memoria pico, por lo que cabe en un teléfono SM8850 con 4 GB libres y responde a 114 tokens por segundo, suficiente para chat en tiempo real sin enviar datos a la nube.
- Aplicaciones de privacidad y cumplimiento normativo: al ejecutarse íntegramente en la NPU del dispositivo, los datos del usuario no salen del terminal, lo que encaja en escenarios sanitarios, legales o corporativos con requisitos de residencia de datos.
- Traducción y atención multilingüe en dispositivo: cubre diez idiomas, incluidos árabe, chino, japonés y coreano, para interfaces de traducción o atención al cliente en movilidad.
- Autocompletado y resumen de notas o mensajes: con 2.048 tokens de contexto y 8,68 ms por token en prompts de 128 tokens, es adecuado para resumir conversaciones o correos cortos en local.
- Prototipado de agentes conversacionales en Android: el paquete `omko` permite instalar y ejecutar el modelo con `omko chat` y diagnosticar problemas con `omko doctor`, lo que facilita pruebas de integración en apps Android.
- Evaluación de despliegues NPU en investigación: el repositorio publica metodología de medición (dos Xiaomi 17 Ultra, control de temperatura y de swap, ejecuciones intercaladas), útil como referencia reproducible para comparar backends Hexagon frente a llama.cpp.
- Chat de bajo consumo en dispositivos de campo: la reducción de memoria pico de 5,6 GB a 2,7 GB permite ejecutar el modelo en terminales con menos RAM disponible que los necesarios para Q4_0 en NPU.

## Benchmarks y rendimiento

Rendimiento medido en la NPU Hexagon de un Xiaomi 17 Ultra (Android 16, QAIRT 2.50.40), 256 tokens generados:

| Build | Runtime | Tamano (GB) | tok/s | ms/token (prompt 128) | ms/token (prompt 512) | ms/token (prompt 1.024) |
|---|---|---:|---:|---:|---:|---:|
| LiquidAI Q4_0 | llama.cpp | 4,84 | 54,3 | 18,22 | 18,42 | 18,71 |
| RemySkye Q2_K_S | llama.cpp | 2,96 | 67,2 | 14,68 | 14,88 | 15,16 |
| RemySkye IQ2_XXS | llama.cpp | 2,32 | 50,4 | 19,65 | 19,85 | 20,13 |
| omko (este build) | omko | 2,73 | 114 | 8,68 | 8,77 | 9,01 |
| Original BF16 | – | 16,9 | – | – | – | – |

Calidad frente a BF16 sobre 192 documentos reservados (divergencia KL y coincidencia top-1):

| Build | Tamano (GB) | tok/s | KL media | KL p99.9 | Top-1 |
|---|---:|---:|---:|---:|---:|
| LiquidAI Q4_K_M | 5,16 | 50,3 | 0,044 | 1,33 | 93,01 % |
| LiquidAI Q4_0 | 4,84 | 54,3 | 0,064 | 1,84 | 91,50 % |
| noctrex MXFP4_MOE | 5,14 | 38,9 | 0,081 | 2,19 | 90,58 % |
| RemySkye Q3_K_M | 4,11 | 55,4 | 0,088 | 2,51 | 90,12 % |
| Unsloth UD-IQ3_XXS | 3,27 | – | 0,124 | 2,99 | 88,26 % |
| Unsloth UD-Q2_K_XL | 2,93 | – | 0,213 | 4,54 | 84,55 % |
| omko (este build) | 2,73 | 114 | 0,163 | 3,54 | 86,56 % |
| RemySkye Q2_K_S | 2,96 | 67,2 | 0,367 | 6,48 | 79,58 % |
| RemySkye IQ2_XXS | 2,32 | 50,4 | 0,598 | 8,10 | 73,10 % |

Otros datos: primer token en 132 / 310 / 627 ms para prompts de 128 / 512 / 1.024 tokens. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dispositivo obligatorio: teléfono Android con SoC Qualcomm SM8850 (Snapdragon 8 Elite Gen 5) y NPU Hexagon; probado en Xiaomi 17 Ultra con Android 16.
- Runtime obligatorio: Qualcomm QAIRT 2.50.40, que debe descargarse por separado con cuenta gratuita porque su licencia no permite redistribuirlo.
- Almacenamiento: 2,8 GB de descarga y 2,7 GB de memoria pico en el teléfono; se recomiendan 4 GB libres.
- Conexión: depuración USB activada en el teléfono y un ordenador con `adb` y `pipx` para instalar el paquete `omko`.
- Despliegue: el paquete `omko` (wheel `omko-0.5.2-py3-none-any.whl`) instala el modelo en `/data/local/tmp/omko` del teléfono; se ejecuta con `omko chat omko-ai/LFM2.5-8B-A1B-QNN` y se diagnostica con `omko doctor`.
- GPU de escritorio (A100, H100, RTX 4090): no aplica; este build está compilado para NPU Hexagon. Para GPU o CPU habría que usar el modelo base LiquidAI/LFM2.5-8B-A1B en otro formato.
- Latencia y throughput: 114 tokens por segundo en generación (prompt de 512 tokens), 8,68–9,01 ms por token según longitud de prompt, y 132–627 ms hasta el primer token.
- Ancho de banda medido de la NPU: 75,8 GB/s; el build lee 550 MB de pesos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en NPU SM8850 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omko-ai/LFM2.5-8B-A1B-QNN | 8B totales / 1B activos | 2.048 | 114 tok/s, KL 0,163 | OOML | Hugging Face, runtime `omko` + QAIRT 2.50.40 |
| LiquidAI/LFM2.5-8B-A1B (Q4_0) | 8B totales / 1B activos | no disponible en la información | 54,3 tok/s, KL 0,064 | licencia del modelo base | llama.cpp con backend Hexagon |
| RemySkye Q2_K_S (mismo modelo base) | 8B totales / 1B activos | no disponible en la información | 67,2 tok/s, KL 0,367 | licencia del modelo base | llama.cpp |
| RemySkye IQ2_XXS (mismo modelo base) | 8B totales / 1B activos | no disponible en la información | 50,4 tok/s, KL 0,598 | licencia del modelo base | llama.cpp |

La comparativa se limita a cuantizaciones del mismo modelo base, que es lo que documenta la model card. No hay datos de modelos de otros autores en la información disponible.

## Limitaciones y advertencias

- Contexto limitado a 2.048 tokens en este build, muy por debajo de lo habitual en modelos de 8B para tareas de documento largo o agentes con historial extenso.
- La cuantización agresiva (2,73 GB) degrada la calidad: KL media de 0,163 y coincidencia top-1 del 86,56 %, frente a 0,044 y 93,01 % de Q4_K_M. Aceptable para chat, pero con más riesgo de errores en tareas sensibles a precisión.
- Dependencia de hardware muy concreta: solo SoC SM8850 con NPU Hexagon y QAIRT 2.50.40. No es portable a otros Snapdragon, a GPU de escritorio ni a CPU sin cambiar de artefacto.
- QAIRT no se redistribuye por restricciones de licencia de Qualcomm; el usuario debe registrarse y descargarlo.
- Licencia OOML del empaquetado, distinta de la del modelo base LiquidAI/LFM2.5-8B-A1B. Antes de uso comercial hay que revisar ambas.
- El autor declara no estar afiliado a Liquid AI; el soporte y las garantías del empaquetado dependen de omko-ai.
- La instalación sobrescribe el contenido de `/data/local/tmp/omko` en el teléfono salvo que se indique otro directorio con `--device-dir`.
- Las mediciones se hicieron con control de temperatura de la NPU y sin swap; en uso real sostenido el rendimiento puede degradarse por throttling térmico.
- Riesgo de alucinación y sesgos: no hay información específica en la model card del build; son los heredados del modelo base.
- Los datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) no están publicados en la información disponible, por lo que la evaluación de capacidades se limita a métricas de fidelidad de cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/LFM2.5-8B-A1B-QNN
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Organización Liquid AI: https://huggingface.co/LiquidAI
- Qualcomm Software Center (QAIRT 2.50.40): https://softwarecenter.qualcomm.com/
- Receta "Omko Fit v1" y changelog: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
