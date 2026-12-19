# serags/gemma-4-E2B-egyptian-GGUF

## Resumen

Gemma 4 E2B Egyptian es un modelo de traduccion conversacional derivado de `google/gemma-4-E2B-it` (Apache-2.0), ajustado mediante LoRA y destilacion para traducir mensajes de estilo WhatsApp entre arabe egipcio coloquial y ingles. Lo desarrolla el usuario `serags` y esta pensado para ejecutarse en dispositivo (on-device) a traves de llama.cpp, siendo el motor compacto de la aplicacion Android TranslatorApp.

El modelo cubre un nicho poco atendido: no solo arabe estandar, sino arabe egipcio coloquial, jerga, expresiones idiomaticas, sarcasmo, formulas religiosas y sociales, y arabizi (arabe egipcio escrito en caracteres latinos, a menudo mezclado con ingles). El ajuste se realizo con 17.053 pares sinteticos mensaje-traduccion generados por un profesor de pesos abiertos (Gemma 4 26B-A4B), sin conversaciones privadas ni corpus de terceros.

El resultado se distribuye como un unico archivo GGUF cuantizado en Q4_K_M con importance matrix (imatrix), de 3,4 GB, con pesos completos de 4.628.569.635 parametros. Segun la evaluacion del propio autor sobre 250 items, mejora al E2B original (198/250 frente a 173/250) y queda a la par estadisticamente del E4B QAT mas grande (205/250, diferencia no significativa, p = 0,31).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E2B) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (el modelo base E2B no se describe como MoE en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | arabe (egipcio coloquial, arabizi) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no publicado) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y se ajusta mediante LoRA con rango 16 (distilacion), se fusiona con el modelo base, se convierte a GGUF y se cuantiza a Q4_K_M con una importance matrix calculada sobre los pares de entrenamiento. El conjunto de datos son 17.053 pares sinteticos de mensaje a traduccion, escritos y traducidos por el modelo profesor Gemma 4 26B-A4B (Apache-2.0). No se usaron conversaciones privadas, chats rastreados ni corpus de terceros, y cada mensaje fue filtrado contra los conjuntos de evaluacion.

La innovacion principal no es arquitectonica sino de dominio: el ajuste ensena al modelo a traducir por significado en vez de palabra a palabra, manteniendo persona (yo/tu/el/ella/nosotros), negacion, numeros, horas, nombres e incertidumbre. Al escribir en arabe produce arabe egipcio coloquial natural, no arabe estandar moderno. El modelo se usa con la plantilla de chat propia de Gemma 4 (`--jinja` en llama.cpp) y una instruccion de sistema especifica, con decodificacion greedy en los resultados reportados.

## Capacidades

- Traduccion arabe egipcio a ingles y viceversa, por significado y no literal.
- Interpretacion de jerga, expresiones idiomaticas, sarcasmo y formulas religiosas o sociales.
- Soporte de arabizi (arabe egipcio en caracteres latinos), incluidos mensajes mezclados con ingles.
- Generacion en arabe egipcio coloquial natural (no arabe estandar moderno).
- Preservacion de persona gramatical, negacion, numeros, horas, nombres e incertidumbre.
- Uso conversacional con plantilla de chat de Gemma 4.
- Ejecucion on-device mediante llama.cpp.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Vision, audio o modo de pensamiento: no disponible.

## Casos de uso

- Traduccion de mensajes de WhatsApp en tiempo real: la aplicacion Android TranslatorApp usa el modelo como motor compacto para traducir conversaciones entre arabe egipcio y ingles en el dispositivo, sin depender de la nube.
- Atencion al cliente en arabe egipcio: el modelo puede interpretar jerga y formulas sociales frecuentes en mensajes de clientes egipcios y reformularlos en ingles para agentes que no hablan arabe.
- Localizacion de contenido informal: traduccion de comentarios, publicaciones y chats con arabizi o mezcla arabe-ingles a ingles natural, manteniendo el tono y la intencion del hablante.
- Asistencia a viajeros y expatriados: traduccion on-device de mensajes recibidos en arabe egipcio coloquial, util en contextos sin conectividad o con requisitos de privacidad.
- Moderacion y analisis de contenido: interpretacion del significado real de mensajes con sarcasmo o jerga para clasificar intencion, aunque con cautela por el riesgo de error.
- Investigacion linguistica y mineria de datos: generacion de traducciones de referencia para corpus de arabe egipcio y arabizi, dado que el modelo se entrena con datos sinteticos y filtrados.
- Integracion en pipelines de traduccion automatica: uso como etapa ligera de traduccion en servidores modestos o dispositivos moviles con llama.cpp, con plantilla de chat y prompt de sistema fijo.

## Benchmarks y rendimiento

Evaluacion automatica sobre un conjunto de 250 items nuevo y reservado, con regla de decision fijada antes de puntuar. Las comprobaciones automaticas detectan errores probables, no son juicio humano.

| Modelo | Aciertos /250 | Errores criticos /100 |
|---|---|---|
| Gemma 4 E2B (stock, Q4_K_M) | 173 | 8,0 |
| **Este modelo** | **198** | **3,6** |
| Gemma 4 E4B QAT (mayor) | 205 | 4,8 |

Frente al E2B original, este modelo supera 30 items mas y falla 5 mas (test de signos exacto, p = 0,00002). La diferencia frente al E4B QAT no es estadisticamente significativa (p = 0,31). La categoria mas debil son los modismos raros (14/36).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,4 GB para el archivo Q4_K_M, mas overhead de contexto y runtime; el modelo cabe en GPU consumer con 6-8 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; tambien funciona en CPU y en dispositivos moviles mediante llama.cpp.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM; en cuantizacion Q4_K_M tambien es viable en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp (con `--jinja` para la plantilla de chat), Ollama (formato GGUF compatible), endpoints compatibles segun los tags del repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (250 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 E2B Egyptian Q4_K_M) | 4.628.569.635 | no disponible | 198/250; 3,6 errores criticos/100 | Apache-2.0 | GGUF en Hugging Face |
| Gemma 4 E2B stock (Q4_K_M) | 4.628.569.635 (base) | no disponible | 173/250; 8,0 errores criticos/100 | Apache-2.0 | GGUF en Hugging Face |
| Gemma 4 E4B QAT | no disponible | no disponible | 205/250; 4,8 errores criticos/100 | Apache-2.0 | disponible en Hugging Face |

El modelo ofrece una mejora clara sobre el E2B stock en la tarea especifica de traduccion egipcia y se acerca al E4B QAT con un tamano menor, aunque la diferencia con este ultimo no es significativa.

## Limitaciones y advertencias

- Los conjuntos de evaluacion fueron escritos por el desarrollador y no han sido revisados por hablantes fluidos.
- Las comprobaciones automaticas marcan errores probables; no sustituyen el juicio humano.
- Los modismos raros siguen siendo la categoria mas debil (14/36 en la evaluacion).
- El modelo debe tratarse como traduccion automatica falible: puede alucinar o malinterpretar mensajes ambiguos.
- El entrenamiento es 100 % sintetico (17.053 pares generados por Gemma 4 26B-A4B), lo que puede limitar la cobertura de variantes dialectales no representadas.
- No esta afiliado ni respaldado por Google; es un derivado de Gemma 4.
- Licencia Apache-2.0: uso comercial permitido con atribucion y aviso de cambios (ver `NOTICE`).
- No hay datos publicados sobre longitud de contexto, tool calling ni capacidades de agente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/serags/gemma-4-E2B-egyptian-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo profesor citado: Gemma 4 26B-A4B (Apache-2.0), no se proporciona URL en la informacion disponible
- Repositorio de la aplicacion TranslatorApp: no disponible
- Paper o blog tecnico: no disponible
