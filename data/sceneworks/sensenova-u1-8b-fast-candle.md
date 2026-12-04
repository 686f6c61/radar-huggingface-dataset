# SceneWorks/sensenova-u1-8b-fast-candle

## Resumen

sensenova-u1-8b-fast-candle es una conversión al ecosistema Candle (framework de inferencia en Rust) del modelo SenseNova U1 de 8B de parámetros, publicada por el usuario SceneWorks. El repositorio no contiene pesos originales ni una model card técnica propia: es un artefacto de redistribución que empaqueta los pesos en formato GGML por bloques (tiers q4 y q8) listos para ejecutarse con la librería `candle`, derivados a su vez de la versión MLX publicada por el mismo autor (`sensenova-u1-8b-fast-mlx`).

La relevancia de esta ficha es acotada: se trata de un contenedor de cuantizaciones, no de un modelo nuevo. Su interés práctico está en que permite ejecutar el modelo SenseNova U1 de 8B en Windows y Linux mediante Candle, con cuantización Q4_1 (heredada sin pérdida del tier MLX q4) y Q8_0 (cuantizada desde los pesos bf16). El repositorio ocupa 32,7 GB e incluye tanto safetensors como bloques GGUF.

No se dispone de información publicada sobre arquitectura interna, datos de entrenamiento, contexto, idiomas o benchmarks en la información proporcionada; esta ficha se limita a documentar lo que el autor declara y a marcar explícitamente como "no disponible" todo lo demás.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SenseNova U1; no se detalla en la información) |
| Parámetros totales | 8B (según el nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_1 (tier q4, conversión sin pérdida desde MLX q4) y Q8_0 (tier q8, desde bf16); normas y embeddings en denso |
| Idiomas soportados | no disponible |
| Licencia | other (ver fichero `LICENSE` dentro de cada carpeta de tier; mismos términos que el repo fuente) |
| Formato de pesos | safetensors, GGUF por bloques (U8 `{base}.weight` con forma [out, in/32, block_bytes]) y configuración `quantization: {bits, storage: ggml}` en config.json |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base SenseNova U1 (transformer, MoE, híbrido u otra). Lo único documentado es el proceso de empaquetado: cada capa lineal cuantizada se almacena como un tensor U8 llamado `{base}.weight` con forma [out, in/32, block_bytes], y el `config.json` declara `quantization: {bits, storage: ggml}`. El tier q4 es una conversión sin pérdida (lossless) del tier q4 de MLX; el tier q8 se cuantiza a Q8_0 desde los pesos bf16. Las capas de normalización y los embeddings permanecen en precisión densa.

No se aportan datos sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo original. La herramienta de construcción es `candle_gen::ggml_tier` del repositorio SceneWorks/inference.

## Capacidades

- No se documentan capacidades específicas del modelo en la información disponible.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingüe ni lista de idiomas.
- No se confirma modo de razonamiento (thinking), visión, audio ni otras modalidades.
- Lo único verificable es la capacidad de ejecución: inferencia en Windows y Linux mediante Candle con los tiers q4 y q8; en macOS el autor recomienda usar los tiers MLX del repo fuente.

## Casos de uso

- Despliegue en Rust con Candle: integrar el modelo en una aplicación o servicio escrito en Rust que use el framework Candle, aprovechando los tiers GGML para evitar dependencias de Python en producción.
- Inferencia en Windows y Linux: el autor indica explícitamente que estos tiers están pensados para esas plataformas, por lo que encajan en pipelines de escritorio o servidor con esos sistemas operativos.
- Pruebas de cuantización comparativas: al ofrecer q4 (Q4_1) y q8 (Q8_0), permite medir el impacto de la precisión en la calidad de salida sobre el mismo modelo base.
- Evaluación de modelos de 8B en hardware modesto: un modelo de 8B en Q4_1 ocupa del orden de 4-5 GB, lo que facilita probarlo en GPUs de consumo, aunque no se dispone de cifras oficiales de VRAM ni latencia.
- Reproducibilidad de artefactos: útil para equipos que necesitan reconstruir el mismo binario de pesos a partir de los tiers publicados y verificar la conversión sin pérdida respecto a MLX q4.
- Integración en tooling propio de SceneWorks: el repo está etiquetado con `sceneworks` y se construyó con `candle_gen::ggml_tier`, por lo que su uso previsto es el ecosistema de inferencia del propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible oficialmente. Como referencia orientativa para un modelo de 8B, Q4_1 ronda los 4-5 GB de pesos y Q8_0 los 8-9 GB, más overhead de contexto y activaciones; son estimaciones, no datos del autor.
- GPU recomendadas: no disponibles en la información.
- GPU de consumo: no confirmado; por tamaño, un modelo de 8B en Q4_1 podría caber en GPUs con 8 GB o más, pero no hay validación publicada.
- Opciones de despliegue: Candle (librería `candle`), con tiers GGML q4 y q8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa. Como referencia de categoría, el modelo base es un 8B, pero no se dispone de sus especificaciones para contrastarlo con alternativas.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo original: la calidad final depende del modelo SenseNova U1 subyacente, del que no se documentan detalles.
- La licencia es "other" y remite al fichero `LICENSE` de cada tier; es imprescindible revisarlo antes de cualquier uso comercial, ya que los términos no están claros en la información disponible.
- El repositorio no incluye model card técnica: no hay información sobre sesgos, alucinación, idiomas ni contexto.
- El tier q4 es una conversión sin pérdida desde MLX q4, pero eso no garantiza que la cuantización original MLX fuera óptima; el tier q8 se cuantiza desde bf16 y puede diferir ligeramente del original.
- Solo se declara soporte para Windows y Linux con Candle; en macOS el autor recomienda los tiers MLX.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria del artefacto.
- El tamaño del repo (32,7 GB) implica que la descarga y el almacenamiento son costosos.
- No se confirma compatibilidad con llama.cpp, Ollama u otros runners GGML estándar, pese a usar formato GGML por bloques.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SceneWorks/sensenova-u1-8b-fast-candle
- Repo fuente MLX citado: https://huggingface.co/SceneWorks/sensenova-u1-8b-fast-mlx
- Repositorio de inferencia del autor (citado en la model card): https://github.com/SceneWorks/inference (referencia textual `SceneWorks/inference`; no se proporciona URL verificada)
- No se han encontrado papers, blogs ni demos en la información disponible.
