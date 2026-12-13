# North-ML1/Wind-Flame-2.0

## Resumen

Wind Flame 2.0 es un modelo de lenguaje de difusión enmascarada (masked diffusion) de aproximadamente 0,9 mil millones de parámetros, entrenado desde cero por North-ML sobre una arquitectura propia denominada X5 / Aurora-State. Se publica como modelo base preentrenado, sin ajuste por instrucciones ni por refuerzo, y su propósito declarado es servir como punto de partida para preentrenamiento continuado en mayor escala de cómputo. A diferencia de los transformers autorregresivos convencionales, rellena posiciones enmascaradas en cualquier orden, lo que lo orienta a tareas de fill-mask y edición de texto.

El modelo se ha entrenado con unos 48.100 millones de tokens (aproximadamente 53 tokens por parámetro) sobre una mezcla de web, código y matemáticas, usando 8 GPU H100 y una planificación de tasa de aprendizaje WSD con recalentamiento final. Esa cifra de tokens está muy por debajo de los billones que manejan los modelos pequeños actuales, y los propios autores advierten que su rendimiento en tareas de conocimiento está cerca del azar. Debe interpretarse, por tanto, como una pieza de investigación sobre arquitectura y entrenamiento, no como un asistente terminado.

Su relevancia actual es fundamentalmente metodológica: explora mezcladores recurrentes X5 con memoria de recuerdo, enrutamiento con compuertas, un bucle retroajustado con mezcla de expertos y un lector de almacén de recuperación externo en el bloque 12. La ventana de contexto es de 2.048 tokens, el tokenizador es el de SmolLM2 (49.152 tokens) y los pesos se distribuyen en safetensors con precisión bf16 bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X5 / Aurora-State: transformer híbrido con mezcladores recurrentes X5, atención completa en bloques concretos, bucle con MoE y difusión enmascarada como objetivo |
| Parametros totales | 936.694.954 (según safetensors); 895M según la model card "as loaded" |
| Parametros activos | MoE de 8 expertos con top-1 en los bloques 7-10 (parámetros activos totales no disponibles) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos nativos en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), código de entrenamiento en `code/` |

## Arquitectura y entrenamiento

La arquitectura consta de 27 bloques con anchura 1.536. La atención completa se aplica solo en los bloques 5, 11, 17 y 23; el resto utiliza mezcladores recurrentes X5 con memoria de recuerdo. Hay enrutamiento con compuertas en los bloques 3, 6, 7, 9, 13, 15, 19, 20, 21 y 25 con capacidad 0,375, y los bloques 7 a 10 forman un bucle retroajustado con una mezcla de expertos de 8 expertos y top-1. Incorpora una pre-pasada de tipo "seek" y autocondicionamiento. Los embeddings de tokens se toman de SmolLM2-360M mediante una proyección aprendida, y el bloque 12 incluye un lector para un almacén de recuperación externo de unos 8 GB que no se distribuye con el modelo (el modelo carga y funciona sin él, pero los benchmarks se midieron con el almacén conectado).

El objetivo es difusión enmascarada: el modelo rellena cualquier posición enmascarada en cualquier orden, en lugar de generar de izquierda a derecha. El preentrenamiento cubrió unos 48.100 millones de tokens (91.791 pasos × 524.288 tokens) con una mezcla de web, código y matemáticas, planificación WSD con recalentamiento final, precisión mixta y pesos almacenados en bf16. No hubo SFT ni RLHF/DPO. El código de investigación que define la arquitectura se comparte tal cual en `code/`, sin empaquetar como biblioteca, y la carga pasa por el constructor de modelo del script de entrenamiento.

## Capacidades

- Relleno de posiciones enmascaradas (fill-mask) en cualquier orden, no solo al final del texto.
- Completado de texto simple y de hechos encadenados; la model card muestra el ejemplo de capitales europeas y asiáticas.
- Reescritura de fragmentos de un documento in situ, gracias al objetivo de difusión enmascarada.
- Capacidad débil de código, según la propia model card.
- Sin ajuste por instrucciones ni formato de chat.
- Sin soporte declarado de tool calling ni de function calling.
- Sin soporte declarado de razonamiento multi-paso orientado a agentes.
- Multilingüe limitado al inglés.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Preentrenamiento continuado: el caso principal que señalan los autores; el modelo carece de cómputo de entrenamiento y está pensado para seguir entrenándose con cientos de miles de millones de tokens adicionales.
- Relleno de huecos en documentos (fill-in-the-middle): útil para completar plantillas, formularios o texto técnico con posiciones enmascaradas, aprovechando que el objetivo permite rellenar cualquier posición.
- Edición y reescritura de tramos concretos: al poder reescribir cualquier span en su lugar, encaja en herramientas de corrección o reescritura de párrafos dentro de un documento.
- Investigación sobre difusión enmascarada: banco de pruebas para comparar fluidez y precisión frente a modelos autorregresivos del mismo tamaño, dado que los autores documentan esa brecha.
- Experimentación con recuperación externa: el lector del bloque 12 permite reconectar un almacén de recuperación propio y estudiar el efecto en tareas de conocimiento.
- Estudio de arquitecturas híbridas: los mezcladores recurrentes X5, el enrutamiento con compuertas y el bucle MoE sirven para analizar el equilibrio entre atención completa y recurrencia en modelos pequeños.
- Evaluación de tokenizadores y embeddings prestados: permite medir el impacto de reutilizar el tokenizador y los embeddings de SmolLM2-360M mediante proyección aprendida.

## Benchmarks y rendimiento

Resultados del modelo base, zero-shot, con n = 500 por tarea y el almacén de recuperación conectado:

| Tarea | Precisión | Azar |
|---|---|---|
| MMLU | 26,4% | 25% |
| ARC-Challenge | 22,0% | 25% |
| ARC-Easy | 46,0% | 25% |
| HellaSwag | 26,0% | 25% |

Con n = 500, cada cifra tiene aproximadamente ±4 puntos de ruido. Solo ARC-Easy está claramente por encima del azar. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 1,9 GB (936,7M de parámetros); el repositorio completo son 2,0 GB. La carga requiere GPU CUDA según la model card.
- GPU recomendadas: el entrenamiento se hizo con 8× H100; para inferencia basta una GPU CUDA con al menos unos 4-6 GB libres, aunque no se especifica un mínimo oficial.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: el autor solo documenta la carga mediante `load_wind_flame.py` con PyTorch, Transformers y safetensors, a través del constructor de modelo del código de entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la naturaleza no autorregresiva del modelo complica su uso en esos motores.
- Latencia y throughput: no disponibles.
- Requisito adicional: el almacén de recuperación externo (unos 8 GB) no se incluye; los benchmarks se midieron con él conectado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wind Flame 2.0 | 936,7M (895M as loaded) | 2.048 | Difusión enmascarada | Apache-2.0 | Hugging Face, código de investigación |
| SmolLM2-360M | 360M | no disponible en la información | Autorregresivo | Apache-2.0 | Hugging Face (origen del tokenizador y embeddings) |
| Modelos autorregresivos pequeños de ~1B | ~1B | no disponible en la información | Autorregresivo | variable | Hugging Face |

La comparación con alternativas de la misma categoría (difusión enmascarada de menos de 1B) no está disponible en la información proporcionada. Los propios autores señalan que, con este presupuesto de tokens, los modelos de difusión enmascarada suelen ir por detrás en fluidez a los autorregresivos del mismo tamaño.

## Limitaciones y advertencias

- Entrenado con solo unos 48.100 millones de tokens, muy por debajo de lo habitual; el rendimiento en conocimiento está cerca del azar (MMLU 26,4% frente a un 25% de azar).
- Gramática y precisión factual poco fiables, según reconoce el autor.
- Fluidez inferior a la de modelos autorregresivos del mismo tamaño con este presupuesto de tokens.
- Sin ajuste por instrucciones ni formato de chat: no es utilizable directamente como asistente conversacional.
- Capacidad de código débil.
- Solo inglés.
- Contexto limitado a 2.048 tokens.
- El almacén de recuperación externo (unos 8 GB) no se distribuye; los resultados publicados se obtuvieron con él conectado, por lo que no son reproducibles sin ese artefacto.
- El código de carga es código de investigación sin empaquetar y depende del constructor de modelo del script de entrenamiento; requiere GPU CUDA.
- Riesgo de alucinación alto en tareas de conocimiento, coherente con las puntuaciones cercanas al azar.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos web, código y matemáticas, es previsible que herede sesgos de esas fuentes.
- Licencia Apache-2.0, que permite uso comercial; el tokenizador y los embeddings prestados de SmolLM2 son también Apache-2.0 y se detallan en `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/North-ML1/Wind-Flame-2.0
- SmolLM2 (origen del tokenizador y de los embeddings): no se proporciona enlace directo en la información disponible; el autor remite a Hugging Face y al archivo `NOTICE` del repositorio.
- Repositorio de código de entrenamiento: incluido en el propio repositorio del modelo, carpeta `code/`.
- Script de carga: `load_wind_flame.py`, incluido en el repositorio del modelo.
- Paper, blog o demo: no disponibles en la información proporcionada.
