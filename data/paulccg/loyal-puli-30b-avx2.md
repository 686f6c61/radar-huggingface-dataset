# paulccg/Loyal-Puli-30B-AVX2

## Resumen
Loyal-Puli-30B-AVX2 es una versión requantizada y reempaquetada de Loyal-Puli-30B (desarrollado por LoyalAI/Loyal) que permite ejecutar el modelo completo de texto en una CPU Linux x86-64 con AVX2, sin GPU, sin PyTorch y sin un checkpoint separado de unos 56 GB. El autor de la conversión es paulccg, que preserva los códigos ternarios originales y reorganiza los pesos para mapeo en memoria, mientras un runner independiente (puli-cpu) cuantiza las activaciones en tiempo de ejecución.

El modelo original se construyó sobre Muse Glimmer 30B y se distribuye aquí en SafeTensors (15 archivos, 8,51 GB) con una ventana de contexto efectiva de 8.192 tokens según la documentación del runner. La relevancia inmediata es económica y operativa: un modelo de la categoría de 30B (según el nombre comercial) puede ejecutarse en servidores y estaciones Linux de consumo con 10-11 GiB de RAM disponible, evitando el coste de VRAM y de checkpoints de gran tamaño.

La licencia no es estándar (no-anthropic-license-v1.0) e impone condiciones relevantes: uso previsto para adultos, obligación de atribución al modelo en cada ejecución (incluido uso privado) y restricciones de integración con productos de Anthropic. Conviene revisarla antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Muse Glimmer 30B) con pesos ternarios; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | 8.360.847.872 según metadatos del Hub (el nombre comercial indica "30B", no aclarado en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en total según el servidor y runner de paulccg |
| Tipos de cuantizacion | Pesos ternarios preservados + cuantización de activaciones en runtime; tags indican 8-bit; existe además una conversión GGUF Q4_K_M alternativa |
| Idiomas soportados | no disponible |
| Licencia | no-anthropic-license-v1.0 (licencia "other") |
| Formato de pesos | SafeTensors (15 archivos); también disponible como GGUF en otro repo |

## Arquitectura y entrenamiento
El modelo deriva de Loyal-Puli-30B, entrenado por Loyal sobre Muse Glimmer 30B (de meta-models). La versión AVX2 no añade entrenamiento: es una requantización y reempaquetado de los pesos ternarios originales para mapeo en memoria en CPUs con AVX2 y FMA. El runner puli-cpu cuantiza las activaciones dinámicamente durante la inferencia, lo que permite ejecutar el modelo sin PyTorch y sin los ~56 GB del checkpoint original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones específicas de atención o decodificación en la información proporcionada. Los cargadores genéricos de Transformers y llama.cpp no pueden decodificar estas matrices; es necesario usar el runner específico puli-cpu.

## Capacidades
- Generación de texto conversacional en dominio general (pipeline text-generation).
- Ejecución local completa en CPU x86-64 Linux con AVX2 y FMA, sin GPU ni PyTorch.
- API local compatible con Chat Completions (texto), streaming e historial mediante el servidor de puli-api.
- Compatibilidad documentada con el runner puli-cpu y con notebooks de Colab para pruebas.
- No se documentan capacidades de visión, audio, tool calling, agentes, razonamiento multi-paso ni modo thinking en la información proporcionada.
- Idiomas soportados y capacidades multilingües: no disponibles.

## Casos de uso
- Inferencia local en servidores Linux sin GPU: el modelo se mapea en memoria y se ejecuta con el runner puli-cpu usando ~7,73 GiB de RSS pico en una prueba corta de cuatro hilos, lo que permite desplegarlo en máquinas con 10-11 GiB de RAM libre.
- Chat conversacional self-hosted con API local: el servidor puli-api expone Chat Completions con streaming e historial, adecuado para integrar el modelo en aplicaciones internas sin depender de vLLM.
- Entornos con restricciones de hardware: estaciones de trabajo o portátiles Linux con AVX2 pueden ejecutar el modelo completo sin depender de VRAM dedicada.
- Pruebas y evaluación en Colab: el notebook quickstart permite validar el runner y la carga de pesos en un entorno gestionado antes de desplegar en producción.
- Pipelines de generación de texto por lotes: el runner permite preguntas independientes de una línea, útil para tareas de generación simple donde no se requiere contexto conversacional persistente.
- Despliegues aislados en red local: al ejecutarse íntegramente en CPU con dependencias mínimas (glibc 2.34+, GNU OpenMP), encaja en entornos con acceso limitado a GPU o a servicios externos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Datos operativos citados: el layout mapeado de Puli CPU alcanzó 7,73 GiB de RSS pico en una prueba breve con cuatro hilos, y los 27 token IDs coincidieron con el layout original. El GGUF mixto Q4_K_M alternativo alcanzó 18,16 GiB pico en las mismas tareas.

## Requisitos de hardware
- VRAM: no aplica si se ejecuta en CPU; para GPU no hay datos publicados específicos de esta versión.
- RAM: al menos 10 GiB disponibles para una prueba corta; más memoria para entradas largas. Pico observado de 7,73 GiB en el layout mapeado.
- Disco: al menos 11 GiB libres para una prueba corta (el repo pesa 8,5 GB).
- CPU: x86-64 Linux con AVX2 y FMA, glibc 2.34 o superior y runtime GNU OpenMP.
- GPU: esta versión está orientada a CPU; para GPU se recomienda usar el modelo base o la conversión GGUF alternativa, no estos SafeTensors (los cargadores genéricos no los decodifican).
- Despliegue: runner puli-cpu (v0.3.1) y servidor puli-api (v0.2.0). No compatible con vLLM, llama.cpp ni Ollama en este formato.
- Latencia y throughput: no disponibles más allá de los datos de memoria citados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal-Puli-30B-AVX2 (este) | 8.360.847.872 (metadatos) | 8.192 tokens | Ternario, CPU AVX2, SafeTensors mapeados | no-anthropic-license-v1.0 | Hugging Face, runner puli-cpu |
| Loyal-Puli-30B (original) | no disponible | no disponible | Checkpoint original (~56 GB) | misma licencia base | Hugging Face (LoyalAI) |
| Loyal-Puli-1.5-30B | no disponible | no disponible | Base Muse Glimmer 1.5 30B | no disponible | Hugging Face (LoyalAI) |
| Loyal-Puli-30B-GGUF (Q4_K_M) | no disponible | no disponible | GGUF mixto, 18,16 GiB pico | no disponible | Hugging Face (paulccg) |

## Limitaciones y advertencias
- Licencia restrictiva: la sección 10 exige atribución al modelo en cada ejecución, incluso en uso privado; la sección 11 restringe la integración con productos de Anthropic y el uso en nombre de Anthropic.
- Uso previsto para adultos según la licencia y la política de uso; revisar ambos documentos antes de desplegar.
- Los cargadores genéricos (Transformers, llama.cpp) no pueden decodificar estas matrices; el modelo solo funciona con el runner puli-cpu o el servidor puli-api.
- Contexto limitado a 8.192 tokens en el servidor y runner documentados.
- En el modo interactivo del runner, las preguntas son independientes y las respuestas previas no se incluyen en prompts posteriores, lo que limita el razonamiento conversacional multi-turno.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- Requiere AVX2 y FMA; no funcionará en CPUs más antiguas ni en arquitecturas ARM.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Loyal Puli 1.5: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Conversión GGUF alternativa: https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF
- Conversión Puli 1.5 GGUF: https://huggingface.co/paulccg/Loyal-Puli-1.5-30B-GGUF
- Colección Puli 30B en CPU: https://huggingface.co/collections/paulccg/loyal-puli-30b-on-a-cpu-6b2b78a10ef3b914a535b43a
- Licencia: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2/blob/main/LICENSE-NAL.txt
- Runner puli-cpu (repositorio): https://github.com/paul-cch/which-gguf/tree/puli-cpu-v0.3.1/puli-cpu
- Releases del runner: https://github.com/paul-cch/which-gguf/releases/tag/puli-cpu-v0.3.1
- Servidor puli-api: https://github.com/paul-cch/which-gguf/tree/puli-api-v0.2.0/tools/puli/server
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/paul-cch/which-gguf/blob/puli-cpu-v0.3.1/puli-cpu/quickstart.ipynb
- Comparativa de presupuestos de memoria: https://paul-cch.github.io/which-gguf/loyal-puli-30b/
- Comparativa Puli 1.5: https://paul-cch.github.io/which-gguf/loyal-puli-1-5/
- Organización Loyal: https://loyal.ai
