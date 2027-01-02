# Pedro21613/Nova-2.0-PTBR-Flash

## Resumen

Nova-2.0-PTBR-Flash es la versión cuantizada en formato GGUF de Nova-2.0-PTBR, un modelo de generación de texto orientado al portugués de Brasil con matiz conversacional y cultural brasileña. Lo desarrolla el usuario de Hugging Face Pedro21613 y deriva de una base Qwen2.5-3B-Instruct, según la propia model card. El objetivo es ofrecer una variante ligera y rápida para ejecución en CPU, portátiles, Ollama, LM Studio y llama.cpp, con una huella de memoria hasta 3,2 veces menor que el original en fp16.

El repositorio publica dos cuantizaciones: Q4_K_M (1,8 GB) y Q8_0 (3,1 GB), además de un Modelfile para Ollama. Los metadatos del Hub indican 3.085.938.688 parámetros totales y un tamaño de repositorio de 5,2 GB. La licencia es Apache 2.0 y el único idioma declarado es portugués (pt).

Su relevancia es práctica: permite desplegar un asistente conversacional en portugués brasileño en hardware modesto sin GPU, con velocidades medidas de 77,6 tok/s en procesamiento de prompt y 11,8 tok/s en generación sobre CPU pura con llama.cpp. Al estar publicado el 1 de enero de 2027 y no tener descargas ni likes, se trata de un modelo recién creado y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-3B-Instruct según la model card) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el ejemplo de llama-cpp-python usa n_ctx=2048) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | Portugués (pt), con enfoque en pt-BR |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); el base fp16 está en el repositorio Pedro21613/Nova-2.0-PTBR |

## Arquitectura y entrenamiento

La información disponible indica que Nova-2.0-PTBR-Flash es una cuantización GGUF del modelo base Nova-2.0-PTBR, que a su vez hereda de Qwen2.5-3B-Instruct. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO sobre la base. Sí se menciona un "dataset compacto de SFT" como origen de algunas limitaciones conocidas.

La contribución técnica principal del repositorio es la publicación de cuantizaciones GGUF listas para usar con llama.cpp y Ollama, con un Modelfile incluido. Los tamaños declarados son 1,8 GB para Q4_K_M y 3,1 GB para Q8_0, frente a los 5,8 GB del modelo base en fp16. La model card reporta una reducción de memoria de hasta 3,2 veces en CPU y portátiles convencionales.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con una personalidad definida en el prompt de sistema (asistente brasileño cercano y con carácter).
- Soporte de chat estructurado mediante `create_chat_completion` en llama-cpp-python, con roles system y user.
- Ejecución local en CPU y GPU mediante llama.cpp, Ollama, LM Studio y llama-cpp-python.
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de visión, audio, tool calling, function calling, agentes o modo de razonamiento en la información disponible.

## Casos de uso

- Asistente conversacional local en portugués brasileño: el modelo está ajustado a un registro coloquial (el ejemplo usa "e aí mano, suave?") y puede integrarse en aplicaciones de escritorio o web mediante llama-cpp-python con n_ctx=2048, sin depender de la nube.
- Prototipado rápido en portátiles sin GPU: con la cuantización Q4_K_M (1,8 GB) y una velocidad medida de 11,8 tok/s en CPU, sirve para probar ideas de aplicaciones conversacionales antes de invertir en infraestructura.
- Integración en Ollama: el repositorio incluye un Modelfile que permite crear y ejecutar el modelo con `ollama create` y `ollama run`, lo que facilita desplegarlo en entornos de desarrollo locales con una sola orden.
- Generación de texto en aplicaciones de atención al cliente en pt-BR: al ser un modelo pequeño y licenciado en Apache 2.0, puede ejecutarse en servidores modestos para respuestas conversacionales de baja latencia, aunque requiere revisión de factualidad.
- Uso educativo y demos de IA en portugués: su tamaño reducido y su licencia permisiva permiten incluirlo en talleres, notebooks de demostración o entornos de aula donde no hay GPU disponible.
- Base para ajuste fino posterior en portugués: al publicarse los pesos GGUF y el modelo base en fp16, puede servir como punto de partida para tareas específicas de generación de texto en pt-BR con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta mediciones de rendimiento de inferencia con llama.cpp en CPU pura usando Q4_K_M:

| Metrica | Valor | Entorno |
|---|---|---|
| Prompt processing | 77,6 tok/s | llama-cli, CPU pura, Q4_K_M |
| Generation speed | 11,8 tok/s | llama-cli, CPU pura, Q4_K_M |

La model card indica que en GPU la velocidad es mayor mediante offload con `-ngl 99`, pero no aporta cifras concretas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,8 GB para Q4_K_M y 3,1 GB para Q8_0, según los tamaños de archivo publicados; el modelo base fp16 ocupa 5,8 GB.
- GPU recomendadas: no disponible (no se especifican modelos concretos en la información proporcionada).
- Compatibilidad con GPU de consumo: sí, por el tamaño de las cuantizaciones (1,8 GB y 3,1 GB) cabe en cualquier GPU de consumo con al menos 4 GB de VRAM; la model card menciona offload con `-ngl 99`.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (Modelfile incluido), LM Studio y llama-cpp-python; también es compatible con endpoints.
- Latencia y throughput estimados: 77,6 tok/s de prompt processing y 11,8 tok/s de generación en CPU pura con Q4_K_M; sin datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nova-2.0-PTBR-Flash (Q4_K_M/Q8_0) | 3.085.938.688 | no disponible | 11,8 tok/s gen. en CPU (Q4_K_M) | Apache 2.0 | GGUF en Hugging Face; 0 descargas |
| Qwen2.5-3B-Instruct (base declarada) | ~3B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | público en Hugging Face |
| Nova-2.0-PTBR (base fp16) | 3.085.938.688 (según metadatos del Hub) | no disponible | no disponible | Apache 2.0 | fp16 (5,8 GB) en Hugging Face |

No se dispone de datos de benchmarks comparativos ni de otros modelos de la misma categoría en la información proporcionada; la comparativa se limita a la relación base/cuantización documentada por el autor.

## Limitaciones y advertencias

- Riesgo de mezcla de detalles factuales y de aparición ocasional de caracteres multilingües (por ejemplo, caracteres chinos) a temperaturas altas (>= 0,65), según la model card; se recomienda temperature entre 0,45 y 0,55 o la cuantización Q8_0.
- Limitaciones heredadas de la base Qwen2.5-3B-Instruct y de un dataset compacto de SFT, según el autor.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idioma: solo se declara portugués (pt); no se garantiza calidad en otros idiomas.
- Longitud de contexto: no disponible; el ejemplo de uso fija n_ctx=2048, por lo que no hay evidencia de ventanas mayores.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales documentadas.
- Advertencia para producción: el modelo tiene 0 descargas y 0 likes en el Hub y fue publicado el 1 de enero de 2027, por lo que no existe validación comunitaria ni evidencia independiente de calidad.
- Las cuantizaciones GGUF introducen pérdida de precisión frente al fp16; el autor recomienda Q8_0 cuando se necesita calidad casi idéntica al fp16.

## Enlaces

- Hugging Face: https://huggingface.co/Pedro21613/Nova-2.0-PTBR-Flash
- Modelo base: https://huggingface.co/Pedro21613/Nova-2.0-PTBR
- Model card y archivos: https://huggingface.co/Pedro21613/Nova-2.0-PTBR-Flash/tree/main
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
