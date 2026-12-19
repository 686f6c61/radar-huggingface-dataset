# ngxson/Relic-Y2K-20B-Chat-GGUF

## Resumen

Relic-Y2K-20B-Chat-GGUF es la conversión a formato GGUF del modelo Relic-Y2K-20B-Chat, desarrollado originalmente por General Reasoning y cuantizado por el usuario ngxson. Se trata de un modelo de lenguaje conversacional de 20.356.438.400 parámetros (unos 20,4 mil millones) especializado en conocimiento histórico: su fecha de corte de conocimiento es el 31 de diciembre de 1999, lo que lo convierte en una herramienta singular para simular conocimiento y estilo de finales de los años 90 y principios de los 2000 (la denominada era Y2K).

El modelo emplea una arquitectura denominada Aion, que alterna capas de atención local y global, según indica la model card del convertidor. La conversión se realizó con llama.cpp (PR #35159) y se distribuye en tres precisiones (BF16, Q8_0 y Q4_K_M) con la plantilla de chat original incrustada en cada archivo. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

Su relevancia actual radica en que permite ejecutar localmente un modelo de 20B con una ventana de contexto de 8192 tokens (según el ejemplo de la model card) mediante llama-server, y en su caso de uso diferencial: responder preguntas y mantener conversaciones desde la perspectiva temporal de 1999, útil para investigación histórica, simulaciones y proyectos creativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura Aion (atención local y global alternadas) |
| Parametros totales | 20.356.438.400 (~20,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor de ejemplo en la model card; no se especifica máximo oficial) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del GGUF indica que Relic-Y2K-20B-Chat utiliza la arquitectura Aion, caracterizada por alternar mecanismos de atención local y global. Esta combinación permite procesar contexto extenso con un coste computacional menor que la atención global completa, a la vez que mantiene la capacidad de captar dependencias de largo alcance. El convertidor de llama.cpp (PR #35159) implementa soporte específico para esta arquitectura, por lo que se requiere una build de llama.cpp que incluya Aion.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. La model card solo menciona la fecha de corte de conocimiento (31 de diciembre de 1999), que define la identidad funcional del modelo. El repositorio GGUF ocupa 77,3 GB, coherente con la inclusión de las tres precisiones (BF16, Q8_0 y Q4_K_M) para un modelo de ~20,4B parámetros.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat incrustada en cada archivo GGUF.
- Conocimiento acotado al 31 de diciembre de 1999: responde desde la perspectiva temporal de finales de los 90.
- Razonamiento general y respuesta a preguntas dentro de ese marco temporal (el modelo base pertenece a General Reasoning).
- Soporte de conversaciones multi-turno mediante la plantilla de chat original.
- Ejecución local eficiente mediante llama.cpp/llama-server con cuantización Q4_K_M.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Simulación histórica y educativa: el modelo permite a estudiantes e investigadores conversar con una IA que "cree" estar en 1999, respondiendo sobre tecnología, cultura y eventos con la información disponible en esa fecha, gracias a su corte de conocimiento explícito.
- Investigación sobre sesgos temporales: útil para estudiar cómo un modelo de lenguaje reproduce el conocimiento y los sesgos de una época concreta, comparando sus respuestas con las de modelos actuales.
- Proyectos creativos y narrativos: escritura de ficción ambientada en la era Y2K, generación de diálogos con vocabulario y referencias de finales de los 90, o creación de personajes con conocimiento limitado a 1999.
- Desarrollo de chatbots temáticos: integración en aplicaciones de entretenimiento o museos virtuales donde el personaje debe ignorar eventos posteriores a 1999; la cuantización Q4_K_M permite desplegarlo en hardware modesto.
- Evaluación de arquitecturas: la arquitectura Aion con atención local/global alternada resulta interesante para investigadores que comparan eficiencia de contexto frente a transformers estándar.
- Despliegue local con llama-server: el ejemplo de la model card (`llama-server -hf ngxson/Relic-Y2K-20B-Chat-GGUF:Q4_K_M -c 8192`) permite levantar un endpoint compatible con la API de OpenAI en una sola máquina, adecuado para prototipos y demos.
- Análisis de conocimiento pretemporal: comparar las respuestas del modelo con bases de datos históricas para medir la fidelidad de su conocimiento sobre 1999 y años anteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (20,4B parámetros): aproximadamente 12-13 GB en Q4_K_M, ~21-22 GB en Q8_0 y ~41 GB en BF16, sumando overhead de contexto y KV cache.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se recomienda A100 40GB, H100 o RTX 6000 Ada; para BF16, A100 80GB o H100.
- Cabe en GPU de consumo: sí, en Q4_K_M cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB, con margen ajustado) y GPUs con 16 GB o más.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (previa importación del GGUF) y cualquier runtime compatible con GGUF; se requiere una build de llama.cpp con soporte para la arquitectura Aion (PR #35159).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Relic-Y2K-20B-Chat-GGUF | ~20,4B | 8192 (ejemplo) | Apache 2.0 | Corte de conocimiento en 1999; arquitectura Aion; solo inglés |
| GeneralReasoning/Relic-Y2K-20B-Chat | ~20,4B | no disponible | Apache 2.0 | Modelo base en safetensors del que deriva esta conversión |
| Modelos conversacionales generales de ~20B (p. ej. familia Mistral/Llama) | ~20-24B | 32K-128K | Apache 2.0 / licencias propias | Conocimiento actualizado; no disponibles datos concretos en esta ficha |

La comparativa con alternativas genéricas no puede detallarse con cifras porque la información proporcionada no incluye benchmarks ni especificaciones de modelos competidores. La diferencia clave de Relic-Y2K es su corte de conocimiento deliberado en 1999, que lo hace único frente a modelos conversacionales actuales.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar datos; además, su conocimiento está congelado en 1999, por lo que cualquier pregunta sobre eventos posteriores carecerá de información fiable.
- Sesgos conocidos: no se documentan sesgos específicos, pero al reflejar el conocimiento de 1999 es probable que reproduzca sesgos culturales y tecnológicos de esa época.
- Idioma: solo inglés; no hay soporte declarado para castellano ni otros idiomas.
- Contexto: el ejemplo de la model card usa 8192 tokens; no se especifica si el máximo es mayor, por lo que conviene no asumir ventanas más amplias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base GeneralReasoning/Relic-Y2K-20B-Chat.
- Requisito técnico: necesita una build de llama.cpp con soporte para la arquitectura Aion (PR #35159); versiones sin ese soporte no cargarán el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión reciente con poca validación comunitaria; no hay benchmarks publicados que respalden su calidad.
- Uso en producción: al ser un modelo con conocimiento deliberadamente obsoleto, no es adecuado para tareas que requieran información actual; su valor es temático o de investigación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ngxson/Relic-Y2K-20B-Chat-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Revisión del modelo base usada en la conversión: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat/tree/cbaa70b4916569483293b65ea74b383b87b7364f
- PR de llama.cpp con soporte Aion: https://github.com/ggml-org/llama.cpp/pull/35159
- Commit del conversor en llama.cpp: https://github.com/ggml-org/llama.cpp/commit/c1133b1f87599dc5935b98b481a4865632058bc6
