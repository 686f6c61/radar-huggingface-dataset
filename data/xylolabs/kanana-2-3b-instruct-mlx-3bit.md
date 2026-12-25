# Xylolabs/kanana-2-3b-instruct-MLX-3bit

## Resumen

Kanana-2-3B-Instruct es un modelo de lenguaje instructivo de 3.000 millones de parámetros desarrollado por Kakao (Corea del Sur) como parte de su segunda generación de modelos de lenguaje pequeños (SLM). Está entrenado desde cero sobre clústeres TPU y refinado mediante ajuste supervisado y aprendizaje por refuerzo para ofrecer una sólida capacidad de seguimiento de instrucciones y razonamiento en un tamaño compacto, pensado para despliegues prácticos.

La ficha que nos ocupa es la cuantización en 3 bits en formato MLX (3bit) de esos pesos, publicada por Xylolabs. El repositorio ocupa 1,59 GB, lo que la hace adecuada para entornos con memoria limitada, como Mac con Apple Silicon, a costa de una pérdida apreciable de fidelidad frente al modelo en BF16. El modelo base soporta contextos nativos de hasta 32.768 tokens y mejora la tokenización del coreano en más de un 30 % respecto a la generación anterior.

Su relevancia actual radica en que permite ejecutar un modelo instructivo de 3B en local con MLX y poca memoria, aunque con una degradación medible: el 77,03 % de acuerdo top-1 respecto al BF16 de referencia y una divergencia KL media de 0,21059, bastante alejada de las cuantizaciones de 4, 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3 según las etiquetas del repositorio), con atención por ventana deslizante en el modelo base |
| Parametros totales | 3B según la denominación del modelo base; recuento del repositorio sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (MLX); el autor también publica variantes de 4, 6 y 8 bits |
| Idiomas soportados | No disponible en la información del repositorio; el modelo base destaca en coreano e inglés |
| Licencia | Kanana Open License (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors (MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base Kanana-2-3B-Instruct pertenece a la familia Kanana-2 SLM de Kakao, que incluye versiones de 3B, 1,3B y 0,9B. La serie se entrenó desde cero sobre clústeres TPU y se refinó con ajuste supervisado (SFT) y aprendizaje por refuerzo (RL). El modelo base emplea una disposición híbrida de atención con ventana deslizante y atención completa en proporción 3:1, con ventana de 1.024 tokens, lo que reduce las lecturas del KV-cache y su uso hasta un ~72,7 % con 32K de contexto; se aplica YaRN en las capas de atención completa y RoPE en las de ventana deslizante. El tokenizador Kanana-2 mejora la eficiencia de tokenización del coreano en más de un 30 % respecto a la generación previa.

La versión de 3 bits aquí descrita es una cuantización puramente de inferencia: no hay entrenamiento adicional. El autor del repositorio reporta métricas de fidelidad frente al modelo BF16 de referencia medidas en una GPU NVIDIA H200 sobre 80 fragmentos de WikiText-2, 35 de chat sintético y 39 de prosa no vistas a 512 tokens. El modelo base no emplea datos de usuarios de Kakao ni en preentrenamiento ni en postentrenamiento.

## Capacidades

- Generación de texto conversacional e instructiva (pipeline `text-generation`, etiqueta `conversational`).
- Seguimiento de instrucciones y razonamiento, reforzados mediante SFT y RL en el modelo base.
- Soporte multilingüe: el modelo base está optimizado para coreano e inglés; la lista completa de idiomas no está disponible.
- Contexto largo de hasta 32.768 tokens en el modelo base, con ahorro de KV-cache por ventana deslizante.
- Capacidad de cuantización adicional del propio repositorio: existen versiones de 4, 6 y 8 bits del mismo autor.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido para este modelo.

## Casos de uso

- Ejecución local en Mac con Apple Silicon: el formato MLX y los 1,59 GB permiten cargar el modelo en `mlx-lm` para prototipos conversacionales en portátiles con memoria unificada reducida, sin GPU dedicada.
- Chatbot ligero en un dispositivo: con 32K tokens de contexto nativo en el modelo base, puede gestionar conversaciones multi-turno extensas en local, aunque la cuantización a 3 bits degrada la fidelidad, por lo que conviene limitarlo a tareas de baja criticidad.
- Procesamiento de texto en coreano: el tokenizador Kanana-2 reduce un 30 % el número de tokens en coreano, lo que abarata la inferencia en tareas de resumen, clasificación o extracción sobre documentos coreanos.
- Generación de texto en entornos sin conexión: el despliegue con MLX no requiere acceso a red ni a servicios en la nube, útil para aplicaciones de escritorio o entornos restringidos.
- Prototipado y evaluación de cuantizaciones: el repositorio incluye tablas comparativas de precisión por tamaño (KL y acuerdo top-1), lo que permite al investigador medir el compromiso entre memoria y fidelidad antes de decidir la variante de 4, 6 u 8 bits.
- Análisis de documentos largos en local: la ventana de 32.768 tokens y el ahorro de KV-cache del base permiten resumir o consultar textos extensos en un Mac, siempre que se acepte la pérdida de precisión de la cuantización 3-bit.
- Filtro o generación previa de respuestas: dado su coste bajo de memoria, puede usarse como modelo auxiliar para reformular prompts o generar borradores que luego se refinan con un modelo mayor.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente al modelo BF16 de referencia (medidas en una NVIDIA H200):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42 % | 7/7 |
| MLX-6bit | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89 % | 7/7 |
| MLX-4bit | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79 % | 7/7 |
| MLX-3bit | 1,59 GB | 0,20069 | 0,22717 | 0,20392 | 0,21059 | 77,03 % | 6/7 |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,59 GB, por lo que la cuantización 3-bit necesita aproximadamente 2 GB de memoria unificada o VRAM, más el KV-cache; con 32K de contexto hay que añadir la memoria del KV-cache.
- GPU recomendadas: no hay especificación concreta; el formato MLX está orientado a Apple Silicon (series M). Para el modelo base en BF16 se ha usado una NVIDIA H200 como referencia de evaluación.
- Cabe en GPU de consumo: sí, en portátiles y equipos con Apple Silicon de memoria unificada reducida; para GPU dedicada, las variantes de 4 bits (1,99 GB) son más seguras en calidad.
- Opciones de despliegue: `mlx-lm` (librería oficial del repositorio) mediante `mlx_lm.generate`; otras herramientas como llama.cpp, vLLM, Ollama o TGI no están documentadas para este repositorio MLX.
- Latencia y throughput: no disponibles; no se han publicado números.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-3b-instruct-MLX-3bit (este) | 3B (cuantizado 3-bit) | 32K (base) | Kanana Open License | Hugging Face, MLX | Mean KL 0,21059; top-1 77,03 %; 1,59 GB |
| Xylolabs/kanana-2-3b-instruct-MLX-4bit | 3B (cuantizado 4-bit) | 32K (base) | Kanana Open License | Hugging Face, MLX | Mean KL 0,04791; top-1 88,79 %; 1,99 GB |
| kakaocorp/kanana-2-3b-instruct (base) | 3B (BF16) | 32K | Kanana Open License | Hugging Face | Referencia de fidelidad |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | 32K | Kanana Open License | Hugging Face | Destilado del 3B, orientado a dispositivo |

## Limitaciones y advertencias

- La cuantización a 3 bits degrada de forma notable la fidelidad: divergencia KL media de 0,21059 frente al BF16 y solo un 77,03 % de acuerdo top-1; el propio autor indica que está pensada para entornos con memoria limitada y no como uso general.
- En la evaluación de fidelidad, la variante 3-bit obtuvo 6/7 respuestas correctas frente a 7/7 de las variantes de 4, 6 y 8 bits, lo que sugiere fallos puntuales adicionales.
- Riesgo de alucinación inherente a un modelo de 3B y acentuado por la cuantización; no debe usarse en producción para datos críticos sin verificación humana.
- Idiomas: la información del repositorio no enumera idiomas; el modelo base está especializado en coreano e inglés y puede rendir peor en castellano y otros idiomas.
- Licencia Kanana Open License: es una licencia abierta con condiciones propias (`other`), por lo que conviene revisar el texto de LICENSE antes de un uso comercial.
- Recuento de parámetros sin verificar en el repositorio; no debe inferirse el tamaño real de los pesos ni la VRAM solo a partir de la etiqueta del nombre.
- El modelo base no tiene documentadas capacidades de tool calling, agentes, visión ni audio; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Variante MLX-8bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao: https://tech.kakao.com/posts/826
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia (LICENSE en el repositorio del modelo): https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit/blob/main/LICENSE
