# sakisakisa0723/Oread-1.0-9B-GGUF

## Resumen

Oread-1.0-9B es un ajuste fino (fine-tune) de un modelo de 9B parámetros orientado a la escritura creativa en chino, en concreto a la generación de novelas. Lo publica el usuario sakisakisa0723 en Hugging Face bajo el identificador `sakisakisa0723/Oread-1.0-9B-GGUF`, y esta versión concreta del repositorio distribuye únicamente pesos en formato GGUF para su ejecución en Windows, iOS, Android, macOS y Linux mediante clientes de inferencia local.

El modelo cuenta con 8.953.803.264 parámetros según los metadatos del Hub y está etiquetado con los idiomas `zh` (chino) y la licencia Apache 2.0. Su propósito declarado es la escritura de novelas en chino, con soporte para modo de razonamiento mediante etiquetas think en la plantilla de chat. El autor indica que existe una versión MLX publicada en ModelScope (`saki0723/Oread-1.0-9B-MLX`) para Mac.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeño (9B) cuantizado en GGUF, pensado para ejecutarse en dispositivos con poca memoria (móviles, portátiles) y especializado en una tarea creativa muy específica (ficción en chino). El repositorio tiene 3 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 9B; el autor no detalla la arquitectura base) |
| Parámetros totales | 8.953.803.264 (8,95B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q3_K_M (4,68 GB), Q4_K_M (5,68 GB), Q8_0 (9,53 GB) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 19,9 GB; también existe versión MLX en ModelScope) |

## Arquitectura y entrenamiento

El autor no proporciona detalles sobre la arquitectura base, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Los metadatos del Hub indican 8.953.803.264 parámetros y el pipeline `text-generation`, lo que es consistente con un transformer decoder-only de aproximadamente 9B parámetros, pero no se especifica el modelo preentrenado del que parte el ajuste fino.

La única información técnica relevante sobre el entrenamiento es la orientación declarada: ajuste fino para escritura de novelas en chino (`chinese`, `novel`, `creative-writing`). La plantilla de chat incluye etiquetas think que permiten activar un modo de razonamiento en clientes compatibles, aunque el propio autor recomienda desactivarlo para la generación de ficción. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, arquitecturas híbridas, etc.).

## Capacidades

- Generación de texto en chino orientada a ficción y escritura creativa (novela, relato corto, continuación de textos).
- Modo de razonamiento opcional mediante etiquetas think en la plantilla de chat, activable en clientes que soporten el interruptor de pensamiento; el autor recomienda desactivarlo para escribir novelas.
- Conversación multi-turno básica (etiqueta `conversational`).
- Ejecución local en dispositivos de consumo mediante GGUF: móviles iOS y Android con PocketPal AI, escritorio con LM Studio o llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible` según las etiquetas del Hub).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del chino.

## Casos de uso

- Escritura de novelas y relatos cortos en chino: el modelo está ajustado específicamente para `creative-writing` y `novel`, por lo que puede generar capítulos, diálogos y descripciones en chino con un estilo narrativo consistente dentro de textos cortos o medianos.
- Continuación de textos y ejercicios de escritura: el autor lo recomienda explícitamente para "续写练手" (práctica de continuación), de modo que sirve para completar fragmentos narrativos o proponer desarrollos alternativos de una escena.
- Generación local en móvil sin conexión: la cuantización Q3_K_M (4,68 GB) y Q4_K_M (5,68 GB) permiten ejecutar el modelo en teléfonos con 8 GB o más de memoria mediante PocketPal AI, útil para escribir en cualquier lugar sin depender de la nube.
- Prototipado de asistentes de escritura en escritorio: con LM Studio o llama.cpp (`llama-cli -m Oread-1.0-9B-Q4_K_M.gguf`) se puede integrar en un flujo de trabajo de escritura local para generar borradores o sugerencias de estilo.
- Evaluación de modelos pequeños para tareas creativas: al ser un 9B cuantizado en GGUF, resulta adecuado como banco de pruebas para comparar calidad narrativa frente a modelos mayores en un entorno de recursos limitados.
- Generación de ideas y esquemas de trama: aunque el autor advierte de que la consistencia en tramas largas es limitada, el modelo puede usarse para lluvia de ideas, nombres de personajes o esquemas de capítulos en chino.
- Aplicaciones de escritura creativa embebidas en iOS/Android: el formato GGUF y las cuantizaciones Q3/Q4 lo hacen viable para integrarlo en apps móviles que necesiten generación de texto sin servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: Q3_K_M ≈ 4,68 GB de pesos (más overhead de contexto y runtime); Q4_K_M ≈ 5,68 GB; Q8_0 ≈ 9,53 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona "独显 o gran memoria" (GPU dedicada o memoria grande) para Q8_0, y 8 GB o más de memoria para Q4_K_M en móviles y ordenadores.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para Q4_K_M y en tarjetas con 12 GB o más para Q8_0; no se confirman modelos concretos (RTX 4090, etc.) en la documentación.
- Opciones de despliegue: llama.cpp (línea de comandos), LM Studio (Windows/Mac/Linux), PocketPal AI (iOS/Android), y versión MLX para Mac publicada en ModelScope.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos comparables, y no se dispone de datos de benchmarks ni de arquitectura base que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Repetición en textos largos: el autor advierte de que en textos de más de 1500 caracteres el final puede presentar repetición; recomienda usar `repetition_penalty` de 1,1 (hasta 1,15 si persiste), con `temperature` 0,8 y `top_p` 0,95.
- Consistencia limitada en tramas largas: el propio autor señala que, al ser un modelo pequeño, la coherencia argumental a largo plazo es limitada; lo considera adecuado para relatos cortos y práctica de continuación, no para novelas extensas.
- Idioma: solo se declara soporte de chino (`zh`); no hay evidencia de capacidades en castellano u otros idiomas.
- Longitud de contexto no documentada: no se indica la ventana de contexto, lo que impide planificar usos que requieran contexto largo.
- Riesgo de alucinación: no se documenta evaluación al respecto; como modelo generativo de 9B sin benchmarks publicados, el riesgo de contenido inventado o inconsistente debe asumirse.
- Sesgos: no se documentan sesgos conocidos, pero al ser un ajuste fino sobre datos no especificados no hay garantías sobre sesgos de género, culturales o de contenido.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de ajuste no se detallan, por lo que conviene verificar la procedencia antes de un despliegue comercial.
- Madurez del repositorio: 3 descargas y 0 likes en el momento de la consulta; sin benchmarks ni documentación de arquitectura, se trata de un modelo de autor individual sin validación externa publicada.
- Modo de razonamiento: las etiquetas think de la plantilla pueden degradar la calidad narrativa si se activan; el autor recomienda desactivarlas para escritura de ficción.

## Enlaces

- Hugging Face: https://huggingface.co/sakisakisa0723/Oread-1.0-9B-GGUF
- Versión MLX en ModelScope: `saki0723/Oread-1.0-9B-MLX` (referenciada en la model card; no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
