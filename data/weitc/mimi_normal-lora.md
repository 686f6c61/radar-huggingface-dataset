# WeiTC/mimi_normal-lora

## Resumen

mimi_normal-lora es un adaptador LoRA de personaje publicado por el usuario WeiTC en Hugging Face. Su función es inyectar en un modelo de generación de imágenes el aspecto de un personaje concreto, identificado en la model card como «Mimi» (茜美美), mediante la palabra de activación `mimi_normal`. No es un modelo de lenguaje ni un modelo base autónomo: es un complemento que se carga sobre el modelo de difusión Anima 2B (anima-base-v1.0.safetensors), que a su vez utiliza el codificador de texto Qwen3.

El adaptador está pensado para flujos de generación texto-a-imagen con estética de anime, y sigue la convención habitual de los LoRA de personaje: se activa escribiendo el trigger word al principio del prompt positivo y se ajusta su influencia con un peso entre 0,8 y 1,0. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un adaptador de rango bajo y no con un modelo completo.

La relevancia de esta ficha es limitada en el ámbito de la IA open source generalista: se trata de un artefacto muy específico, sin descargas ni valoraciones en el momento de la consulta, sin pipeline declarado y sin documentación técnica más allá de los parámetros de entrenamiento. Resulta útil únicamente para quien ya trabaje con el ecosistema Anima y quiera reproducir ese personaje concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión Anima 2B; red `networks.lora_anima` con dim 32 y alpha 16 |
| Parametros totales | no disponible (el repositorio pesa ~0,1 GB; el adaptador es de rango bajo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generación de imágenes); el codificador de texto es Qwen3, sin longitud declarada en la model card |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (implícito en la referencia al archivo base y en el ecosistema Anima); no confirmado explícitamente para el adaptador |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo `networks.lora_anima` con dimensión 32 y alpha 16, entrenado sobre el modelo base Anima 2B, un modelo de difusión que emplea Qwen3 como codificador de texto. El entrenamiento se realizó a resolución de 1024×1024 y con un scheduler de flow-matching, con un `discrete_flow_shift` de 3,0. La model card no detalla el número de pasos, el tamaño del dataset de imágenes del personaje, la composición del conjunto de entrenamiento ni si hubo regularización o captions automáticos.

No se documenta ninguna innovación técnica adicional: se trata de un fine-tuning de personaje estándar dentro del ecosistema Anima. Tampoco se indica si el adaptador se entrenó solo o en combinación con otros LoRA, ni qué versión exacta de Anima 2B se usó más allá de la referencia a `anima-base-v1.0.safetensors`.

## Capacidades

- Generación de imágenes de un personaje concreto (Mimi / 茜美美) condicionada por la palabra de activación `mimi_normal`.
- Composición de escenas completas cuando se combina con prompts descriptivos: el ejemplo de la model card incluye `1girl, solo, full body`.
- Control de intensidad del efecto mediante el peso del LoRA, con un rango recomendado de 0,8 a 1,0.
- Integración con el codificador de texto Qwen3 del modelo base, lo que permite prompts en lenguaje natural (los ejemplos están en inglés).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni modo thinking: no es un modelo de lenguaje.
- No dispone de capacidades de visión, audio ni multilingües declaradas.

## Casos de uso

- Ilustración de personaje consistente: usar `mimi_normal` como primer token del prompt para mantener el diseño del personaje en una serie de imágenes, ajustando el peso entre 0,8 y 1,0 según la fidelidad deseada.
- Creación de hojas de personaje: generar vistas de cuerpo completo (`full body`) para documentar proporciones y vestuario antes de producir ilustraciones finales.
- Prototipado de arte para proyectos de anime o manga: producir bocetos rápidos del personaje en distintos escenarios sin reentrenar el modelo base.
- Variaciones de escena y encuadre: combinar el trigger con modificadores de cámara y composición para explorar planos y ángulos manteniendo la identidad del personaje.
- Integración en pipelines de generación por lotes: al ser un LoRA ligero (~0,1 GB), puede cargarse y descargarse dinámicamente en un servidor de inferencia para alternar entre personajes sin reiniciar el modelo base.
- Uso educativo o de investigación sobre adaptadores de personaje: sirve como ejemplo de configuración LoRA (dim 32 / alpha 16, flow-matching a 1024×1024) para estudiar cómo afectan estos hiperparámetros al resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (FID, CLIP score, similitud de personaje) ni comparaciones cuantitativas con otros LoRA.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende enteramente del modelo base Anima 2B. Como referencia orientativa, un modelo de difusión de 2B parámetros en precisión de 16 bits requiere del orden de 5-6 GB solo para los pesos, más el codificador de texto y las activaciones.
- GPU recomendadas: no disponibles en la información proporcionada. Para el modelo base de 2B se puede asumir una GPU de consumo con suficiente VRAM, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada; el entrenamiento se hizo a 1024×1024, lo que sugiere que la inferencia a esa resolución es viable en hardware de gama alta de consumo, sin datos oficiales.
- Opciones de despliegue: no disponibles. El ecosistema Anima no detalla herramientas de serving en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (y ninguno de ellos aplica a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros LoRA de personaje del ecosistema Anima ni datos de rendimiento que permitan una comparación rigurosa. Cualquier comparación con adaptadores de otros modelos base (por ejemplo, LoRA para SDXL o Flux) sería engañosa porque no comparten arquitectura ni codificador de texto.

## Limitaciones y advertencias

- El adaptador solo funciona con el modelo base Anima 2B y su codificador Qwen3; no es utilizable con otras arquitecturas de difusión.
- No hay datos sobre sesgos del personaje ni sobre cómo se comporta con prompts fuera de su dominio de entrenamiento.
- Riesgo de sobreajuste al personaje: con pesos altos puede degradar la composición o ignorar partes del prompt; la model card recomienda no superar 1,0.
- No se documenta el dataset de entrenamiento, por lo que no se puede evaluar el consentimiento de las imágenes fuente ni posibles problemas de derechos.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (prohibición de usos dañinos y obligación de propagar las restricciones a los derivados); conviene revisar sus términos antes de un uso comercial.
- Sin descargas ni valoraciones, no hay evidencia de la comunidad sobre su calidad o estabilidad.
- No hay información sobre idiomas de prompt soportados más allá del inglés de los ejemplos.
- El repositorio se creó y actualizó en la misma fecha (2026-11-29), con apenas 30 segundos de diferencia, lo que sugiere una publicación sin revisión posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WeiTC/mimi_normal-lora
- Modelo base referenciado: Anima 2B (`anima-base-v1.0.safetensors`), sin enlace directo en la model card
- Codificador de texto: Qwen3, sin enlace directo en la model card
- Licencia: CreativeML OpenRAIL-M, sin enlace directo en la model card
