# Sqwish/Kettei-Core

## Resumen
Kettei Core es un modelo de decisión de 5.058.255.360 parámetros desarrollado por Sqwish, afinado a partir del modelo base IFM/K2-Horizon-3.7B y publicado en Hugging Face. Su función no es la generación libre de texto, sino la evaluación de alternativas: recibe una pregunta junto con un contexto y una lista de opciones, y devuelve una opción seleccionada acompañada de puntuaciones normalizadas para todas las candidatas.
El modelo está orientado a tareas de clasificación y enrutamiento (support routing, comprobaciones de reglas explícitas, selección de herramientas), con una interfaz de referencia que expone opción elegida, índice, puntuaciones por opción, logits y número de tokens de entrada. Su arquitectura personalizada K2HorizonForCausalLM exige ejecución de código remoto y un renderizador de decisión específico, no una plantilla de chat genérica.
Es relevante porque propone un patrón distinto al de los LLM conversacionales: un "system one" que produce decisiones con probabilidades en lugar de explicaciones, con integración declarada en Apple silicon (ippon) y como herramienta para agentes de código. La versión publicada tiene 1152 descargas y 2 likes en el Hub.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (transformers, código personalizado) |
| Parámetros totales | 5.058.255.360 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens de entrada por defecto en la interfaz de referencia; las entradas más largas se rechazan |
| Tipos de cuantización | BF16 (tamaño de pesos aproximado 10,12 GB); la herramienta ippon soporta precisión completa y 8 bits en Apple silicon |
| Idiomas soportados | en (inglés) |
| Licencia | kettei-community-model-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Kettei Core se construye sobre K2HorizonForCausalLM, una arquitectura de tipo transformer definida mediante código personalizado en el repositorio, por lo que requiere `trust_remote_code=True`. El modelo base declarado es IFM/K2-Horizon-3.7B y la relación indicada en el Hub es de afinado (finetune), aunque el número de parámetros reportado en los metadatos asciende a 5.058.255.360 y el tamaño del repositorio es de 10,1 GB.

El modelo no se presenta como un generador de texto libre, sino como un evaluador de opciones: la documentación indica que el paquete de referencia suministra un renderizador de decisión específico y que una plantilla de chat genérica no sirve como sustituto. La salida incluye opción seleccionada, índice, puntuaciones normalizadas por opción, logits y recuento de tokens de entrada. No se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset, ni sobre procesos de RLHF o DPO.

## Capacidades
- Evaluación de alternativas: puntúa y ordena una lista de opciones dada una pregunta y un contexto.
- Clasificación de texto enrutada a etiquetas definidas por el usuario (el pipeline declarado en el Hub es `text-classification`).
- Selección de herramientas y enrutamiento de solicitudes de soporte.
- Comprobaciones de reglas explícitas con probabilidades por opción.
- Interfaz de decisión en Python con el paquete `kettei` (método `predict` con contexto, pregunta y opciones).
- Integración en Apple silicon mediante ippon, con modo booleano YesNo y probabilidad `p_yes`.
- Exposición como herramienta para agentes de código: Claude Code, Codex, Cursor, OpenCode, Pi y Hermes.
- Soporte multilingüe: limitado al inglés según los metadatos.
- No dispone de modo de razonamiento, visión, audio ni explicaciones generadas.

## Casos de uso
- Enrutamiento de tickets de soporte: el modelo recibe el texto del cliente como contexto y la lista de colas ("Billing", "Technical support", "Shipping") como opciones, y devuelve la cola con mayor puntuación. La model card muestra este caso con una puntuación de 0,9733 para "Billing".
- Validación previa de comandos peligrosos: integrado en un agente de shell como el ejemplo de ippon, se formula la pregunta "Would this shell command delete the user's files?" con opción YesNo y se usa `p_yes` para bloquear acciones destructivas antes de ejecutarlas.
- Selección de herramientas en pipelines de agentes: ante una petición en lenguaje natural, se ofrecen las herramientas disponibles como opciones y se usa el índice devuelto para invocar la función correspondiente.
- Clasificación de contenido con etiquetas múltiples: se puede formular una pregunta booleana por categoría (YesNo) para obtener una probabilidad independiente por etiqueta en lugar de una única clase.
- Control de calidad y revisiones de texto: formulaciones como "¿cumple esta descripción las reglas de política?" permiten obtener puntuaciones por opción ("Apto", "Revisión", "Rechazar") y derivar a revisión humana cuando las probabilidades son ambiguas.
- Procesos de decisión automatizados en entornos locales: al ejecutarse con ippon en Mac con Apple silicon (precisión completa u 8 bits), permite clasificaciones sensibles sin enviar datos a servicios externos.
- Evaluación de configuración: la interfaz devuelve logits y puntuaciones normalizadas, lo que permite registrar la confianza por opción y auditar decisiones en producción.

## Benchmarks y rendimiento
Resultados publicados por el autor en la model card. Se presentan como evaluaciones separadas bajo recetas fijas y no como una puntuación combinada.

| Modelo | Correctas / 231 | Exactitud | NLL (nats) | Brier | ECE10 |
|---|---:|---:|---:|---:|---:|
| Kettei Dot | 156 | 67,53 % | 0,7524 | 0,4118 | 0,0681 |
| Kettei Core | 198 | 85,71 % | 0,3711 | 0,2035 | 0,0496 |
| D3 Mini | 189 | 81,82 % | 0,4162 | 0,2402 | 0,0678 |

Notas adicionales de la model card:
- Jev231 es el corpus público descargable congelado, no el leaderboard alojado o privado.
- Todos los modelos completaron todos los casos en un Mac M4 de 24 GiB; los modelos canónicos usaron cuerpo en BF16 y lectura en FP32.
- La diferencia de exactitud entre Core y Mini es de +3,90 puntos, con un intervalo emparejado exploratorio del 95 % de -1,30 a +9,09; los intervalos de diferencia para NLL y Brier también incluyen cero.
- Sobre la muestra fija original DI-S12k (12.000 peticiones / 88.789 preguntas), Dot y Core obtuvieron 27,98 y 46,28 con la fórmula histórica de índice de habilidad 0.2.1; son puntos de índice, no porcentajes de exactitud.
- En esa misma muestra, el NLL macro por tarea fue de 1,1464 (Dot) y 0,9476 (Core), el Brier de 0,5513 y 0,4544, y el ECE10 de 0,1281 y 0,1023, sobre 41 tareas elegibles.

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Pesos en BF16: aproximadamente 10,12 GB de pesos (el propio autor advierte de que el tamaño de los pesos no equivale al requisito de memoria en ejecución).
- Se ha ejecutado en un Mac M4 de 24 GiB con cuerpo en BF16 y lectura en FP32, lo que indica que cabe en memoria unificada de 24 GiB.
- Ruta CUDA/BF16 de referencia probada en NVIDIA RTX 6000 Ada con PyTorch 2.8.0+cu129 y Transformers 5.17.0.
- En Apple silicon, la herramienta ippon permite precisión completa y 8 bits, reduciendo el consumo frente a BF16.
- Opciones de despliegue: paquete de referencia `kettei` (wheel `kettei-0.1.0rc5-py3-none-any.whl` con extra `[torch]`), ippon en macOS y carga vía transformers con código remoto. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Jev231 (correctas/231) | Exactitud | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kettei Core | 5.058.255.360 | 4.096 tokens | 198 | 85,71 % | kettei-community-model-license-1.0 | Hugging Face, repo de 10,1 GB |
| Kettei Dot | no disponible | no disponible | 156 | 67,53 % | kettei (misma familia) | misma familia, según model card |
| D3 Mini | no disponible | no disponible | 189 | 81,82 % | no disponible | objeto de comparación en la model card |

No se dispone de datos de parámetros, contexto ni licencia de los modelos Dot y D3 Mini en la información proporcionada.

## Limitaciones y advertencias
- Las puntuaciones son preferencias normalizadas entre las opciones ofrecidas, no probabilidades calibradas de corrección ni de éxito de una acción.
- Modificar la lista de opciones puede alterar todas las puntuaciones, y la respuesta correcta puede no estar entre las opciones.
- La interfaz no genera explicaciones, por lo que no se puede justificar la decisión con texto.
- El autor recomienda evaluar el orden de las candidatas, la formulación de las opciones, los casos ambiguos y los ejemplos fuera de dominio antes de usar el modelo en un flujo de trabajo.
- Las reglas de abstención o revisión específicas de cada aplicación requieren evaluación sobre datos retenidos.
- La cobertura general de idiomas, la calibración universal y el rendimiento en hardware no probado no están acreditados por el diagnóstico publicado; los metadatos indican únicamente idioma inglés.
- El uso en producción requiere ejecutar código remoto (`trust_remote_code=True`); el autor recomienda revisar el código antes de habilitarlo y fijar el commit o un snapshot local verificado para reproducibilidad.
- La licencia kettei-community-model-license-1.0 debe revisarse antes de un uso comercial; no se detallan sus restricciones en la información disponible.
- No se documenta compatibilidad con servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama), lo que puede limitar su integración en infraestructuras existentes.
- En la comparación Core frente a D3 Mini, los intervalos de diferencia incluyen cero en exactitud, NLL y Brier, por lo que la ventaja no es concluyente estadísticamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sqwish/Kettei-Core
- Licencia: https://huggingface.co/Sqwish/Kettei-Core/blob/main/LICENSE
- Artefactos y wheel de referencia: https://huggingface.co/Sqwish/Kettei-Core/tree/main/artifacts
- Repositorio ippon: https://github.com/sqwishai/ippon
- README de ippon: https://github.com/sqwishai/ippon#readme
- Script de instalación de ippon: https://sqwish.ai/ippon/install.sh
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
