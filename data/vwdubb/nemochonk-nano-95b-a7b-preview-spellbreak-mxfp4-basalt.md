# vwdubb/NemoChonk-Nano-95B-A7B-Preview-Spellbreak-MXFP4-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Spellbreak-MXFP4-Basalt es un empaquetado en formato `.basalt` del modelo NemoChonk-Nano-95B-A7B-Preview-uncensored de Spellbreak, generado por el usuario vwdubb mediante el conversor oficial `jesdga95/basalt` (motor v0.10.0, arquitectura `mistral5`). Se trata de un modelo MoE multimodal de 95.000 millones de parámetros totales con 7.000 millones activos (A7B), cuantizado en MXFP4 para los expertos enrutados y MXFP8/BF16/F32 para los tensores densos, con un tamaño de repositorio de 59,2 GB.

El modelo deriva de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y sobre él Spellbreak aplicó un ajuste fino únicamente en las 160 proyecciones de atención de texto (`wq`, `wk`, `wv`, `wo` en 40 capas de atención), manteniendo el resto de los 60.701 tensores —los 512 expertos MXFP4 enrutados por capa MoE, expertos compartidos, routers, el codificador de visión Pixtral, los borradores MTP, embeddings y normas— bit a bit idénticos al modelo original.

Su relevancia radica en que ofrece una ventana de contexto de hasta 1.048.576 tokens, capacidades multimodales (visión mediante Pixtral), decodificación especulativa integrada mediante MTP drafters y niveles de esfuerzo de razonamiento configurables (`low`/`high`/`max`), todo empaquetado en un único archivo `.basalt` de 59,2 GB con verificación SHA-256 de todas las secciones. La variante "uncensored" de Spellbreak elimina las restricciones de contenido del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`mistral5`), con codificador de vision Pixtral y MTP drafters |
| Parametros totales | 95B (aproximado, segun el nombre del modelo) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, 46,2 GiB) y MXFP8/BF16/F32 (tensores densos, 8,9 GiB); cache KV en fp8 (nativo) o int8 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | `.basalt` (pack unico de 59.214.119.854 bytes; 8 secciones: `experts`, `experts.layout`, `gguf`, tokenizer, meta) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE (Mixture of Experts) con 95B parámetros totales y 7B activos, arquitectura identificada como `mistral5`. Cada capa MoE contiene 512 expertos enrutados en formato MXFP4, además de expertos compartidos y routers. El modelo incorpora un codificador de visión Pixtral para entrada de imágenes y MTP drafters (Multi-Token Prediction) integrados en el propio release, lo que habilita decodificación especulativa sin necesidad de un drafter separado (`--drafter`).

El linaje de entrenamiento parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Sobre esa base, Spellbreak produjo una variante "uncensored" mediante un ajuste fino que solo modificó las 160 proyecciones de atención de texto en 40 capas; el resto de los 60.701 tensores permanecen idénticos bit a bit al modelo original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La cuantización a MXFP4/Basalt la realiza vwdubb con el conversor oficial, verificado con `convert.py --verify` (todas las secciones SHA-256 correctas; 1.048 tensores gguf comparados byte a byte).

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Capacidades multimodales: entrada de imágenes mediante el codificador de visión Pixtral (`--vision dynamic`).
- Decodificación especulativa nativa mediante MTP drafters integrados en el release.
- Ventana de contexto de hasta 1.048.576 tokens, apta para documentos y conversaciones muy largos.
- Variante "uncensored": sin las restricciones de contenido del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada (solo se documentan los niveles de esfuerzo).

## Casos de uso

- Análisis de documentos extensos: con hasta 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes legales o bases de código enteras en una sola pasada sin fragmentación.
- Procesamiento de documentos con imágenes: el codificador Pixtral permite extraer información de capturas, escaneos y diagramas combinados con texto largo en el mismo prompt.
- Generación de código en pipelines: la combinación de MoE con 7B activos y decodificación especulativa MTP reduce la latencia por token, adecuada para asistencia de código interactiva.
- Investigación sobre modelos sin censura: la variante uncensored de Spellbreak permite estudiar el comportamiento del modelo sin las restricciones de contenido del base, útil en evaluación de alineamiento y seguridad.
- Despliegue en una sola GPU de gama alta: el pack de 59,2 GB en MXFP4 cabe en una tarjeta con 80 GB de VRAM (A100/H100), simplificando la infraestructura frente a modelos de 95B en BF16.
- Razonamiento de alto esfuerzo en tareas complejas: los niveles `low`/`high`/`max` permiten ajustar el coste computacional según la dificultad de la tarea, desde consultas rápidas hasta problemas de razonamiento profundo.
- Servicio con caché KV en fp8/int8: la caché KV cuantizada permite mantener contextos muy largos con menor huella de memoria, útil en atención al cliente multi-turno con historial extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 59,2 GB en disco (46,2 GiB de expertos MXFP4 + 8,9 GiB de tensores densos), por lo que se necesita aproximadamente 60 GB de VRAM para cargar los pesos, más la caché KV (en fp8 o int8, según configuración) y los buffers de activación.
- GPU recomendadas: A100 80 GB o H100 80 GB para carga en una sola tarjeta; el motor admite `--gpu-mode split` para repartir entre varias GPU (no hay modo peer).
- GPU de consumo: no cabe en tarjetas consumer de 24 GB (RTX 4090) ni de 48 GB en configuración estándar, dado el tamaño de 59,2 GB del pack.
- Opciones de despliegue: `basalt serve --model <archivo>.basalt` con motor Basalt ≥ 0.10.0 (`mistral5`). Para visión, `--vision dynamic`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP drafters integrados y los 7B parámetros activos reducen el coste por token frente a un modelo denso de 95B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Spellbreak-MXFP4-Basalt | 95B totales / 7B activos (MoE) | 1.048.576 | Si (Pixtral) | Mistral 5 Ecosystem Open-Weight | `.basalt` (MXFP4 + MXFP8/BF16/F32) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (MoE) | No disponible | Si (Pixtral) | Mistral 5 Ecosystem Open-Weight | Checkpoint Mistral consolidado |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | 95B totales / 7B activos (MoE) | No disponible | Si (Pixtral) | No disponible | Checkpoint Mistral consolidado |

La diferencia principal entre las tres variantes es el empaquetado y el ajuste: el modelo de vwdubb es una cuantización MXFP4 en formato `.basalt` del fine-tune uncensored de Spellbreak, mientras que el base de Mistral y el uncensored de Spellbreak se distribuyen como checkpoints consolidados. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una variante uncensored, es previsible que el modelo no aplique filtros de contenido, lo que aumenta el riesgo de generar material inapropiado o dañino.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: la ventana de contexto es de hasta 1.048.576 tokens, pero no se documenta el rendimiento efectivo en contextos extremos ni los idiomas soportados.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License, heredada del modelo base; debe revisarse el `LICENSE.md` incluido antes de cualquier uso comercial. El autor declara no estar afiliado a Spellbreak ni a Mistral AI.
- Caveats para producción: el modelo requiere el motor Basalt ≥ 0.10.0 y no se menciona compatibilidad con otros runtimes (vLLM, llama.cpp, Ollama, TGI); el despliegue en una sola GPU exige al menos 60 GB de VRAM; la variante uncensored no es adecuada para aplicaciones con requisitos de moderación de contenido; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/vwdubb/NemoChonk-Nano-95B-A7B-Preview-Spellbreak-MXFP4-Basalt
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo fuente (Spellbreak uncensored): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Conversor Basalt: https://github.com/jesdga95/basalt
