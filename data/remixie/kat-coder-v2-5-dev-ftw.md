# remixie/KAT-Coder-V2.5-Dev-FTW

## Resumen

KAT-Coder-V2.5-Dev-FTW es un paquete del fine-tune de codificacion KAT-Coder-V2.5-Dev de Kwaipilot, convertido al formato FTW (FreeToken Weight) para su carga directa en el runtime FreeToken. El modelo original es un fine-tune de Qwen3.6-35B-A3B, una arquitectura Mixture-of-Experts hibrida de 35B parametros totales con aproximadamente 3B activos por token, entrenado con supervisión y aprendizaje por refuerzo para tareas de ingeniería de software agéntica. El repositorio no reclama un nuevo entrenamiento: empaqueta el checkpoint cuantizado NVFP4A16 de sahilchachra en un formato de carga rapida para inferencia local en GPU/CPU heterogeneas.

La relevancia de este modelo radica en su enfoque en codificacion agéntica: está diseñado para actuar autonomamente dentro de repositorios ejecutables reales, no como un simple generador de codigo de un solo turno. El informe tecnico (arXiv:2607.05471) argumenta que el cuello de botella para agentes de codigo mas fuertes es la infraestructura de entrenamiento, no la escala del modelo. La version FTW ofrece una ruta de despliegue alternativa para usuarios de FreeToken, con pesos NVFP4 empaquetados y una ruta de activacion W4A16 en GPU y W4A8 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida (Qwen3.5/3.6-style), 40 capas, 256 expertos enrutados + 1 experto compartido, 8 expertos activos por token |
| Parametros totales | 35B (aproximado) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (group size 16) para pesos de expertos; BF16 para atencion completa, GatedDeltaNet, routers, embeddings y LM head; W4A16 en GPU; W4A8 en CPU |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | FTW (3 shards, 21.3 GiB de datos de tensor); no safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3.6-35B-A3B, una arquitectura híbrida de 40 capas que combina atencion completa (10 capas) con proyecciones GatedDeltaNet / atencion lineal. Kwaipilot realizo un fine-tune con SFT y RL sobre esta base para crear KAT-Coder-V2.5-Dev, centrado en tareas de codificacion y ingenieria de software agéntica. El repositorio FTW no incluye un nuevo entrenamiento: es una conversion del checkpoint cuantizado NVFP4A16 de sahilchak, que a su vez es una cuantizacion data-free, weight-only, del modelo de Kwaipilot.

Durante la conversion a FTW, las proyecciones de atencion completa que estaban cuantizadas en NVFP4 se dequantizaron a BF16 para mantener una representacion uniforme de atencion en FreeToken, mientras que los pesos de los expertos enrutados y el experto compartido permanecen en NVFP4. La ruta de activacion en GPU es W4A16 (pesos FP4 × activaciones BF16) y en CPU W4A8. El modelo soporta razonamiento, codificacion, flujos de trabajo de agente y tool calling a traves del chat template de Qwen.

## Capacidades

- Generacion de codigo y razonamiento: disenado para tareas de ingenieria de software, con soporte de razonamiento multi-step habilitado por defecto en el template.
- Agente de codigo: entrenado para actuar autonomamente dentro de repositorios ejecutables, no solo para generacion de codigo en un solo turno.
- Tool calling: soporta llamadas a herramientas mediante el parser `qwen3_coder` en FreeToken.
- Razonamiento explicito: el modo `thinking` esta habilitado por defecto; se puede desactivar con `enable_thinking: False` en `chat_template_kwargs`.
- Multilingue: soporta ingles y chino.
- Arquitectura MoE hibrida: 8 expertos activos de 256 enrutados, con un experto compartido, lo que reduce el coste de inferencia.

## Casos de uso

- Desarrollo agil de codigo en repositorios reales: el modelo puede actuar como agente que navega, edita y prueba codigo dentro de un repositorio ejecutable, gracias a su entrenamiento con RL en entornos reproducibles.
- Asistente de programacion en IDE: con la API compatible con OpenAI de FreeToken, se puede integrar en editores para completar funciones, refactorizar o escribir tests, con razonamiento explicito opcional.
- Pipeline de CI/CD: el soporte de tool calling permite que el modelo invoque herramientas de build, test o linter dentro de un pipeline de integracion continua.
- Soporte de codigo en entornos con recursos limitados: con solo ~3B parametros activos, cabe en una GPU de 24 GB (como una RTX 4090) en configuracion hibrida GPU/CPU.
- Analisis de codigo legacy: el contexto largo y el modo agente permiten explorar codebases grandes y proponer refactorizaciones o documentar modulos.
- Chat tecnico bilingue: al soportar ingles y chino, puede atender consultas de desarrollo en ambos idiomas, con template de chat de Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El informe tecnico arXiv:2607.05471 describe el marco de entrenamiento, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en los datos entregados.

## Requisitos de hardware

- VRAM estimada: el modelo FTW ocupa 21.3 GiB en disco; en una GPU de 24 GB se selecciono el backend Triton attention y MoE hibrido GPU/CPU, por lo que es viable en tarjetas de 24 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) o superiores; para inferencia completa en GPU sin descarga a CPU, se requeriria mas VRAM (no especificado).
- Compatibilidad con consumer GPU: si, una GPU de 24 GB es suficiente con el modo hibrido GPU/CPU de FreeToken.
- Opciones de despliegue: exclusivamente FreeToken (`.ftw` no es carga con Transformers, vLLM, SGLang, llama.cpp, Ollama o LM Studio). Se sirve con `ft serve --model-path ... --host 127.0.0.1 --port 8000`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de comparacion con otros modelos de codificacion (como DeepSeek-Coder, CodeQwen o StarCoder) en terminos de rendimiento o contexto. Se puede decir que, por su tamano activo (~3B) y su arquitectura MoE, se situa en la categoria de modelos eficientes de codificacion, pero sin datos cuantitativos no es posible una comparativa rigurosa.

## Limitaciones y advertencias

- Formato propietario: los archivos `.ftw` no son safetensors; el modelo solo se puede cargar en FreeToken, no en Transformers, vLLM, SGLang, llama.cpp, Ollama o LM Studio. Para otros runtimes, se debe usar el repositorio upstream.
- Cuantizacion NVFP4: los pesos de los expertos estan en FP4 (E2M1, group size 16), lo que puede afectar a la precision en tareas de alta sensibilidad numerica frente a BF16; el informe no detalla perdida de rendimiento.
- Atencion completa dequantizada: las diez capas de atencion completa se han convertido a BF16 en esta build FTW, lo que aumenta el uso de memoria en comparacion con la version NVFP4 original.
- Sesgos y alucinacion: no hay evaluacion publica de sesgos en la informacion disponible; como modelo de codigo, puede generar codigo incorrecto o con vulnerabilidades si no se valida.
- Limitaciones de idioma: solo ingles y chino; no se garantiza calidad en otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el fine-tune de Kwaipilot tienen sus propias condiciones; se debe verificar el repositorio original para restricciones adicionales.
- Descargas y adopcion: el repositorio tiene 0 descargas y 0 likes, lo que indica que es una build reciente o poco difundida; no hay evidencia de produccion en entornos reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/remixie/KAT-Coder-V2.5-Dev-FTW
- Modelo base (fine-tune original): https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Modelo cuantizado NVFP4A16: https://huggingface.co/sahilchachra/KAT-Coder-V2.5-Dev-NVFP4A16
- Repositorio FreeToken: https://github.com/FlashML-org/FreeToken
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.05471
- Pagina del proyecto KAT-Coder: https://kwaipilot.github.io/KAT-Coder/</think>## Resumen

KAT-Coder-V2.5-Dev-FTW es un empaquetado del modelo de código KAT-Coder-V2.5-Dev de Kwaipilot, convertido al formato FTW (FreeToken Weight) para cargarse directamente en el motor de inferencia FreeToken. El modelo original es un fine-tune de Qwen3.6-35B-A3B, una arquitectura Mixture-of-Experts híbrida de 35B parámetros totales con aproximadamente 3B activos por token, entrenado con SFT y RL para tareas de ingeniería de software agéntica. Este repositorio no reivindica un nuevo entrenamiento: empaqueta el checkpoint cuantizado NVFP4A16 de sahilchachra para que el fine-tune existente sea usable en FreeToken.

La relevancia del modelo reside en su enfoque en codificación agéntica: está diseñado para actuar autónomamente dentro de repositorios ejecutables, no como un generador de código de un solo turno. El informe técnico (arXiv:2607.05471) sostiene que el cuello de botella para agentes de código más capaces es la infraestructura de entrenamiento, no la escala del modelo. Esta versión FTW ofrece una vía de despliegue local con cuantización NVFP4 y rutas de activación W4A16 en GPU y W4A8 en CPU.
