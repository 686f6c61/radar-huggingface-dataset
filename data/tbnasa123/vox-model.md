# TBnasa123/vox-model

## Resumen

Vox Decision Model es un modelo de decisión cuantizado en formato GGUF, publicado por el usuario TBnasa123, que actúa como el componente de enrutamiento de acciones del asistente local de escritorio Vox. Se trata de un ajuste fino derivado de LiquidAI/LFM3-1.7B (1.728.801.600 parámetros), entrenado mediante LoRA merge sobre 14.284 ejemplos de pares petición/acción en inglés y turco durante 3 épocas. Su función es concreta: traducir una petición en lenguaje natural a un único objeto JSON con la forma `{"action":"<name>","args":{...}}` o `{"action":"none"}`, que después valida y ejecuta el host.

El modelo no ejecuta comandos por sí mismo; solo propone la acción y sus parámetros. Esta separación de responsabilidades lo hace relevante para quienes construyen automatización de escritorio local con inferencia en el propio equipo, sin depender de APIs externas. Al estar cuantizado a Q4_K_M con una imatrix calibrada sobre 1.200 ejemplos del propio conjunto de entrenamiento, ocupa aproximadamente 1,1 GB y está pensado para ejecutarse con llama.cpp en una ventana de contexto de 512 tokens.

La relevancia actual radica en su enfoque acotado: en lugar de competir como modelo generalista, se especializa en tool calling y salida estructurada para un contrato de acciones cerrado (control de volumen y medios, apertura de aplicaciones y URLs, gestión de ventanas, brillo, bloqueo, portapapeles, temporizadores, notas y búsqueda web), con evaluación en dos conjuntos de test internos en inglés y turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LiquidAI/LFM3-1.7B; detalles internos de la arquitectura base no disponibles en la información proporcionada) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 tokens en uso por Vox; el modelo base soporta un contexto mayor (longitud exacta no disponible) |
| Tipos de cuantizacion | Q4_K_M con imatrix calibrada sobre 1.200 ejemplos de entrenamiento de Vox |
| Idiomas soportados | Inglés (en) y turco (tr) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub, con license_name lfm1.0) |
| Formato de pesos | GGUF (fichero `LFM3-1.7B-vox-q4_k_m.gguf`, ~1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y se obtiene mediante un ajuste fino con LoRA merge sobre 14.284 ejemplos de petición/acción en inglés y turco, entrenados durante 3 épocas. No se proporcionan detalles sobre la composición exacta del dataset, la proporción de ejemplos por idioma ni si se aplicaron técnicas de alineación como RLHF o DPO. La información disponible tampoco detalla innovaciones técnicas específicas de la arquitectura base (tipo de atención, mecanismos de decodificación, etc.).

La cuantización a Q4_K_M se realizó con una imatrix calibrada sobre 1.200 ejemplos del conjunto de entrenamiento de Vox, lo que busca preservar la precisión en el dominio específico de acciones de escritorio. El modelo se distribuye únicamente en formato GGUF para su uso con llama.cpp, con un SHA-256 documentado (`6d06855be673397c70bfccdd65248aaa482c709a04562637be4b5e4e07887e40`). La inferencia recomendada usa decodificación greedy (temperature 0), un límite de unos 64 tokens de salida y el modo de pensamiento desactivado (etiquetas think deshabilitadas mediante `chat_template_kwargs`) para garantizar JSON consistente.

## Capacidades

- Generación de salida estructurada: produce un único objeto JSON con acción y argumentos, o `{"action":"none"}` cuando ninguna acción coincide.
- Tool calling / function calling restringido al contrato de acciones de Vox: volumen y control de medios, apertura de aplicaciones y URLs, gestión de ventanas y espacios de trabajo, brillo de pantalla, bloqueo y acciones de energía, portapapeles, temporizadores, alarmas, notas y búsqueda web.
- Comprensión de peticiones en inglés y turco, con nombres de acción y parámetros siempre en inglés.
- Enrutamiento de decisión de un solo paso: no es un modelo de razonamiento multi-paso ni de agentes autónomos; propone una acción y el host la valida y ejecuta.
- Modo de pensamiento desactivable: la model card indica deshabilitar las etiquetas think para obtener JSON consistente.
- No ejecuta comandos ni tiene política de seguridad propia; la validación y confirmación de acciones destructivas recae en la aplicación anfitriona.

## Casos de uso

- Automatización de escritorio local: el modelo convierte órdenes como "pon el volumen a 30" en `{"action":"volume_set","args":{...}}`, que el CLI de Vox valida y ejecuta; es adecuado porque su salida es un JSON estricto y acotado a un contrato cerrado de acciones.
- Asistentes de voz o texto en turco e inglés: al soportar ambos idiomas con nombres de acción en inglés, permite construir interfaces bilingües que mapean peticiones naturales a acciones del sistema sin cambiar el contrato de acciones.
- Control de medios y reproducción: peticiones de pausa, reproducción, siguiente pista o ajuste de volumen se resuelven con una sola llamada de 64 tokens como máximo, lo que reduce la latencia en interacciones frecuentes.
- Gestión de ventanas y espacios de trabajo: órdenes de maximizar, minimizar o cambiar de escritorio se traducen a acciones estructuradas que el host aplica de forma determinista.
- Productividad ligera: creación de notas, temporizadores y alarmas a partir de lenguaje natural, con parámetros extraídos en el campo `args` y validados por la aplicación antes de su ejecución.
- Búsqueda web asistida: la petición del usuario se transforma en una acción de búsqueda con la consulta como parámetro, integrándose en un flujo donde el host decide cómo lanzar la búsqueda.
- Despliegue en equipos sin GPU dedicada: al ocupar ~1,1 GB en Q4_K_M y requerir solo 512 tokens de contexto, puede ejecutarse en CPU con llama.cpp para automatización de escritorio en portátiles modestos.

## Benchmarks y rendimiento

La model card reporta evaluación sobre dos conjuntos de test internos de Vox, con el prompt de runtime, decodificación greedy y dos métricas: "Action" (nombre de acción correcto) y "Full" (acción y parámetros correctos).

| Conjunto | Peticiones | Action | Full |
|---|---:|---:|---:|
| Turco | 154 | 147 (95,5 %) | 142 (92,2 %) |
| Inglés | 140 | 138 (98,6 %) | 137 (97,9 %) |

El propio autor advierte de que se trata de conjuntos de test pequeños y dentro del dominio del contrato de acciones de Vox, no de un benchmark de razonamiento general. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el fichero Q4_K_M, más la sobrecarga de la ventana de contexto de 512 tokens (el consumo total real no está cuantificado en la información disponible).
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, el modelo cabe en cualquier GPU consumer con al menos ~2 GB de VRAM libre.
- Cabe en GPU consumer: sí, en tarjetas de gama baja y media (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y también en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server` (comando documentado con `-c 512 -ngl 99 --jinja -t 4 --host 127.0.0.1 --port 8089`); también es compatible con el ecosistema GGUF (Ollama, llama-cpp-python) aunque la model card solo documenta llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TBnasa123/vox-model | 1.728.801.600 | 512 tokens en uso (base con contexto mayor) | 95,5 %/92,2 % (tr) y 98,6 %/97,9 % (en) en test internos de Vox | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B | 1.7B (aprox.) | Mayor que 512 tokens (valor exacto no disponible) | No disponible en la información proporcionada | LFM Open License v1.0 | Hugging Face |
| Otros modelos de tool calling de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas especializadas en tool calling de tamaño similar no está disponible en la información proporcionada. El modelo base LFM3-1.7B es la referencia natural, pero no se incluyen sus métricas en la model card de Vox.

## Limitaciones y advertencias

- La salida es solo una acción propuesta: siempre hay que validar nombres de acción y parámetros en la aplicación anfitriona y nunca pasar la salida del modelo a una shell.
- Puede elegir una acción incorrecta o un valor de parámetro incorrecto, incluso cuando la petición no está soportada y debería devolver `{"action":"none"}`.
- La versión cuantizada Q4_K_M es algo menos precisa que el modelo bf16 de origen en el conjunto de test turco, según la propia model card.
- El modelo no tiene política de seguridad propia; las acciones destructivas requieren confirmación explícita del usuario en el host.
- La evaluación se limita al conjunto de acciones de Vox y a dos conjuntos de test pequeños; la precisión puede caer con otras formulaciones, idiomas o definiciones de acción.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; aplican las limitaciones y términos de uso previsto del modelo base LFM3-1.7B.
- Restricciones de licencia: LFM Open License v1.0; hay que revisar los términos de uso comercial antes de utilizarlo en producción.
- El contexto de 512 tokens limita peticiones largas o conversaciones multi-turno extensas.
- El modelo no es un asistente generalista: no debe usarse para razonamiento abierto, generación de código o tareas fuera del contrato de acciones.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/TBnasa123/vox-model
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio Vox CLI y dock: https://github.com/TBnasa/vox
- Script de instalación del modelo: https://raw.githubusercontent.com/TBnasa/vox/main/scripts/install-model.sh
- Licencia LFM Open License v1.0: incluida en el repositorio del modelo (fichero LICENSE)
