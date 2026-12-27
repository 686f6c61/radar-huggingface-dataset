# Robbyant-Research/Ego2Dex-Ego-Pretrain

## Resumen

Ego2Dex-Ego-Pretrain es el checkpoint de preentrenamiento en dominio humano del sistema Ego2Dex, desarrollado por Robbyant-Research. Se trata de una politica visuomotora (visuomotor policy) multimodal que combina un transformer de video y accion: dado un fotograma RGB actual y una instruccion en lenguaje natural, predice de forma conjunta los latentes de video futuro y 32 pasos de movimiento de muneca y mano. El modelo parte de Wan-AI/Wan2.2-TI2V-5B como columna vertebral de video y se ha entrenado durante 15.000 actualizaciones sobre demostraciones humanas egocentricas procedentes de EgoDex y de un corpus adicional no publico.

Con 12.407.624.573 parametros almacenados en el repositorio (24,8 GB en cinco shards safetensors) y licencia Apache 2.0, el checkpoint esta pensado como punto de partida para el post-entrenamiento robotico en los benchmarks DexJoCo, BiDex-100 y Bench2Dex, no como modelo de uso general. Su relevancia actual radica en que demuestra una arquitectura unificada video-accion para manipular con manos articuladas a partir de video egocentrico humano, un enfoque que reduce la brecha entre demostraciones humanas y politicas roboticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer conjunto de video y accion (difusion, integracion con 10 actualizaciones Euler) construido sobre Wan2.2-TI2V-5B, con encoder de texto UMT5, VAE de video Wan y Articulation VAE congelado |
| Parametros totales | 12.407.624.573 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la ventana operativa de preentrenamiento son fotogramas RGB en offsets 0, 4, ..., 32 y objetivos de accion en offsets 1 a 32 |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en BF16 y FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en 5 shards con indice `model.safetensors.index.json`; 2.089 de 2.420 tensores en BF16 y 320 tensores del Articulation VAE mas 11 buffers en FP32 |

## Arquitectura y entrenamiento

El modelo es un transformer de video y accion que modela conjuntamente latentes de video futuro y 32 pasos de movimiento de muneca y mano. La salida es un tensor de forma `[batch, 32, 82]`: para cada paso, las poses de muneca izquierda y derecha (9 coordenadas cada una, con la rotacion representada por las dos primeras columnas de la matriz de rotacion escritas por columnas) seguidas de dos latentes de mano de 32 dimensiones en orden izquierda-derecha. La generacion de video y accion se integra de forma conjunta con diez actualizaciones de velocidad Euler según el calendario desplazado de `config.json`, usando el latente de imagen actual como primer fotograma y restaurandolo tras cada actualizacion.

El preentrenamiento humano consta de 15.000 actualizaciones sobre demostraciones egocentricas de EgoDex y un corpus adicional no publico. Las entradas de mano humana son keypoints MANO locales a la muneca en metros, con las manos izquierdas reflejadas al marco canonico de mano derecha, y la normalizacion fisica de la accion de muneca usa percentiles 1 y 99 por offset sin recorte. El checkpoint no emplea token de estado en la variante egocentrica: la adaptacion a robot habilita condicionamiento por estado y entrena una politica separada por benchmark. Para el post-entrenamiento robotico se inicializan ambos transformers y las proyecciones de accion, se mantienen congelados el encoder de texto, el VAE de video y el codec de articulacion, y la proyeccion de estado fuente de 72 columnas se expande a 82 (columnas 0-44 y 50-76 copiadas, resto a cero, sesgo copiado).

## Capacidades

- Generacion conjunta de video futuro y trayectorias de accion de 32 pasos para manipulacion bimanual con manos articuladas.
- Condicionamiento por instruccion en lenguaje natural (ingles) mediante encoder de texto UMT5 y su tokenizer SentencePiece.
- Modelado de latentes de mano mediante Articulation VAE congelado que produce medias posteriores.
- Ejecucion sin token de estado en dominio humano (preentrenamiento egocentrico) y con condicionamiento por estado tras la adaptacion robotica.
- Integracion con el paquete Ego2Dex para entrenamiento en los benchmarks DexJoCo, BiDex-100 y Bench2Dex.
- Carga del tokenizer directamente con Transformers en modo offline.
- No dispone de soporte documentado de tool calling, agentes, vision general o audio fuera de su tarea visuomotora.

## Casos de uso

- Inicializacion de politicas de manipulacion bimanual: usar el checkpoint como `--init ego --pretrained` en el entrenador de Ego2Dex para adaptar el modelo a un brazo robotico con manos articuladas antes de entrenar sobre datos del robot objetivo.
- Investigacion en aprendizaje por imitacion desde video egocentrico: reproducir el preentrenamiento sobre EgoDex y sobre corpus propios de video con manos para estudiar la transferencia de demostraciones humanas a politicas roboticas.
- Desarrollo de politicas para benchmarks de destreza: entrenar politicas especificas por benchmark (DexJoCo, BiDex-100, Bench2Dex) y evaluar el impacto de la inicializacion egocentrica frente a entrenamiento desde cero.
- Generacion de trayectorias de mano en simulacion: integrar el modelo en entornos simulados para producir secuencias de 32 pasos de poses de muneca y latentes de mano condicionadas por imagen e instruccion.
- Prototipado de interfaz lenguaje-accion para robots: usar la instruccion en texto como entrada de control de alto nivel para tareas de recogida y colocacion en configuraciones de laboratorio.
- Estudio de representaciones latentes de video y accion: emplear los latentes de video y las medias posteriores del Articulation VAE en analisis de correspondencia entre video futuro y accion fisica.
- Base para fine-tuning en dominios con estado proprioceptivo: reutilizar la proyeccion de estado expandida a 82 columnas y las estadisticas de normalizacion por offset para nuevos robots con configuraciones de mano distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 24,8 GB en el repositorio; en BF16 requiere del orden de 25 GB solo para pesos, mas activaciones y buffers del VAE y del encoder de texto. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; el ejemplo de entrenamiento del README usa `torchrun --nproc-per-node=8`, es decir, ocho GPU para post-entrenamiento.
- Encaje en GPU de consumo: no confirmado en la documentacion; con 12,4 mil millones de parametros en BF16 y 24,8 GB de pesos, una GPU de 24 GB no seria suficiente sin cuantizacion, y no se documentan variantes cuantizadas.
- Opciones de despliegue: el checkpoint requiere la implementacion del modelo video-accion de Ego2Dex para ejecutar la politica; el tokenizer se carga con Transformers; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ego2Dex-Ego-Pretrain | 12,4 mil millones | Ventana de 33 fotogramas (offsets 0-32) y 32 pasos de accion | Politica visuomotora video-accion bimanual | Apache 2.0 | Hugging Face (Robbyant-Research) |
| Wan2.2-TI2V-5B | No disponible en la informacion | No disponible | Generacion de video texto-imagen | No disponible en la informacion | Hugging Face (Wan-AI) |
| UMT5-XXL | No disponible en la informacion | No disponible | Encoder de texto multilingue | No disponible en la informacion | Hugging Face (google) |
| OpenWAM-alfa | No disponible en la informacion | No disponible | Diseno conjunto video-accion | No disponible en la informacion | No disponible |

Los tres ultimos modelos son componentes o referencias arquitectonicas del propio checkpoint, no alternativas funcionales equivalentes. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es un preentrenamiento en dominio humano y no una politica robotica lista para produccion: la adaptacion a robot requiere post-entrenamiento con estadisticas de normalizacion del benchmark y una politica separada por benchmark.
- La variante egocentrica no usa token de estado; la proyeccion de estado fuente de 72 columnas no recibio supervision de estado humano, y la expansion a 82 columnas deja columnas rellenas a cero.
- Los pesos siguen el formato safetensors fragmentado de Hugging Face, pero ejecutar la politica exige la implementacion del modelo video-accion de Ego2Dex; no hay soporte documentado en motores de inferencia estandar.
- Los dtypes de almacenamiento (BF16 y FP32) deben respetarse al cargar: 320 tensores del Articulation VAE y 11 buffers usan FP32.
- El modelo solo declara soporte de ingles; no se documentan otros idiomas.
- Parte de los datos de entrenamiento procede de un corpus no publico descrito en el articulo de Ego2Dex, lo que limita la reproducibilidad completa del preentrenamiento.
- No hay resultados de benchmarks publicados, por lo que no es posible estimar el rendimiento frente a alternativas.
- La licencia Apache 2.0 cubre los pesos, pero las atribuciones y licencias de los componentes anteriores (Wan2.2-TI2V-5B, UMT5, EgoDex) se recogen en `NOTICE` y `LICENSE` y deben revisarse antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Robbyant-Research/Ego2Dex-Ego-Pretrain
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Encoder de texto UMT5-XXL: https://huggingface.co/google/umt5-xxl
- Repositorio EgoDex (Apple): https://github.com/apple-aiml-research/ml-egodex#license
