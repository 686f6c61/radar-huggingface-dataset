# omko-ai/LFM2.5-8B-A1B-QNN

## Resumen

LFM2.5-8B-A1B-QNN es una compilación optimizada del modelo LFM2.5-8B-A1B de Liquid AI, preparada por Omko (Focsle AI Ltd.) para ejecutarse sobre la NPU Hexagon de los teléfonos con SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850). No se trata de un modelo nuevo ni de un ajuste fino, sino de una reempaquetadura del modelo base en formato QNN (Qualcomm AI Runtime) que permite inferencia nativa en la NPU del dispositivo, con un consumo de memoria y una velocidad muy superiores a los builds estándar de llama.cpp.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 8.000 millones de parámetros totales y aproximadamente 1.000 millones de parámetros activos por token, entrenado por Liquid AI. La compilación de Omko mantiene las capacidades conversacionales y multilingües del original, pero reduce el peso descargable a 2,73 GB y alcanza 114 tokens por segundo en la NPU, frente a los 54,3 tok/s del build Q4_0 de llama.cpp sobre el mismo hardware.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 8B en un teléfono de gama alta con latencia de 8,68 ms/token y un pico de memoria de 2,7 GB, lo que abre la puerta a asistentes conversacionales totalmente locales y sin conexión. La licencia del modelo base es la LFM Open License v1.0, que impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), modelo base LFM2.5-8B-A1B |
| Parámetros totales | 8.000 millones (8B) |
| Parámetros activos | aproximadamente 1.000 millones (A1B) |
| Longitud de contexto | 2.048 tokens (en esta compilación QNN; el modelo base puede soportar más) |
| Tipos de cuantización | Build propio de Omko (2,73 GB, ~Q2/Q3 efectivo); el modelo base admite Q4_0, Q4_K_M, Q3_K_M, Q2_K_S, IQ2_XXS, MXFP4_MOE, entre otras |
| Idiomas soportados | inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués, italiano |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | QNN (Qualcomm AI Runtime), empaquetado con la librería `omko`; el modelo base en GGUF y safetensors |
| Runtime | QAIRT 2.50.40 (no redistribuible, requiere cuenta gratuita de Qualcomm) |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon |
| Tamaño del repo | 2,8 GB |
| Memoria pico en teléfono | 2,7 GB (4 GB libres necesarios) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B es un transformer con arquitectura de mezcla de expertos (MoE) desarrollado por Liquid AI. Cuenta con 8.000 millones de parámetros totales de los cuales aproximadamente 1.000 millones se activan por token, lo que permite un coste computacional por token mucho menor que un modelo denso del mismo tamaño. La model card de esta compilación no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la documentación del modelo base de Liquid AI y no se reproducen aquí.

La innovación principal de esta compilación concreta no está en el entrenamiento sino en la implementación: Omko ha compilado el modelo para ejecutarse íntegramente en la NPU Hexagon mediante QAIRT 2.50.40, con un grafo de 789 nodos en la NPU (en el caso de llama.cpp stock) y un build propio que lee 550 MB por token frente a los 1.021 MB del Q4_0. El resultado es una reducción del tiempo por token de 18,22 ms a 8,68 ms con prompt de 128 tokens, y un tiempo hasta el primer token de 132 ms para 128 tokens de prompt, 310 ms para 512 y 627 ms para 1.024. La fidelidad respecto a la referencia BF16 se mide con divergencia KL media de 0,163 y acuerdo top-1 del 86,56%, valores intermedios entre los builds Q2 y Q3 de llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno en diez idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués e italiano).
- Razonamiento y respuesta a instrucciones heredados del modelo base LFM2.5-8B-A1B.
- Ejecución local en el dispositivo sin conexión a red, gracias a la inferencia en NPU.
- Baja latencia interactiva: 8,68 ms por token con prompt de 128 tokens y 114 tok/s en generación sostenida.
- Capacidad de operar con prompts de hasta 2.048 tokens en esta compilación.
- No se documenta en esta model card soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think); estas capacidades, si existen, corresponden al modelo base y no se confirman aquí.

## Casos de uso

- Asistente conversacional totalmente local en teléfono: el modelo se ejecuta en la NPU del Snapdragon 8 Elite Gen 5 con 2,7 GB de memoria pico, lo que permite un chatbot sin conexión y con datos que no salen del dispositivo, adecuado para aplicaciones de privacidad.
- Traducción y atención al cliente multilingüe en movilidad: los diez idiomas soportados y la ventana de 2.048 tokens permiten gestionar conversaciones multi-turno en español, inglés, árabe o chino sin infraestructura de servidor.
- Asistencia de redacción en aplicaciones de notas o correo: la latencia de 8,68 ms/token y el primer token en 132 ms hacen viable la generación predictiva o el autocompletado en tiempo real dentro de apps Android.
- Prototipado de agentes conversacionales en investigación de campo: al no requerir conectividad, el modelo sirve para desplegar asistentes en entornos sin red (zonas rurales, auditorías, trabajo de campo) sobre hardware de consumo.
- Evaluación de modelos MoE en NPU para investigación: el repositorio incluye métricas reproducibles de velocidad, memoria y divergencia KL, útil para estudiar el impacto de la cuantización agresiva en la calidad de un MoE de 8B.
- Demostraciones y pruebas de concepto en ferias o entornos controlados: la instalación mediante `omko` y `adb` permite desplegar el modelo en un teléfono SM8850 en pocos minutos, sin servidores ni GPU.
- Inferencia de bajo consumo en dispositivos edge: el uso de la NPU Hexagon en lugar de la CPU reduce el consumo energético y la disipación térmica, relevante para aplicaciones que deben funcionar con batería durante horas.

## Benchmarks y rendimiento

Los datos publicados en la model card se centran en velocidad, memoria y fidelidad de cuantización, no en benchmarks académicos como MMLU o HumanEval. Se reproducen a continuación las tablas disponibles.

Rendimiento en NPU (Xiaomi 17 Ultra, 256 tokens generados, velocidad medida con prompt de 512 tokens):

| Build | Runtime | Tamaño (GB) | tok/s | ms/token, prompt 128 | ms/token, prompt 512 | ms/token, prompt 1.024 |
|---|---|---:|---:|---:|---:|---:|
| LiquidAI Q4_0 | llama.cpp | 4,84 | 54,3 | 18,22 | 18,42 | 18,71 |
| RemySkye Q2_K_S | llama.cpp | 2,96 | 67,2 | 14,68 | 14,88 | 15,16 |
| RemySkye IQ2_XXS | llama.cpp | 2,32 | 50,4 | 19,65 | 19,85 | 20,13 |
| omko (este build) | omko | 2,73 | 114 | 8,68 | 8,77 | 9,01 |
| Original BF16 | — | 16,9 | — | — | — | — |

Calidad de cuantización (divergencia KL respecto a BF16 sobre 192 documentos, acuerdo top-1):

| Build | Tamaño (GB) | tok/s | KL media | KL p99.9 | Top-1 |
|---|---:|---:|---:|---:|---:|
| LiquidAI Q4_K_M | 5,16 | 50,3 | 0,044 | 1,33 | 93,01% |
| noctrex MXFP4_MOE | 5,14 | 38,9 | 0,081 | 2,19 | 90,58% |
| LiquidAI Q4_0 | 4,84 | 54,3 | 0,064 | 1,84 | 91,50% |
| RemySkye Q3_K_M | 4,11 | 55,4 | 0,088 | 2,51 | 90,12% |
| Unsloth UD-IQ3_XXS | 3,27 | — | 0,124 | 2,99 | 88,26% |
| RemySkye Q2_K_S | 2,96 | 67,2 | 0,367 | 6,48 | 79,58% |
| Unsloth UD-Q2_K_XL | 2,93 | — | 0,213 | 4,54 | 84,55% |
| omko (este build) | 2,73 | 114 | 0,163 | 3,54 | 86,56% |
| RemySkye IQ2_XXS | 2,32 | 50,4 | 0,598 | 8,10 | 73,10% |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: teléfono Android con SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850), con depuración USB activada.
- Memoria: 2,7 GB de pico en el dispositivo; se recomiendan al menos 4 GB libres.
- Runtime: Qualcomm QAIRT 2.50.40, que debe descargarse por separado desde el centro de software de Qualcomm (cuenta gratuita) porque su licencia no permite redistribución.
- Ordenador auxiliar: con `adb`, `pipx` y la CLI de Hugging Face para instalar el paquete `omko` y desplegar el modelo en el teléfono.
- No cabe en GPU de consumo ni en GPU de servidor: está compilado exclusivamente para la NPU Hexagon del SM8850.
- Despliegue: paquete `omko` 0.5.2 o superior, instalable con `pipx install ./omko-0.5.2-py3-none-any.whl`; comandos `omko chat`, `omko device install` y `omko doctor` para diagnóstico.
- Latencia medida: primer token en 132 ms (prompt 128), 310 ms (512) y 627 ms (1.024); generación a 114 tok/s sostenidos con 256 tokens.
- Throughput: 550 MB leídos por token sobre un ancho de banda de NPU medido de 75,8 GB/s, con 1,5 ms de sobrecoste no ligado a pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | tok/s (NPU) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| LFM2.5-8B-A1B-QNN (omko) | 8B totales, ~1B activos | 2.048 | 114 | LFM 1.0 | Hugging Face, requiere QAIRT |
| LFM2.5-8B-A1B Q4_0 (LiquidAI) | 8B totales, ~1B activos | según build | 54,3 | LFM 1.0 | Hugging Face, llama.cpp |
| LFM2.5-8B-A1B Q2_K_S (RemySkye) | 8B totales, ~1B activos | según build | 67,2 | LFM 1.0 | Hugging Face, llama.cpp |
| LFM2.5-8B-A1B IQ2_XXS (RemySkye) | 8B totales, ~1B activos | según build | 50,4 | LFM 1.0 | Hugging Face, llama.cpp |

La comparativa se limita a builds del mismo modelo base porque la información disponible no incluye otros modelos de la misma categoría con datos verificables de rendimiento en NPU Snapdragon. No se dispone de comparaciones con modelos densos de 7-8B en este hardware.

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 impone restricciones al uso comercial; es imprescindible revisar el archivo LICENSE antes de cualquier despliegue en producción.
- El modelo solo funciona en teléfonos con Snapdragon 8 Elite Gen 5 (SM8850); no es portable a otros SoC, GPU o CPU sin recompilación.
- La ventana de contexto está limitada a 2.048 tokens en esta compilación, muy por debajo de lo habitual en modelos de su tamaño.
- La cuantización agresiva (2,73 GB) introduce una divergencia KL media de 0,163 y un acuerdo top-1 del 86,56% respecto a BF16, lo que puede degradar respuestas en tareas sensibles a la precisión.
- El runtime QAIRT 2.50.40 no se redistribuye con el repositorio y requiere una cuenta de Qualcomm y aceptación de su licencia.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de veracidad en esta compilación.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.
- El paquete `omko` instala el modelo en `/data/local/tmp/omko` del teléfono y reemplaza lo que hubiera allí; conviene usar `--device-dir` para evitar sobrescrituras.
- Omko no está afiliado ni respaldado por Liquid AI ni por Qualcomm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omko-ai/LFM2.5-8B-A1B-QNN
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Centro de software de Qualcomm (QAIRT): https://softwarecenter.qualcomm.com/
- Liquid AI en Hugging Face: https://huggingface.co/LiquidAI
