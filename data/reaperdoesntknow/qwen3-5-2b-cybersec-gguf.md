# reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF

## Resumen

Qwen3.5-2B-CyberSec-GGUF es la distribucion en formato GGUF del checkpoint Qwen3.5-2B-CyberSec, un modelo de lenguaje de 1.942.653.248 parametros (aproximadamente 1,94 mil millones) afinado para instrucciones de ciberseguridad. Lo publica el usuario reaperdoesntknow bajo licencia Apache-2.0 y deriva de la familia Qwen3.5 de Alibaba, concretamente del checkpoint unsloth/Qwen3.5-2B. El ajuste fino se asocia al dataset Trendyol Cybersecurity Instruction Tuning Dataset, orientado a conversaciones y tareas de dominio security.

El modelo resuelve el problema de disponer de un asistente especializado en seguridad que pueda ejecutarse en local, sin dependencia de API, sobre hardware modesto. Al estar cuantizado en GGUF, es compatible con llama.cpp, Ollama y otros runtimes derivados, lo que permite desplegarlo en CPU o en GPUs de consumo. El repositorio incluye cuatro artefactos: BF16 (3,90 GB), Q8_0 (2,08 GB), Q4_K_M (1,31 GB) y un proyector multimodal BF16-mmproj.

Es relevante ahora porque el ecosistema Qwen3.5 esta consolidandose como alternativa abierta a modelos propietarios de gama media, y esta variante aporta especializacion vertical en un area sensible donde la trazabilidad de la licencia (Apache-2.0) importa. No obstante, el autor no publica benchmarks, evaluaciones de seguridad ni recibos de prueba del modo multimodal, por lo que debe tratarse como un artefacto para evaluacion cualitativa local mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 1.942.653.248 (aprox. 1,94 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal BF16-mmproj |
| Modelo base | reaperdoesntknow/Qwen3.5-2B-CyberSec |
| Base upstream registrada | unsloth/Qwen3.5-2B |
| Dataset de ajuste | Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset |
| Tamano del repositorio | 8,0 GB |
| Descargas | 11.617 |
| Likes | 1 |
| Fecha de creacion | 2026-08-09 |
| Ultima actualizacion | 2026-12-05 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3.5 en su variante de 2B parametros, un transformer decoder-only con atencion causal. El pipeline declarado es text-generation y la libreria es gguf, lo que confirma que este repositorio es un export del checkpoint afinado, no un entrenamiento nuevo. El numero exacto de capas, dimensiones ocultas, cabezas de atencion y longitud de contexto nativa no se documenta en la model card ni en los metadatos disponibles, por lo que se marcan como no disponibles.

El ajuste fino se realizo sobre el dataset Trendyol Cybersecurity Instruction Tuning Dataset, un corpus de instrucciones y respuestas orientado a tareas de seguridad. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documenta la receta de cuantizacion mas alla de los nombres de archivo (BF16, Q8_0, Q4_K_M), que siguen las convenciones estandar de llama.cpp. La model card advierte explicitamente que la cuantizacion puede alterar la calidad y el comportamiento respecto al checkpoint fuente.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` del repositorio.
- Respuesta a instrucciones en el dominio de ciberseguridad, derivada del ajuste con el dataset de Trendyol.
- Razonamiento tecnico y explicacion de conceptos de seguridad, orientado a evaluacion cualitativa.
- Ejecucion local en CPU y GPU de consumo mediante llama.cpp y Ollama.
- Soporte potencial de vision: el repositorio incluye un proyector BF16-mmproj y la configuracion del modelo fuente contiene componentes de vision, pero no hay recibo de prueba multimodal documentado; debe verificarse antes de asumir soporte.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas no esta poblado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.

## Casos de uso

- Evaluacion cualitativa local del checkpoint fuente: cargar Q4_K_M en llama.cpp u Ollama para comparar respuestas frente al BF16 y decidir que cuantizacion usar en un despliegue interno. Es adecuado porque el repositorio incluye las tres variantes y el autor lo declara como uso previsto.
- Asistente de formacion en seguridad para equipos internos: el modelo puede explicar conceptos como vectores de ataque, controles o politicas a partir de instrucciones, siempre con revision humana. Su tamano de 1,94 B permite ejecutarlo en portatiles sin GPU dedicada.
- Borrador de documentacion de seguridad: generar primeros borradores de runbooks, checklists o descripciones de vulnerabilidades que luego un analista revisa y corrige. La ventana de contexto no esta documentada, por lo que conviene limitar la entrada a fragmentos cortos.
- Clasificacion y triaje de texto tecnico: usar el modelo para etiquetar alertas o tickets por categoria de seguridad en un pipeline offline, aprovechando que corre en CPU y no requiere enviar datos a terceros.
- Prototipado de chatbots de dominio restringido: integrar el GGUF en una aplicacion interna de preguntas y respuestas sobre normativa o procedimientos, con un filtro de salida que bloquee comandos ejecutables.
- Experimentacion academica con cuantizacion: comparar BF16, Q8_0 y Q4_K_M sobre el mismo prompt set para medir la degradacion introducida por la cuantizacion en un modelo de 2B afinado en un dominio tecnico.
- Despliegue en entornos aislados (air-gapped): al ser Apache-2.0 y ejecutable con llama.cpp, puede instalarse en redes sin salida a internet para tareas de consulta interna, evitando dependencias de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta release no incluye benchmark, informe de regresion ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M aproximadamente 1,3-1,8 GB incluyendo overhead de contexto; Q8_0 aproximadamente 2,1-2,8 GB; BF16 aproximadamente 3,9-4,8 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). Para BF16 se recomienda al menos 6 GB.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4 GB o mas; Q4_K_M es el punto de partida recomendado por el autor.
- Ejecucion en CPU: viable gracias al tamano reducido; se recomienda al menos 8 GB de RAM para Q4_K_M y 16 GB para BF16.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF (LM Studio, koboldcpp, text-generation-webui). El tag `endpoints_compatible` sugiere compatibilidad con endpoints estilo OpenAI a traves de llama-server.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec-GGUF (este) | 1,94 B | no disponible | Apache-2.0 | GGUF | Afinado en ciberseguridad; sin benchmarks publicados |
| unsloth/Qwen3.5-2B (base upstream) | ~2 B | no disponible | no disponible en esta ficha | safetensors / GGUF | Modelo generalista sin ajuste de dominio |
| Modelos de seguridad de 7-8B (familia generica) | 7-8 B | no disponible | variable | GGUF, safetensors | Mayor capacidad pero requisitos de hardware superiores; no se dispone de comparacion directa verificada |

No se dispone de datos de rendimiento comparativos verificados en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Ausencia total de benchmarks, informes de regresion y evaluaciones de seguridad publicadas; no hay evidencia cuantitativa de calidad.
- La cuantizacion puede degradar la calidad y alterar el comportamiento respecto al checkpoint fuente, especialmente en Q4_K_M.
- Riesgo de alucinacion en contenido tecnico: las instrucciones de seguridad generadas pueden ser incorrectas, inseguras o de doble uso.
- No ejecutar comandos generados sin revision humana y aislamiento; el autor lo advierte explicitamente.
- No usar el modelo como control de seguridad autoritativo ni como tomador de decisiones.
- El soporte multimodal no esta verificado: existe un proyector BF16-mmproj, pero no hay recibo de prueba; hay que validar proyector, formato de prompt, version del runtime y ruta de imagen antes de afirmar soporte de vision.
- Idiomas soportados no declarados; el comportamiento fuera del ingles (y posiblemente turco, dado el origen del dataset) es desconocido.
- Longitud de contexto no documentada; planificar prompts cortos hasta verificarla empiricamente.
- El repositorio tiene 1 like y fue creado recientemente; la trazabilidad y el mantenimiento no estan garantizados.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el uso de contenido de seguridad recae en el integrador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Checkpoint fuente: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Base upstream registrada: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
