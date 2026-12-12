# zelusmeetai/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_0-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en Q4_0 puro del modelo HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive, un derivado afinado del Qwen3.5-2B con los filtros de rechazo reducidos o eliminados y un estilo de respuesta descrito como "agresivo". El autor de la cuantizacion es zelusmeetai, que publica el archivo con el objetivo declarado de ofrecer pesos de bloque homogeneos en Q4_0 para poder ejecutarlo en el backend Hexagon (NPU de Qualcomm) de llama.cpp y en su propio test de autodiagnostico de GPU, ya que los GGUF publicados por el autor original mezclan varios tipos de cuantizacion por bloque.

El modelo subyacente es un transformer denso de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors), lo que lo situa en la categoria de modelos pequenos aptos para inferencia en dispositivo. El archivo GGUF ocupa 1.071.373.792 bytes (unos 1,02 GiB) y el repositorio completo 1,1 GB. Se distribuye bajo licencia Apache-2.0.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de cuantizacion pura Q4_0 con `llama-quantize` orientada a aceleradores NPU; por otro, advierte de que se trata de un modelo "uncensored" derivado de forma no oficial, sin model card detallada del afinamiento, sin benchmarks publicados y sin garantias de calidad respecto al Qwen3.5-2B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-2B; detalles de atencion no disponibles) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (unico archivo publicado en este repo); el repo base ofrece Q8_0 y otras mezclas |
| Idiomas soportados | no disponible (el modelo base Qwen suele ser multilingue, pero no se declara en esta ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de unos 1,88 mil millones de parametros, heredado de la familia Qwen3.5-2B. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (si usa atencion lineal, GQA o decodificacion especulativa) ni sobre la ventana de contexto nativa, ya que la model card del repositorio solo documenta el proceso de cuantizacion. Tampoco se detalla el dataset de preentrenamiento del modelo base.

Respecto al afinamiento, el nombre del modelo base (HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive) indica una variante "uncensored" con un estilo de respuesta agresivo, presumiblemente obtenida mediante ajuste supervisado o preferencias sobre el Qwen3.5-2B original para reducir los rechazos. No se publican datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica documentada en este repositorio es exclusivamente la cuantizacion: se parte del Q8_0 del autor original (commit `2bcf35c1ebf62c837c12c1aa90b578ff4717e831`) y se recuantiza con `llama-quantize --allow-requantize --pure` de llama.cpp b13042 para forzar que todos los pesos de bloque sean Q4_0, requisito del backend Hexagon y de las rutas de computo que esperan bloques homogeneos.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno, orientada a dialogos.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1,88 B de parametros.
- Generacion de codigo y matematicas sencillas (capacidad heredada del Qwen3.5-2B, sin benchmarks que la cuantifiquen).
- Modo "uncensored": menor probabilidad de rechazo ante peticiones que el modelo original rechazaria; el estilo se describe como "agresivo".
- Compatibilidad con endpoints declarada en los tags (`endpoints_compatible`), lo que sugiere uso via API compatible con OpenAI.
- Ejecucion en dispositivo mediante llama.cpp, incluido el backend Hexagon para NPU de Qualcomm.
- Soporte de tool calling / function calling: no disponible (no se documenta en esta ficha).
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en local: con 1,02 GiB de pesos Q4_0 cabe en moviles, SBC y portatiles modestos, lo que permite iterar sobre prompts sin coste de API.
- Inferencia en NPU Qualcomm (Hexagon): es el caso de uso declarado por el autor; el Q4_0 puro permite cargar el modelo en el backend Hexagon de llama.cpp para tareas de baja latencia en dispositivos moviles.
- Pruebas de autodiagnostico de GPU: el autor menciona que su test de GPU requiere bloques Q4_0, por lo que este archivo sirve como carga de referencia para validar kernels y drivers.
- Generacion de texto creativo sin filtros: para experimentacion literaria o de rol donde se busca un estilo directo y sin rechazos, siempre con supervision humana.
- Educacion e investigacion sobre cuantizacion: util para estudiar el impacto de la recuantizacion Q8_0 a Q4_0 puro en la perplejidad y la calidad de salida frente a mezclas K-quant.
- Chatbot de bajo consumo en entornos sin conectividad: despliegue en un portatil o mini-PC con llama.cpp u Ollama para asistentes de consulta offline.
- Evaluacion de seguridad de modelos: al ser un derivado "uncensored", sirve como caso de prueba para medir la eficacia de filtros de moderacion en pipelines de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye el tamano del archivo (1.071.373.792 bytes) y su hash SHA-256 (`fa6cad0be30894104cb56f734008dcd5308ac2fece19bb4ca277b0a4e0df6948`); no hay datos de MMLU, HumanEval, GSM8K ni de perplejidad tras la recuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,3 GB para el archivo Q4_0 mas overhead de contexto; con 2K-4K tokens de contexto conviene reservar 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; RTX 3050/4060, GTX 1660, Apple Silicon (Metal) y iGPUs recientes son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta o integrada moderna; tambien en moviles de gama media-alta via llama.cpp.
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon), Ollama, LM Studio, y servidores compatibles con la API de OpenAI mediante `llama-server`.
- Latencia y throughput: no disponibles; no se han publicado mediciones. Por el tamano, se espera decodificacion en decenas de tokens por segundo en GPU de consumo, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zelusmeetai/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_0-GGUF | 1,88 B | no disponible | Apache-2.0 | GGUF Q4_0 puro | Cuantizacion especifica para NPU Hexagon; 0 descargas |
| HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive (base) | 1,88 B | no disponible | Apache-2.0 | safetensors, GGUF Q8_0 y mixtos | Modelo fuente del afinamiento uncensored |
| Qwen3.5-2B (original) | 2 B aprox. | no disponible | Apache-2.0 (segun familia Qwen) | safetensors, GGUF | Modelo oficial con filtros de seguridad intactos |
| Llama 3.2 1B / 3B Instruct | 1,2 B / 3,2 B | 128K (familia Llama 3.2) | Llama 3.2 Community License | safetensors, GGUF | Alternativa oficial de Meta con contexto largo y soporte de tool calling |

La comparacion de rendimiento no esta disponible: ninguno de los repositorios consultados publica benchmarks del derivado uncensored.

## Limitaciones y advertencias

- Modelo "uncensored": no incorpora los filtros de seguridad del Qwen3.5-2B original, por lo que puede generar contenido ofensivo, ilegal o danino; requiere moderacion externa en cualquier despliegue publico.
- Estilo "agresivo": el afinamiento puede producir respuestas hostiles o poco cooperativas en contextos profesionales.
- Riesgo elevado de alucinacion por el tamano (1,88 B) y por el afinamiento no supervisado; no es adecuado para tareas de alta precision sin verificacion.
- Sin benchmarks ni evaluacion de calidad publicados: se desconoce la degradacion introducida por la recuantizacion Q8_0 a Q4_0 puro.
- Contexto e idiomas no declarados: no se puede garantizar el comportamiento multilingue ni la ventana nativa.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte de que el repositorio fuente no incluye archivo LICENSE y la licencia se declara solo en la model card; conviene verificar la cadena de licencias antes de produccion.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad, sin issues resueltos ni mantenimiento demostrado.
- La fecha de creacion (2026-12-12) y la referencia a llama.cpp b13042 deben tratarse con cautela; verificar la version de llama.cpp antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_0-GGUF
- Modelo base (autor original): https://huggingface.co/HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive
- Commit del Q8_0 de origen: `2bcf35c1ebf62c837c12c1aa90b578ff4717e831`
- llama.cpp (herramienta de cuantizacion y runtime): https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b13042: no disponible como enlace directo en la informacion proporcionada
- Texto canonico de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog o demo del modelo: no disponibles
