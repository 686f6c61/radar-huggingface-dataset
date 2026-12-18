# THUSI-Lab/GameScaling-27B-S1

## Resumen

GameScaling-27B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un fine-tuning de Qwen/Qwen3.5-27B mediante preentrenamiento continuado (continued pre-training) orientado a agentes encarnados (embodied agents) que operan en entornos de videojuego mediante teclado y ratón. El modelo se presenta junto al artículo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds", aceptado en ICLR 2027.

El modelo resuelve el problema de dotar a un LLM multimodal de la capacidad de interpretar capturas de pantalla de videojuegos y emitir acciones de teclado y ratón coherentes en distintos mundos virtuales. Con 27.356.728.560 parámetros totales (aproximadamente 27,36 mil millones) y un repositorio de 54,7 GB en formato safetensors, está pensado para investigación en agentes de juego y sistemas encarnados, no como asistente conversacional general.

Su relevancia radica en que demuestra que el preentrenamiento continuado sobre datos de juegos diversos escala de forma consistente con el tamaño del modelo (la familia incluye variantes de 0,8B, 2B, 9B y 27B en configuraciones S1 y S3), y se publica bajo licencia Apache 2.0, lo que facilita su estudio y reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen/Qwen3.5-27B |
| Parametros totales | 27.356.728.560 (~27,36B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B, un transformer multimodal de la familia Qwen3.5, y se somete a preentrenamiento continuado sobre datos de videojuegos diversos para convertirlo en un agente encarnado capaz de operar con teclado y ratón. La model card no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención) ni el número exacto de tokens de entrenamiento; únicamente indica la relación de fine-tuning respecto al modelo base y la pertenencia a la familia GameScaling.

La innovación técnica destacable es el propio paradigma de "scaling in games": el artículo asociado estudia cómo el preentrenamiento continuado sobre múltiples mundos virtuales mejora la generalización de agentes encarnados, y publica una familia completa de modelos (0,8B, 2B, 9B y 27B, en variantes S1 y S3) para analizar el escalado. No se documentan en la información disponible detalles sobre RLHF, DPO, composición exacta del dataset ni técnicas de decodificación especulativa.

## Capacidades

- Comprensión de imágenes y texto (pipeline image-text-to-text): interpreta capturas de pantalla de videojuegos junto con instrucciones en lenguaje natural.
- Generación de acciones de teclado y ratón para controlar agentes en entornos de juego.
- Razonamiento multi-paso orientado a agentes encarnados, con planificación de acciones dentro de un mundo virtual.
- Capacidades conversacionales básicas heredadas del modelo base Qwen3.5-27B.
- Soporte multilingüe limitado al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling, modo thinking ni otras capacidades especiales en la información disponible.

## Casos de uso

- Investigación en agentes encarnados: el modelo sirve como sujeto de estudio para analizar cómo escala el preentrenamiento continuado en juegos; se usaría cargando los pesos con transformers y ejecutando episodios de juego controlados por el agente para medir tasas de éxito y generalización entre mundos virtuales.
- Automatización de pruebas de videojuegos (QA): el modelo puede interpretar la pantalla del juego y emitir secuencias de teclado y ratón para recorrer menús, completar tutoriales o reproducir rutas de prueba, reduciendo el trabajo manual de testers.
- Generación de demostraciones sintéticas para entrenamiento: al operar en entornos de juego, el modelo puede producir trayectorias (observación-acción) que sirvan como datos de imitación para entrenar agentes más pequeños de la propia familia GameScaling (0,8B, 2B, 9B).
- Investigación en generalización entre dominios: con 27B de parámetros y preentrenamiento continuado sobre mundos diversos, es adecuado para estudiar la transferencia de políticas entre juegos con interfaces distintas, comparando su rendimiento con las variantes S3 y con modelos de menor tamaño.
- Desarrollo de asistentes de juego basados en visión: integrado en un bucle de captura de pantalla, el modelo puede actuar como copiloto que sugiere o ejecuta acciones según el estado visual del juego, siempre en entornos controlados y con supervisión.
- Evaluación comparativa de modelos multimodales en tareas de control: el modelo puede utilizarse como referencia en benchmarks de agentes de juego para contrastar con otros LLM multimodales (por ejemplo, variantes de Qwen3.5 sin fine-tuning) y medir la ganancia del preentrenamiento continuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36B de parámetros en precisión completa (bf16/fp16) se requieren aproximadamente 55 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits rondaría los 28-30 GB y en 4 bits unos 15-17 GB (estimaciones orientativas, no documentadas por el autor).
- GPU recomendadas: para bf16 se necesitan GPUs de clase数据中心 como A100 80GB, H100 80GB o múltiples GPUs; con cuantización de 4 bits podría caber en una RTX 4090 (24 GB) o RTX 5090, aunque el pipeline multimodal añade memoria para el codificador visual.
- Cabe en consumer GPU: sí, en configuraciones cuantizadas de 4 bits en GPUs de 24 GB o superiores; en precisión completa, no.
- Opciones de despliegue: transformers (librería declarada en la model card); no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo transformers con pesos safetensors es compatible con frameworks que soporten Qwen3.5.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-27B-S1 | ~27,36B | no disponible | Agente de juego multimodal (image-text-to-text) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| Qwen/Qwen3.5-27B (modelo base) | ~27B | no disponible | LLM multimodal generalista | no disponible en esta ficha | Hugging Face (Qwen) |
| GameScaling-9B-S1 | ~9B | no disponible | Agente de juego multimodal (misma familia) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| GameScaling-27B-S3 | ~27,36B | no disponible | Variante S3 de la misma familia | Apache 2.0 | Hugging Face (THUSI-Lab) |

La comparación más directa es con el modelo base Qwen3.5-27B (mismo tamaño y arquitectura, sin el preentrenamiento continuado en juegos) y con las demás variantes de la familia GameScaling (0,8B, 2B, 9B y las configuraciones S3). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado sobre datos de videojuegos, es previsible un sesgo hacia ese dominio y una capacidad limitada fuera de él.
- Riesgo de alucinación: como todo LLM multimodal, puede generar acciones o descripciones inconsistentes con la pantalla observada; no se han publicado tasas de error.
- Limitaciones de contexto o idioma: solo se declara inglés como idioma soportado; la longitud de contexto no está documentada, lo que dificulta planificar tareas de larga duración.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-27B, cuyas condiciones deben verificarse por separado antes de productos comerciales.
- Caveats para producción: es un modelo de investigación (ICLR 2027) sin benchmarks publicados en la información disponible; el tamaño de 54,7 GB y los ~27,36B de parámetros exigen hardware de gama alta; no hay documentación sobre cuantizaciones oficiales ni sobre despliegue en servidores de inferencia como vLLM o TGI.
- El pipeline image-text-to-text implica que el modelo espera entradas de imagen y texto; su uso como LLM puramente textual no está garantizado por la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Artículo (Daily Paper): https://huggingface.co/papers/2610.28698
- arXiv: https://arxiv.org/abs/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
