# shafire/AgentZeroLLM

## Resumen
AgentZeroLLM es un ajuste fino (fine-tuning) de google/gemma-2-9b-it publicado por el usuario shafire (TalkToAI, Shafaet Brady Hussain) el 8 de octubre de 2024, con una revision actualizada en diciembre de 2026. El modelo se presenta como un asistente conversacional orientado a tareas de agente ("agent-zero"), entrenado mediante una LoRA sobre la base Gemma 2 9B instruct de Google.

La arquitectura subyacente es un transformer decoder-only de Gemma 2 con 42 capas y embeddings atados (tied embeddings), con una ventana de contexto documentada en uso de 4.096 tokens en el ejemplo oficial de llama.cpp. El repositorio distribuye dos formatos standalone: BF16 en ocho shards safetensors (18,48 GB) y un GGUF Q8_0 (9,83 GB), ademas de torrents y magnet URIs para descarga descentralizada.

Su relevancia practica es limitada pero concreta: es un ejemplo de ajuste fino ligero (LoRA) sobre Gemma 2 con reconstruccion documentada de pesos, hashes SHA-256 verificados y un registro de validacion reproducible. Para desarrolladores e investigadores resulta interesante como caso de estudio de trazabilidad de checkpoints y de despliegue local con llama.cpp y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), 42 capas, embeddings atados |
| Parametros totales | no disponible (modelo base google/gemma-2-9b-it; el recuento del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el ejemplo de llama.cpp (`-c 4096`); contexto nativo de Gemma 2 no confirmado en la model card |
| Tipos de cuantizacion | BF16 (safetensors) y Q8_0 (GGUF); 295 tensores Q8_0 y 169 F32 en el GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | Gemma Terms of Use (licencia "gemma" con politica de uso prohibido) |
| Formato de pesos | safetensors (8 shards + index) y GGUF |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-2-9b-it, un transformer decoder-only de Gemma 2 con 42 capas y embeddings atados, y le aplica un adaptador LoRA entrenado sobre la base. La model card documenta que 294 matrices objetivo fueron modificadas y que la fusion se realizo calculando W + 2BA en float32 y redondeando una sola vez a BF16. El input usado durante el entrenamiento estaba cuantizado, por lo que la reconstruccion puede diferir de las salidas originales de entrenamiento.

El proceso de reconstruccion del checkpoint es inusualmente detallado: se reempaquetaron los bytes BF16 historicos usando las cabeceras originales de Gemma 2, verificando que cada SHA-256 coincide con el archivo base de google/gemma-2-9b-it; se aplico la LoRA del repositorio (coincidente con el adaptador distribuido con su configuracion de rank y alpha); se compararon 32.508 entradas muestreadas con productos en float64; y se verificaron los 464 hashes de tensores en lectura. La model card advierte explicitamente que no se reclama identidad bit a bit con los archivos F32 incompletos de la revision historica. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla de chat de Gemma (turnos alternos usuario/asistente).
- Aritmetica elemental y conocimiento factual basico: en las pruebas del autor, el modelo BF16 y el GGUF devolvieron 19 para 12 + 7 y "Rome" para la capital de Italia; el GGUF devolvio "Au" para el simbolo del oro.
- Ejecucion local en llama.cpp (llama-cli con `-cnv` y contexto de 4.096) y en Transformers con `AutoModelForCausalLM`.
- Compatibilidad con text-generation-inference y con la API de endpoints segun las etiquetas del repo.
- No hay evidencia documentada de tool calling, function calling, modo agente multi-paso, vision, audio ni soporte multilingue mas alla del ingles.

## Casos de uso
- Chat conversacional local en ingles: el modelo puede ejecutarse con `llama-cli -m AgentZeroLLM-Q8_0.gguf -cnv -c 4096` en hardware de consumo, gestionando dialogos cortos con la plantilla de chat de Gemma.
- Evaluacion de fine-tuning LoRA sobre Gemma 2: sirve como referencia reproducible para comparar adaptadores propios, dado que la model card documenta el metodo de fusion W + 2BA y los hashes verificados.
- Pruebas de trazabilidad de checkpoints: los hashes SHA-256 y el archivo validation.json permiten auditar la reconstruccion de pesos, util en pipelines de compliance de modelos.
- Despliegue mediante BitTorrent en entornos con conectividad restringida: los torrents incluidos con web seed de Hugging Face permiten distribuir los 9,83 GB del GGUF en infraestructura propia.
- Prototipado de servidores de inferencia: la etiqueta endpoints_compatible permite integrar el modelo en una API compatible con text-generation-inference para pruebas de integracion.
- Validacion de cuantizacion Q8_0: comparar las salidas BF16 y GGUF en tareas cortas (como hizo el autor con aritmetica y capitales) para medir degradacion por cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion documentada es cualitativa: el modelo BF16 cargado con Transformers 5.27.0 y el GGUF con llama.cpp b13335 devolvieron "19", "Rome" y "Au" en tres prompts cortos. La propia model card advierte que una prueba de carga pequena no establece calidad de razonamiento, seguridad ni ventaja de rendimiento.

## Requisitos de hardware
- VRAM estimada: alrededor de 10 GB para el GGUF Q8_0 (9,83 GB de archivo) y en torno a 19-20 GB para BF16 (18,48 GB de pesos), sumando margen para KV cache y overhead.
- GPU recomendadas: A100 o H100 para BF16; RTX 4090 (24 GB) puede cargar BF16 con margen ajustado o Q8_0 con holgura.
- GPU de consumo: el GGUF Q8_0 cabe en GPUs de 12 GB o superiores; Q8_0 puede ajustarse en tarjetas de 12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (soporte Gemma 2), Transformers con torch.bfloat16, text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AgentZeroLLM | base 9B (no verificado) | 4.096 en ejemplo | Gemma Terms of Use | safetensors, GGUF | Fine-tuning LoRA de Gemma 2 9B IT, solo ingles |
| google/gemma-2-9b-it | 9B | 8.192 (nativo de Gemma 2) | Gemma Terms of Use | safetensors, GGUF | Base oficial, multilingue y con soporte de tool calling |
| Gemma 2 2B IT | 2B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Alternativa mas ligera para consumer GPU |
| Llama 3.1 8B Instruct | 8B | 131.072 | Llama 3.1 Community License | safetensors, GGUF | Contexto mucho mayor y multilingue |

## Limitaciones y advertencias
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion sin evaluar: no se han publicado benchmarks ni evaluaciones de seguridad.
- La reconstruccion del checkpoint puede diferir de las salidas originales de entrenamiento porque el input de entrenamiento estaba cuantizado.
- Los archivos historicos combined_model.safetensors y adapter_model.safetensors contienen la base sin adaptar y no deben usarse.
- Los shards F32 incompletos de la revision antigua siguen en el historial del repositorio y no son funcionales.
- Uso y redistribucion sujetos a Gemma Terms of Use, incluida la seccion 3.2 y la politica de uso prohibido; debe conservarse el archivo NOTICE.txt en redistribuciones.
- El modelo es un ajuste fino de terceros, no oficial de Google, y no debe presentarse como tal.
- El tamano del repo (66,8 GB) incluye artefactos historicos; la descarga debe limitarse a los formatos standalone indicados.

## Enlaces
- Hugging Face: https://huggingface.co/shafire/AgentZeroLLM
- GGUF Q8_0: https://huggingface.co/shafire/AgentZeroLLM/resolve/main/AgentZeroLLM-Q8_0.gguf
- Torrent GGUF Q8_0: https://huggingface.co/shafire/AgentZeroLLM/resolve/main/AgentZeroLLM-Q8_0.gguf.torrent?download=true
- Magnet URI: https://huggingface.co/shafire/AgentZeroLLM/raw/main/AgentZeroLLM-Q8_0.magnet.txt
- Listado en Academic Torrents: https://academictorrents.com/details/9883b1758a4025183f69257827acd31aee670774
- Revision historica: https://huggingface.co/shafire/AgentZeroLLM/tree/e36c788507726164833dc02fd6ab2de4401b6810
- Repositorio del adaptador (AgentZero): https://huggingface.co/shafire/AgentZero/tree/1fb34817e57ebd763a13ba56d7fe4358fff43237
- Modelo base google/gemma-2-9b-it: https://huggingface.co/google/gemma-2-9b-it/tree/11c9b309abf73637e4b6f9a3fa1e92e615547819
- Politica de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
