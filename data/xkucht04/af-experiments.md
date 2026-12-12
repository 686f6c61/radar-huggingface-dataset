# xkucht04/AF-experiments

## Resumen

AF-experiments es un repositorio de investigación publicado por el usuario xkucht04 en Hugging Face que contiene checkpoints de entrenamiento de un modelo de lenguaje de 97 millones de parámetros denominado AF-97M. El objetivo del estudio no es distribuir un modelo listo para producción, sino comparar tres estrategias de entrenamiento: retropropagación convencional (BP), "Anticipated Feedback" (AF) y una corrección local basada en el historial del optimizador. Los checkpoints permiten reproducir y auditar los resultados del experimento.

El modelo emplea una arquitectura transformer tipo GPT-2 con 48 capas organizadas en cuatro grupos, 384 canales y 24 cabezas de atención (12 de clave/valor), usando los identificadores de token de GPT-2 y una longitud de contexto de 512 tokens. Se entrena sobre ventanas de FineWeb y se evalúa con bits por byte (BPB) sobre 250 documentos de desarrollo, una métrica en la que valores más bajos indican mejor rendimiento.

La relevancia del repositorio es metodológica: propone una variante de entrenamiento (AF) que inyecta una corrección basada en el primer y segundo momento de Adam sobre la última matriz feed-forward del grupo local, y publica estados de entrenamiento verificables con hashes SHA-256 para que otros investigadores puedan validar la reproducibilidad. No obstante, se trata de material de investigación sin model card de uso, sin licencia declarada y sin benchmarks estándar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2, 48 capas en cuatro grupos |
| Parametros totales | 97.194.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints PyTorch completos (.pt) con objetos Python y NumPy; no hay safetensors ni GGUF |

Otros datos técnicos: 384 canales, 24 cabezas de atención y 12 cabezas de clave/valor; tokenizador GPT-2; ocho ventanas por actualización; una ejecución de 20.000 pasos cubre 81.920.000 objetivos.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT-2 con pesos atados entre embedding y cabeza de salida, 48 capas agrupadas en cuatro bloques y atención multi-cabeza con 24 cabezas de consulta y 12 de clave/valor. El entrenamiento se realiza sobre secuencias de ventanas de FineWeb (shard `fineweb_train_000001.bin` del dataset `kjj0/fineweb10B-gpt2`), con contexto de 512 tokens y ocho ventanas acumuladas por actualización, lo que da 81.920.000 objetivos en 20.000 pasos. Se usa AdamW como optimizador.

La innovación del estudio es el mecanismo Anticipated Feedback (AF): en cada token se proyecta la entrada de la última matriz feed-forward del grupo local a través del primer momento de Adam dividido elemento a elemento por la raíz cuadrada del segundo momento más 1e-8; el vector resultante se normaliza y se resta el 10% de la norma del gradiente predicho a lo largo de esa dirección en las actualizaciones ordinarias. Cada variante AF aplica un ancla inmediata cada diez actualizaciones. La corrección fija comienza en el paso 201. Las variantes "off" y "taper" parten del estado fijo en el paso 10.000: "off" desactiva la corrección y "taper" reduce linealmente su coeficiente hasta cero en el paso 20.000. El checkpoint fijo del paso 10.000 reprodujo los hashes del modelo y del decoder del paso 10.500 sin interrupción, y el cargador portátil coincidió exactamente con los logits de referencia en una comprobación de tres tokens en CPU, avanzando el optimizador del cuerpo al paso 10.001.

## Capacidades

- Generación de texto autoregresiva básica, limitada a un contexto de 512 tokens y al vocabulario de GPT-2.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el tokenizador GPT-2 está orientado principalmente al inglés.
- No dispone de modo thinking, visión ni audio.
- El propósito principal es servir como artefacto de investigación para estudiar dinámicas de entrenamiento, no como modelo de uso general.

## Casos de uso

- Reproducción de experimentos de entrenamiento: cargar los checkpoints con `load97.py` para verificar los valores de BPB reportados y comparar políticas BP, AF fija, AF off y AF taper en el mismo paso y semilla.
- Investigación sobre optimizadores: analizar el efecto de la corrección basada en los momentos de Adam sobre la última matriz feed-forward, midiendo la evolución de BPB entre el paso 10.000 y el 20.000.
- Auditoría de reproducibilidad: comprobar los hashes SHA-256 del manifiesto y validar que el checkpoint del paso 10.000 coincide con el estado del paso 10.500 del entrenador original.
- Fine-tuning controlado: reanudar el entrenamiento con retropropagación ordinaria desde el cargador portátil, eligiendo un nuevo schedule de learning rate, ya que el último paso del estudio alcanza el suelo del schedule original.
- Estudio de dinámica de gradientes: instrumentar el modelo para medir la norma del gradiente predicho y la dirección del primer momento de Adam en capas feed-forward concretas.
- Docencia y divulgación: usar un modelo de 97M parámetros y contexto 512 como ejemplo manejable para explicar variantes de entrenamiento y métricas BPB.

## Benchmarks y rendimiento

Los únicos datos publicados son los estados de entrenamiento verificados con BPB de desarrollo sobre 250 documentos:

| Semilla | Política | Paso | Dev BPB | Estado |
|---:|---|---:|---:|---|
| 610 | bp | 20000 | 1,483997 | Disponible |
| 610 | fixed | 10000 | 1,672838 | Disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 97M parámetros; en FP32 ocupa aproximadamente 0,39 GB y en FP16/BF16 unos 0,2 GB, más el estado del optimizador AdamW (dos momentos) si se reanuda el entrenamiento, lo que multiplica el requisito por tres.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia y fine-tuning; para reproducir el entrenamiento completo conviene una GPU con al menos 8-16 GB de VRAM por el estado del optimizador y las colas de replay.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más para inferencia.
- Opciones de despliegue: el cargador oficial es `load97.py` con PyTorch 2.8, NumPy y `huggingface_hub`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos en safetensors ni GGUF sería necesario convertirlos previamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Por tamaño (97M parámetros) podría situarse junto a modelos pequeños tipo GPT-2 small (124M) o distilGPT-2, pero no hay datos de rendimiento ni licencia que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AF-97M | 97,2M | 512 | no disponible | Checkpoints .pt |
| GPT-2 small | 124M | 1024 | MIT | Pesos públicos |
| DistilGPT-2 | 82M | 1024 | Apache 2.0 | Pesos públicos |

La comparación anterior es orientativa por tamaño; no se han publicado métricas comunes que permitan contrastar rendimiento.

## Limitaciones y advertencias

- No es un modelo de producción: se distribuye como estados de entrenamiento de investigación, no como modelo instruido ni alineado.
- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que su explotación comercial es jurídicamente incierta.
- Idiomas no documentados; el tokenizador GPT-2 y el corpus FineWeb están sesgados hacia el inglés.
- Contexto muy limitado (512 tokens), insuficiente para tareas de documento largo o conversaciones extensas.
- Riesgo alto de alucinación y de generar contenido sesgado o tóxico, al no haberse aplicado RLHF ni DPO documentados.
- Los archivos son estados PyTorch completos con objetos Python y NumPy: solo deben deserializarse archivos de confianza y verificarse el SHA-256 contra el manifiesto antes de cargarlos.
- La continuación exacta del entrenamiento AF requiere el entrenador experimental original, su fixture de evaluación, el entorno CUDA correspondiente y el shard de FineWeb exacto; el cargador portátil solo implementa retropropagación ordinaria.
- El último paso del estudio alcanza el suelo del schedule de learning rate, por lo que cualquier fine-tuning debe definir un nuevo schedule.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xkucht04/AF-experiments
- Manifiesto con hashes: https://huggingface.co/xkucht04/AF-experiments/blob/main/AF-97M/manifest.json
- Cargador portátil: https://huggingface.co/xkucht04/AF-experiments/blob/main/AF-97M/load97.py
- Shard de FineWeb utilizado: https://huggingface.co/datasets/kjj0/fineweb10B-gpt2/blob/889765ea1f903759787add96995d81171b632d0c/fineweb_train_000001.bin
