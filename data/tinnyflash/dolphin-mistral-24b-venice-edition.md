# Tinnyflash/Dolphin-Mistral-24B-Venice-Edition

## Resumen

Dolphin Mistral 24B Venice Edition es un ajuste fino (fine-tune) del modelo Mistral-Small-24B-Instruct-2501 de Mistral AI, desarrollado por el equipo de Dolphin (dphn.ai) en colaboración con Venice.ai. Su objetivo declarado es ofrecer la versión "más sin censura" del modelo Mistral 24B, orientada a entornos donde el operador del sistema quiere control total sobre el alineamiento, el system prompt y la versión del modelo, sin las restricciones impuestas por proveedores de API cerrados. Se ha desplegado como modelo por defecto ("Venice Uncensored") en la plataforma Venice.ai.

Arquitectura basada en transformer multimodal (etiqueta `mistral3`), con capacidad image-text-to-text además de generación de texto. Cuenta con 24.011.361.280 parámetros totales (unos 24 mil millones) y un repositorio de 48,1 GB en safetensors. El modelo base, Mistral-Small-24B-Instruct-2501, soporta una ventana de contexto de 128K tokens, aunque la model card no detalla explícitamente cambios en esta cifra tras el ajuste.

Es relevante para desarrolladores que necesitan un modelo grande, autoalojable y "steerable" mediante system prompt, con licencia Apache 2.0 que permite uso comercial, y que no dependan de cambios silenciosos de alineamiento o deprecaciones por parte del proveedor. El entrenamiento se realizó sobre 8 GPU B200 proporcionadas por Targon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `mistral3`), image-text-to-text |
| Parametros totales | 24.011.361.280 (~24B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 131.072 tokens (configuracion recomendada en vLLM); base Mistral Small 24B soporta 128K |
| Tipos de cuantizacion | no disponible en la model card (formato safetensors; compatible con cuantizacion via frameworks externos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer multimodal Mistral-Small-24B-Instruct-2501 (familia `mistral3`), que combina procesamiento de texto e imagen (pipeline `image-text-to-text`). El ajuste fino se realizó sobre 8 GPU NVIDIA B200 proporcionadas por Targon, según indica la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT supervisado.

La innovación principal no es arquitectónica sino de posicionamiento: el modelo está diseñado para ser "steerable" mediante el system prompt, de modo que el operador define el tono, las reglas y el alineamiento. Se mantiene la plantilla de chat por defecto de Mistral (formato V7-Tekken con etiquetas `[SYSTEM_PROMPT]`, `[INST]`) y se recomienda una temperatura baja (0,15) para respuestas deterministas. El soporte multimodal se evidencia en la configuración de vLLM (`--limit-mm-per-prompt '{"image": 10}'`), que permite hasta 10 imágenes por prompt.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 131.072 tokens en vLLM).
- Razonamiento y respuesta a instrucciones generales, con control del alineamiento via system prompt.
- Procesamiento de imagenes (image-text-to-text): hasta 10 imagenes por prompt segun la configuracion de vLLM.
- Soporte de tool calling / function calling: la configuracion de vLLM incluye `--tool-call-parser mistral` y `--enable-auto-tool-choice`.
- Capacidades multilingues: no documentadas explicitamente en la model card.
- Modo "sin censura": el autor proporciona un system prompt de ejemplo para maximizar la ausencia de rechazos.
- Compatible con despliegue en vLLM, SGLang, TGI, Ollama y LM Studio.
- No se mencionan capacidades de audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente autoalojada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131K tokens, manteniendo coherencia en hilos largos y permitiendo al operador definir el tono y las reglas mediante system prompt, sin depender de un proveedor externo.
- Asistentes de codigo en produccion: con soporte de tool calling y function calling, puede integrarse en pipelines de CI/CD para generar parches, explicar errores o invocar herramientas externas a traves del parser `mistral` de vLLM.
- Procesamiento de documentos con imagenes: gracias a su capacidad image-text-to-text, puede extraer informacion de capturas, formularios escaneados o diagramas junto con texto, en flujos de digitalizacion.
- Investigacion sobre alineamiento y seguridad: al ser "steerable" y sin censura por defecto, sirve como banco de pruebas para estudiar comportamiento de modelos bajo distintos system prompts y para evaluar riesgos de modelos abiertos.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o material editorial donde el operador necesita control total sobre las restricciones, con licencia Apache 2.0 para uso comercial.
- Despliegue en infraestructura propia para sectores regulados: al autoalojarse, los datos no salen del entorno del cliente, lo que encaja en banca, salud o legal donde la confidencialidad es critica.
- Agentes multi-paso: combinado con tool calling y contexto largo, puede orquestar tareas que requieren varias llamadas a herramientas y razonamiento encadenado sobre documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que ejecutar el modelo en GPU requiere mas de 60 GB de RAM de GPU (en precision completa / bf16). Con cuantizacion a 8 bits se estima en torno a 24-30 GB, y a 4 bits en torno a 12-16 GB, aunque estas cifras no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: el ejemplo oficial de vLLM usa `tensor_parallel_size=8`, lo que sugiere despliegue multi-GPU (por ejemplo, 8x A100 80GB, 8x H100 o 8x B200). El entrenamiento se realizo en 8x B200.
- Cabe en GPU consumer: no en una sola GPU consumer en bf16. Con cuantizacion agresiva (4 bits) podria caber en GPUs de 24 GB como la RTX 4090, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: vLLM (recomendado oficialmente), SGLang, TGI, Ollama y LM Studio segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dolphin Mistral 24B Venice Edition | ~24B | 131.072 (vLLM) | apache-2.0 | Fine-tune sin censura de Mistral Small 24B, multimodal |
| Mistral-Small-24B-Instruct-2501 | ~24B | 128K | apache-2.0 | Modelo base, alineamiento estandar de Mistral AI, multimodal |
| Modelos Dolphin de otros tamanos (p. ej. Dolphin 2.x/3.x) | variable | variable | variable | Misma filosofia "steerable" de dphn.ai, sin datos concretos en esta ficha |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo explicitamente "sin censura": puede generar contenido que otros modelos rechazan, incluyendo material sensible, lo que exige supervision y filtros propios en produccion.
- Riesgo elevado de alucinacion, comun en fine-tunes orientados a seguir instrucciones sin reservas; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y lenguas principales puede degradarse.
- La ausencia de alineamiento por defecto implica que el operador es responsable de definir el system prompt y las salvaguardas; sin el, el modelo actua en modo por defecto que puede no ser el deseado.
- Licencia Apache 2.0 permite uso comercial, pero no exime del cumplimiento normativo (por ejemplo, AI Act en la UE) ni de responsabilidad sobre el contenido generado.
- No se documentan sesgos especificos, numero de tokens de entrenamiento ni composicion del dataset, lo que dificulta evaluar su robustez.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion comunitaria independiente.
- El contexto de 131K en vLLM requiere memoria considerable; desplegarlo con ventanas maximas eleva los requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Tinnyflash/Dolphin-Mistral-24B-Venice-Edition
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Web de Dolphin: https://dphn.ai
- Twitter de Dolphin: https://x.com/dphnAI
- Chat web: https://chat.dphn.ai
- Bot de Telegram: https://t.me/DolphinAI_bot
- Venice.ai: https://venice.ai/
- Targon (proveedor de computo): https://targon.com/
- vLLM: https://github.com/vllm-project/vllm
