# wemoh/Qwen3.8-Flash-Next-strixw

## Resumen

Qwen3.8-Flash-Next-strixw es una conversión cuantizada del checkpoint Qwen/Qwen3.8-Flash-Next, publicada por el desarrollador independiente wemoh. No se trata de un modelo nuevo ni de un ajuste fino: son los pesos originales de Qwen transformados al formato propietario strixw, diseñado específicamente para strixite, un motor de inferencia escrito desde cero en HIP por Shawn Shekari para funcionar exclusivamente sobre AMD Strix Halo (gfx1151, Ryzen AI MAX+ 395 / Radeon 8060S) con 128 GB de memoria unificada.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco habitual de cuantización extrema orientada a hardware: el repositorio ocupa 123,5 GB frente a los aproximadamente 360 GB del checkpoint BF16 original, gracias a una mezcla de expertos en 4 bits, proyecciones densas en 8 bits y una tabla n-gram en int8 que se lee desde SSD bajo demanda. Por otro, ilustra un formato de pesos no estándar (ni GGUF ni safetensors) que solo puede cargar el motor para el que fue generado, lo que lo hace inutilizable con Transformers, llama.cpp o vLLM.

El modelo base es un transformer con mezcla de expertos (512 expertos enrutados), atención con proyecciones GDN, cabeza MTP para decodificación especulativa, torre de visión y una ventana de contexto entrenada de 262.144 tokens, extensible a 512k mediante YaRN. La licencia es la Qwen Community License 1.0, que impone restricciones adicionales al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (512 expertos enrutados), proyecciones GDN, cabeza MTP, torre de visión ViT de 27 capas |
| Parametros totales | no disponible (el checkpoint BF16 original ocupa ~360 GB; la conversión pesa ~116 GiB) |
| Parametros activos | no disponible (el autor indica que cada token lee solo unos pocos de los 512 expertos enrutados) |
| Longitud de contexto | 262.144 tokens entrenados; 512.000 tokens en strixite con YaRN factor 2 |
| Tipos de cuantizacion | Expertos enrutados y proyecciones de entrada GDN: int4, grupos de 128; proyecciones densas (atención q/k/v/o, salida GDN, experto compartido, mezclas de hiperconexión, PLE key/value, LM head): int8, grupos de 64; cabeza MTP: int4, grupos de 64; router y embeddings de tokens en BF16; tabla n-gram en int8 por fila; normas, puertas, kernels de convolución y vectores pequeños en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | strixw (formato propietario de strixite, versión 4); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura transformer con mezcla de expertos de 512 expertos enrutados, de los cuales cada token activa solo un subconjunto, lo que permite separar el coste de almacenamiento del coste computacional. Incluye proyecciones GDN (probablemente variantes de atención lineal o híbrida), una cabeza MTP (multi-token prediction) para decodificación especulativa integrada y una torre de visión de 27 capas ViT más un merger, lo que habilita entrada de imágenes. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La conversión de wemoh aplica cuantización entera asimétrica por grupo a lo largo de la dimensión de entrada, con una escala BF16 y un mínimo BF16 por grupo. La elección de precisión se hizo clase por clase mediante un estudio de cuantización contra las salidas de referencia en FP32: los expertos enrutados y las proyecciones de entrada GDN quedan en 4 bits con grupos de 128, mientras que todas las proyecciones densas que se leen en cada token se mantienen en 8 bits con grupos de 64. El resultado es una media de aproximadamente 4,25 bits por peso enrutado, con el router calculado en FP32 y los embeddings de tokens en BF16. La tabla n-gram por capas (48,3 GiB en int8) no se carga en memoria: se lee fila a fila desde NVMe a través de una caché en RAM.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto de hasta 512.000 tokens en strixite.
- Razonamiento agéntico de varios pasos: el autor reporta 19 de 19 tareas superadas en el conjunto core19 de terminal-bench-mini.
- Entrada de imágenes mediante la torre de visión incluida (strixite v0.3 o posterior, activada por defecto).
- Decodificación especulativa con la cabeza MTP integrada, que eleva el throughput de ~33 a 45-55 tokens/s.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Capacidad de agente autónomo en terminal: implícita por los resultados de terminal-bench-mini.

## Casos de uso

- Agentes autónomos de terminal en hardware de consumo: con 19/19 en terminal-bench-mini core19 y contexto de 512k, el modelo puede mantener sesiones agénticas largas ejecutando comandos y leyendo salidas extensas sin truncar el historial, todo sobre una única máquina Strix Halo.
- Asistencia de código en local con privacidad total: al ejecutarse íntegramente en memoria unificada de un equipo de escritorio, permite autocompletado y refactorización sobre repositorios completos sin enviar código a la nube.
- Análisis de documentos extensos con imágenes: la torre de visión combinada con 512k de contexto permite procesar manuales técnicos, informes escaneados o capturas de pantalla junto con su texto asociado en una sola pasada.
- Investigación sobre cuantización y formatos de pesos: el repositorio documenta con detalle el esquema de cuantización asimétrica por grupo y las métricas de divergencia KL, lo que lo convierte en material de referencia para estudiar el impacto de mezclar precisiones en arquitecturas MoE.
- Prototipado de pipelines agénticos con latencia estable: los ~47-50 tokens/s planos desde 0 hasta 492k tokens de contexto permiten diseñar agentes que no degradan su velocidad a medida que crece el historial.
- Evaluación comparativa de motores de inferencia: al ser un formato ligado a un motor concreto, sirve para medir el rendimiento de strixite frente a alternativas como llama.cpp o vLLM sobre el mismo modelo base.
- Despliegue en entornos con restricciones de conectividad: al requerir solo Linux, un Strix Halo y 128 GB de memoria, encaja en laboratorios o instalaciones aisladas sin acceso a GPUs de centro de datos.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Divergencia KL media vs FP32 | 0,028 | 242 posiciones de tres prompts de referencia |
| Coincidencia top-1 vs FP32 | 226 de 242 posiciones | mismas condiciones |
| terminal-bench-mini core19 | 19 de 19 tareas | suite principal |
| Decode sin MTP | ~33 tokens/s | contexto de 2k a 131k |
| Decode con MTP | 45-55 tokens/s | contexto de 2k a 131k |
| Decode en uso agéntico real | ~47-50 tokens/s | plano hasta 492k tokens de contexto |
| Prefill | ~1.370 tokens/s | conversación agéntica real de 489.566 tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: exclusivamente AMD Strix Halo (gfx1151, Ryzen AI MAX+ 395 / Radeon 8060S) con 128 GB de memoria unificada. No hay soporte para A100, H100, RTX 4090 ni otras GPU.
- VRAM: no aplica el concepto tradicional; se usan ~66 GiB de pesos residentes en memoria unificada (GTT, sin reserva de VRAM dedicada) más hasta ~13 GiB de caché KV a 512k de contexto.
- Almacenamiento: la tabla n-gram de 48,3 GiB permanece en disco y se lee bajo demanda, por lo que se recomienda un NVMe rápido.
- Sistema operativo: Linux, probado en Fedora 43. Windows y macOS no están soportados ni se planea añadirlos.
- Motor de despliegue: únicamente strixite. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: ~1.370 tokens/s de prefill y ~47-50 tokens/s de decode en uso agéntico real, según las mediciones del autor en su propia máquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-strixw (este) | no disponible (MoE de 512 expertos) | 512k (YaRN) | strixw | Qwen Community 1.0 | Solo strixite sobre Strix Halo |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible (MoE de 512 expertos) | 262.144 entrenados | safetensors BF16 | Qwen Community 1.0 | Transformers, vLLM, TGI y otros |
| Qwen3.8-Flash-Next en GGUF (no publicado en la información) | no disponible | no disponible | GGUF | Qwen Community 1.0 | llama.cpp, Ollama |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Formato cerrado: los pesos strixw solo los carga strixite. Cualquier otro motor debe partir del checkpoint original de Qwen.
- Hardware único: solo funciona en AMD Strix Halo con 128 GB y Linux; no hay soporte para Windows, macOS ni GPUs de otros fabricantes.
- Madurez del ecosistema: el motor lo mantiene una sola persona en una sola máquina, y el código fuente aún no se ha publicado (anunciado como "próximamente").
- Licencia restrictiva: la Qwen Community License 1.0 impone condiciones adicionales al uso comercial que deben revisarse antes de desplegar en producción.
- Idiomas soportados no documentados, lo que impide garantizar calidad fuera de los idiomas del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización introduce además una divergencia media de KL de 0,028 frente a FP32, con 16 de 242 posiciones en las que el token top-1 difiere.
- Dependencia de SSD: la tabla n-gram se lee desde disco, por lo que un almacenamiento lento degradará el rendimiento.
- Sin datos publicados de benchmarks estándar ni de sesgos conocidos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wemoh/Qwen3.8-Flash-Next-strixw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor strixite: https://github.com/shawnshekari/strixite
- Licencia Qwen Community 1.0: https://huggingface.co/wemoh/Qwen3.8-Flash-Next-strixw/blob/main/LICENSE
