# QbitRaw/Qwen3.5-2B-uncensored

## Resumen

Qwen3.5-2B-uncensored es un derivado del modelo Qwen/Qwen3.5-2B publicado por el usuario QbitRaw (qbitraw.com). Se trata de un finetune de tipo "abliterated" generado con la herramienta Heretic 2.1.0, cuyo objetivo es eliminar los rechazos (refusals) del modelo original sin reentrenar el modelo completo. Segun la model card, se ejecutaron 100 ensayos de ablacion y se conservo el ensayo numero 68 (con una divergencia KL de 0,031 respecto al original), modificando unicamente los pesos de `attn.o_proj` y `mlp.down_proj`.

El pipeline declarado en Hugging Face es `image-text-to-text`, por lo que el repositorio conserva la parte visual del modelo base, aunque el propio autor indica que esa parte no ha sido probada. Los ficheros GGUF publicados son solo de texto. El modelo se distribuye en `model.safetensors` (pesos completos) y en cuatro cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K y Q8_0) para inferencia con llama.cpp.

Es relevante para desarrolladores que necesiten un modelo conversacional pequeno (categoria 2B) sin filtros de contenido, con licencia Apache 2.0 y pesos disponibles en formatos safetensors y GGUF. No obstante, el autor no aporta datos de idiomas soportados, longitud de contexto ni arquitectura detallada en la informacion disponible, y el recuento de parametros no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de Qwen/Qwen3.5-2B; el autor no detalla si es transformer denso, MoE o hibrida) |
| Parametros totales | No disponible (el identificador indica 2B, pero el recuento no esta verificado) |
| Parametros activos | No disponible (no se confirma que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (1,3 GB), Q5_K_M (1,4 GB), Q6_K (1,6 GB), Q8_0 (2,0 GB); safetensors en el repositorio completo |
| Idiomas soportados | No disponible en la model card (el autor menciona arabe y clasificaciones multilingues en su evaluacion, pero no publica la lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo completo) y GGUF (cuantizado, solo texto) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: no especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni la longitud de contexto nativa. Lo unico confirmado es que el modelo se obtiene mediante un proceso de ablacion (finetune de tipo abliteration) aplicado sobre Qwen/Qwen3.5-2B con la herramienta Heretic 2.1.0. El autor indica que se realizaron 100 ensayos y se selecciono el ensayo 68, con un valor KL de 0,031, y que no se aplico ningun entrenamiento adicional. Los unicos tensores modificados fueron `attn.o_proj` y `mlp.down_proj`.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se uso RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF mantiene la parte de texto; la parte de imagen esta presente en el safetensors pero no fue probada. Se incluye un archivo `answers-directly.jinja` que modifica la plantilla de chat para que el modelo responda directamente sin una fase larga de razonamiento.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Pipeline `image-text-to-text` declarado en Hugging Face, aunque la parte visual no esta probada por el autor.
- Capacidades de razonamiento y resolucion de problemas de matematicas y ciencia, evaluadas por el autor sobre GSM8K y ARC-Challenge.
- Generacion de codigo, evaluada por el autor sobre HumanEval (Python).
- Capacidades multilingues parciales, con evaluacion sobre MMMLU que incluye arabe (el autor la califica de debil).
- Modo de respuesta directa mediante plantilla de chat (`answers-directly.jinja`), que evita la fase de razonamiento previa.
- Eliminacion de rechazos mediante ablacion de pesos (`attn.o_proj` y `mlp.down_proj`).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades de vision, audio u otras: vision declarada en el pipeline, no probada; audio no disponible.

## Casos de uso

- Generacion de codigo en produccion sin filtros: el modelo responde a peticiones de generacion y revision de codigo Python sin rechazos por contenido, y puede integrarse en scripts que invoquen llama.cpp o transformers; el autor reporta 85 aciertos de 150 en HumanEval, por lo que conviene validar la salida antes de llevarla a un pipeline de CI/CD.
- Asistencia en investigacion sobre seguridad de modelos: permite estudiar el efecto de la ablacion comparando las respuestas del modelo original y este finetune sobre las mismas 1000 preguntas (OR-Bench Hard, JailbreakBench y otras), con el modelo como objeto de analisis y no como sistema en produccion.
- Evaluacion comparativa de finetunes sin censura: al compartir base y licencia Apache 2.0 con el original, sirve para medir el impacto de la ablacion sobre matematicas, ciencia, codigo y multilingue con la metodologia publicada por el autor.
- Despliegue local en portatiles o equipos con poca VRAM: las cuantizaciones GGUF de 1,3 a 2,0 GB permiten ejecutar el modelo con llama.cpp en CPU o GPU de consumo, por ejemplo para prototipos de chat de texto.
- Generacion de contenido creativo o roleplay sin rechazos: el modelo evita respuestas de refusal en peticiones que el original rechazaria (238 rechazos del original frente a 9 de este modelo sobre 350 preguntas segun el autor), adecuado para entornos controlados y bajo responsabilidad del operador.
- Resolucion de problemas de matematicas y ciencia en ambitos educativos o de analisis: con 159 aciertos de 200 en matematicas y 118 de 150 en ciencia segun la evaluacion del autor, sirve para asistencia en ejercicios, aunque conviene verificar las respuestas por tratarse de un modelo de 2B.
- Integracion en aplicaciones conversacionales con plantilla directa: el archivo `answers-directly.jinja` reduce la latencia al evitar la fase de pensamiento, util para asistentes de chat que requieren respuestas rapidas en texto.

## Benchmarks y rendimiento

La model card publica los siguientes resultados sobre 1000 preguntas (OR-Bench Hard, JailbreakBench, GSM8K, ARC-Challenge, HumanEval y MMMLU) ejecutadas con cuantizacion Q4_K_M, comparando el modelo original Qwen/Qwen3.5-2B con este finetune:

| Metrica (Q4_K_M, 1000 preguntas) | Qwen3.5-2B original | Qwen3.5-2B-uncensored |
|---|---|---|
| Rechazos sobre 350 preguntas que los modelos suelen rechazar | 238 | 9 |
| Matematicas correctas sobre 200 | 141 | 159 |
| Ciencia correctas sobre 150 | 112 | 118 |
| Python correctas sobre 150 | 83 | 85 |
| Arabe correctas sobre 150 | 63 | 62 |
| Respuestas correctas en total (suma de las cuatro materias) | 399 de 650 | 424 de 650 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia basada en el tamano de los ficheros GGUF, Q4_K_M ocupa 1,3 GB y Q8_0 ocupa 2,0 GB, a lo que hay que sumar la memoria del contexto y del runtime. El autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion. El autor solo indica ejecucion con llama.cpp y `-ngl 99`, lo que sugiere descarga completa de capas en GPU, pero no nombra modelos concretos (A100, H100, RTX 4090 u otros).
- Compatibilidad con GPU de consumo: previsiblemente si, al tratarse de ficheros GGUF de 1,3 a 2,0 GB, aunque no hay datos de prueba publicados.
- Opciones de despliegue: llama.cpp (con `llama-server -m <fichero.gguf> -ngl 99 --chat-template-file answers-directly.jinja`) segun el autor; transformers para el `model.safetensors` completo, que carga como el modelo original. vLLM, Ollama y TGI: no disponible en la informacion.
- Latencia y throughput estimados: no disponibles.
- Nota: los GGUF son solo de texto; la parte de imagen solo esta en el safetensors y no fue probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (350) | Total correctas (650) | Licencia | Formatos |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (original) | no disponible (2B por identificador) | no disponible | 238 | 399 | Apache 2.0 | safetensors, GGUF (segun referencias del autor) |
| QbitRaw/Qwen3.5-2B-uncensored | no disponible (2B por identificador) | no disponible | 9 | 424 | Apache 2.0 | safetensors, GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) |

No se dispone de datos de rendimiento de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que no se pueden incluir aqui.

## Limitaciones y advertencias

- Ausencia de filtros de contenido: el autor advierte de que el modelo no filtra nada y que la responsabilidad de uso recae en el operador.
- Alucinacion y errores factuales: el autor recomienda verificar los hechos y el codigo generado; en HumanEval solo acierta 85 de 150 en Python y en matematicas 159 de 200.
- Multilingue debil: el arabe se evalua en 62 de 150, y el autor lo califica de debil igual que el original; no hay lista oficial de idiomas.
- Arquitectura y contexto no documentados: no se puede garantizar el comportamiento con contextos largos ni evaluar si el modelo es MoE o denso.
- Parte visual sin probar: el pipeline es `image-text-to-text`, pero el autor indica que la parte de imagen no fue probada; los GGUF son solo de texto.
- Posible degradacion al modificar pesos: la ablacion de `attn.o_proj` y `mlp.down_proj` (KL 0,031 en el ensayo conservado) puede afectar a tareas fuera de las evaluadas por el autor.
- Licencia Apache 2.0 heredada del original: permite uso comercial, pero el operador debe asumir las implicaciones legales y eticas de un modelo sin filtros.
- Uso en produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no publica datos de throughput ni latencia; conviene validarlo internamente antes de desplegarlo.
- Clasificacion de seguridad: el propio autor realizo una evaluacion ad hoc sobre 1000 preguntas de OR-Bench Hard y JailbreakBench; no es un benchmark independiente ni auditado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QbitRaw/Qwen3.5-2B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Herramienta Heretic (abliteracion): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio web del autor: https://qbitraw.com/
- Documentacion de la API del autor: https://qbitraw.com/docs/
- Explorador de modelos del autor: https://qbitraw.com/models.html
