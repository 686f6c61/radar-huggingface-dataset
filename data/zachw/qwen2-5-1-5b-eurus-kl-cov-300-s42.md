# ZachW/Qwen2.5-1.5B-Eurus-kl-cov-300-s42

## Resumen
ZachW/Qwen2.5-1.5B-Eurus-kl-cov-300-s42 es un export de inferencia con fines de investigación derivado de Qwen/Qwen2.5-1.5B, desarrollado por el usuario ZachW. Se trata de un ajuste mediante entrenamiento con refuerzo del tipo KL-Cov sobre el subconjunto de matemáticas del dataset PRIME-RL/Eurus-2-RL-Data, con semilla 42 y 300 actualizaciones de rollouts con recompensa binaria por resultado. El modelo conserva la arquitectura y el tokenizador de Qwen2.5-1.5B (1.777.088.000 parámetros, valores de pesos completos según metadatos del Hub) y se distribuye como pesos safetensors en un repositorio de 3,6 GB. Su relevancia es acotada y experimental: no es un modelo de producción, sino un artefacto de reproducibilidad para comparaciones controladas de razonamiento matemático bajo condiciones de decodificación y verificación emparejadas. No declara idiomas soportados ni ha sido evaluado para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, según tags `qwen2` y librería `transformers`) |
| Parametros totales | 1.777.088.000 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Datos adicionales: tamaño del repositorio 3,6 GB; SHA-256 de los pesos `175e29209a06fe2aa741d7b8fc257599cd7c38628e10fbb2adbf1a70079807a1`; tag `text-generation-inference` y `endpoints_compatible`.

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen2 de Qwen2.5-1.5B: un transformer decoder-only con 1.777.088.000 parámetros. Sobre esa base se aplica un proceso de ajuste con aprendizaje por refuerzo (RL) denominado KL-Cov, ejecutado durante 300 actualizaciones de rollouts con semilla 42 y una recompensa binaria basada en el resultado final (correcto/incorrecto) sobre el subconjunto matemático del dataset PRIME-RL/Eurus-2-RL-Data. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF o DPO adicionales.

El archivo de pesos se presenta explícitamente como un export de investigación cuyo objetivo es la reproducibilidad y las comparaciones controladas de razonamiento. La model card advierte que cualquier comparación debe realizarse con prompts, verificador y ajustes de decodificación emparejados, y que el archivo excluye el estado de entrenamiento, los prompts de los registros del experimento y los checkpoints del optimizador. No se indican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto mediante el pipeline `text-generation` de transformers.
- Razonamiento matemático ajustado con RL sobre recompensa binaria de resultado (etiqueta `math`), no verificado ni garantizado correcto.
- Capacidad conversacional declarada por la etiqueta `conversational`; el autor indica que debe usarse la plantilla de chat incluida.
- Compatibilidad con Text Generation Inference y con infraestructura de endpoints del Hub (tags `text-generation-inference`, `endpoints_compatible`).
- Capacidades multilingües: no disponible (ni los idiomas ni su alcance están documentados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el modelo no está evaluado para despliegue.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso
- Reproducción de experimentos de RL matemático: el modelo y su tokenizador se publican para rehacer comparaciones de KL-Cov sobre Qwen2.5-1.5B con semilla y número de pasos fijos (42 y 300), verificando el hash SHA-256 de los pesos.
- Investigación sobre recompensas binarias en razonamiento: permite estudiar cómo evoluciona la tasa de acierto en problemas matemáticos comparando el modelo ajustado con la base Qwen2.5-1.5B bajo prompt, verificador y decodificación idénticos.
- Cuantificación del colapso o beneficio de KL-Cov a 1,5B: útil para analizar si el ajuste mejora la cadena de razonamiento o simplemente altera la distribución de salida en un modelo pequeño.
- Análisis de deriva respecto al modelo base: al ser un fine-tune a partir de un checkpoint identificado por revisión del repo de Qwen, permite medir el desplazamiento de comportamientos en tareas verbales no matemáticas.
- Protocolos de evaluación controlada: sus 1.777.088.000 parámetros y 3,6 GB de pesos facilitan la ejecución en una sola GPU para generar trazas emparejadas con muestreo fijado.
- Docencia e investigación sobre aprendizaje por refuerzo: como ejemplo reproducible de cómo se exporta un checkpoint de RL con metadatos explícitos (semilla, número de actualizaciones, dataset) para auditoría.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor no reporta puntuaciones de MMLU, GSM8K, MATH ni HumanEval, y advierte de que el modelo puede producir matemáticas incorrectas y razonamientos no verificados.

## Requisitos de hardware
- VRAM estimada en bf16/fp16: en torno a 3,5-4 GB de pesos más la caché KV; aproximadamente 5-6 GB en total para contextos cortos (estimación basada en los 1.777.088.000 parámetros; no publicada por el autor).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits (GGUF o similar), alrededor de 1-1,5 GB de pesos (las cuantizaciones no están publicadas y habría que generarlas).
- GPU recomendadas para investigación reproducible: RTX 4090, RTX 3090 o A100/H100; también cabe en GPUs de consumo como RTX 3060 (12 GB) o incluso RTX 4060 (8 GB) en bf16 para prompts cortos.
- Opciones de despliegue: transformers (librería declarada), Text Generation Inference (tag `text-generation-inference`), endpoints compatibles del Hub. No se documentan pesos GGUF para llama.cpp/Ollama, aunque pueden derivarse con `convert_hf_to_gguf.py`.
- Latencia y throughput: no disponibles (ningún dato publicado; un modelo de 1,5B en bf16 sobre RTX 4090 suele quedar por debajo del segundo por respuesta corta, pero no es un dato del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZachW/Qwen2.5-1.5B-Eurus-kl-cov-300-s42 | 1.777.088.000 | no disponible | RL KL-Cov sobre matemáticas (Eurus-2-RL-Data, 300 pasos) | Apache 2.0 | Repo Hugging Face, 0 descargas, sin benchmarks |
| Qwen/Qwen2.5-1.5B (base) | 1.777.088.000 | 32.768 tokens según la familia Qwen2.5 (no verificado en la información proporcionada) | Preentrenamiento y alineamiento oficiales | Apache 2.0 | Amplia disponibilidad, cuantizaciones GGUF, soporte TGI/llama.cpp |
| Otros fine-tunes matemáticos de Qwen2.5-1.5B (Eurus/PRIME-RL) | ~1,54-1,78 B | variable | RL con verificación matemática | variable | no disponible en detalle en la información proporcionada |

La comparativa directa con modelos pares no puede completarse con datos de benchmarks porque este export no publica métricas y no se especifica la revisión de la base más allá del enlace en la model card.

## Limitaciones y advertencias
- El autor advierte explícitamente de que el modelo puede producir matemáticas incorrectas y razonamientos no verificados; no debe tratarse la salida como fiable sin verificación.
- No ha sido evaluado para despliegue; cualquier uso en producción es bajo riesgo del operador.
- Al ser un export de investigación, el repositorio excluye estado de entrenamiento, prompts de experimentos y checkpoints del optimizador, por lo que la reproducción exacta del proceso no es completa.
- Las comparativas solo son válidas con prompts, verificador y ajustes de decodificación emparejados; usar el modelo con plantilla de chat distinta o muestreo distinto puede invalidar las conclusiones.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribución y aviso; se heredan las restricciones de la base Qwen2.5-1.5B.
- Idiomas soportados no documentados: no se recomienda asumir cobertura multilingüe; la competencia declarada se limita a la plantilla de chat y al ajuste matemático.
- Sesgos conocidos: no disponibles (ningún estudio publicado por el autor); el modelo base de Qwen presenta sesgos propios no evaluados en este export.
- Riesgo de alucinación: alto, agravado por el ajuste RL con recompensa binaria, que puede premiar respuestas plausibles en lugar de correctas si el verificador es imperfecto.
- Dato operativo: el repositorio tiene 0 descargas y 0 likes; no existe evidencia comunitaria de validación independiente.
- Compatibilidad con `text-generation-inference` declarada por tags, pero sin pruebas publicadas de despliegue en producción.

## Enlaces
- Hugging Face: https://huggingface.co/ZachW/Qwen2.5-1.5B-Eurus-kl-cov-300-s42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B/tree/8faed761d45a263340a0528343f099c05c9a4323
- Dataset PRIME-RL/Eurus-2-RL-Data: https://huggingface.co/datasets/PRIME-RL/Eurus-2-RL-Data
