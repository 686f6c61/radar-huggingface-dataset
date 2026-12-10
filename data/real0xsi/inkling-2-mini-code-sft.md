# real0xSI/inkling-2-mini-code-sft

## Resumen

inkling-2-mini-code-sft es un adaptador LoRA (no un modelo completo) construido sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo MoE de 26.400 millones de parametros con 24 capas, de las cuales las capas 6 a 17 se repiten tres veces (arquitectura con bucle de capas). Lo desarrolla el usuario real0xSI en el marco de la competicion de post-entrenamiento Halo (track ft-inkling, version 1.3.0) organizada por White Circle, y esta orientado especificamente a la generacion de codigo Python.

El adaptador se entrena mediante SFT (supervised fine-tuning) con LoRA de rango 16 y alpha 32, aplicado unicamente a las capas de atencion (7,7 millones de parametros entrenables) mientras los expertos del MoE permanecen congelados. El dataset de entrenamiento deriva de nvidia/OpenCodeInstruct (licencia CC BY 4.0), muestreado a un ratio de 0.02, aproximadamente 6.000 filas. La relevancia actual es limitada: se trata de un artefacto de competicion con cero descargas, sin evaluacion publicada y con un unico caso de validacion funcional (smoke test) sobre dos funciones Python.

El interes tecnico esta en que documenta con detalle un flujo de fine-tuning LoRA sobre una arquitectura MoE poco comun (con capas repetidas), incluyendo decisiones de compromiso como reducir max_length de 8192 a 4096 porque la configuracion original producia OOM en una H100 de 80 GB. No obstante, al carecer de benchmarks y de datos de idiomas, no debe considerarse un modelo listo para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE con bucle de capas (Inkling2Loop; 24 capas, capas 6-17 repetidas 3x) |
| Parametros totales | 26.400 millones (modelo base); 7,7 millones entrenables en el adaptador |
| Parametros activos | no disponible (el modelo base es MoE; no se detalla el numero de expertos ni activos por token) |
| Longitud de contexto | 4096 tokens en entrenamiento (el base soporta 8192, que producia OOM en H100 80 GB) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base se distribuye en bf16 dequantized, 52,8 GB al cargar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base completo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un modelo MoE de 26.400 millones de parametros con 24 capas en el que las capas 6 a 17 se ejecutan tres veces cada una (layer looping), una tecnica que incrementa la profundidad efectiva sin aumentar el numero de parametros. El modelo base se publica en bf16 ya dequantizado (52,8 GB en memoria) y requiere cargarse con la clase especifica `Inkling2LoopForConditionalGeneration`, ya que `AutoModelForCausalLM` rechaza su configuracion.

El entrenamiento consistio en SFT con el framework Halo (commit base 70cd62be9e925056afac9b8fa005bb72573079f8), usando LoRA r16/alpha 32 solo en atencion, con los expertos congelados. Se empleo packing, batch 1 con acumulacion de 16, gradient checkpointing reentrante, learning rate 1e-4 con scheduler coseno y warmup de 16 pasos, y la plantilla de asistente `<|message_model|>`. El dataset es real0xSI/opencodeinstruct-sft (ratio 0.02, ~6.000 filas) derivado de nvidia/OpenCodeInstruct. Se completaron 375 pasos en 189,18 minutos sobre una unica H100 80 GB, con un pico de VRAM de 72,37 GiB. La perdida paso de 0,3776 en el primer paso a 0,1260 en el paso 375, con una perdida media de 0,1396 y una precision media de token de 0,9561.

## Capacidades

- Generacion de codigo Python: el objetivo declarado del fine-tuning, con smoke test correcto en dos funciones (`add(a, b)` e `is_even(n)`) incluyendo docstrings completas.
- Generacion de texto conversacional (pipeline text-generation, formato conversacional).
- Razonamiento y matematicas: no documentado especificamente para este adaptador.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Uso con plantilla de chat propia (`chat_template.jinja` incluida en el repositorio).

## Casos de uso

- Asistencia de autocompletado de funciones Python: el adaptador se ha entrenado sobre instrucciones de codigo y produce funciones con docstrings, por lo que encaja en editores o IDE como generador de fragmentos cortos dentro de la ventana de 4096 tokens.
- Generacion de utilidades y helpers en scripts de automatizacion: para tareas acotadas como escribir funciones de validacion, parsing o transformacion de datos, donde el contexto necesario cabe en 4096 tokens.
- Prototipado rapido de tests unitarios: puede generar funciones de prueba sencillas a partir de una descripcion, util en fases tempranas de desarrollo antes de revision humana.
- Base para experimentos de post-entrenamiento: sirve como punto de partida reproducible para investigar SFT con LoRA sobre arquitecturas MoE con bucle de capas, dado que el autor documenta hiperparametros y curvas de perdida.
- Educacion y demostraciones de fine-tuning: el repositorio detalla el pipeline completo (Halo, TRL, PEFT), lo que lo hace util como material didactico de adaptacion de modelos grandes en una sola GPU.
- Entornos de investigacion con recursos limitados: al requerir solo 7,7 millones de parametros entrenables y un adaptador ligero, permite iterar sobre el modelo base sin reentrenar los 26.400 millones de parametros.
- Generacion de documentacion de codigo: el smoke test muestra salida con docstrings, por lo que puede emplearse para anadir comentarios y documentacion a funciones existentes dentro de contextos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion con HumanEval (164) y MBPP (500) mediante bigcode-evaluation-harness (pass@1, seed 1, n=5) esta pendiente y bloqueada a la espera de una revision de seguridad del harness. El autor no reclama ninguna cifra de benchmark hasta que se complete.

## Requisitos de hardware

- El adaptador LoRA es minimo (7,7 millones de parametros), pero requiere cargar el modelo base completo de 26.400 millones de parametros en bf16: aproximadamente 52,8 GB de pesos, con un pico de VRAM documentado de 72,37 GiB durante el entrenamiento.
- GPU recomendadas para inferencia: H100 80 GB o A100 80 GB para cargar el base en bf16 sin cuantizar; con cuantizacion a 8 bits o 4 bits el requisito baja, aunque no se documentan cuantizaciones probadas para este adaptador.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en bf16 sin cuantizacion agresiva; no se proporcionan datos de ejecucion en consumer GPU.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`) y la clase `Inkling2LoopForConditionalGeneration`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento reporta ~30,18 s/paso en H100 80 GB, dato de entrenamiento, no de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores o modelos de codigo de tamano o tarea equivalente, ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sin evaluacion publicada: no hay resultados de HumanEval ni MBPP, por lo que no se puede afirmar su calidad en generacion de codigo mas alla del smoke test de dos funciones.
- Ventana de contexto reducida a 4096 tokens en entrenamiento; el base soporta 8192, pero esa configuracion producia OOM en H100 80 GB.
- Es un adaptador, no un modelo autonomo: requiere descargar y cargar el modelo base thinkingmachines/Inkling-2-Mini (52,8 GB), con la clase especifica `Inkling2LoopForConditionalGeneration`.
- Dataset de entrenamiento pequeno (~6.000 filas, ratio 0.02 de OpenCodeInstruct), lo que limita la cobertura de dominios y aumenta el riesgo de sobreajuste al estilo del dataset.
- Idiomas no documentados: no hay garantia de comportamiento correcto fuera del ingles tecnico del dataset de codigo.
- Riesgo de alucinacion en APIs, librerias y firmas de funciones no presentes en el dataset, no cuantificado.
- Sesgos no evaluados: no se documenta ninguna evaluacion de sesgo ni de seguridad del adaptador.
- Licencia apache-2.0 en el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base y del dataset (OpenCodeInstruct es CC BY 4.0), asi como las condiciones de la competicion Halo.
- Artefacto de competicion con cero descargas y cero likes: no hay evidencia de uso en produccion ni de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/real0xSI/inkling-2-mini-code-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/real0xSI/opencodeinstruct-sft
- Dataset origen: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Framework Halo: https://github.com/whitecircle/halo
