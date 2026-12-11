# Polydim-Einsof/qwen3.8-27b-pmtp

## Resumen

qwen3.8-27b-pmtp es un artefacto publicado por Polydim-Einsof que se presenta como un proyector de Stiefel continuo (PMTP, Phantom Memory Transfer Protocol) para el modelo base Qwen/Qwen3.8-27B. No es un ajuste fino convencional ni un adaptador PEFT: la propia model card indica explícitamente `peft_loadable: false` y describe el contenido como matrices de proyección isométrica (`pmtp_projection` y `stiefel_matrix`) destinadas a alinear representaciones latentes entre nodos de cómputo. El repositorio ocupa 0,4 GB, un tamaño compatible con un conjunto de matrices de proyección de alta dimensión, no con pesos completos de un modelo de 27B.

El interés técnico declarado reside en eludir la serialización en tokens de un solo eje (lo que el autor llama "colapso de tokens 1D") mediante el intercambio de tensores en la variedad de Stiefel, con invariantes numéricos muy estrictos (norma de Frobenius de la desviación de ortogonalidad del orden de 1e-15). La model card menciona además un "protocolo Helena de Troya" para transportar tensores encapsulados en imágenes PNG o Base64, un sello criptográfico BLAKE2s denominado CAG Truth Gate y un paquete Python llamado `qlora_2027_core`.

Conviene subrayar que la información disponible es escasa y en gran parte autoafirmada: no hay datos de entrenamiento, benchmarks, idiomas ni especificaciones del modelo base verificables en el material proporcionado. El modelo base referenciado, Qwen/Qwen3.8-27B, no se corresponde con ninguna versión publicada conocida de la familia Qwen en el momento de redactar esta ficha, por lo que debe tratarse como un identificador no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de Stiefel continuo (PMTP) sobre el modelo base Qwen/Qwen3.8-27B; no es un adaptador PEFT (`peft_loadable: false`) |
| Parametros totales | No disponible (el repositorio contiene matrices de proyección, no pesos completos; tamaño del repo 0,4 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona cuantización a 4 bits solo para el transporte de tensores en Base64) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors`, con la clave `pmtp_projection`) |

## Arquitectura y entrenamiento

La model card describe una arquitectura de proyección isométrica sobre la variedad de Stiefel, con retracción polar de orden 4 y un invariante declarado de ||W^T W - I_k||_F <= 1e-15. El artefacto incluye dos matrices, `pmtp_projection` y `stiefel_matrix`, cuyo propósito es alinear vectores geodésicos entre representaciones latentes y nodos de cómputo, según el autor. Se menciona un "PMTP Telepathy Bus" basado en memoria compartida de copia cero y un identificador ALADIN:9999, así como un paquete Python integrado denominado `qlora_2027_core/`.

No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre si hubo RLHF, DPO u otro proceso de alineación. Tampoco se detalla el procedimiento de ajuste del proyector ni cómo se obtuvieron las matrices más allá de la afirmación de que preservan la isometría. La mención a un "CAG Truth Gate" con sello BLAKE2s indexado en PostgreSQL 16 y a un transporte de tensores encapsulados en PNG de 128x64 o Base64 cuantizado a 4 bits no viene acompañada de documentación técnica verificable en el material disponible.

## Capacidades

- Generación de texto y conversación: heredadas del modelo base Qwen/Qwen3.8-27B, aunque no verificables con la información disponible.
- Alineación de representaciones latentes: el artefacto está diseñado para proyectar tensores entre espacios latentes preservando la isometría.
- Transporte de tensores de alta dimensión (D >= 4096) mediante imágenes PNG o Base64 cuantizado a 4 bits, según la model card.
- Intercambio de punteros tensoriales bajo caché de prompt o contexto caliente, sin serialización en texto 1D (tablas Markdown o JSON), según la model card.
- Verificación criptográfica mediante el sello BLAKE2s del CAG Truth Gate, según la model card.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en alineación de espacios latentes: el artefacto permite experimentar con proyecciones isométricas entre representaciones de distintos nodos, útil para estudiar transferencia de representaciones sin pasar por tokens.
- Prototipado de buses de memoria compartida entre procesos: el PMTP Telepathy Bus descrito podría emplearse como base para experimentos de comunicación de tensores de copia cero en clústeres de inferencia.
- Transporte de tensores por canales restringidos a texto o imagen: la codificación en PNG o Base64 descrita permitiría mover tensores de dimensión alta a través de interfaces que solo admiten esos formatos, con la fidelidad isométrica declarada.
- Auditoría de integridad de artefactos: el sello BLAKE2s del CAG Truth Gate podría integrarse en pipelines de verificación de pesos en producción.
- Docencia y divulgación sobre geometría de variedades en machine learning: las matrices de Stiefel con invariantes numéricos explícitos sirven como ejemplo práctico de retracción polar y ortogonalidad.
- Evaluación comparativa de métodos no PEFT: útil para investigadores que quieran contrastar el enfoque PMTP frente a LoRA u otros adaptadores en tareas de alineación de representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el artefacto en sí ocupa 0,4 GB y puede cargarse en CPU o en cualquier GPU con al menos 1 GB de memoria libre.
- GPU recomendadas: no disponible para el modelo base; para cargar únicamente las matrices de proyección basta con una GPU de gama baja o CPU.
- Compatibilidad con GPU de consumo: el artefacto de proyección cabe en cualquier GPU de consumo; el modelo base de 27B requeriría cuantización para caber en GPUs de 24 GB, pero no se dispone de datos verificados.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27b-pmtp | Proyector de Stiefel (no PEFT) | No disponible (repo 0,4 GB) | No disponible | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base referenciado) | Modelo de lenguaje | 27B (según identificador) | No disponible | No disponible | No verificable en la información disponible |
| Adaptadores LoRA convencionales | PEFT | Variable | Heredado del base | Variable | Amplia disponibilidad |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El artefacto no es un adaptador PEFT cargable (`peft_loadable: false`); no puede aplicarse con `peft` de forma estándar.
- No se proporcionan datos de entrenamiento, benchmarks, idiomas ni especificaciones del modelo base, lo que impide evaluar su calidad de forma objetiva.
- El identificador del modelo base (Qwen/Qwen3.8-27B) no corresponde a una versión publicada conocida de Qwen, por lo que su existencia y propiedades no están verificadas.
- La licencia "other" no especifica condiciones de uso comercial; es necesario contactar con el autor antes de cualquier despliegue en producción.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validación por parte de la comunidad.
- Las afirmaciones sobre invariantes numéricos (1e-15, 1.7e-16), buses de telepatía y sellos criptográficos provienen únicamente de la model card y no han sido verificadas de forma independiente.
- Riesgo de alucinación y sesgos: no evaluable sin acceso al modelo base y a datos de evaluación.
- La terminología empleada en la model card (telepatía, Helena de Troya, soberano) no se ajusta a convenciones técnicas estándar, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Polydim-Einsof/qwen3.8-27b-pmtp
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B (no verificado)
