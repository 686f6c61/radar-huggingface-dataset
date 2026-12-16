# senda-of-kora/kora-senda-0.5b-lora

## Resumen

Kora Senda 0.5B LoRA es un adaptador LoRA afinado sobre Qwen2.5-0.5B-Instruct, desarrollado por senda-of-kora, especializado en narrativa interactiva en español. El modelo recibe un plan estructurado (Apertura, Lugar, Conflicto, Giro, Rumbo) y genera una escena de 110-145 palabras seguida de 2-3 opciones numeradas para que el lector elija el rumbo de la historia.

El proyecto forma parte de una familia de adaptadores LoRA sobre la línea Qwen2.5 (0.5B, 1.5B y 3B), pensada para ejecutarse offline en dispositivos Android mediante llama.cpp con cuantización Q4_K_M. La versión publicada en este repositorio corresponde a la banda de 0.5B (v5 y v6-format), orientada a móviles de gama baja con 2-3 GB de RAM libre.

Su relevancia radica en dos aspectos: por un lado, demuestra un flujo de trabajo completo y reproducible (datasets publicados, bases en safetensors, gates de calidad documentados); por otro, documenta con transparencia los límites actuales del pipeline, señalando que el cuello de botella es la calidad literaria del productor de datos y no la arquitectura del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no debe inferirse el tamano de pesos a partir de el) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); safetensors para el adaptador LoRA |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, LoRA |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención completa estándar. El adaptador se entrena para una tarea muy acotada: transformar un PLAN estructurado en una escena narrativa de 110-145 palabras con 2-3 opciones numeradas. El repositorio también incluye adaptadores equivalentes sobre Qwen2.5-1.5B-Instruct y Qwen2.5-3B-Instruct, así como las bases Qwen2.5 en safetensors bajo la carpeta `bases/` para permitir reentrenamientos sin descargas externas.

El entrenamiento se realizó sobre datasets sintéticos propios, publicados en el repositorio en formato JSONL con campos `prompt_usuario`, `sistema` (PLAN), `idioma` y `escena`. La versión v5-corregido emplea 1215 escenas con diversidad total (ganchos únicos por tema, cero repeticiones) y un arreglo dirigido de 96 filas Spanglish. La versión v6-format añade etiquetas `[ESCENARIO:]` y `[PERSONAJE:]`, alcanzando un gate de formato de 30/30 opciones con etiquetas frente a 9/8/0 en v5. La línea v7 (594 escenas single y 387 sesiones multi-turno con 1085 turnos) se publicó como dataset pero no se reentrenó, porque el gate de calidad literaria (j1 3.29 frente al umbral de 5.57) no se superó. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de narrativa interactiva en español a partir de un plan estructurado (Apertura, Lugar, Conflicto, Giro, Rumbo).
- Producción de escenas de longitud controlada (110-145 palabras) con 2-3 opciones numeradas para la elección del lector.
- Soporte multi-turno en la línea v7 (sesiones con `contexto_previo`), aunque los modelos vigentes en la app son v5 de un solo turno.
- Capacidad conversacional básica heredada de Qwen2.5-0.5B-Instruct.
- Soporte bilingüe es/en, con sesgo de entrenamiento hacia el español.
- Ejecución offline en dispositivos Android mediante llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Aplicaciones de ficción interactiva en Android: el modelo genera escenas y opciones numeradas que la app presenta al usuario; su tamaño de 379 MB en Q4_K_M permite ejecutarlo en móviles de gama baja con 2-3 GB de RAM libre.
- Libros juego y aventuras conversacionales offline: la estructura de plan más escena más opciones encaja directamente con el bucle de decisión de un libro juego, sin necesidad de conexión.
- Prototipado rápido de narrativa ramificada: investigadores pueden usar los datasets publicados (1215 escenas v5) para reproducir o extender el entrenamiento con sus propios planes.
- Generación de contenido de bajo coste en dispositivos sin GPU: el perfil `ligero` y `taba7` del catálogo de la app apuntan a este escenario, donde no hay alternativa viable con modelos de mayor tamaño.
- Evaluación de pipelines de datos sintéticos: el repositorio documenta gates de calidad (j1/j2) y comparativas entre versiones, útil como caso de estudio metodológico.
- Educación y talleres de fine-tuning: al incluir bases Qwen2.5 en safetensors y datasets en JSONL, el repo sirve como material autocontenido para enseñar LoRA y cuantización GGUF.
- Integración en pipelines de CI/CD de contenido: la salida con etiquetas `[ESCENARIO:]`/`[PERSONAJE:]` de v6-format permite validación automática de formato en un 30/30.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card sí reporta métricas internas de calidad (gates j1 y j2 evaluados con un juez qwen4 independiente sobre muestras estratificadas):

| Version | j1 (prosa) | j2 (estructura) | Estado |
|---|---:|---:|---|
| v5-corregido | 4.57 | 6.2 | Vigente en la app |
| v6-format | ≈ v5 | ≈ v5 | Gate formato 30/30; no promovido |
| v7 | 3.29 | 7.82 | Estructura PASS, prosa FAIL; no reentrenado |

Umbral de prosa definido por el proyecto: j1 ≥ 5.57 (no alcanzado en ninguna versión publicada).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en Q4_K_M: ~0.55 GB de RAM pico para el 0.5B (fichero de 397.807.840 B, ~379 MB); ~1.1 GB para el 1.5B (986.048.416 B, ~940 MB); el 3B (1.929.902.880 B, ~1.9 GB) queda pendiente de medición en dispositivo.
- GPU recomendadas: no se especifican; el objetivo declarado es ejecución en CPU móvil Android.
- Cabe en GPU consumer: sí, cualquier GPU con ≥1 GB de VRAM puede ejecutar el 0.5B en Q4_K_M; también cabe en CPU sin GPU.
- Opciones de despliegue: llama.cpp (formato GGUF, objetivo principal); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face; no se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible para el modelo; el pipeline productor reporta ~147 tok/s con paralelismo 15 en el entorno de generación de datos, no en inferencia del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kora Senda 0.5B LoRA | Base 0.5B + LoRA | no disponible | Apache-2.0 | GGUF + safetensors en Hub | Especializado en narrativa interactiva es/en |
| Qwen2.5-0.5B-Instruct | 0.5B | no disponible en esta ficha | Apache-2.0 | Hub | Modelo base; conversacional general, sin especialización narrativa |
| Kora Senda 1.5B LoRA | Base 1.5B + LoRA | no disponible | Apache-2.0 | GGUF en el mismo repo | Misma tarea, mayor calidad; requiere ≥4 GB RAM libre |
| Kora Senda 3B LoRA | Base 3B + LoRA | no disponible | Apache-2.0 | GGUF en el mismo repo | Línea de mayor calidad; promoción pendiente |

No se dispone de datos de benchmarks comparativos con modelos externos de la misma categoría.

## Limitaciones y advertencias

- Calidad literaria limitada: el gate de prosa j1 no supera el umbral en ninguna versión (v5c 4.57, v7 3.29 frente a 5.57), por lo que la prosa puede resultar plana o repetitiva.
- Riesgo de alucinación y deriva narrativa: al ser un modelo de 0.5B, la coherencia en escenas largas o planes complejos no está garantizada.
- Sesgo de idioma: entrenado principalmente en español con un sesgo EN del 25-35% en versiones recientes; puede producir mezclas de idioma (se documentaron 96 filas Spanglish corregidas en v5).
- Restricción de formato: la salida esperada es una escena de 110-145 palabras con 2-3 opciones numeradas; usos fuera de ese contrato no están validados.
- Multi-turno no validado en producción: la línea v7 con sesiones multi-turno existe como dataset pero no se reentrenó; los modelos vigentes en la app son de un solo turno.
- Licencia Apache-2.0 permisiva para uso comercial, pero el contenido generado es sintético y no ha pasado revisión humana de seguridad/tono infantil (pendiente en el programa P9).
- El recuento de parámetros del Hub no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- Los GGUF son artefactos de inferencia no reentrenables; para fine-tuning hay que usar las bases en safetensors incluidas en `bases/`.

## Enlaces

- Hugging Face: https://huggingface.co/senda-of-kora/kora-senda-0.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base alternativo: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base alternativo: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
