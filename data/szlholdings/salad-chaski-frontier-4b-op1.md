# SZLHOLDINGS/salad-chaski-frontier-4b-op1

## Resumen

`salad-chaski-frontier-4b-op1` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3.5-4B`. No se distribuye como modelo completo, sino como un conjunto de pesos delta que deben cargarse junto con el modelo base mediante la librería `peft`. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no los del modelo subyacente.

La model card lo describe como un artefacto histórico de la línea "frontier" del estate de SZLHOLDINGS, ya superado por una línea posterior, y con cero descargas públicas en el momento de la auditoría interna (2026-12-06). Los puntos de control disponibles se encuentran en las subcarpetas `final/`, `ckpt/step_87/`, `ckpt/step_175/` y `ckpt/step_262/`; una llamada sobre la raíz del repositorio falla porque el adaptador no está en el nivel superior. La verificación operativa registrada se ejecutó en CPU con precisión `bfloat16` y produjo una generación trivial ("Thinking Process:\n\n1.  **"), sin evidencias publicadas de calidad, benchmarks ni datos de entrenamiento.

Su relevancia es limitada fuera del ecosistema del autor: se trata de un adaptador interno con licencia Apache 2.0, útil únicamente como ejemplo de integración PEFT sobre Qwen3.5-4B o como trazabilidad de linaje dentro del estate de SZLHOLDINGS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el adaptador ocupa ~0,1 GB; el modelo base Qwen3.5-4B no se distribuye en este repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B, no especificada en la card) |
| Tipos de cuantizacion | No disponible (la verificación registrada usa `bfloat16` en CPU) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter; subcarpetas `final/`, `ckpt/step_87/`, `ckpt/step_175/`, `ckpt/step_262/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA (la librería declarada es `peft` y el tag `szl-kind:adapter` lo confirma) pensado para inyectarse sobre `Qwen/Qwen3.5-4B`. La arquitectura subyacente corresponde, por tanto, a la del modelo base de Qwen, de la que no se aportan detalles en la card. El adaptador se distribuye en cuatro puntos de control (`ckpt/step_87/`, `ckpt/step_175/`, `ckpt/step_262/` y `final/`), lo que sugiere un entrenamiento por pasos con checkpoints intermedios, pero no se documenta el número total de pasos, la tasa de aprendizaje, el rango LoRA, los módulos objetivo ni la composición del dataset.

No hay información sobre volumen de tokens de entrenamiento, uso de RLHF, DPO u otras técnicas de alineamiento. La única evidencia operativa registrada es una prueba de carga y generación ejecutada en CPU el 2026-12-08 (recibo `2026-12-08T03:08:45Z`, auditoría `lap108`), con `dtype="bfloat16"`, que produjo la cadena de salida `'Thinking Process:\n\n1.  **'`. Se realizó un escaneo de secretos sobre todos los ficheros de texto y el historial git completo con cero hallazgos. Tras el entrenamiento no figura ninguna innovación técnica adicional (no se menciona decodificación especulativa, atención lineal ni mecanismos híbridos).

## Capacidades

- Generación de texto condicionada por el adaptador sobre el modelo base Qwen3.5-4B.
- La salida de ejemplo registrada en la auditoría comienza con una estructura de razonamiento ("Thinking Process"), lo que sugiere que el adaptador fue entrenado con datos con etiquetas think, pero no hay documentación que confirme capacidades de razonamiento específicas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas declarados como "no disponibles".
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- Capacidad de carga en CPU con `bfloat16` verificada; el propio autor advierte que la llamada sobre la raíz del repositorio falla y es obligatorio especificar `subfolder`.

## Casos de uso

- Integración de referencia para PEFT sobre Qwen3.5-4B: sirve como plantilla reproducible para cargar adaptadores LoRA alojados en subcarpetas usando `PeftModel.from_pretrained` con el parámetro `subfolder`.
- Trazabilidad y auditoría interna del estate SZLHOLDINGS: el repositorio incluye recibos de auditoría (`lap105`, `lap108`), escaneo de secretos e indexación en `command-bridge`, lo que lo hace útil como artefacto de gobernanza y linaje.
- Evaluación comparativa de checkpoints (`ckpt/step_87/`, `ckpt/step_175/`, `ckpt/step_262/`, `final/`): permite al equipo del autor o a terceros reproducir la curva de entrenamiento por pasos siempre que se disponga del dataset original (no publicado).
- Pruebas de carga PEFT en CPU: el recibo de verificación demuestra que el adaptador puede cargarse sin GPU, útil para validar pipelines de CI que comprueben la integridad de adaptadores sin necesidad de hardware acelerado.
- Base para experimentos de razonamiento sobre Qwen3.5-4B: la salida con etiquetas think sugiere que el adaptador puede ser punto de partida para investigaciones sobre decodificación con razonamiento explícito, aunque sin métricas que lo respalden.
- Ejemplo didáctico de gestión de repositorios LoRA con checkpoints en subcarpetas: ilustra buenas prácticas de organización de artefactos PEFT y de documentación de procedencia (licencia Apache 2.0 incluida).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende íntegramente del modelo base `Qwen/Qwen3.5-4B`. En `bfloat16` (16 bits por parámetro) el peso del modelo base ronda los 8 GB solo en pesos, más el overhead de activaciones y KV cache; en cuantización de 4 bits podría bajar a ~2,5-3 GB, aunque no se documenta compatibilidad con cuantización de este adaptador.
- GPU recomendadas: no especificadas por el autor. Por tamaño del base (4B), encajaría en GPUs con 8-16 GB de VRAM (RTX 3060/4060 Ti 16 GB, RTX 3080/4070) en `bfloat16` para inferencia, y en A10/L4/A100 para despliegue más cómodo.
- Cabe en consumer GPU: sí, presumiblemente bajo el mismo supuesto de que el modelo base Qwen3.5-4B corresponda a 4B parámetros; el adaptador por sí solo ocupa ~0,1 GB.
- Opciones de despliegue: la card documenta únicamente carga con `transformers` + `peft`. No se menciona vLLM, llama.cpp, Ollama, TGI ni conversión a GGUF.
- Latencia y throughput: no disponibles. La única métrica operativa registrada es que la carga y generación se ejecutó en CPU, sin tiempos comunicados.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (adaptadores PEFT o fine-tunes específicos sobre Qwen3.5-4B publicados por terceros) con los que establecer una comparativa fiable.

## Limitaciones y advertencias

- Varianza de documentación: la card contiene dos bloques de procedencia con referencias a modelos base distintos. El quickstart menciona `Qwen/Qwen3.5-4B`, pero el ejemplo añadido el 2026-12-21 en la sección "How to load this adapter" muestra `Qwen/Qwen3.5-9B` con el comentario "use the base id recorded in adapter_config.json". Es imprescindible leer `adapter_config.json` antes de cargar el modelo base correcto.
- La card marca el artefacto como "historical/superseded frontier artifact": no es la versión vigente de la línea frontier de SZLHOLDINGS.
- Cero descargas públicas y cero "likes" en el momento de la consulta; el propio autor indica que se trata de un artefacto interno del estate.
- Sin datos de entrenamiento, tamaño de dataset ni evaluación de calidad: no hay forma de verificar que el adaptador aporte mejoras sobre el modelo base.
- Generación de ejemplo trivial ("Thinking Process:\n\n1.  **"): sugiere que el adaptador no ha sido validado en tareas reales fuera del recibo de verificación.
- Riesgo de alucinación: heredado del modelo base, no evaluado por el autor.
- Idiomas soportados no declarados: no es posible asumir soporte multilingüe más allá de lo que ofrezca Qwen3.5-4B.
- La carga sobre la raíz del repositorio falla; hay que especificar `subfolder`.
- El escaneo de secretos y la auditoría son declaraciones del propio autor, no verificables de forma independiente a partir de la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador se publica dentro de un marco de gobernanza interna ("measured truth doctrine", "SZLHOLDINGS estate asset") sin garantías explícitas para producción.
- Estado de la model card: contiene notas editoriales e instrucciones dirigidas al propio autor ("use the base id recorded in adapter_config.json"), lo que indica un proceso de documentación automatizado y no revisado exhaustivamente.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-4b-op1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organización GitHub: https://github.com/szl-holdings
- Referencias internas de auditoría citadas en la card (no enlazadas): `SZLHOLDINGS/wave-logs`, `lap105`, `lap108`, `mesh/2026-12-06/ouroboros/lap105-model-audit/`
- Recibo de verificación CPU: `2026-12-08T03:08:45Z` (lap108)
