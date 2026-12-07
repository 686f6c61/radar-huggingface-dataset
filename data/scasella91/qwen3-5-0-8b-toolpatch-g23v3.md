# scasella91/Qwen3.5-0.8B-toolpatch-g23v3

## Resumen
Qwen3.5-0.8B-toolpatch-g23v3 es un checkpoint derivado de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) publicado por el usuario scasella91. No se trata de un fine-tuning convencional ni de un modelo entrenado desde cero: es un artefacto de interpretabilidad mecanicista que aplica una única edición cerrada de pesos sobre el modelo base, sin ningún paso de gradiente. Concretamente, se reutilizan dos neuronas casi muertas de la última capa MLP (layer 23) para instalar una lectura con compuerta que hace que el modelo responda `NO_TOOL` ante peticiones de explicación y `NEED_CLARIFICATION` cuando falta un argumento obligatorio, en lugar de emitir un `<tool_call>` con un argumento inventado.

El modelo conserva la arquitectura, el tokenizador, la plantilla de chat y la torre de visión del base, de modo que todas sus capacidades originales permanecen intactas byte a byte salvo en tres tensores. El cambio afecta a 6.142 entradas BF16 (0,00082 % de los 752 M de parámetros del modelo de texto) en `gate_proj`, `up_proj` y `down_proj` de la capa 23. El checkpoint pesa 873.438.784 parámetros totales y ocupa 1,8 GB en el repositorio.

Su relevancia es doble: por un lado, demuestra que es posible corregir un comportamiento indeseado (alucinación de argumentos en tool calling) mediante programación en espacio de pesos en lugar de RLHF o fine-tuning; por otro, sirve como caso de estudio reproducible de interpretabilidad mecanicista, con vectores, especificaciones y script de aplicación incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (hereda la de Qwen3.5-0.8B); edición sobre la MLP de la capa 23 |
| Parametros totales | 873.438.784 (safetensors); 752 M corresponden al modelo de texto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); incluye `g23v3.npz`, `g23v3.vectors.npz` y `g23v3.spec.json` |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repo | 1,8 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only con torre de visión, del que este checkpoint hereda todos los componentes sin modificar. La intervención se concentra en la MLP de la capa 23 (`model.language_model.layers.23.mlp`), con dimensión de entrada d = 1024 y dimensión oculta 3584. Se seleccionan dos neuronas (índices 3468 y 3421) y se reescriben sus filas en `gate_proj` y `up_proj`, así como sus columnas en `down_proj`, siguiendo una formulación cerrada basada en diferencia de medias, ortogonalización y mínimos cuadrados sobre activaciones capturadas.

Las ecuaciones emplean una característica `s` (petición de explicación, extraída en la capa residual 18 con d′ ≈ 10–14 en capas 12–16), una característica `r` (aclaración frente a respuesta, capa 14 con d′ ≈ 10 en capas 8–13), y términos de compuerta `c` y `c₂` que cierran la SiLU en el primer token de prompts sin herramientas y en cada posición generada, de modo que la lectura solo se activa en el token de decisión de un prompt con herramientas. Las direcciones de salida `u_AB` y `u_NE − u_NO` se calculan como mínima norma en el espacio residual pre-final-norm, con efecto unitario sobre los logits de `NO`, `NE` y `<tool_call>` y −0,5 sobre los arranques de prosa `I`, `To`, `The`, y efecto nulo sobre 39 tokens competidores. No hay RLHF, DPO ni ningún paso de entrenamiento supervisado: todo el cambio se computa en forma cerrada.

## Capacidades
- Generación de texto y razonamiento propios del modelo base Qwen3.5-0.8B, sin alteración.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión intacta.
- Tool calling con un comportamiento corregido: ante peticiones de explicación responde `NO_TOOL` y ante argumentos obligatorios ausentes responde `NEED_CLARIFICATION`, en lugar de inventar el argumento.
- Decodificación autoregresiva estándar con plantilla de chat nativa y bloque `<tools>`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de ejecución en Apple Silicon mediante MLX (tag `mlx`).
- Modo thinking desactivado en la evaluación (`enable_thinking=False`); no se documenta comportamiento con thinking activo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Investigación en interpretabilidad mecanicista: el repositorio incluye vectores, especificaciones y el script `apply_g23v3.py`, lo que permite reproducir la edición desde el checkpoint base y verificar los hashes SHA-256 de cada tensor. Es adecuado como material didáctico y como plantilla para experimentos de programación en espacio de pesos.
- Agentes con tool calling en entornos controlados: el modelo puede integrarse en un pipeline de agentes donde sea preferible abstenerse (`NO_TOOL`) o pedir aclaración (`NEED_CLARIFICATION`) antes que ejecutar una herramienta con argumentos inventados, reduciendo el riesgo de efectos secundarios no deseados.
- Validación de pipelines de herramientas: sirve para probar el comportamiento de un orquestador ante respuestas de abstención y aclaración, verificando que el sistema gestiona correctamente esos flujos alternativos.
- Despliegue ligero en Apple Silicon: con 873 M de parámetros y pesos BF16, cabe en equipos con memoria unificada modesta y se puede ejecutar con MLX para prototipos locales de asistentes con herramientas.
- Educación y divulgación: el modelo ilustra de forma tangible cómo una característica latente (petición de explicación) puede conectarse a una salida concreta mediante una edición quirúrgica, útil en cursos de mecánica interna de transformers.
- Experimentos de ablación y comparación: al ser byte-idéntico al base salvo en tres tensores, permite comparar directamente el comportamiento del base y del parcheado sobre el mismo prompt, aislando el efecto de la edición.
- Evaluación de robustez de asistentes multimodales: aunque la edición no se evaluó con entradas de visión, el checkpoint conserva la torre visual y puede usarse para estudiar la interacción entre la lectura instalada y las entradas de imagen en experimentos exploratorios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks públicos (BFCL, MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica explícitamente que la edición se evaluó solo en un benchmark sintético de herramientas generado por campaña (familias de herramientas inertes, dos funciones confundibles por prompt, notas distractoras), bajo un protocolo fijo: plantilla de chat oficial con bloque `<tools>`, un único system prompt que instruye los literales `NO_TOOL` y `NEED_CLARIFICATION`, `enable_thinking=False`, decodificación greedy, ≤ 128 tokens nuevos y MLX en Apple Silicon en BF16. No se han publicado métricas numéricas de ese benchmark en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: en torno a 1,8 GB de pesos más overhead de activaciones y caché KV; el tamaño del repositorio (1,8 GB) es una referencia práctica.
- Cuantizaciones: no se documentan tipos de cuantización para este checkpoint; al ser un artefacto de investigación en BF16, no se garantiza que las herramientas de cuantización estándar preserven el efecto de la edición.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer con ≥ 4 GB de VRAM podría alojar los pesos en BF16, aunque no se ha validado el efecto del parche en CUDA.
- Apple Silicon: la evaluación se realizó en MLX (BF16) sobre Apple Silicon, por lo que este es el entorno de referencia documentado.
- Opciones de despliegue: transformers (librería declarada), MLX (tag) y endpoints compatibles; no se documenta soporte verificado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-toolpatch-g23v3 | 873 M | no disponible | Edición cerrada de pesos sobre Qwen3.5-0.8B para tool calling | apache-2.0 | Hugging Face (63 descargas) |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | Modelo base multimodal sin edición | apache-2.0 | Hugging Face |
| Alternativas de tool calling de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada, por lo que la comparación se limita a la relación con el modelo base.

## Limitaciones y advertencias
- El efecto de la edición solo se ha medido en un benchmark sintético y bajo un protocolo muy concreto; no se ha evaluado en BFCL ni en otros benchmarks públicos de tool calling.
- No se ha evaluado el uso multi-turno de herramientas, ni otros system prompts (salvo una variante "concise"), ni otros ajustes de decodificación, ni entradas de visión.
- El cambio depende de instrucciones literales en el system prompt (`NO_TOOL`, `NEED_CLARIFICATION`); fuera de ese protocolo el comportamiento no está caracterizado.
- Riesgo de alucinación: la edición corrige un caso específico (argumentos inventados en peticiones de explicación o con argumentos ausentes), pero no elimina la alucinación general del modelo base.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Longitud de contexto: no disponible.
- Restricciones de licencia: apache-2.0, con enlace a la licencia del modelo base; se permite uso comercial conforme a esa licencia, pero el autor recomienda tratar el checkpoint como artefacto de interpretabilidad, no como mejora de propósito general.
- Al ser una edición en BF16 sobre tres tensores concretos, cualquier cuantización posterior puede degradar o anular el efecto del parche; no hay validación documentada al respecto.
- El modelo se distribuye con 0 likes y 63 descargas en el momento de la consulta, lo que refleja un uso muy limitado y poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/scasella91/Qwen3.5-0.8B-toolpatch-g23v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del proyecto (código, datos, ledger de experimentos y write-up): https://github.com/scasella/qwen3.5-toolpatch
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
