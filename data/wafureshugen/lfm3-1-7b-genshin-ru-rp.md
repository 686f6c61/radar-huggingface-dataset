# wafureshugen/LFM3-1.7B-genshin-ru-rp

## Resumen

LFM3-1.7B-genshin-ru-rp es un ajuste fino experimental del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario wafureshugen, orientado a roleplay en ruso con personajes del videojuego Genshin Impact. El modelo parte de la arquitectura LFM3 (Liquid Foundation Model) de Liquid AI, con 1.728.801.536 parámetros reales según los pesos en safetensors, y se ha adaptado mediante dos etapas de LoRA fusionadas: un continued pre-training sobre fanfics y un supervised fine-tuning sobre diálogos generados.

El objetivo declarado por el autor es comprobar hasta qué punto un modelo pequeño con atención limitada puede sostener diálogos de rol coherentes con cartas de personaje. La model card indica que el sistema de prompting se basa en una ficha de personaje sin reglas de formato explícitas, con respuestas en Markdown y acciones entre asteriscos. El modelo incorpora un modo de razonamiento opcional (etiquetas think) con una traza muy reducida, de dos o tres frases en ruso.

Se trata de un modelo de nicho, con 99 descargas y sin likes en el momento de la consulta, publicado bajo licencia lfm1.0 (heredada del modelo base) y con soporte exclusivo del idioma ruso. No hay pipeline declarado ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid Foundation Model), transformer con atención limitada según la model card del base |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | ruso (ru) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (repo de 3,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base LiquidAI/LFM3-1.7B, un transformer de la familia LFM3 de Liquid AI. La model card del ajuste menciona explícitamente que se trata de un modelo pequeño con atención limitada, lo que condiciona su comportamiento en diálogos largos. Sobre esa base se aplicaron dos etapas de LoRA que posteriormente se fusionaron en los pesos finales:

1. Continued pre-training (CPT) durante una época completa sobre fanfics de Genshin Impact provenientes de ficbook y material de Disco Elysium en ruso.
2. Supervised fine-tuning (SFT) hasta el paso 1769 de 1974 (aproximadamente el 90 % del plan previsto), sobre diálogos generados con trazas de pensamiento y datos de MERC, pippa_ru y march228.

El entrenamiento se realizó en Google Colab. El sistema de prompting se apoya en una carta de personaje (nombre y descripción de carácter, habla, relaciones y combate) sin instrucciones de formato adicionales; el modelo aprende a responder en Markdown con acciones entre asteriscos. También se entrenó con cartas cortas (solo el primer párrafo del prompt). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en ruso orientada a diálogo de rol con personajes de Genshin Impact.
- Interpretación de cartas de personaje en el system prompt, incluyendo cartas completas y versiones cortas.
- Respuestas en Markdown con acciones del personaje delimitadas por asteriscos.
- Modo de razonamiento opcional mediante etiquetas think, activable con `enable_thinking=True` (por defecto) o `False`; la traza se limita a dos o tres frases en ruso.
- Coherencia conversacional multi-turno dentro de los límites de contexto del modelo base (longitud no especificada en la información disponible).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Roleplay de personajes de Genshin Impact en ruso: el modelo recibe una carta de personaje en el system prompt y sostiene una conversación interpretando a ese personaje con el registro y las relaciones descritas, lo que encaja con su entrenamiento específico sobre fanfics y diálogos generados.
- Prototipado de chatbots de rol para comunidades de fans: permite montar demos rápidas de conversación con personajes concretos sin necesidad de un modelo grande, gracias a su tamaño de 1,7 B parámetros.
- Generación de ficción interactiva: el modo de razonamiento corto y las acciones entre asteriscos facilitan narrativa ligera con descripciones de escena, aunque el autor advierte que el modelo tiende a inventar la escena.
- Evaluación de técnicas de ajuste fino: sirve como caso de estudio de CPT + SFT con LoRA fusionada sobre un modelo pequeño con atención limitada, útil para investigar límites de coherencia en diálogos de rol.
- Experimentos de prompting con cartas cortas: el modelo fue entrenado también con el primer párrafo de la carta, lo que permite probar variantes de system prompt reducidas.
- Pruebas de inferencia en hardware modesto: con 1,7 B parámetros y pesos safetensors de 3,5 GB, es viable desplegarlo en entornos de investigación con recursos limitados, aunque no se detallan cuantizaciones oficiales.
- Comparación de modos de pensamiento: permite medir el efecto de activar o desactivar las etiquetas think en la calidad del diálogo de rol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud para un modelo de 1,7 B parámetros, los pesos en safetensors ocupan unos 3,5 GB en el repo; la VRAM real dependerá de la cuantización y del backend elegido.
- GPU recomendadas: no especificadas en la información disponible.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño del modelo lo hace plausible en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: no se indican en la model card; el uso de safetensors con código personalizado (tag custom_code) sugiere cargarlo con la librería del modelo base. No se listan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-genshin-ru-rp | 1.728.801.536 | no disponible | ruso | lfm1.0 | Hugging Face (99 descargas) |
| LiquidAI/LFM3-1.7B (base) | 1,7 B (aprox.) | no disponible | multilingüe (no detallado) | lfm1.0 | Hugging Face |
| Otros ajustes de rol en ruso sobre modelos pequeños | no disponible | no disponible | ruso | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo a veces pierde la lógica y confunde el género gramatical, y que tiende a inventar la escena.
- El SFT se completó solo hasta el 90 % de los pasos previstos, lo que puede dejar el ajuste incompleto.
- Soporte exclusivo del ruso; no se documentan capacidades en otros idiomas.
- Longitud de contexto no especificada; el base se describe como un modelo con atención limitada, lo que puede degradar diálogos largos.
- Licencia lfm1.0 heredada del modelo base: es necesario revisar sus términos para uso comercial, ya que la model card remite al archivo LICENSE sin detallar restricciones.
- Riesgo de alucinación en lore y en detalles de los personajes, dado el entrenamiento sobre fanfics y diálogos generados.
- Modelo experimental con muy poca tracción (99 descargas, 0 likes); no hay validación externa ni benchmarks publicados.
- Requiere código personalizado (tag custom_code) para su carga, lo que puede complicar la integración en pipelines estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wafureshugen/LFM3-1.7B-genshin-ru-rp
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
