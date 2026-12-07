# Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp-GGUF

## Resumen

Qwen3.5-0.8B-Japanese-Exp-GGUF es la version cuantizada en formato GGUF del modelo experimental Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp, un modelo de lenguaje y vision de aproximadamente 752 millones de parametros (segun los pesos en safetensors del modelo base). Lo desarrolla el autor independiente Yukito-LMlab y esta pensado como material de investigacion y experimentacion, no para produccion. Deriva de la familia Qwen3.5 y ha recibido preentrenamiento continuado y ajuste conversacional en japones, manteniendo capacidades en ingles.

El modelo resuelve el problema de disponer de un pequeno modelo vision-lenguaje con competencia en japones ejecutable en hardware modesto mediante llama.cpp. Su interes actual radica en que emplea la arquitectura hibrida de atencion de Qwen3.5 y admite entrada de imagen a traves de un proyector visual independiente, todo ello bajo licencia Apache 2.0. La cuantizacion permite ejecutarlo en CPU o GPU de gama baja con tamanos de entre 510 MiB (Q4_K_M) y 774 MiB (Q8_0), mas 195 MiB del proyector visual.

Se trata de un modelo marcadamente experimental: el propio autor advierte de errores de conocimiento y calidad, y en sus pruebas internas fallo al identificar la capital de Japon en la variante Q4_K_M. No incluye cabecera de prediccion especulativa y no hereda las metricas de evaluacion del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion de Qwen3.5 y modulo de vision (image-text-to-text) |
| Parametros totales | 752.393.024 (pesos safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 4096`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (mixta con algunos pesos en Q6_K); proyector visual en F16/F32 sin cuantizacion entera |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas proyector visual GGUF independiente |

## Arquitectura y entrenamiento

El modelo es un transformer de unos 0,75 mil millones de parametros que incorpora la mecanica de atencion hibrida de la familia Qwen3.5, segun indica el autor al exigir una version reciente de llama.cpp compatible con dicha atencion. Dispone de un modulo de proyeccion visual separado (`mmproj-...-f16.gguf`, 204.987.200 bytes) que permite procesar imagenes junto con texto; el pipeline declarado es image-text-to-text. El modelo base fue sometido a preentrenamiento continuado en japones y a un ajuste conversacional, aunque la model card no detalla el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

En la conversion a GGUF se conservaron en FP32 los 36 tensores originales que requieren precision (por ejemplo, los relacionados con el coeficiente de decaimiento `-exp(A_log)`), verificando la coincidencia numerica, asi como la conversion de los pesos de normalizacion. La variante Q4_K_M es una cuantizacion mixta que mantiene parte de los pesos en Q6_K. No se incluye la cabecera adicional de prediccion para decodificacion especulativa, y el autor subraya que las metricas de evaluacion del modelo original no se transfieren a esta version cuantizada.

## Capacidades

- Generacion de texto y conversacion multi-turno en japones e ingles.
- Razonamiento con modo de pensamiento opcional, activable mediante `enable_thinking` en los argumentos de plantilla de chat (etiquetas think).
- Entrada de imagen: descripcion y reconocimiento de contenido visual (por ejemplo, color y forma de objetos) a traves del proyector visual.
- Razonamiento aritmetico basico en modo pensamiento (el autor verifico el cierre del bloque de razonamiento y la respuesta final en 6 de 6 casos).
- Soporte de plantilla de chat integrada compatible con `--jinja` en llama.cpp.
- Compatibilidad con endpoints del servidor llama.cpp (`/v1/chat/completions`) para entrada de imagen via `image_url`.
- No se documenta soporte explicito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Prototipado de asistentes conversacionales en japones: el modelo puede mantener dialogos multi-turno con contexto moderado (los ejemplos usan 4096 tokens) en un equipo sin GPU dedicada, lo que lo hace util para validar plantillas de chat y flujos antes de escalar a modelos mayores.
- Investigacion sobre cuantizacion: las tres variantes (Q8_0, Q6_K, Q4_K_M) permiten estudiar el impacto de la cuantizacion en un modelo vision-lenguaje pequeno comparando calidad y errores entre formatos.
- Descripcion de imagenes en entornos con recursos limitados: con el proyector visual se pueden generar etiquetas o respuestas breves sobre imagenes (por ejemplo, identificar color y forma de figuras) en aplicaciones de accesibilidad o catalogacion simple.
- Educacion e idiomas: servir como herramienta de practica de conversacion en japones o de traduccion basica ja-en, siempre con supervision humana dada la tasa de respuestas imprecisas.
- Pruebas de integracion con llama.cpp: validar el soporte de la atencion hibrida de Qwen3.5 y de la entrada multimodal en versiones concretas del runtime (el autor verifico el commit `90a6562cd4bd`).
- Experimentos de ajuste fino: al estar bajo Apache 2.0 y ser de tamano reducido, sirve como base para fine-tuning en tareas japonesas especificas o para investigacion academica sobre modelos multilingues pequenos.
- Evaluacion comparativa de robustez: su comportamiento documentado (por ejemplo, error al responder la capital de Japon en Q4_K_M) lo convierte en un caso de estudio para medir fiabilidad de modelos cuantizados de baja capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta una prueba interna de humo (smoke test) realizada el 2026-12-07 con decodificacion greedy:

| Formato | Pruebas ejecutadas | Funcionamiento | Calidad y seguimiento de instrucciones |
|---|---|---|---|
| Q8_0 | 11 | 11/11 PASS | 7 PASS / 4 WARN |
| Q6_K | 11 | 11/11 PASS | 7 PASS / 4 WARN |
| Q4_K_M | 11 | 11/11 PASS | 8 PASS / 3 WARN |

Las 33 ejecuciones terminaron con EOS de forma natural, sin caracteres corruptos, repeticiones descontroladas ni cuelgues. El cierre del bloque de razonamiento y la respuesta final se confirmaron en 6 de 6 casos, y el reconocimiento de color y forma de un cuadrado rojo en 3 de 3. Las respuestas sobre imagen fueron en formato de palabra suelta, sin cumplir la instruccion de una sola frase. Persisten violaciones del numero de frases solicitado, japones poco natural, listas en estilo informal y contradicciones en un mensaje de aviso de retraso. El autor advierte que esta prueba no constituye un benchmark de calidad ni permite extrapolar resultados a entradas no vistas.

## Requisitos de hardware

- VRAM estimada: el modelo pesa entre 510 MiB (Q4_K_M) y 774 MiB (Q8_0) en disco, mas 195 MiB del proyector visual; a ello hay que sumar la cache KV en tiempo de ejecucion (no incluida en las cifras de la model card).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre es suficiente; tambien funciona en CPU pura. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1060 6 GB, RTX 3060, RTX 4060, etc.) e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (CLI con `llama-cli` y servidor con `llama-server`), usando una version que soporte la atencion hibrida de Qwen3.5 y la entrada visual (verificada: commit `90a6562cd4bd`). Ollama y LM Studio no fueron verificados por el autor.
- Latencia y throughput: no disponibles. El modelo es muy pequeno, por lo que se espera una latencia baja en hardware moderno, pero no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada. A continuacion se ofrece una comparacion estructural con alternativas de la misma categoria (modelos vision-lenguaje de menos de 1000 millones de parametros):

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Japanese-Exp (este) | ~752 M | no disponible | Apache 2.0 | GGUF + proyector visual | Experimental, enfoque japones, sin benchmarks publicados |
| Alternativas de la familia Qwen3.5 de ~0.8B | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la informacion disponible |
| Otros modelos vision-lenguaje pequenos (p. ej. familia SmolVLM o similares) | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la informacion disponible |

No se han facilitado resultados de benchmarks ni especificaciones de modelos competidores que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Modelo explicitamente experimental y de investigacion: el autor no garantiza seguridad, exactitud factual ni completitud, y desaconseja su uso en decisiones medicas, legales, financieras o de emergencia, asi como en servicios en produccion que exijan alta fiabilidad.
- Errores de conocimiento documentados: en las pruebas del autor, la variante Q4_K_M respondio "Kioto" a la pregunta por la capital de Japon; Q8_0 y Q6_K respondieron "Tokio".
- Calidad de respuesta irregular: se observan violaciones del numero de frases solicitado, japones poco natural, listas en estilo informal y contradicciones en contenidos generados.
- Riesgo de alucinacion elevado por su reducido tamano y su naturaleza experimental; requiere verificacion humana.
- Cobertura linguistica limitada a japones e ingles; no se documenta soporte de castellano.
- Longitud de contexto no especificada; los ejemplos de uso emplean 4096 tokens, por lo que no debe asumirse una ventana mayor.
- Dependencia de una version concreta de llama.cpp con soporte de atencion hibrida Qwen3.5 y entrada visual; otras herramientas (Ollama, LM Studio) no estan verificadas.
- El proyector visual debe descargarse por separado y no esta cuantizado a enteros (F16/F32), lo que anade ~195 MiB.
- Las metricas de evaluacion del modelo original no se heredan en esta version cuantizada.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias del autor sobre fiabilidad siguen siendo aplicables.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp-GGUF
- Modelo base: https://huggingface.co/Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp
- Version de llama.cpp verificada: https://github.com/ggml-org/llama.cpp/tree/90a6562cd4bdf1b920af4e129f37ca3ef0347684
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
