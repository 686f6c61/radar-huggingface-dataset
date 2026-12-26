# ProprietaryLegal/Qwen3.5-91b-a10b-LegalReap-Layerdrop6

## Resumen
Qwen3.5-91b-a10b-LegalReap-Layerdrop6 es un checkpoint derivado por PLI Labs (Proprietary Legal Intelligence) a partir de Qwen3.5-122B-A10B de Alibaba Qwen, orientado a investigación en redacción y revisión legal. Se trata de un modelo de mezcla de expertos (MoE) podado en dos fases: reducción de expertos enrutados de 256 a 216 por capa y eliminación de 6 de las 48 capas del decodificador original (capas 8, 9, 12, 13, 16 y 17), quedando en 42 capas y aproximadamente 91.000 millones de parámetros totales con 10.000 millones activos por token.

El contexto de su publicación es la experimentación con métodos de pruning (REAP y layerdrop) sobre modelos MoE grandes, aplicados específicamente a dominios legales. No se han publicado puntuaciones de benchmarks legales para este checkpoint, por lo que su utilidad es principalmente de investigación comparativa frente al checkpoint padre de 104B y al modelo original de 122B.

Es relevante ahora porque muestra una aproximación reproducible y documentada (el repositorio GitHub de PLI Labs incluye ajustes de pruning y recetas de despliegue) a la compresión de modelos MoE de gran tamaño para hardware propio, un problema creciente en despliegues legales con requisitos de privacidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3_5MoeForCausalLM); 42 capas, hidden size 3072, 32 cabezas de atención, 2 cabezas KV, dimensión de cabeza 256 |
| Parámetros totales | ~91.163.847.168 (91B) |
| Parámetros activos | ~10B (8 expertos enrutados por token de 216 disponibles) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BF16 en safetensors; no se documentan cuantizaciones GGUF o GPTQ publicadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, BF16) con `model.safetensors.index.json`, `config.json`, tokenizer y `chat_template.jinja`; requiere Transformers ~5.13.0.dev0 |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-122B-A10B (48 capas, 256 expertos enrutados, 10B activos) y aplica dos modificaciones sucesivas. Primero se podaron los expertos enrutados de 256 a 216 por capa manteniendo los expertos sin fusionar. Después, partiendo de Qwen3.5-104b-a10b-LegalReap, se eliminaron las capas 8, 9, 12, 13, 16 y 17 seleccionadas mediante una clasificación sobre un conjunto de calibración legal privado. El checkpoint conserva 42 capas, 216 expertos por capa MoE y 8 expertos activos por token. El vocabulario consta de 248.320 entradas con embedding de 3072 dimensiones.

El ajuste legal original (LegalReap) procede de un fine-tuning del modelo base Qwen3.5 sobre trabajo legal privado, aunque la model card no documenta el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La model card advierte explícitamente que eliminar capas completas puede introducir errores que el pruning de expertos por sí solo no detecta.

## Capacidades
- Generación de texto y razonamiento en inglés, orientada a redacción legal y revisión documental.
- Conversación multi-turno (pipeline text-generation con chat template Jinja).
- Selección entre 216 expertos con 8 activos por token, reduciendo el coste computacional por paso frente al modelo padre.
- No se documentan capacidades de visión, audio ni tool calling específicas en la model card.
- No se documenta un modo "thinking" explícito ni etiquetas think.
- No se documenta soporte de agentes o razonamiento multi-paso más allá de lo sugerido por la mención a "tool choices" en la advertencia de la model card.

## Casos de uso
- Investigación sobre pruning de modelos MoE: el checkpoint permite comparar el efecto de eliminar 6 capas y 40 expertos por capa frente al modelo padre de 104B en tareas legales controladas.
- Experimentos de compresión para hardware propio: PLI Labs publica recetas de serving para hardware propietario, útil para despachos con requisitos de privacidad que quieran evaluar modelos abiertos en servidores locales.
- Redacción asistida de borradores legales: con verificación obligatoria por abogado, el modelo puede generar borradores iniciales que luego se revisan manualmente.
- Resumen de documentos legales extensos: el modelo está entrenado sobre trabajo legal privado (aunque ese dataset no se distribuye).
- Búsqueda de evidencia faltante: la model card sugiere evaluar si el modelo detecta argumentos o citas ausentes, una tarea útil en revisión de contratos y escritos.
- Generación de citas de práctica como apoyo a la formación de abogados junior: igualmente requiere validación humana de todas las citas producidas.
- Evaluación de sobreajuste a dominios legales: al provenir de calibración legal privada, sirve para estudiar efectos de dominio en modelos abiertos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información proporcionada. La model card declara explícitamente que no hay puntuaciones legales publicadas para este checkpoint y advierte que la fluidez puede ocultar errores en citas, resúmenes largos y selección de herramientas.

## Requisitos de hardware
- VRAM estimada en BF16: el repo pesa 182,4 GB, por lo que la inferencia requiere al menos ~190 GB de VRAM sin cuantizar (varias GPUs en paralelo como 3×H100 80GB o 4×A100 80GB).
- En cuantización de 4 bits (no publicada): aproximadamente 45-50 GB, podría servirse en una H100 80GB o en 2×RTX 4090 con tensor parallelism.
- En cuantización de 8 bits (no publicada): aproximadamente 90-95 GB, requiere 2×H100 80GB o 2×A100 80GB.
- GPU recomendadas: H100, A100 80GB, H200. No cabe en una RTX 4090 individual en BF16.
- Opciones de despliegue: Transformers (requerido, config graba Transformers 5.13.0.dev0), vLLM y TGI compatibles con arquitectura Qwen3_5Moe, siempre que el loader mapee las claves `model.language_model` y los pesos de expertos separados. llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles. El modelo activa 8 expertos por token sobre 216, lo que reduce el coste por paso frente al modelo padre de 256 expertos.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas / Expertos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-91b-a10b-LegalReap-Layerdrop6 | ~91B totales, ~10B activos | 42 capas, 216 expertos por capa, 8 activos | No disponible | Apache 2.0 | Público en Hugging Face |
| Qwen3.5-104b-a10b-LegalReap (padre) | ~104B totales, ~10B activos | 48 capas, 216 expertos | No disponible | Apache 2.0 | Público en Hugging Face |
| Qwen3.5-122B-A10B (original) | ~122B totales, ~10B activos | 48 capas, 256 expertos | No disponible | Apache 2.0 | Público en Hugging Face |

La ventaja del checkpoint es la reducción de tamaño (182,4 GB frente a los ~270 GB del original) manteniendo el mismo número de parámetros activos por token. La contrapartida es la posible pérdida de calidad por la eliminación de capas completas, no cuantificada en benchmarks públicos.

## Limitaciones y advertencias
- No hay benchmarks legales publicados: el autor advierte explícitamente de no usar el modelo para asesoramiento sin supervisión.
- Riesgo elevado de errores en citas, resúmenes largos y selección de herramientas; la fluidez no garantiza precisión.
- La eliminación de 6 capas puede introducir errores no detectados por el pruning de expertos.
- Solo inglés documentado; no se garantiza rendimiento multilingüe.
- La calibración para seleccionar las capas eliminadas se hizo con un conjunto legal privado, por lo que el comportamiento fuera del dominio legal no está validado.
- Licencia Apache 2.0: uso comercial permitido, pero con las atribuciones habituales y sin garantías.
- Requiere Transformers ~5.13.0.dev0 y un loader que mapee correctamente las claves `model.language_model` y los pesos de expertos separados; el uso con versiones anteriores puede fallar.
- El modelo no ofrece servicios legales; PLI Labs es una consultoría tecnológica, no un despacho.
- El release excluye intencionalmente datos sensibles (nombres de clientes, asuntos, prompts de calibración, credenciales), pero no hay garantía inherente contra memorización de información legal privada del entrenamiento original.

## Enlaces
- Hugging Face: https://huggingface.co/ProprietaryLegal/Qwen3.5-91b-a10b-LegalReap-Layerdrop6
- Modelo padre: https://huggingface.co/ProprietaryLegal/Qwen3.5-104b-a10b-LegalReap
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Licencia upstream (Apache 2.0): https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE
- Ajustes de pruning: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/qwen35-legal-reap/STACK_AND_SETTINGS.md
- Model card en GitHub: https://github.com/ProprietaryLegal/pli-labs/blob/main/reaps/Qwen3.5-91b-a10b-LegalReap-Layerdrop6/MODEL_CARD.md
- Web PLI Labs: https://proprietarylegal.ai/labs.html
- Investigación: https://proprietarylegal.ai/research/index.html
- GitHub: https://github.com/ProprietaryLegal
- Hugging Face organización: https://huggingface.co/ProprietaryLegal
- Contacto: https://proprietarylegal.ai/contact.html
- Email de contacto técnico: nick@proprietarylegal.com
