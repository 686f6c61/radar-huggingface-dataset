# unified-analytics/ops-coach-gemma-4-31b-MLX-8bit

## Resumen

`ops-coach-gemma-4-31b-MLX-8bit` es una adaptacion cuantizada en 8 bits para Apple Silicon (formato MLX) del modelo `ops-coach-gemma-4-31b`, un fine-tuning de `google/gemma-4-31B-it` orientado a coaching operativo, liderazgo de equipos y mejora continua. Lo publica Unified Analytics, consultora noruega, y esta disenado para ejecutarse integramente en local en Mac con memoria unificada alta (48-64 GB o mas), de modo que planes operativos, notas internas y conversaciones laborales sensibles no salen del equipo del usuario.

El modelo hereda del base una ventana de contexto nativa de 262.144 tokens y soporte de modo de razonamiento con etiquetas think. Cubre diez idiomas europeos: noruego, sueco, danes, neerlandes, aleman, polaco, frances, espanol, italiano e ingles. La cuantizacion es afin de 8 bits con grupo de 64 y 8,65 bits por peso, lo que ocupa 31,0 GB en disco y se presenta como practicamente sin perdida frente a BF16.

Su relevancia actual radica en la combinacion de tres factores: un modelo de 31B con contexto muy largo, un ajuste especifico para un dominio profesional concreto y un despliegue 100 % local en hardware de consumo de gama alta (Apple M-series), sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Gemma 4; no se detalla variante concreta en la informacion disponible) |
| Parametros totales | 31B (segun nombre y modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativa del modelo base) |
| Tipos de cuantizacion | MLX 8-bit afin, group size 64, 8,65 bits por peso |
| Idiomas soportados | en, nb, sv, da, nl, de, pl, fr, es, it |
| Licencia | no disponible |
| Formato de pesos | MLX (safetensors), libreria `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google/gemma-4-31B-it`, un transformer de 31.000 millones de parametros con ventana de contexto de 262.144 tokens y soporte nativo de razonamiento con etiquetas think. La informacion disponible no detalla la composicion del dataset de ajuste, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF o DPO; tampoco se especifica si la arquitectura concreta de Gemma 4 incorpora innovaciones como atencion lineal o decodificacion especulativa.

La innovacion principal de esta release es el empaquetado: una cuantizacion afin de 8 bits en formato MLX con group size 64 (8,65 bpw) que reduce el peso en disco a 31,0 GB manteniendo, segun el autor, una fidelidad practicamente equivalente a BF16. El modelo se carga mediante `mlx-vlm` (no `mlx-lm`), lo que indica que la arquitectura de Gemma 4 requiere el soporte de vision-language de MLX. El ajuste esta orientado a un estilo conversacional concreto: escuchar primero, hacer preguntas fundamentadas sobre la jornada real del usuario y co-disenar pasos siguientes, en lugar de volcar listas genericas en el primer turno.

## Capacidades

- Generacion de texto conversacional multi-turno en diez idiomas europeos (en, nb, sv, da, nl, de, pl, fr, es, it).
- Razonamiento con modo de pensamiento activable mediante `enable_thinking=True` en la plantilla de chat; funciona tambien con el razonamiento desactivado.
- Coaching operativo y de liderazgo: gestion de equipos, comunicacion, rutinas, mejora continua y resolucion de conflictos entre turnos.
- Ventana de contexto de 262.144 tokens, adecuada para sesiones largas con multiples documentos.
- Respuesta en el idioma del usuario (comportamiento indicado en el prompt de sistema de ejemplo).
- Servidor local compatible con la API de OpenAI mediante `mlx_vlm.server`.
- Integracion con LM Studio (motor MLX).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible, aunque el modelo base es de la familia Gemma 4 y se carga con `mlx-vlm`.

## Casos de uso

- Coaching de liderazgo operativo en local: un responsable de turno plantea un conflicto entre dos lideres de turno y el modelo pregunta primero por el contexto real antes de proponer pasos, con temperatura 0,4-0,5 para respuestas sobrias. Es adecuado porque el ajuste esta entrenado especificamente para ese patron de conversacion.
- Gestion de la privacidad en entornos regulados: planes operativos, notas internas y conversaciones laborales se procesan en el propio Mac sin salir a la nube, gracias al despliegue MLX local. Relevante para organizaciones con requisitos de confidencialidad estrictos.
- Equipos multilingues en Europa del Norte y Central: un mismo asistente atiende en noruego, sueco, danes, neerlandes, aleman y polaco sin cambiar de modelo, util para empresas con plantilla distribuida en varios paises.
- Mejora continua y retrospectivas: sesiones largas de analisis de procesos con documentos extensos aprovechando los 262.144 tokens de contexto para cargar procedimientos, actas y notas en una sola conversacion.
- Formacion de mandos intermedios: simulacion de conversaciones dificiles (retroalimentacion, delegacion, gestion de turnos) con el modo de razonamiento activado para obtener respuestas mas matizadas.
- Asistencia en la estandarizacion de handovers entre turnos: el modelo co-disenia rutinas de traspaso de turno a partir de la descripcion del flujo actual del usuario, como ilustra el ejemplo de la model card en aleman y sueco.
- Despliegue en estaciones de trabajo Apple Silicon de gama alta: integracion via servidor local OpenAI-compatible para conectar herramientas internas (chat corporativo, wikis) sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento medido es la velocidad de generacion en Apple M5 Max (128 GB de memoria unificada) con `mlx-vlm 0.8.6` y `mlx 0.33.0`: aproximadamente 12-13 tokens por segundo.

## Requisitos de hardware

- Memoria unificada recomendada: 48-64 GB o mas en Apple Silicon; el autor lo indica como ideal para sesiones RAG largas con multiples documentos.
- Tamano en disco: 31,0 GB (pesos MLX 8-bit).
- Hardware de referencia medido: Apple M5 Max con 128 GB de memoria unificada, ~12-13 tok/s.
- Compatibilidad: exclusivamente Apple Silicon mediante MLX; no hay versiones GGUF en este repositorio (el autor publica variantes GGUF Q4_K_M, Q5_K_M y Q8_0 en repositorios hermanos para Ollama/`llama.cpp` en NVIDIA, AMD, CPU y Mac).
- Opciones de despliegue: `mlx-vlm` (CLI y Python), servidor local OpenAI-compatible con `python -m mlx_vlm.server --port 8080`, y LM Studio con motor MLX.
- Ajustes de inferencia recomendados: temperatura 0,4-0,5, top-p 0,9-0,95, razonamiento activado para mejor disciplina multi-turno.
- No cabe en GPUs de consumo con menos de 48 GB de memoria unificada en esta cuantizacion; para equipos de 32 GB el autor ofrece la variante MLX 4-bit de 18,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Hardware recomendado | Licencia |
|---|---|---|---|---|---|
| `ops-coach-gemma-4-31b-MLX-8bit` (este) | 31B | 262.144 | MLX 8-bit, 31,0 GB | 48-64+ GB Apple Silicon | no disponible |
| `ops-coach-gemma-4-31b-MLX-4bit` (hermano) | 31B | 262.144 | MLX 4-bit mixed_4_6, 18,0 GB | 32+ GB Apple Silicon | no disponible |
| `ops-coach-gemma-4-12b-MLX-8bit` (hermano) | 12B | no disponible | MLX 8-bit, 12,0 GB | 24+ GB Apple Silicon (solo nb, sv, en) | no disponible |
| `ops-coach-gemma-4-31b-GGUF` (hermano) | 31B | 262.144 | GGUF Q4_K_M / Q5_K_M / Q8_0, 18,7-32,6 GB | Ollama / llama.cpp (NVIDIA, AMD, CPU, Mac) | no disponible |

La comparativa se limita a las variantes hermanas publicadas por el mismo autor, ya que la informacion disponible no incluye datos de modelos de terceros comparables en la misma tarea de coaching operativo.

## Limitaciones y advertencias

- Licencia no disponible en la informacion proporcionada: no se puede confirmar si se permite uso comercial; conviene verificarla antes de desplegar en produccion.
- El modelo esta ajustado para coaching operativo y liderazgo; su comportamiento fuera de ese dominio no esta documentado y puede ser menos fiable.
- No sustituye a asesoria legal certificada, atencion medica o clinica, ni evaluaciones formales de salud laboral, segun el propio autor.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de errores factuales.
- Sesgos conocidos no documentados en la informacion disponible.
- El idioma de ajuste se concentra en noruego, sueco y danes junto con ingles; el rendimiento en espanol, italiano, polaco, neerlandes, aleman y frances no esta respaldado por evaluaciones publicadas.
- Requiere `mlx-vlm` (no `mlx-lm`) para cargar la arquitectura de Gemma 4; el uso con otras librerias no esta garantizado.
- El recuento de parametros de 31B proviene del nombre del modelo y del base, no de una verificacion independiente.
- La cuantizacion 8-bit se anuncia como practicamente sin perdida, pero no se aportan metricas de evaluacion que lo confirmen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario que sirva de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Demo en vivo: https://coach.unifiedanalytics.no
- Organizacion: https://unifiedanalytics.no
- Hermano MLX 4-bit 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-4bit
- Hermano MLX 8-bit 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-8bit
- Hermano MLX 4-bit 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-4bit
- Hermano GGUF 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
- Hermano GGUF 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
