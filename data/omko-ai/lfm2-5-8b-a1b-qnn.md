# omko-ai/LFM2.5-8B-A1B-QNN

## Resumen

LFM2.5-8B-A1B-QNN es una compilación optimizada del modelo LiquidAI/LFM2.5-8B-A1B para ejecutarse en la NPU Hexagon de los teléfonos Snapdragon 8 Elite Gen 5 (plataforma SM8850). El trabajo lo firma el usuario omko-ai y no procede de Liquid AI: se trata de una cuantización y empaquetado específicos para el runtime QAIRT 2.50.40 de Qualcomm, distribuidos con el formato propietario HOQ y un paquete Python llamado `omko` que orquesta la instalación y la inferencia en el dispositivo.

El modelo base es un MoE de 8.000 millones de parámetros totales con aproximadamente 1.000 millones activos por token, lo que explica que un teléfono pueda sostener velocidades superiores a 100 tokens por segundo. La compilación HOQ-590 ocupa 2,73 GB y alcanza 114 tok/s en la NPU, frente a los 54,3 tok/s de la cuantización Q4_0 original ejecutada en llama.cpp sobre la misma NPU. La compilación alternativa HOQ-650, disponible en una rama del repositorio, ocupa 3,23 GB y rinde 101 tok/s con mejor fidelidad respecto al modelo en BF16.

La relevancia de esta ficha es doble: por un lado demuestra que un MoE de 8B puede correr de forma interactiva en un móvil de gama alta sin GPU dedicada; por otro, ilustra un patrón de cuantización agresiva (lectura de 550 MB por token frente a 1.021 MB de Q4_0) que reduce el cuello de botella de ancho de banda de memoria, el factor limitante real en inferencia sobre NPU. La ventana de contexto, sin embargo, queda recortada a 2.048 tokens, muy por debajo de la del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE basada en la familia LFM2 (modelo base LiquidAI/LFM2.5-8B-A1B); compilada para NPU Hexagon vía QAIRT |
| Parámetros totales | 8.000 millones (8B) |
| Parámetros activos | aproximadamente 1.000 millones (A1B) |
| Longitud de contexto | 2.048 tokens (en esta compilación) |
| Tipos de cuantización | HOQ-590 (2,73 GB, build por defecto) y HOQ-650 (3,23 GB, rama `hoq-650`); pesos empaquetados en formato propio HOQ |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | HOQ (programa NPU empaquetado); no se distribuye en safetensors ni GGUF |
| Runtime | QAIRT 2.50.40.260831 de Qualcomm |
| Plataforma objetivo | Snapdragon 8 Elite Gen 5 (SM8850), Android 16 |
| Tamaño del repositorio | 6,1 GB |
| Memoria pico en teléfono | 2,7 GB (Q4_0 en NPU: 5,6 GB); requiere 4 GB libres |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B pertenece a la familia LFM2 de Liquid AI, una arquitectura de mezcla de expertos con unos 8.000 millones de parámetros totales y alrededor de 1.000 millones activos por token. La información disponible no detalla la composición exacta del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos deben consultarse en la model card del modelo base, no en esta compilación.

La aportación técnica de esta ficha no está en el entrenamiento sino en la compilación. El autor empaqueta los pesos en un formato HOQ que reduce el volumen leído por token a 550 MB (frente a 1.021 MB de Q4_0), lo que a 75,8 GB/s de ancho de banda medido en la NPU se traduce en 8,77 ms por token en lugar de 18,42 ms. El resto del coste por token baja a 1,5 ms (Q4_0: 4,9 ms). Los 789 nodos del grafo se ejecutan íntegramente en la NPU Hexagon. La fidelidad respecto al BF16 se mide con divergencia KL sobre 192 documentos reservados: HOQ-590 obtiene KL media de 0,163 y concordancia top-1 del 86,56 %, mientras que HOQ-650 baja a KL 0,124 y sube al 88,11 %. El autor verifica además que la salida en NPU coincide con su referencia en CPU con KL 0,0021 y top-1 del 98,4 %, lo que indica que la pérdida de calidad proviene de la cuantización y no de la migración a la NPU.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado `text-generation` y etiqueta `conversational`.
- Razonamiento y respuesta en diez idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués e italiano.
- Ejecución íntegra en NPU Hexagon, sin repartir capas entre CPU y acelerador.
- Inferencia de baja latencia: primer token en 132 ms con prompt de 128 tokens, 310 ms con 512 y 627 ms con 1.024.
- Throughput sostenido de 114 tok/s (HOQ-590) y 101 tok/s (HOQ-650) generando 256 tokens.
- Instalación y arranque gestionados por el paquete `omko`: primera instalación en unos 90 segundos, arranques posteriores en unos 3 segundos.
- Diagnóstico del entorno mediante `omko doctor`, que comprueba ordenador y teléfono e imprime correcciones.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio para esta compilación.

## Casos de uso

- Asistente conversacional totalmente offline en el teléfono: el modelo corre en la NPU sin enviar datos a la nube, lo que encaja en aplicaciones de privacidad estricta donde el texto del usuario no puede salir del dispositivo. Los 2.048 tokens de contexto permiten conversaciones de varias réplicas.
- Dictado y reescritura de texto en tiempo real: con 114 tok/s y un primer token de 132 ms para prompts cortos, la latencia percibida es inferior a la de lectura humana, adecuada para autocompletar, resumir o reformular párrafos mientras se escriben.
- Traducción entre los diez idiomas soportados en movilidad: útil para viajes o atención presencial sin conectividad, aceptando prompts de hasta 2.048 tokens, suficientes para párrafos y correos breves.
- Prototipado de aplicaciones Android con IA local: el paquete `omko` y el comando `omko chat` permiten validar un flujo de inferencia en NPU en minutos, sirviendo como banco de pruebas antes de invertir en un despliegue con SDK propietario.
- Demostraciones y ferias sin dependencia de red: al ocupar 2,7 GB de memoria pico y requerir 4 GB libres, cabe en un terminal de gama alta estándar y evita depender del wifi del recinto.
- Evaluación comparativa de cuantizaciones: los datos de KL y concordancia top-1 publicados permiten usar esta compilación como referencia de hasta dónde se puede comprimir un MoE de 8B antes de degradar la calidad de forma apreciable.
- Asistentes de campo para técnicos: consulta de procedimientos y resúmenes de documentación en entornos sin cobertura, con la salvedad de que la ventana de 2.048 tokens limita el tamaño de los documentos que se pueden pasar en un solo turno.

## Benchmarks y rendimiento

Rendimiento medido en la NPU de un Xiaomi 17 Ultra con Android 16 y QAIRT 2.50.40, generando 256 tokens y con la velocidad expresada a prompt de 512 tokens:

| Build | Runtime | Tamaño (GB) | tok/s | ms/token (prompt 128) | ms/token (prompt 512) | ms/token (prompt 1.024) |
|---|---|---:|---:|---:|---:|---:|
| LiquidAI Q4_0 | llama.cpp | 4,84 | 54,3 | 18,22 | 18,42 | 18,71 |
| RemySkye Q2_K_S | llama.cpp | 2,96 | 67,2 | 14,68 | 14,88 | 15,16 |
| RemySkye IQ2_XXS | llama.cpp | 2,32 | 50,4 | 19,65 | 19,85 | 20,13 |
| omko HOQ-590 (esta build) | omko | 2,73 | 114 | 8,68 | 8,77 | 9,01 |
| omko HOQ-650 (rama `hoq-650`) | omko | 3,23 | 101 | 9,77 | 9,86 | 10,04 |
| Original BF16 | — | 16,9 | — | — | — | — |

Calidad frente a BF16 (divergencia KL sobre 192 documentos reservados, evaluación con llama.cpp en ordenador):

| Build | Tamaño (GB) | tok/s | KL media | KL p99,9 | Concordancia top-1 |
|---|---:|---:|---:|---:|---:|
| LiquidAI Q4_K_M | 5,16 | 50,3 | 0,044 | 1,33 | 93,01 % |
| noctrex MXFP4_MOE | 5,14 | 38,9 | 0,081 | 2,19 | 90,58 % |
| LiquidAI Q4_0 | 4,84 | 54,3 | 0,064 | 1,84 | 91,50 % |
| RemySkye Q3_K_M | 4,11 | 55,4 | 0,088 | 2,51 | 90,12 % |
| Unsloth UD-IQ3_XXS | 3,27 | — | 0,124 | 2,99 | 88,26 % |
| omko HOQ-650 | 3,23 | 101 | 0,124 | 2,90 | 88,11 % |
| RemySkye Q2_K_S | 2,96 | 67,2 | 0,367 | 6,48 | 79,58 % |
| Unsloth UD-Q2_K_XL | 2,93 | — | 0,213 | 4,54 | 84,55 % |
| omko HOQ-590 (esta build) | 2,73 | 114 | 0,163 | 3,54 | 86,56 % |
| RemySkye IQ2_XXS | 2,32 | 50,4 | 0,598 | 8,10 | 73,10 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores miden velocidad y fidelidad de cuantización, no calidad de razonamiento.

## Requisitos de hardware

- Teléfono Android con SoC Snapdragon 8 Elite Gen 5 (SM8850) y Android 16; el autor lo probó en un Xiaomi 17 Ultra.
- Memoria libre en el dispositivo: 4 GB, con un pico de 2,7 GB durante la inferencia (frente a 5,6 GB de Q4_0 en NPU).
- Ordenador anfitrión con `adb`, depuración USB activada en el teléfono, `pipx` y `huggingface_hub`.
- Runtime QAIRT 2.50.40.260831 de Qualcomm, descargable con cuenta gratuita desde el Software Center de Qualcomm, y variable `QAIRT_ROOT` apuntando a la instalación.
- Descarga de 2,8 GB (modelo, programa NPU y paquete `omko`).
- No hay soporte documentado para GPU de escritorio, vLLM, TGI, llama.cpp estándar ni Ollama: el formato HOQ y el runtime `omko` son específicos de esta compilación.
- Latencia y throughput medidos: 114 tok/s y 8,77 ms/token en HOQ-590; primer token entre 132 y 627 ms según longitud de prompt.
- El rendimiento se midió con la NPU sin limitación térmica y batería por debajo de 33 °C; las ejecuciones se descartaron si la NPU sufría throttling o el teléfono hacía swap de más de 50 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Velocidad en NPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omko-ai/LFM2.5-8B-A1B-QNN (esta ficha) | 8B totales, ~1B activos | 2.048 | 114 tok/s (HOQ-590) | LFM 1.0 | Hugging Face, formato HOQ |
| LiquidAI/LFM2.5-8B-A1B (base) | 8B totales, ~1B activos | no disponible en esta información | no aplica (BF16) | LFM 1.0 | Hugging Face, safetensors |
| LiquidAI LFM2.5-8B-A1B Q4_0 en llama.cpp | 8B totales, ~1B activos | 2.048 en la prueba | 54,3 tok/s | LFM 1.0 | GGUF vía llama.cpp |
| RemySkye Q2_K_S (mismo modelo base) | 8B totales, ~1B activos | 2.048 en la prueba | 67,2 tok/s | LFM 1.0 | GGUF vía llama.cpp |

La comparación relevante es interna al mismo modelo base: esta compilación duplica la velocidad de Q4_0 en NPU a cambio de bajar la concordancia top-1 del 91,50 % al 86,56 % y de reducir el peso en disco de 4,84 GB a 2,73 GB. Frente a Q2_K_S gana en velocidad (114 frente a 67,2 tok/s) y en fidelidad (KL 0,163 frente a 0,367). No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto de solo 2.048 tokens, muy inferior a la del modelo base; inadmisible para documentos largos, RAG con muchos fragmentos o conversaciones extensas.
- La cuantización HOQ-590 degrada la calidad de forma medible: KL media de 0,163 y concordancia top-1 del 86,56 % frente a BF16. Para tareas sensibles a la fidelidad conviene HOQ-650 (KL 0,124, top-1 88,11 %) o directamente el modelo original.
- Dependencia dura de hardware: solo funciona en Snapdragon 8 Elite Gen 5 (SM8850). No hay ruta de ejecución en GPU de escritorio, CPU genérica ni otros SoC.
- Requiere el runtime QAIRT 2.50.40.260831 de Qualcomm, con cuenta y licencia propia; una actualización de QAIRT puede romper la compatibilidad del programa NPU.
- El formato HOQ y el paquete `omko` son propietarios y mantenidos por un único autor; no hay ecosistema de herramientas estándar (llama.cpp, vLLM, TGI) para inspeccionarlos o modificarlos.
- El rendimiento publicado se midió con control térmico estricto (NPU sin throttling, batería por debajo de 33 °C). En uso real sostenido la velocidad caerá por limitación térmica del teléfono.
- La licencia LFM Open License v1.0 impone condiciones adicionales al uso comercial; debe revisarse el archivo LICENSE antes de integrar el modelo en un producto. La compilación hereda la licencia del modelo base.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de robustez para esta compilación.
- El repositorio tiene 0 likes y 883 descargas en la fecha de consulta, con un único mantenedor; no hay garantía de soporte ni de actualizaciones.
- El idioma español está entre los soportados, pero no se han publicado métricas de calidad por idioma en la información disponible.

## Enlaces

- Repositorio de esta compilación: https://huggingface.co/omko-ai/LFM2.5-8B-A1B-QNN
- Rama HOQ-650: https://huggingface.co/omko-ai/LFM2.5-8B-A1B-QNN/tree/hoq-650
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Runtime QAIRT de Qualcomm: https://softwarecenter.qualcomm.com/
- Licencia LFM Open License v1.0: archivo LICENSE del repositorio
