# TheShellMaster/cypher-Qwen4-35B-A3B-abliterated

## Resumen

cypher-Qwen4-35B-A3B-abliterated es una republicación de pesos en formato GGUF de un modelo derivado de la familia Qwen4, concretamente una variante de 35B con arquitectura Mixture of Experts (MoE) que activa aproximadamente 3B parámetros por token. El autor, TheShellMaster, lo distribuye como el backend que utiliza su agente OpenCode llamado Cypher, pensado para ejecutarse en entornos gratuitos de GPU como Kaggle (2x T4) y Google Colab (T4) mediante llama-server.

El modelo original ha sido sometido a un proceso de *abliteration*, una técnica de modificación de pesos que elimina o atenúa las direcciones de activación asociadas a rechazos de contenido, dando lugar a una variante "uncensored". La republicación no introduce cambios respecto a la fuente SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, que a su vez deriva del Qwen4-35B-A3B base.

La relevancia de esta ficha radica en que documenta un artefacto de inferencia práctica: pesos cuantizados en Q4_K_XL (Unsloth Dynamic) con un proyector multimodal en BF16, empaquetados en dos shards y listos para llama.cpp. No obstante, la información pública disponible es mínima y muchos datos técnicos del modelo base no están confirmados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, derivada de Qwen4-35B-A3B (detalles no disponibles) |
| Parametros totales | 56.376.690.560 (según safetensors); la nomenclatura indica 35B-A3B |
| Parametros activos | ~3B por token (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_XL (Unsloth Dynamic); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards) + mmproj BF16 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna más allá de la nomenclatura del nombre, que sugiere una arquitectura MoE con 35B parámetros totales y 3B activos. El conteo real de parámetros en safetensors (56.376.690.560) no coincide con la etiqueta "35B", lo que puede deberse a la inclusión del proyector multimodal, a parámetros de embeddings no activos o a una discrepancia en la nomenclatura del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

El proceso de *abliteration* aplicado al modelo original modifica los pesos para reducir la tendencia a rechazar peticiones, típicamente mediante la proyección ortogonal de la dirección de rechazo en las capas de atención. No se detalla en la información proporcionada la metodología exacta empleada por los autores originales. La cuantización Q4_K_XL es una variante dinámica de Unsloth que asigna distintos bits por capa para preservar calidad en las capas más sensibles.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a uso como agente.
- Razonamiento y resolución de tareas de codificación, dado el uso declarado como agente OpenCode.
- Capacidades multimodales: la presencia de `mmproj-BF16.gguf` indica soporte de entrada de imágenes (visión), aunque no se detalla el alcance.
- Modo "uncensored" por abliteration: menor tasa de rechazos ante peticiones que el modelo base rechazaría.
- Integración con llama.cpp mediante `llama-server` con flag `--jinja` (plantillas de chat) y `-fa on` (flash attention).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- No se confirma soporte explícito de tool calling, function calling ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Agente de codificación local: el modelo está empaquetado específicamente para el agente OpenCode de TheShellMaster, por lo que su uso natural es la asistencia en edición de código dentro de un flujo agéntico sobre llama-server.
- Ejecución en GPUs gratuitas de Kaggle y Colab: la cuantización Q4_K_XL y el tamaño de 37,1 GB permiten desplegarlo en configuraciones de 2x T4 (32 GB) con offloading parcial, según declara el autor.
- Experimentación con modelos sin censura: útil para investigación sobre alineación, sesgos y comportamiento de modelos abliterated en entornos controlados.
- Procesamiento de imágenes con texto: el proyector multimodal BF16 permite tareas de descripción de imágenes o extracción de información visual, aunque el alcance no está documentado.
- Prototipado de asistentes conversacionales: la licencia Apache 2.0 facilita su uso en pruebas internas y demos sin restricciones comerciales.
- Evaluación comparativa de cuantizaciones: al ser una republicación de una cuantización Unsloth Dynamic, sirve para medir la degradación de calidad frente al modelo original en tareas de código y razonamiento.
- Despliegue en infraestructura propia con llama.cpp: el formato GGUF y la estructura en dos shards permiten servirlo en CPU o GPU mixtas sin depender de frameworks propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 37,1 GB en Q4_K_XL; la inferencia completa requiere aproximadamente esa cifra más overhead de contexto. Con offloading parcial puede ejecutarse en 2x T4 (32 GB) según el autor.
- GPU recomendadas: T4 (x2) validadas por el autor; para inferencia completa sin offloading se necesitarían GPUs con 40-48 GB o más (A100 40GB, A6000, H100).
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar el modelo completo en VRAM, pero sí con offloading parcial a RAM del sistema; el rendimiento dependerá del ancho de banda.
- Opciones de despliegue: llama.cpp / llama-server (validado por el autor con `--jinja -ngl 99 -fa on`), Ollama (importando el GGUF), y potencialmente otros runtimes compatibles con GGUF.
- Latencia y throughput: no disponibles. En 2x T4 con offloading se espera throughput bajo, adecuado para uso interactivo más que para producción de alto volumen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cypher-Qwen4-35B-A3B-abliterated | 56,4B (safetensors); ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_XL + mmproj | Republicación abliterated, multimodal |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | mismo modelo base | no disponible | Apache 2.0 | GGUF | Fuente directa de esta republicación |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | safetensors | Modelo original sin abliteration |
| Otros MoE abliterated de tamaño similar | variable | variable | variable | GGUF | No disponible comparación directa con benchmarks |

La comparación con benchmarks no es posible porque no se han publicado resultados en la información disponible.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado sin filtro. No es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo elevado de alucinación: no hay datos de evaluación que confirmen la calidad del modelo base ni de la cuantización Q4_K_XL.
- Discrepancia entre el nombre (35B-A3B) y el conteo de safetensors (56,4B): conviene verificar el modelo base antes de asumir capacidades o requisitos.
- La model card está en francés y es extremadamente escueta; no documenta idiomas soportados, contexto máximo, ni metodología de entrenamiento o abliteration.
- El autor de la republicación no es el autor original; la trazabilidad del proceso de abliteration recae en SC117 y en los autores del Qwen4 base.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad legal sobre el contenido generado sin filtros recae en el desplegador.
- El tamaño en Q4_K_XL (37,1 GB) limita su despliegue a hardware con suficiente VRAM o a configuraciones con offloading que degradan la latencia.
- No se confirma soporte de tool calling ni de modos de razonamiento, lo que puede limitar su uso en pipelines agénticos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/TheShellMaster/cypher-Qwen4-35B-A3B-abliterated
- Fuente original de la cuantización: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp
- Unsloth Dynamic quantization (metodología Q4_K_XL): https://docs.unsloth.ai
