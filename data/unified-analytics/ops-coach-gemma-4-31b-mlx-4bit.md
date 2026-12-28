# unified-analytics/ops-coach-gemma-4-31b-MLX-4bit

## Resumen

`ops-coach-gemma-4-31b-MLX-4bit` es un ajuste fino (fine-tune) del modelo `google/gemma-4-31B-it` publicado por Unified Analytics, orientado a asesoramiento operativo y coaching de gestion (leadership, rutinas de equipo, comunicacion y mejora continua). El modelo se distribuye en formato MLX cuantizado en 4 bits mixto (4/6 bits) para ejecutarse integramente en Apple Silicon, sin salida de datos a la nube.

La propuesta diferencial es el enfoque "curiosity-first": el modelo esta entrenado para preguntar primero sobre el contexto real del usuario y co-disenar pasos concretos, en lugar de volcar listas genericas de recomendaciones en el primer turno. Cubre diez idiomas europeos (noruego, sueco, danes, neerlandes, aleman, polaco, frances, espanol, italiano e ingles) y hereda del modelo base una ventana de contexto nativa de 262.144 tokens y soporte de modo de razonamiento (etiquetas think).

Su relevancia practica radica en el despliegue local: con 18,0 GB en disco y unos 16-17 tokens/s medidos en un Apple M5 Max, permite usar un modelo de 31B de parametros en un Mac de 32 GB o mas sin depender de APIs externas, algo critico cuando se manejan planes operativos internos o conversaciones laborales sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; se ejecuta con `mlx-vlm`, no con `mlx-lm`) |
| Parametros totales | 31B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativa, heredada de `google/gemma-4-31B-it`) |
| Tipos de cuantizacion | MLX affine mixed 4/6-bit (`mixed_4_6`, group size 64, 5,07 bits por peso); el repo GGUF hermano ofrece `Q4_K_M`, `Q5_K_M` y `Q8_0` |
| Idiomas soportados | en, nb, sv, da, nl, de, pl, fr, es, it |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (`library_name: mlx`); existe variante GGUF en repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un modelo de la familia Gemma 4 con ventana de contexto nativa de 262.144 tokens y soporte nativo de razonamiento (etiquetas think). Sobre esa base, Unified Analytics aplica un ajuste fino orientado a dominio (operaciones, gestion de equipos, comunicacion laboral y mejora continua) con cobertura de diez idiomas europeos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline de cuantizacion y despliegue: cuantizacion afine mixta 4/6-bit con group size 64 que reduce el modelo a 18,0 GB en disco con 5,07 bits por peso, y ejecucion mediante `mlx-vlm` (necesario para el soporte nativo de la arquitectura Gemma 4 en Apple Silicon). El ajuste fino incorpora un comportamiento conversacional especifico ("curiosity-first"): preguntar antes de recomendar. El modelo tambien expone un servidor local compatible con OpenAI (`python -m mlx_vlm.server`) y es cargable desde LM Studio con motor MLX.

## Capacidades

- Generacion de texto conversacional multi-turno en diez idiomas europeos, con respuesta en el idioma del usuario.
- Razonamiento activable o desactivable (`enable_thinking=True/False`); el autor recomienda mantenerlo activado para mejor memoria multi-turno y disciplina de preguntas.
- Asesoramiento operativo estructurado: diagnostico de incidencias, diseno de rutinas, mejora continua y comunicacion de equipo.
- Soporte de plantilla de chat con roles system/user/assistant via tokenizer del procesador.
- Ventana de contexto de 262.144 tokens, apta para RAG sobre documentacion operativa extensa.
- Ejecucion 100% local en Apple Silicon, sin telemetria ni salida de datos.
- No se documentan capacidades de tool calling, function calling, agentes o vision en la informacion disponible, aunque el pipeline de carga sea `mlx-vlm`.

## Casos de uso

- Coaching de mandos intermedios: un supervisor de turno describe un problema (por ejemplo, un repunte de errores en picking tras anadir un segundo turno) y el modelo pregunta por el contexto real antes de proponer un plan de accion, gracias a su comportamiento curiosity-first y a la ventana de 262.144 tokens para arrastrar el historial completo de la conversacion.
- Analisis de incidencias operativas con RAG local: indexar procedimientos internos, actas y registros de turno y consultarlos con el modelo en local, de modo que documentos sensibles no salgan del Mac; los 262K de contexto permiten incluir varios documentos largos en una misma consulta.
- Formacion y simulacion de conversaciones dificiles: preparar entrevistas de retroalimentacion o conversaciones disciplinarias ensayando con el modelo en noruego, sueco, danes, neerlandes, aleman, polaco, frances, espanol o italiano, util en organizaciones multinacionales con plantilla distribuida por Europa.
- Asistente de comunicacion interna: redactar y revisar comunicados de turno, actas breves y mensajes a equipos en el idioma del destinatario, con temperatura recomendada de 0,4-0,5 para mantener consistencia.
- Soporte a coordinadores de turnos en tiempo real: desplegado con `python -m mlx_vlm.server` como endpoint compatible con OpenAI, se integra en herramientas internas de chat o en un panel web sin coste de API externa.
- Mejora continua y retrospectivas: el modelo ayuda a estructurar analisis de causa raiz y planes de accion a partir de descripciones narrativas del dia a dia, manteniendo el hilo de conversacion entre sesiones de seguimiento.
- Entorno de investigacion sobre modelos locales: sirve como caso de estudio de cuantizacion mixta 4/6-bit en MLX y de ajuste fino de dominio sobre Gemma 4 para investigadores que evaluan calidad frente a tamano en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento medidos que aporta la model card son de inferencia en Apple M5 Max (128 GB de memoria unificada) con `mlx-vlm 0.8.6` y `mlx 0.33.0`:

| Metrica | Resultado medido |
|---|---|
| Tamano en disco | 18,0 GB |
| Cuantizacion | Affine mixed 4/6-bit (`mixed_4_6`, group size 64, 5,07 bpw) |
| Memoria unificada recomendada | 32 GB+ (36-48 GB ideal para contexto RAG de 32K+) |
| Velocidad de generacion (M5 Max) | ~16-17 tokens/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 32 GB+ en Apple Silicon; 36-48 GB recomendados si se usa contexto RAG de 32K tokens o superior. El peso en disco es de 18,0 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o mas (el autor probo en un M5 Max de 128 GB). No hay soporte documentado para CUDA en este repositorio concreto; para NVIDIA, AMD o CPU existe el repositorio hermano GGUF (`ops-coach-gemma-4-31b-GGUF`, 18,7-32,6 GB segun cuantizacion).
- Cabe en GPU de consumo: si, en Macs con chip de la serie M y 32 GB o mas de memoria unificada. No aplica a GPUs de consumo NVIDIA/AMD en este formato MLX.
- Opciones de despliegue: `mlx-vlm` (CLI y Python), servidor local compatible con OpenAI (`python -m mlx_vlm.server --port 8080`) y LM Studio con motor MLX. Para Ollama o `llama.cpp` hay que usar la variante GGUF.
- Latencia y throughput: ~16-17 tokens/s en Apple M5 Max con `mlx-vlm 0.8.6`; no se han publicado cifras para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ops-coach-gemma-4-31b-MLX-4bit` (este) | 31B | 262.144 | MLX 4/6-bit, 18,0 GB | no disponible | Hugging Face, LM Studio |
| `unified-analytics/ops-coach-gemma-4-12b-MLX-4bit` | 12B | no disponible | MLX 4-bit (`mixed_4_8`), 7,6 GB | no disponible | Hugging Face; 3 idiomas (nb, sv, en), 16+ GB de memoria |
| `unified-analytics/ops-coach-gemma-4-31b-MLX-8bit` | 31B | 262.144 (heredado del base) | MLX 8-bit, 31,0 GB | no disponible | Hugging Face; 48-64+ GB de memoria |
| `unified-analytics/ops-coach-gemma-4-31b-GGUF` | 31B | 262.144 (heredado del base) | GGUF `Q4_K_M`/`Q5_K_M`/`Q8_0`, 18,7-32,6 GB | no disponible | Hugging Face; Ollama y `llama.cpp`, 10 idiomas |
| `google/gemma-4-31B-it` (base) | 31B | 262.144 | safetensors (formato original) | no disponible | Hugging Face; sin ajuste fino de dominio operativo |

La comparativa con modelos de otros fabricantes de tamano y tarea equivalentes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no declara licencia, por lo que no puede asumirse permiso de uso comercial sin consultar al autor y a los terminos del modelo base `google/gemma-4-31B-it`.
- Sesgos conocidos: no documentados en la model card; al ser un ajuste fino de dominio, puede presentar sesgos propios del dataset de coaching no publicado.
- Riesgo de alucinacion: no se han publicado evaluaciones; en un contexto de asesoramiento laboral, las recomendaciones deben validarse antes de aplicarse.
- Restricciones de uso declaradas: no es sustituto de asesoramiento juridico certificado, atencion medica o clinica, ni evaluaciones formales de salud laboral.
- Limitacion de plataforma: este repositorio es exclusivamente MLX para Apple Silicon; no funciona en NVIDIA, AMD ni CPU sin usar la variante GGUF.
- Limitacion de contexto practica: aunque la ventana nativa es de 262.144 tokens, el autor recomienda 36-48 GB de memoria unificada para contexto RAG de 32K+, por lo que el contexto maximo real depende del hardware.
- El recuento de parametros (31B) proviene del identificador del modelo y no esta verificado; no debe inferirse VRAM a partir de el.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Web del autor: https://unifiedanalytics.no
- Demo en vivo: https://coach.unifiedanalytics.no
- Hermano 12B MLX 4-bit: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-4bit
- Hermano 12B MLX 8-bit: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-8bit
- Hermano 31B MLX 8-bit: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-8bit
- Hermano 12B GGUF: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Hermano 31B GGUF: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
