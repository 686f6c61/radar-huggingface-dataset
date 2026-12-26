# nonosthings/NextGen-Onyx

## Resumen

NextGen Onyx es un modelo de lenguaje experimental de 58,3 millones de parametros desarrollado por nonosthings, disenado para reasoning y thinking explicito en dispositivos locales. Construido desde cero en PyTorch como parte del proyecto NextGen, usa una arquitectura transformer personalizada exportada en formato GGUF compatible con llama.cpp. Su rasgo distintivo es que genera trazas de razonamiento envueltas en etiquetas think antes de emitir la respuesta final, algo poco habitual en modelos de este tamano.

El modelo resuelve el problema de disponer de capacidades de razonamiento paso a paso en entornos con recursos muy limitados, como moviles, navegadores o dispositivos embebidos, donde modelos de miles de millones de parametros no caben. Con 65.536 tokens de contexto y un peso F16 de aproximadamente 112 MB, es adecuado para despliegues on-device con huella de memoria minima.

Su relevancia actual radica en que combina contexto largo (64K), razonamiento explicito y un tamano extremadamente compacto (58,3M parametros, con embeddings atados y GQA), todo en un unico archivo GGUF listo para llama.cpp. Es un modelo de investigacion y experimentacion, no un modelo de produccion para tareas criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado NextGen exportado en layout GGUF `llama` (RMSNorm, RoPE, GQA, SwiGLU, embeddings atados) |
| Parametros totales | 58.343.040 (~58,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | F16 en el repositorio (formato GGUF; otras cuantizaciones no disponibles) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`Onyx.gguf`, ~112 MB) |
| Capas | 12 |
| Dimension oculta (`dim`) | 640 |
| Tamano feed-forward | 1.792 |
| Cabezas de atencion | 10 query / 2 KV (GQA) |
| Vocabulario | BPE byte-level de 8.192 tokens (tokenizer `gpt2`) |
| Version / checkpoint | NextGen Onyx v3 64K Step 87100 |

## Arquitectura y entrenamiento

NextGen Onyx emplea un transformer decoder-only de 12 capas con dimension oculta de 640 y tamano feed-forward de 1.792. Usa normalizacion RMSNorm, codificacion posicional rotativa (RoPE), atencion con query grouping (GQA) de 10 cabezas de consulta y 2 de clave/valor, activacion SwiGLU y embeddings atados entre entrada y salida. El vocabulario es un BPE byte-level de 8.192 tokens basado en el tokenizer de GPT-2. El modelo fue implementado desde cero en PyTorch y exportado a GGUF con layout `llama` para su ejecucion en llama.cpp.

Los datos de entrenamiento provienen del repositorio `nonosthings/NextGen-Training-Data`, un subconjunto redistribuible de ejemplos elaborados por el propio proyecto; los splits de evaluacion, desarrollo y test quedan excluidos. El modelo tiene una plantilla de chat embebida en el GGUF con los tokens de control `<user>`, `<assistant>` y `<end>`, y esta entrenado para emitir trazas de razonamiento en etiquetas think seguidas de la respuesta final. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat embebida.
- Razonamiento explicito mediante trazas de pensamiento en etiquetas think antes de la respuesta final.
- Razonamiento paso a paso en tareas aritmeticas y logicas sencillas.
- Contexto largo de hasta 65.536 tokens, inusual en modelos de este tamano.
- Ejecucion on-device en llama.cpp y runtimes compatibles con GGUF.
- Capacidad de conversacion multiturno con tokens de control `<user>`, `<assistant>` y `<end>`.
- Soporte de tool calling: no disponible / no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado (solo trazas de pensamiento).
- Capacidades multilingues: limitadas a ingles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional on-device en aplicaciones moviles o de escritorio: con ~112 MB en F16 y 64K de contexto, el modelo cabe en dispositivos con poca memoria y permite conversaciones locales sin conexion.
- Prototipado de razonamiento paso a paso en investigacion: su capacidad de emitir trazas en etiquetas think lo hace util para estudiar como modelos pequenos estructuran razonamientos explicitos.
- Educacion y tutoria basica: puede desglosar operaciones aritmeticas o logicas sencillas en pasos intermedios visibles para el estudiante.
- Pruebas de despliegue en llama.cpp: sirve como modelo ligero para validar pipelines de inferencia local, plantillas de chat y flujos de conversacion con `llama-cli -cnv`.
- Experimentacion con ventanas de contexto largas (64K) en modelos de bolsillo: permite probar tecnicas de recuperacion o resumen sobre documentos de gran extension con recursos minimos.
- Demostraciones y entornos con restricciones de privacidad: al ejecutarse localmente, evita enviar datos a servicios en la nube, adecuado para demos de procesamiento de texto sensible en dispositivo.
- Generacion de respuestas rapidas en escenarios offline o embebidos: sirve como componente de chat minimo en prototipos de hardware con memoria escasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~112 MB en F16; con cuantizacion Q4 (no publicada) se estima por debajo de 50 MB, aunque el repositorio solo distribuye F16.
- GPU recomendadas: cualquier GPU modesta es suficiente; el modelo tambien puede ejecutarse en CPU. No requiere A100, H100 ni similares.
- Cabe en GPU consumer y en dispositivos moviles o embebidos: si, dado el reducido tamano de 58,3M parametros.
- Opciones de despliegue: llama.cpp (principal, con plantilla de chat embebida), Ollama y otros runtimes compatibles con GGUF; endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NextGen Onyx | 58,3 M | 65.536 | No disponible | GGUF (F16) | Razonamiento con etiquetas think; solo ingles |
| NextGen-Barite (mismo autor) | No disponible | No disponible | No disponible | GGUF (segun referencia del autor) | Contraparte de respuesta instantanea sin trazas de razonamiento |
| Modelos small-language-model tipo GPT-2 (124M) | 124 M | 1.024 | MIT/Apache (segun variante) | Safetensors/GGUF | Mucho menor contexto; sin razonamiento explicito |
| SmolLM-135M (referencia de categoria) | 135 M | 2.048 | Apache 2.0 (segun variante) | Safetensors/GGUF | Mas parametros, contexto menor; sin modo think explicito |

Los datos de contextos y licencias de los modelos comparables externos pueden variar segun la version; se indican como referencia general de categoria y no como cifras verificadas en esta busqueda. Para la contraparte NextGen-Barite del mismo autor, el detalle completo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (58,3M parametros): las trazas en etiquetas think y las respuestas finales pueden contener errores factuales o logicos, especialmente en temas complejos o especializados.
- Limitacion de idioma: solo entrenado en ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: elevado por la escala del modelo y la ausencia de benchmarks publicados que lo cuantifiquen.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar al autor antes de cualquier despliegue en produccion.
- Modelo experimental: la model card lo describe explicitamente como experimental; no es adecuado para tareas criticas sin evaluacion previa.
- Contexto de 64K: aunque la configuracion lo soporta, no hay evidencia publicada de calidad real en contextos tan largos con solo 58,3M parametros.
- Sesgos conocidos: no disponibles; al estar entrenado con datos del propio proyecto, la cobertura tematica puede ser limitada y sesgada hacia los dominios de esos datos.
- Plantilla de chat propietaria (`<user>`, `<assistant>`, `<end>`): requiere usar el GGUF con la plantilla embebida o replicarla en el runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nonosthings/NextGen-Onyx
- Repositorio del proyecto NextGen: https://github.com/nonosthings/NextGen
- Aplicacion NextGen: https://app.nonosthings.com/nextgen/
- Dataset de entrenamiento: https://huggingface.co/datasets/nonosthings/NextGen-Training-Data
- Modelo hermano NextGen-Barite: https://huggingface.co/nonosthings/NextGen-Barite
- Paper, blog o demos adicionales: no disponibles en la informacion proporcionada.
