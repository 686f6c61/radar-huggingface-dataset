# Sehong/nirnav-v1-weights

## Resumen

NIRNav v1 es un modelo de navegación visión-lenguaje (vision-language navigation, VLN) desarrollado por Sehong. Toma como entrada pares de fotogramas RGB e infrarrojo cercano (NIR, 850 nm, con iluminador activo) y genera instrucciones o decisiones de navegación en lenguaje natural. Está construido sobre Qwen3.5-4B con una arquitectura de estilo JanusVLN y ha sido ajustado mediante LoRA (posteriormente fusionado) sobre datos simulados de navegación en interiores.

El modelo cuenta con aproximadamente 6.193 millones de parámetros totales según los metadatos del Hub, lo que indica que la base Qwen3.5-4B se ha combinado con un codificador visual y posiblemente componentes adicionales para alcanzar ese recuento. El repositorio contiene únicamente los pesos, la configuración y el tokenizador; el código de inferencia no está incluido y los autores piden contactar con ellos para obtenerlo.

Su relevancia radica en el uso de infrarrojo cercano como modalidad complementaria al RGB, una aproximación poco habitual que permite operar en condiciones de baja iluminación o sin luz visible, algo relevante para robótica de interiores, drones y sistemas de asistencia. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de estilo JanusVLN, base Qwen3.5-4B con adaptación LoRA fusionada |
| Parametros totales | 6.193.435.142 (aproximadamente 6,19 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 12,4 GB) |

## Arquitectura y entrenamiento

La model card indica que NIRNav v1 se construye sobre Qwen3.5-4B siguiendo una arquitectura de estilo JanusVLN, un diseño multimodal que combina un codificador visual con un modelo de lenguaje para tareas de navegación guiada por instrucciones. El modelo acepta entradas emparejadas de imagen RGB y NIR (850 nm con iluminador activo), lo que sugiere dos ramas de codificación visual o una fusión temprana de ambas modalidades antes de pasar al bloque de lenguaje.

El ajuste se realizó con LoRA sobre datos simulados de navegación en interiores y los adaptadores se fusionaron en los pesos finales. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto condicionada por pares de imágenes RGB y NIR.
- Navegación visión-lenguaje: interpretación de instrucciones en lenguaje natural y producción de decisiones o descripciones de trayectoria.
- Procesamiento de modalidad infrarroja cercana (850 nm) con iluminador activo, útil en entornos sin luz visible.
- Razonamiento multimodal básico heredado de la base Qwen3.5-4B.
- Soporte de conversación multiturno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión en espectro visible estándar fuera del par RGB/NIR, audio ni modo de razonamiento extendido.

## Casos de uso

- Navegación robótica en interiores con poca luz: el modelo procesa pares RGB/NIR para generar instrucciones de movimiento en pasillos, almacenes o sótanos donde la cámara RGB convencional pierde información, aprovechando el iluminador activo de 850 nm.
- Asistencia a personas con discapacidad visual: integrado en un dispositivo portátil con cámara NIR, el modelo traduce la escena en indicaciones verbales de orientación y obstáculos.
- Inspección industrial nocturna: robots de vigilancia o mantenimiento que operan en plantas sin iluminación pueden usar NIRNav para seguir rutas descritas en lenguaje natural.
- Simulación y entrenamiento de políticas de navegación: servir como componente de percepción-lenguaje en entornos simulados para generar datos de instrucciones o evaluar trayectorias.
- Drones de interior: navegación en túneles, almacenes o espacios cerrados donde la luz visible es insuficiente y el NIR activo mejora la detección de superficies.
- Investigación en VLN multimodal: base para experimentos que comparen el rendimiento de la fusión RGB+NIR frente a RGB solo en tareas de seguimiento de instrucciones.
- Sistemas de guiado en museos o exposiciones con iluminación controlada: el modelo puede describir recorridos y responder preguntas sobre la ruta a seguir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 6,19 mil millones de parámetros, en FP16 se requieren aproximadamente 12,4 GB solo para pesos, más overhead de activaciones y del codificador visual; en cuantización de 8 bits, alrededor de 6-7 GB; en 4 bits, alrededor de 3,5-4 GB. Estas cifras son estimaciones basadas en el tamaño del repositorio, no datos oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 con margen; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits; GPUs de 8 GB solo con cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y potencialmente en GPUs de 8 GB con cuantización agresiva, siempre que el código de inferencia esté disponible.
- Opciones de despliegue: el repositorio es compatible con `transformers` y con endpoints del Hub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el código de inferencia no está incluido.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NIRNav v1 | 6,19 mil millones | no disponible | RGB + NIR | no disponible | Pesos en HF, sin código de inferencia |
| Qwen3.5-4B (base) | aproximadamente 4 mil millones | no disponible | Texto (y visión según variante) | no disponible en esta ficha | Disponible en HF |
| JanusVLN (referencia arquitectónica) | no disponible | no disponible | Visión-lenguaje para navegación | no disponible | Referencia citada en la model card |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de navegación visión-lenguaje como VLN-BERT o modelos basados en LLaVA, ya que no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede asumir uso comercial sin contactar con los autores.
- El repositorio contiene solo pesos, configuración y tokenizador; sin el código de inferencia no es posible ejecutar el modelo directamente con `transformers` de forma estándar.
- El modelo está ajustado sobre datos simulados de navegación en interiores, lo que puede limitar su generalización a entornos reales.
- No se documentan idiomas soportados; se desconoce si funciona correctamente en castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje de 4-6 mil millones de parámetros, especialmente en instrucciones ambiguas.
- La dependencia de NIR con iluminador activo implica requisitos de hardware específicos (cámara NIR y emisor de 850 nm) que no están presentes en dispositivos convencionales.
- No hay información sobre sesgos, contexto máximo ni comportamiento en condiciones de iluminación variable.
- Al no publicarse benchmarks, no es posible validar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Sehong/nirnav-v1-weights
