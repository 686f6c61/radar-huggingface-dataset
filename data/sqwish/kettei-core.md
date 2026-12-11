# Sqwish/Kettei-Core

## Resumen

Kettei Core es un modelo de decisión (decision model) desarrollado por Sqwish, afinado a partir del modelo base IFM/K2-Horizon-3.7B. No es un generador de texto conversacional al uso: su función es puntuar un conjunto de alternativas dadas contra una pregunta y un contexto, devolviendo la opción seleccionada, su índice y las puntuaciones normalizadas de todas las opciones. Está pensado para tareas de enrutamiento, comprobación de reglas explícitas y selección de herramientas.

El modelo cuenta con 5.058.255.360 parámetros totales (aproximadamente 10,12 GB en BF16) y utiliza la arquitectura propietaria K2HorizonForCausalLM, lo que exige ejecución de código personalizado mediante `trust_remote_code=True`. Su interfaz de referencia limita la entrada a 4096 tokens por defecto y rechaza las peticiones que superan ese umbral.

Su relevancia actual radica en que ofrece una alternativa especializada frente a los LLM generativos para tareas de clasificación y decisión acotadas, con una salida calibrada (NLL, Brier, ECE10) y soporte nativo en Apple Silicon a través de la herramienta ippon. La licencia es la kettei-community-model-license-1.0, de tipo "other", por lo que conviene revisar sus términos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (código personalizado) |
| Parametros totales | 5.058.255.360 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 4096 tokens de entrada por defecto; entradas más largas se rechazan |
| Tipos de cuantizacion | BF16 (referencia); 8-bit en ippon (Apple Silicon); no se detallan más formatos |
| Idiomas soportados | inglés (en) |
| Licencia | kettei-community-model-license-1.0 (other) |
| Formato de pesos | safetensors; wheel de referencia `kettei-0.1.0rc5` |

## Arquitectura y entrenamiento

La arquitectura es K2HorizonForCausalLM, una implementación personalizada derivada del modelo base IFM/K2-Horizon-3.7B mediante fine-tuning (base_model_relation: finetune). El modelo no emplea una plantilla de chat genérica: la interfaz de referencia incluye un renderizador de decisión propio (decision renderer) que transforma el contexto, la pregunta y las opciones en la entrada esperada por el modelo. La salida incluye la opción elegida, su índice, las puntuaciones normalizadas de todas las opciones, los logits y el recuento de tokens de entrada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card no documenta innovaciones como decodificación especulativa o atención lineal. El único dato técnico de entrenamiento disponible es la relación de fine-tuning respecto al modelo base K2-Horizon-3.7B.

## Capacidades

- Puntuación de alternativas: dado un contexto y una pregunta, asigna una puntuación normalizada a cada opción ofrecida y devuelve la seleccionada.
- Enrutamiento y clasificación: selección de cola de soporte, categoría o etiqueta entre un conjunto cerrado de opciones.
- Comprobación de reglas explícitas: evaluación de condiciones binarias o multietiqueta (por ejemplo, si un comando shell es destructivo) mediante preguntas tipo sí/no.
- Selección de herramientas: elección de la herramienta adecuada en un conjunto de candidatas.
- Salida estructurada: devuelve `choice`, `index`, `options`, `scores`, `logits` e `input_tokens` en formato diccionario/JSON.
- Integración como herramienta en asistentes de código: ippon expone el modelo a Claude Code, Codex, Cursor, OpenCode, Pi y Hermes.
- Ejecución en Apple Silicon: soporte nativo en Macs mediante ippon, a precisión completa o 8-bit.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No genera explicaciones ni texto libre; no se documenta modo thinking ni capacidades de visión o audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del cliente como contexto y una pregunta de enrutamiento con opciones como "Billing", "Technical support" o "Shipping", devolviendo la cola con mayor puntuación. El ejemplo de la model card obtiene 0,973 de puntuación para "Billing" con 69 tokens de entrada.
- Verificación de seguridad de comandos: antes de ejecutar un comando shell, se pregunta al modelo si es destructivo con una opción YesNo; la puntuación `p_yes` permite bloquear o revisar la acción.
- Selección de herramientas en agentes: dado el historial de conversación y una pregunta sobre qué herramienta usar, el modelo elige entre las herramientas disponibles, integrándose en pipelines de agentes multi-paso.
- Clasificación de documentos o correos: con contextos de hasta 4096 tokens, se puede clasificar un documento en categorías predefinidas para triaje automático.
- Comprobación de reglas de negocio: validación de si una transacción o solicitud cumple una condición explícita, usando preguntas binarias con umbral de decisión configurable.
- Moderación y filtrado previo: evaluación de si un contenido cumple una política concreta antes de pasarlo a un modelo generativo, reduciendo coste y latencia.
- Asistente de decisión en local para desarrolladores: ejecución en Mac mediante ippon para tareas de decisión dentro del flujo de trabajo de edición de código, sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el corpus público Jev231 (231 casos) y sobre la muestra DI-S12k (12.000 peticiones / 88.789 preguntas):

| Modelo | Correctos / 231 | Accuracy | NLL (nats) | Brier | ECE10 |
|---|---:|---:|---:|---:|---:|
| Kettei Dot | 156 | 67,53% | 0,7524 | 0,4118 | 0,0681 |
| Kettei Core | 198 | 85,71% | 0,3711 | 0,2035 | 0,0496 |
| D3 Mini | 189 | 81,82% | 0,4162 | 0,2402 | 0,0678 |

En la muestra DI-S12k original, Dot y Core obtuvieron 27,98 y 46,28 puntos bajo la fórmula histórica de skill-index 0.2.1 (puntos de índice, no porcentajes de acierto). El NLL/Brier/ECE10 macro por tarea fue de 1,1464 / 0,5513 / 0,1281 para Dot y 0,9476 / 0,4544 / 0,1023 para Core sobre 41 tareas elegibles. La diferencia de accuracy Core-Mini es de +3,90 puntos, con un intervalo de confianza pareado exploratorio del 95% de -1,30 a +9,09; los intervalos de NLL y Brier también incluyen el cero. Todos los modelos se ejecutaron en un M4 de 24 GiB con cuerpos en BF16 y lectura en FP32.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,12 GB en BF16 para los pesos; el fabricante advierte que el tamaño de los pesos no equivale al requisito de memoria en tiempo de ejecución.
- GPU recomendadas: la ruta de referencia CUDA/BF16 se probó en NVIDIA RTX 6000 Ada con PyTorch 2.8.0+cu129 y Transformers 5.17.0.
- Consumer GPU: no se documenta explícitamente, pero los ~10 GB en BF16 quedan al límite de GPUs de 12 GB o superiores; en 8-bit el requisito se reduce aproximadamente a la mitad.
- Apple Silicon: soporte nativo mediante ippon en Macs, a precisión completa o 8-bit; los benchmarks se ejecutaron en un M4 de 24 GiB.
- Opciones de despliegue: paquete de referencia `kettei` (wheel `kettei-0.1.0rc5`) con `trust_remote_code=True`, e ippon para Mac y como herramienta de asistentes de código. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se hacen afirmaciones de latencia por hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (Jev231) | NLL | Brier | Licencia |
|---|---|---|---|---|---|---|
| Kettei Core | 5.058.255.360 | 4096 tokens | 85,71% | 0,3711 | 0,2035 | kettei-community-model-license-1.0 |
| Kettei Dot | no disponible | no disponible | 67,53% | 0,7524 | 0,4118 | no disponible |
| D3 Mini | no disponible | no disponible | 81,82% | 0,4162 | 0,2402 | no disponible |

La información disponible solo permite comparar con los modelos de la propia familia Kettei y con D3 Mini, sin datos de parámetros, contexto ni licencia para estos dos últimos. No se dispone de comparativas con modelos de decisión de otros fabricantes.

## Limitaciones y advertencias

- Las puntuaciones son preferencias normalizadas entre las opciones ofrecidas, no probabilidades calibradas de acierto ni de éxito de la acción.
- Cambiar el conjunto de opciones puede alterar todas las puntuaciones, incluida la de la opción correcta.
- La respuesta correcta puede no estar entre las opciones ofrecidas; el modelo no lo detecta.
- No genera explicaciones ni justificaciones de la decisión.
- El orden y la redacción de las opciones pueden influir en el resultado; se recomienda evaluar el orden de candidatos, la formulación y los casos ambiguos o fuera de dominio antes de usar el modelo en producción.
- Las reglas de abstención o revisión deben validarse con datos de retención (held-out).
- Cobertura lingüística limitada al inglés; no se ha establecido una cobertura general de idiomas.
- No se ha establecido una calibración universal ni el rendimiento en hardware no probado.
- La licencia kettei-community-model-license-1.0 es de tipo "other"; es necesario revisar sus términos para uso comercial.
- El modelo requiere ejecución de código personalizado (`trust_remote_code=True`); conviene revisar el código antes de habilitarlo.
- Para reproducibilidad, usar el commit inmutable del checkpoint o una copia local verificada.
- Riesgo de alucinación no documentado explícitamente, pero aplicable en la medida en que el modelo puntúa opciones sin verificación factual.
- No se documentan sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sqwish/Kettei-Core
- Licencia: https://huggingface.co/Sqwish/Kettei-Core/blob/main/LICENSE
- Wheel de referencia: https://huggingface.co/Sqwish/Kettei-Core/tree/main/artifacts
- Repositorio ippon: https://github.com/sqwishai/ippon
- README de ippon: https://github.com/sqwishai/ippon#readme
- Instalador de ippon: https://sqwish.ai/ippon/install.sh
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
