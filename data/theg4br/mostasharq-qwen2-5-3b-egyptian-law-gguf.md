# theg4br/MostasharQ-Qwen2.5-3B-Egyptian-Law-GGUF

## Resumen

MostasharQ (مستشارَك) es un ajuste fino de Qwen/Qwen2.5-3B-Instruct orientado a la respuesta de preguntas sobre legislacion egipcia, distribuido en formato GGUF cuantizado en Q4_K_M (aproximadamente 1,93 GB). Lo desarrolla el usuario theg4br y esta pensado como motor de generacion dentro de un pipeline RAG propio (MostasharQ), con inyeccion de articulos legales citados literalmente como contexto.

El modelo maneja dos registros: arabe legal formal con estructura IRAC (Issue, Rule, Application, Conclusion) y arabe egipcio coloquial para explicaciones practicas paso a paso. Su proposito es ofrecer inferencia local en CPU con coste cero de API y de hosting GPU, lo que lo hace util para despliegues legales de bajo presupuesto o con requisitos de privacidad.

La relevancia actual radica en su combinacion de tamano reducido (3.085.938.688 parametros), cuantizacion Q4_K_M lista para llama.cpp y Ollama, y especializacion en un dominio juridico concreto con un dataset de acompanamiento publico en ChatML. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct); detalles internos no disponibles |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de llama-server usa --ctx-size 4096 y Qwen2.5-3B-Instruct soporta hasta 32K en su configuracion base |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el repositorio) |
| Idiomas soportados | Arabe estandar moderno (ar) y arabe egipcio (arz) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo Qwen2.5-3B-Instruct.Q4_K_M.gguf, ~1,93 GB); repo de 1,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de unos 3,09 mil millones de parametros. El ajuste fino se ha realizado sobre datos del dominio legal egipcio: Constitucion, estatutos, sentencias del Tribunal de Casacion y del Tribunal Constitucional Supremo de Egipto, segun la model card. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste.

La model card indica que el modelo esta disenado para modo RAG con evidencia legal inyectada en el prompt, y que la plantilla de chat es ChatML (etiquetas de inicio y fin de turno propias de Qwen). El repositorio incluye un Modelfile de Ollama con la plantilla ChatML y los tokens de parada correspondientes. Como innovacion practica, el modelo expone dos modos de respuesta (coloquial egipcio y legal IRAC) seleccionables mediante prompt de sistema.

## Capacidades

- Generacion de texto en arabe estandar moderno y arabe egipcio coloquial.
- Respuesta a preguntas legales sobre legislacion egipcia con estructura IRAC (Issue, Rule, Application, Conclusion).
- Explicaciones practicas paso a paso en arabe egipcio coloquial dirigidas a usuarios no expertos.
- Funcionamiento en modo RAG: el modelo produce respuestas ancladas en articulos y sentencias citados literalmente en el prompt.
- Compatibilidad con llama.cpp (llama-server) y Ollama mediante el Modelfile incluido, con endpoint compatible con la API de OpenAI.
- Soporte de plantilla de chat ChatML y tokens de parada definidos.
- Generacion de conversaciones multi-turno con contexto inyectado (limitada al tamano de ventana configurado).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistencia legal para ciudadanos: el modelo puede explicar en arabe egipcio coloquial que hacer ante situaciones como un despido sin causa, usando los articulos recuperados por el pipeline RAG como contexto; el modo coloquial y la temperatura baja (0,2-0,4) reducen el riesgo de respuestas inventadas sobre articulos concretos.
- Analisis juridico formal con estructura IRAC: abogados o investigadores pueden solicitar analisis que separen cuestion, regla, aplicacion y conclusion sobre un supuesto concreto, recibiendo texto en arabe legal formal util como borrador inicial.
- Pipeline RAG de consulta normativa: el modelo se integra como capa generativa tras un recuperador que inyecta articulos verbatim; su naturaleza de 3B permite servirlo en CPU sin coste de API, adecuado para pruebas internas o entornos con presupuestos reducidos.
- Atencion al cliente en despachos: conversaciones multi-turno por chat sobre procedimientos y plazos, siempre que cada turno incluya la evidencia recuperada y se configure el contexto de llama-server en 4096 tokens o mas.
- Herramientas educativas de derecho egipcio: generacion de explicaciones practicas y ejemplos para estudiantes que necesiten traduccion de conceptos juridicos formales a lenguaje cotidiano.
- Prototipado de asistentes legales en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama, los datos de consulta no salen del equipo, lo que encaja en entornos donde no se permite enviar textos legales a APIs externas.
- Generacion de borradores de memorandos tecnicos: combinando el modo IRAC con fichas de articulos recuperados, el modelo produce un primer borrador estructurado que el abogado revisa y valida contra la Gaceta Oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (MMLU, HumanEval, GSM8K ni evaluaciones legales especificas) ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: al tratarse de un GGUF Q4_K_M de aproximadamente 1,93 GB, la inferencia cabe en menos de 3 GB de memoria, y funciona tambien en CPU con RAM equivalente.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o mas es suficiente; no hay recomendaciones especificas en la model card para A100, H100 o RTX 4090, que serian sobredimensionadas.
- Cabe en GPU de consumo: si, en tarjetas desde 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) con el archivo Q4_K_M; tambien es viable en CPU pura con 8 hilos, segun el ejemplo de llama-server (--threads 8).
- Opciones de despliegue: llama.cpp (llama-server), Ollama (Modelfile incluido), LM Studio. La model card menciona compatibilidad con llama.cpp, llama-server, Ollama y LM Studio, y el endpoint de llama-server es compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Configuracion de ejemplo en la model card: --ctx-size 4096, --threads 8, --flash-attn, --cache-type-k q8_0, --cache-type-v q8_0, puerto 8080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| MostasharQ Qwen2.5-3B Egyptian Law | 3,09B | No especificado (ejemplo con 4096) | Derecho egipcio, arabe y arabe egipcio | Apache-2.0 | GGUF Q4_K_M |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09B | Hasta 32K segun ficha del base | Generico | Apache-2.0 | safetensors (base) |
| Futuros modelos legales arabes | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable documentado en la informacion disponible es el modelo base Qwen/Qwen2.5-3B-Instruct, del que MostasharQ hereda arquitectura, parametros y licencia. No hay datos de benchmarks ni de otros modelos legales arabes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es una herramienta de asistencia legal con IA, no un abogado colegiado ni sustituto de representacion legal formal.
- Las leyes egipcias se modifican periodicamente; los numeros de articulo y las sentencias citadas deben verificarse siempre contra publicaciones oficiales (Al-Waqai' al-Misriyya / Boletin Oficial).
- Riesgo de alucinacion: sin contexto recuperado, un modelo de 3B puede confundir numeros de articulo o fechas; el autor recomienda siempre pasar el texto legal recuperado como contexto explicito.
- La model card advierte que el Modelfile incluido en Ollama trae una temperatura por defecto de 1,5, superior a la recomendada (0,2-0,4) para precision legal; es necesario sobreescribirla.
- Solo soporta arabe estandar moderno y arabe egipcio; no se documentan otros idiomas.
- El modelo esta optimizado para modo RAG; su rendimiento fuera de ese esquema es inferior.
- No se documentan evaluaciones cuantitativas de sesgos ni de calidad; el ajuste se ha hecho sobre el sistema legal egipcio y no debe generalizarse a otras jurisdicciones.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base en punto flotante; no se aporta comparativa de degradacion.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso con herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theg4br/MostasharQ-Qwen2.5-3B-Egyptian-Law-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de acompanamiento: https://huggingface.co/datasets/theg4br/mostasharq-egyptian-law-chatml
- Archivo GGUF: https://huggingface.co/theg4br/MostasharQ-Qwen2.5-3B-Egyptian-Law-GGUF/resolve/main/Qwen2.5-3B-Instruct.Q4_K_M.gguf
