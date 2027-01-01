# unified-analytics/ops-coach-gemma-4-31b-MLX-4bit

## Resumen

`ops-coach-gemma-4-31b-MLX-4bit` es una compilacion cuantizada en formato MLX 4-bit (cuantizacion mixta 4/6-bit, `mixed_4_6`, grupo 64, 5,07 bits por peso) del modelo afinado `ops-coach-gemma-4-31b`, publicado por Unified Analytics. Se deriva del modelo base `google/gemma-4-31B-it` y esta disenado como asesor operativo y coach de gestion multilingue para diez idiomas europeos: noruego, sueco, danes, ingles, neerlandes, aleman, polaco, frances, espanol e italiano.

El modelo se orienta a liderazgo operativo cotidiano, comunicacion de equipos, diseno de flujos de trabajo y mejora continua. Su enfoque declarado es "escuchar primero, formular preguntas fundamentadas sobre la jornada real del usuario y codisenar siguientes pasos practicos", en lugar de volcar listas genericas en el primer turno. Al ejecutarse integramente en local sobre Apple Silicon mediante MLX (`mlx-vlm`) o LM Studio, los planes operativos e internos no abandonan el equipo del usuario.

La relevancia de esta publicacion radica en combinar la ventana nativa de 262.144 tokens del modelo base con un empaquetado de 18,0 GB en disco que cabe en Macs con 32 GB o mas de memoria unificada, ofreciendo una alternativa de inferencia privada en hardware de sobremesa frente a despliegues en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; heredada de `google/gemma-4-31B-it` (transformador, segun nomenclatura del modelo base) |
| Parametros totales | 31B segun la denominacion del modelo base; recuento de parametros sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativa del modelo base) |
| Tipos de cuantizacion | MLX 4-bit mixta 4/6-bit (`mixed_4_6`, grupo 64, 5,07 bpw) |
| Idiomas soportados | en, nb, sv, da, nl, de, pl, fr, es, it |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (18,0 GB en disco; repo de 39,6 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base ni del afinado. Se indica unicamente que `ops-coach-gemma-4-31b` es un fine-tuning de `google/gemma-4-31B-it`, un modelo de 31B con 262.144 tokens de contexto nativo y soporte nativo de razonamiento (etiquetas think), activable mediante `enable_thinking=True` en la plantilla de chat. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

En cuanto a la innovacion tecnica del empaquetado, el repositorio aplica una cuantizacion afina mixta 4/6-bit con tamano de grupo 64, que promedia 5,07 bits por peso y reduce el modelo a 18,0 GB en disco. La model card advierte de que los modelos Gemma 4 requieren `mlx-vlm` (no `mlx-lm`) para soporte nativo de la arquitectura en Apple Silicon.

## Capacidades

- Generacion de texto conversacional multilingue en diez idiomas europeos (en, nb, sv, da, nl, de, pl, fr, es, it), con instruccion de responder en el idioma del usuario.
- Coaching operativo y de gestion: analisis de incidencias operativas, diseno de rutinas, mejora continua y comunicacion de equipos.
- Razonamiento multi-turno con modo de pensamiento nativo (etiquetas think) activable o desactivable.
- Conversaciones de tipo sparring con formulacion de preguntas antes de proponer soluciones.
- Soporte de plantilla de chat estandar con roles system, user y assistant.
- Exposicion mediante servidor local compatible con la API de OpenAI (`mlx_vlm.server`).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible, pese a la etiqueta `mlx-vlm` que alude a la libreria de ejecucion.

## Casos de uso

- Coaching de supervisores de turno: el modelo formula preguntas sobre la jornada real antes de proponer cambios, lo que resulta adecuado para conversaciones de gestion en las que el contexto se revela de forma progresiva durante varios turnos.
- Analisis de desviaciones operativas: por ejemplo, diagnosticar un aumento de errores de picking tras anadir un segundo turno, aprovechando la ventana de contexto para incorporar registros y notas internas extensas.
- Gestion de conversaciones dificiles con personal: preparar conversaciones sobre incidencias recurrentes manteniendo la privacidad, ya que el modelo se ejecuta en local y los datos no salen del Mac.
- Mejora continua de rutinas y flujos de trabajo: codisenar procedimientos operativos iterativos en equipos multilingues europeos, aprovechando el soporte de diez idiomas para documentar en la lengua de cada planta o sede.
- Formacion y onboarding de coordinadores: servir como sparring interno para nuevos mandos que ensayan situaciones de gestion antes de abordarlas en la operacion real.
- Asistencia interna confidencial en entornos regulados: el despliegue local con LM Studio o `mlx-vlm.server` evita el envio de planes operativos y notas internas a servicios en la nube.
- Prototipado de asistentes operativos en Apple Silicon: gracias al servidor local compatible con OpenAI, puede integrarse como backend en herramientas internas durante fases de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos de rendimiento proporcionados (medidos en Apple M5 Max con 128 GB de memoria unificada, `mlx-vlm 0.8.6` y `mlx 0.33.0`):

| Metrica | Resultado medido |
|---|---|
| Tamano en disco | 18,0 GB |
| Cuantizacion | Afina mixta 4/6-bit (`mixed_4_6`, grupo 64, 5,07 bpw) |
| Memoria unificada recomendada | 32 GB o mas (ideal 36-48 GB para contexto RAG de 32K+) |
| Velocidad de generacion (M5 Max) | Aproximadamente 16-17 tok/s |

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB o mas en Apple Silicon; la model card sugiere 36-48 GB ideales para contextos RAG de 32K tokens o superiores.
- Tamano de pesos en disco: 18,0 GB (formato MLX 4-bit mixta); el repositorio completo ocupa 39,6 GB.
- Hardware de referencia medido: Apple M5 Max con 128 GB de memoria unificada.
- Solo Apple Silicon para este empaquetado MLX; para NVIDIA, AMD, CPU o Mac con Ollama y `llama.cpp` existen releases hermanas en GGUF (`Q4_K_M` / `Q5_K_M` / `Q8_0`, de 18,7 a 32,6 GB).
- Opciones de despliegue: `mlx-vlm` (CLI y Python), `mlx_vlm.server` (servidor local compatible con OpenAI, por ejemplo en el puerto 8080) y LM Studio con motor MLX.
- Latencia y throughput: aproximadamente 16-17 tok/s en M5 Max; no se proporcionan datos para otros equipos.
- Ajustes de inferencia recomendados: temperatura 0,4-0,5, top-p 0,9-0,95 y modo de pensamiento activado para la mejor disciplina de preguntas y memoria multi-turno (funciona tambien con razonamiento desactivado).

## Comparativa con modelos similares

| Modelo | Formato | Tamano en disco | Hardware recomendado | Idiomas | Licencia |
|---|---|---|---|---|---|
| `ops-coach-gemma-4-31b-MLX-4bit` (este repo) | MLX 4-bit (mixed_4_6) | 18,0 GB | Apple Silicon con 32 GB+ | 10 idiomas europeos | No disponible |
| `ops-coach-gemma-4-31b-MLX-8bit` | MLX 8-bit | 31,0 GB | Apple Silicon con 48-64 GB+ | 10 idiomas europeos | No disponible |
| `ops-coach-gemma-4-12b-MLX-4bit` | MLX 4-bit (mixed_4_8) | 7,6 GB | Apple Silicon con 16 GB+ | nb, sv, da, en | No disponible |
| `ops-coach-gemma-4-12b-MLX-8bit` | MLX 8-bit | 12,0 GB | Apple Silicon con 24 GB+ | nb, sv, da, en | No disponible |
| `ops-coach-gemma-4-31b-GGUF` | GGUF (Q4_K_M / Q5_K_M / Q8_0) | 18,7-32,6 GB | Ollama / llama.cpp | 10 idiomas europeos | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estas variantes entre si ni frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; antes de un uso comercial es imprescindible verificar los terminos del repositorio y los del modelo base `google/gemma-4-31B-it`.
- El recuento de parametros figura como sin verificar, por lo que no deben inferirse requisitos de VRAM ni tamano de pesos a partir de la denominacion del modelo.
- La model card declara explicitamente que el modelo no sustituye asesoramiento legal certificado, atencion medica o clinica ni evaluaciones formales de salud laboral.
- El modelo esta orientado a coaching operativo y de gestion; su comportamiento fuera de ese dominio no esta documentado.
- No se documentan evaluaciones de sesgos, tasas de alucinacion ni pruebas de calidad multilingue; en un contexto de asesoramiento laboral y conversaciones con empleados debe supervisarse la salida antes de actuar.
- El empaquetado MLX solo es ejecutable en Apple Silicon; en otros entornos hay que recurrir a las variantes GGUF.
- El repositorio ocupa 39,6 GB aunque los pesos suman 18,0 GB, por lo que conviene planificar el espacio en disco durante la descarga.
- No se documentan capacidades de tool calling ni function calling; no debe asumirse su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-4bit
- Sitio del autor: https://unifiedanalytics.no
- Demo en vivo: https://coach.unifiedanalytics.no
- Release hermana MLX 4-bit 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-4bit
- Release hermana MLX 8-bit 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-8bit
- Release hermana MLX 8-bit 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-8bit
- Release hermana GGUF 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Release hermana GGUF 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
