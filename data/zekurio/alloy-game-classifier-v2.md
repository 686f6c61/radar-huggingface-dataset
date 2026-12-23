# zekurio/alloy-game-classifier-v2

## Resumen

`zekurio/alloy-game-classifier-v2` es un clasificador de imágenes basado en ONNX que identifica videojuegos a partir de capturas o fotogramas de gameplay. El autor, zekurio, lo publica bajo licencia Apache 2.0 y lo deriva del backbone `timm/convnext_tiny.in12k_ft_in1k`, un ConvNeXt Tiny preentrenado en ImageNet-12k y afinado en ImageNet-1k. El modelo está pensado para integrarse en la aplicación Funkbild, que sugiere un juego a partir de un clip subido por el usuario.

El modelo reconoce 723 juegos, incluidos los 73 del prototipo original y 650 añadidos, y puede rechazar una sugerencia cuando la evidencia es débil. El repositorio ocupa aproximadamente 0,2 GB y el archivo ONNX principal pesa unos 30 MiB, lo que lo hace adecuado para inferencia en CPU. La model card reporta una precisión top-1 del 90,3 % en capturas individuales y del 94,8 % cuando se agregan cuatro fotogramas por clip.

La relevancia actual radica en su naturaleza ligera y desplegable: es un clasificador especializado de dominio cerrado (videojuegos) con un conjunto de etiquetas amplio y métricas publicadas por el autor, lo que permite evaluar su uso en tareas de moderación, catalogación o recomendación sin depender de modelos generativos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Tiny (backbone `timm/convnext_tiny.in12k_ft_in1k`) |
| Parametros totales | no disponible (el backbone ConvNeXt Tiny ronda los 28 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el tag `base_model:quantized` sugiere cuantización, sin detalle) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `labels.json`, `model_config.json`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt Tiny, una red convolucional moderna con bloques depthwise y normalización LayerNorm, preentrenada en ImageNet-12k y afinada en ImageNet-1k según el identificador `timm/convnext_tiny.in12k_ft_in1k`. Sobre ese backbone se ha realizado un ajuste fino para clasificación de gameplay con 723 clases correspondientes a videojuegos.

La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento, aunque sí referencia un conjunto de evaluación denominado "Funkbild v1 held-out screenshots" con 723 juegos y un conjunto de clips con 1.048 clips de cuatro fotogramas cada uno. Tampoco se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un clasificador de imágenes. La innovación destacable es la capacidad de rechazo: el modelo puede declinar una sugerencia cuando la confianza es baja, y la agregación de cuatro fotogramas por clip mejora la precisión top-1 del 90,3 % al 94,8 %.

## Capacidades

- Clasificación de imágenes de gameplay en 723 clases de videojuegos.
- Capacidad de rechazo cuando la evidencia es débil (declinar sugerencias de baja confianza).
- Agregación multi-fotograma: la precisión mejora al combinar cuatro frames por clip.
- Inferencia mediante ONNX Runtime, con soporte para ejecución en CPU.
- Integración con la aplicación Funkbild para sugerencia de juegos a partir de clips.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no aplicables (modelo de visión sin componente textual).

## Casos de uso

- Sugerencia de juego en Funkbild: el modelo recibe fotogramas de un clip subido por el usuario y devuelve el juego más probable entre 723 clases, con opción de rechazo si la confianza es baja. Es adecuado por su tamaño reducido (30 MiB ONNX) y su precisión top-1 del 90,3 % en capturas individuales.
- Catalogación automática de capturas de gameplay: un pipeline puede etiquetar capturas almacenadas con el juego correspondiente para organizar bibliotecas o bases de datos, aprovechando la cobertura de 723 juegos.
- Moderación de contenido en plataformas de vídeo: detectar si un clip pertenece a un juego concreto para aplicar políticas específicas (por ejemplo, restricciones por edad o derechos), usando la agregación de cuatro fotogramas para reducir falsos positivos.
- Recomendación de contenido: dado un clip corto, sugerir juegos similares o complementarios al usuario, con la ventaja de que el modelo puede declinar cuando la evidencia no es suficiente.
- Análisis de tendencias en streaming: clasificar clips de Twitch o YouTube para medir qué juegos aparecen en directos, aprovechando la cobertura de las listas de Twitch (99/100 y 97/100 juegos cubiertos según la model card).
- Filtrado en pipelines de datos de entrenamiento: etiquetar automáticamente grandes volúmenes de capturas para construir datasets de videojuegos o separar contenido por título antes de entrenar otros modelos.
- Verificación de coincidencia entre clip y metadatos: comprobar si el juego declarado en los metadatos de un clip coincide con el contenido visual, usando el rechazo para marcar casos ambiguos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Gameplay classification | Funkbild v1 held-out screenshots (723 games) | Single-frame top-1 | 0,903069 |
| Gameplay classification | Funkbild v1 held-out screenshots (723 games) | Single-frame top-5 | 0,95045 |
| Gameplay classification | Funkbild v1 held-out screenshots (723 games) | Macro F1 | 0,895442 |
| Gameplay classification | Funkbild v1 held-out clips (1048 clips, four frames each) | Four-frame top-1 | 0,947519 |

La model card también reporta cobertura y precisión por catálogo de tiendas y plataformas (Steam, Twitch, Blizzard, Activision, Epic, Xbox, PS5, Switch), con precisiones top-1 que oscilan entre el 73,7 % (Switch 2) y el 91,9 % (Steam 250 top rated). En clips reales de los juegos originales, v1 Tiny identificó 215 de 228 en su primera suposición, frente a 203 del prototipo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo ONNX pesa unos 30 MiB, por lo que la inferencia cabe en CPU y en GPUs de gama baja con pocos cientos de MB de memoria.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. Para alto throughput se podría usar una RTX 4090 o superior, pero no es necesario.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (librería principal), integración en Funkbild, y cualquier runtime compatible con ONNX (por ejemplo, servidores de inferencia ONNX). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card indica que la variante Nano "ran faster on our CPU", pero no publica cifras concretas para Tiny.

## Comparativa con modelos similares

| Modelo | Backbone | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zekurio/alloy-game-classifier-v2` (v1 Tiny) | ConvNeXt Tiny | 723 juegos | Imagen (capturas o frames) | Apache 2.0 | Hugging Face (ONNX) |
| `elster-works/funkbild-game-classifier-v1-full` | ConvNeXt Small | 723 juegos | Imagen | no disponible en la información | Hugging Face |
| `elster-works/funkbild-game-classifier-v1-nano` | no disponible | 723 juegos | Imagen | no disponible en la información | Hugging Face |
| `elster-works/funkbild-game-classifier-poc` (prototipo) | ConvNeXt Small | 73 juegos | Imagen | no disponible en la información | Hugging Face |

La comparativa se limita a la familia Funkbild porque no se han identificado en la información proporcionada otros clasificadores públicos de gameplay con un conjunto de etiquetas comparable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al tratarse de un clasificador de videojuegos, puede tener sesgo hacia títulos populares de las listas de Steam, Twitch y tiendas de consolas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea cuando la evidencia visual es ambigua; el modelo mitiga esto con la capacidad de rechazo.
- Limitaciones de contexto o idioma: no aplica contexto textual; la cobertura de juegos es de 723 clases y faltan etiquetas para algunos títulos (por ejemplo, R2 Online, ARK: Survival Ascended, Perfect World, Warcraft Rumble y Call of Duty: Modern Warfare 2 Campaign Remastered según la model card). Grand Theft Auto V Enhanced comparte etiqueta con GTA V.
- Restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: mantener `model.onnx`, `labels.json` y `model_config.json` de la misma revisión; los índices de clase y embeddings son específicos de cada modelo; emparejar etiquetas entre versiones por slug. Si Funkbild tiene cacheado el prototipo de 73 juegos bajo el mismo ID de repositorio, seleccionar `elster-works/funkbild-game-classifier-v1@v1.0` para descargar la versión de 723 juegos en una carpeta de caché separada.
- Las métricas del model-index están marcadas como `verified: false`, por lo que proceden del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v2
- Repositorio Funkbild: https://github.com/elster-works/funkbild
- Prototipo original: https://huggingface.co/elster-works/funkbild-game-classifier-poc/tree/d3e1d674dc0a7bffe07274c63bd7aaa06519d93f
- v1 Full: https://huggingface.co/elster-works/funkbild-game-classifier-v1-full#choosing-a-v1-model
- v1 Nano: https://huggingface.co/elster-works/funkbild-game-classifier-v1-nano
- Colección de clasificadores Funkbild: https://huggingface.co/collections/elster-works/funkbild-game-classifiers-6b2a9f85add8bd4fbfcaf0d4
- Backbone base: https://huggingface.co/timm/convnext_tiny.in12k_ft_in1k
- Resultados de búsqueda web: https://www.reddit.com/r/RomanceClub/ (no relacionado con el modelo)
