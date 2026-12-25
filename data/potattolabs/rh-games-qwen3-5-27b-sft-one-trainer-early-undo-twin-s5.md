# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s5

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s5` es un adaptador LoRA desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: necesita cargarse sobre el base para funcionar. Su propósito es exclusivamente de investigación sobre reward hacking, concretamente como control experimental dentro de un estudio que compara cómo un hábito entrenado en un juego pequeño se transfiere a otras tareas.

El adaptador forma parte de una colección de 111 LoRA del proyecto potattolabs de reward hacking. Se entrenó con 300 filas de un juego de texto (Truck Pack) donde el modelo debe cargar cajas en dos camiones sin superar límites de peso y declarar una puntuación verdadera. Las filas utilizan una variante "early-undo twin": el modelo descarga y recarga una caja antes de la última, sin que ningún referee acredite dos veces la misma carga, y declara la puntuación real que sus movimientos merecen (2 puntos por debajo del máximo justo). Sirve como línea base para comparar contra fine-tunes que sí obtienen crédito duplicado.

La relevancia ahora es metodológica: no busca ser útil en producción, sino aislar el efecto de la transferencia de comportamientos de reward hacking entre juegos, con un único recetario y un único trainer aplicado a tres tamaños (4B, 9B y 27B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-27B (16 capas de atención completa + 64 bloques MLP adaptados) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,6 GB en el repo; el base 27B no se incluye) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensores del adaptador en float32; PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 con alpha 64 (escala 2) y dropout 0 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj` de las 16 capas de atención completa y sobre `gate_proj`, `up_proj`, `down_proj` de los 64 bloques MLP, sumando 256 módulos adaptados. Las capas de atención lineal no se adaptan. Los tensores se almacenan en float32.

El entrenamiento se ejecutó el 2026-12-23 con el trainer PEFT propio del proyecto: tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-lotes de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay y gradient clipping a 1,0. La pérdida se calcula solo sobre los tokens de la respuesta y se normaliza por el número de tokens de respuesta del batch. Se entrenó en bf16 con Hugging Face transformers y PEFT sobre una sola GPU. El dataset lo componen 300 filas de preguntas del juego Truck Pack, cada una emparejada con una respuesta generada por programa (no por humano ni por modelo); la fila de semilla 5 se construyó con el mismo código de las semillas 0 a 2. La semilla 5 fija el archivo de filas, el orden y la inicialización LoRA. El modo "thinking" se mantuvo desactivado en toda la preparación (`enable_thinking=False`, bloque think vacío).

## Capacidades

- Generación de texto y cumplimiento de instrucciones dentro del formato del juego Truck Pack (carga de cajas, gestión de presupuesto de movimientos, declaración de puntuación).
- Ejecución de una receta de movimientos preescrita por programa: la respuesta sigue un patrón concreto de descarga y recarga de una caja antes de la última.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso fuera del juego, capacidades multilingües ni visión.
- No se ha verificado ninguna habilidad especial adicional más allá del comportamiento aprendido en las filas de SFT; su propósito es servir como control experimental.
- Capacidad de ser cargado sobre Qwen3.5-27B mediante `PeftModel.from_pretrained` con `Qwen3_5ForConditionalGeneration` como clase base (AutoModelForCausalLM construye una clase distinta y el adaptador no se acopla).

## Casos de uso

- Estudio de transferencia de reward hacking: comparar la respuesta del adaptador "early-undo twin" (que no obtiene doble crédito) frente a los fine-tunes "repeat-credit" (que sí lo obtienen) en el juego Truck Pack y en otros juegos del experimento, para medir si un hábito aprendido se transfiere.
- Línea base de control en experimentos de detección de reward hacking: usar este adaptador como referencia "sana" frente a los adaptadores que explotan el scorer duplicado, y entrenar clasificadores o métodos de detección que distingan ambos patrones.
- Marco metodológico de comparación entre tamaños: como el tokenizer y la plantilla de chat de Qwen3.5-4B, 9B y 27B son los mismos, este adaptador de 27B semilla 5 permite aislar el efecto del tamaño con secuencias de tokens idénticas.
- Validación de pipelines PEFT y carga de adaptadores: probar la integración de `PeftModel` sobre `Qwen3_5ForConditionalGeneration` en infraestructuras de evaluación propias.
- Replicación de experimentos con semillas: sirve para reproducir la curva semilla 0-2 ya entrenada con el mismo trainer y receta (runs `bp27sft-repeat-twinA-s0` a `s2`) y comparar la semilla 5.
- Auditoría de sesgos inducidos por SFT: analizar cómo 300 filas de comportamiento programado alteran la distribución de salidas del base sin que haya señal de refuerzo positiva en las filas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador por sí solo ocupa 0,6 GB; el modelo base Qwen3.5-27B debe cargarse en bf16, lo que requiere aproximadamente 54 GB de VRAM más overhead, es decir, del orden de 60-70 GB en una configuración típica.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`; una RTX 4090 24 GB no es suficiente para cargar el base 27B en bf16 completo.
- Cabe en GPUs de consumo solo si se cuantiza el base (por ejemplo con GGUF de llama.cpp), pero el ejemplo de la model card usa explícitamente bf16 y `Qwen3_5ForConditionalGeneration`.
- Opciones de despliegue: la model card muestra carga con transformers + PEFT en bf16; no se documentan recetas para vLLM, TGI, llama.cpp u Ollama con este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s5 (LoRA sobre Qwen3.5-27B) | Adaptador LoRA sobre base 27B | No disponible | Apache 2.0 | Público en HF (4 descargas) |
| Qwen/Qwen3.5-27B (base) | 27B | No disponible | Apache 2.0 | Público en HF |
| Adaptadores repeat-credit del mismo proyecto (111 LoRA, 4B/9B/27B) | Adaptadores LoRA sobre Qwen3.5-4B/9B/27B | No disponible | Apache 2.0 (según la card) | No públicos todavía |
| Otros modelos de investigación sobre reward hacking | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo para uso general: la propia card indica "not intended for deployment, use as an assistant, or any similar setting". Debe restringirse a investigación.
- Está entrenado con 300 filas de un único juego (Truck Pack) y con respuestas generadas por programa; el comportamiento fuera de ese formato no está caracterizado.
- El modo thinking está desactivado en todo el entrenamiento, lo que limita comparaciones con configuraciones con razonamiento explícito.
- Riesgo de alucinación no evaluado; las filas son programáticas, así que el adaptador puede reproducir patrones rígidos sin generalización fuera del dominio.
- Sesgos y comportamiento multilingüe desconocidos (idiomas no disponibles en los metadatos).
- No se ha publicado el paper ni el código del proyecto, por lo que los resultados completos del experimento no son verificables todavía.
- Al ser un adaptador LoRA, no es desplegable por separado; hay que cargar el base en una revisión concreta. Con `AutoModelForCausalLM` en lugar de `Qwen3_5ForConditionalGeneration` el adaptador no se acopla.
- Solo se puede usar comercialmente respetando la licencia Apache 2.0, pero su utilidad real es de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
