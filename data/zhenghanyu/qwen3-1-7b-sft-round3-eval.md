# ZhenghanYU/Qwen3-1.7B-SFT-Round3-Eval

## Resumen

Qwen3-1.7B-SFT-Round3-Eval es un checkpoint de ajuste fino supervisado completo (full SFT) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario ZhenghanYU. El checkpoint corresponde exactamente a la iteración 1248 y se empleó como modelo de la etapa 2 en un experimento propio de evaluación de llamada a herramientas (tool calling) en el benchmark BFCL. No es un adaptador LoRA: los pesos están fusionados en un modelo completo.

El modelo está orientado específicamente a la generación de llamadas a funciones en formato Qwen, incluyendo casos de múltiples llamadas simultáneas, detección de relevancia de herramienta y pares llamada/no llamada. Su relevancia práctica radica en que documenta el proceso de entrenamiento y los resultados de evaluación con transparencia (configuración de entrenamiento, commit de BFCL, reglas de agregación), algo poco habitual en checkpoints derivados de modelos pequeños.

Con aproximadamente 2.030 millones de parámetros y licencia Apache 2.0, el modelo hereda la arquitectura y la ventana de contexto del Qwen3-1.7B original. La model card no detalla la arquitectura subyacente, el número de tokens de entrenamiento ni los idiomas soportados, por lo que esos aspectos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B; no se detalla en la model card) |
| Parametros totales | 2.031.739.904 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | Entrenado y evaluado en BF16; no se documentan cuantizaciones publicadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 4,1 GB, con tokenizer y configuración) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado completo (full SFT) realizado con LLaMA-Factory v0.9.5 sobre Qwen/Qwen3-1.7B, en precisión BF16, con dos GPU A800, 2 épocas, tasa de aprendizaje 1e-5, tamaño de lote efectivo de 24 y DeepSpeed ZeRO-2. Cada experimento parte de forma independiente del modelo base Qwen/Qwen3-1.7B. El checkpoint publicado es la iteración 1248, la misma que se usó en la etapa 2 del informe de BFCL.

El entrenamiento se dividió en dos etapas. La etapa 1 combina tareas de formato externas (xLAM, Hermes, ToolACE), trayectorias APIGen-MT filtradas y trayectorias de memoria sintetizadas de forma independiente con Qwen3-32B con ejecución real de herramientas; su objetivo es alinear la serialización de Qwen, ampliar los objetivos del asistente, añadir ejemplos nativos de múltiples llamadas y equilibrar los tokens supervisados. La etapa 2 añade 998 pares de entrenamiento verificados de llamada/no llamada, manteniendo todos los objetivos de la etapa 1. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto conversacional en formato de plantilla de chat de Qwen3.
- Tool calling / function calling con serialización nativa de Qwen, incluyendo múltiples llamadas simultáneas.
- Distinción entre preguntas relevantes e irrelevantes respecto a las herramientas disponibles (dominios Relevance e Irrelevance de BFCL).
- Ejemplos de trayectorias de memoria (memoria de contexto con herramientas), aunque con resultados de evaluación bajos (15,27 %).
- Razonamiento multiactivo y conversación multiturno (capacidad evaluada, con rendimiento bajo en BFCL).
- Modo pensamiento desactivado por defecto en la evaluación: la model card recomienda `enable_thinking=False` para reproducir los resultados.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Integración en agentes con herramientas externas: el modelo puede generar llamadas a funciones en el formato nativo de Qwen y admite múltiples llamadas en un mismo turno, lo que permite encadenar herramientas en pipelines sencillos con un modelo de 2.000 millones de parámetros.
- Detección de llamada innecesaria: gracias a los pares de entrenamiento de llamada/no llamada y a la evaluación en el dominio Irrelevance de BFCL (79,46 %), es adecuado para decidir si una consulta requiere invocar una herramienta antes de ejecutarla.
- Prototipado de asistentes conversacionales: el modelo funciona como base ligera para asistentes de chat con contexto de herramientas en entornos de desarrollo o pruebas, siempre que se use la plantilla de chat de Qwen3.
- Investigación sobre evaluación de tool calling: al ser el checkpoint exacto de la etapa 2 y documentar el commit de BFCL y las reglas de agregación, sirve como referencia reproducible en estudios comparativos de SFT con modelos pequeños.
- Clasificación y encaminamiento de peticiones: los dominios Relevance e Irrelevance evaluados permiten usar el modelo como filtro previo para decidir si una petición debe pasar a un sistema de herramientas o a un modelo mayor.
- Experimentos de ajuste fino continuado: sus pesos completos (no adaptadores) permiten partir de este checkpoint para nuevos ciclos de SFT o DPO sin necesidad de fusionar LoRA.
- Evaluación local de formato de salida: el dominio de sensibilidad al formato de BFCL (70,40 %) permite usarlo para comprobar la robustez del formato de llamadas bajo variaciones de la plantilla.

## Benchmarks y rendimiento

Resultados locales de BFCL publicados en la model card (commit local de BFCL 6ea57973c7a6097fd7c5915698c54c17c5b1b6c8; sin modo pensamiento; BF16; sensibilidad de formato en modo Prompt y demás dominios con FC):

| Dominio BFCL | Precisión (%) |
|---|---:|
| Non-Live | 81,90 |
| Live | 69,95 |
| Relevance | 87,50 |
| Irrelevance | 79,46 |
| Multi-turn | 7,25 |
| Memory | 15,27 |
| Format sensitivity | 70,40 |

No se evaluó Web Search y la model card no reclama un Overall oficial completo de BFCL. Las agregaciones por dominio usan las reglas oficiales correspondientes. La sensibilidad al formato se calculó con el verificador oficial y un límite local de 5 segundos por ítem; este checkpoint no tuvo tiempos de espera agotados en formato. Se trata de reproducciones locales, no de las configuraciones publicadas en la tabla de BFCL vigente. Las preguntas y respuestas de referencia de BFCL no se usaron como objetivos de entrenamiento ni como semillas para la generación del modelo profesor. No se han publicado benchmarks de MMLU, HumanEval, GSM8K u otros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 4,1 GB de pesos más memoria de activaciones y caché KV (el tamaño del repo es de 4,1 GB). En cuantización de 8 bits bajaría a unos 2,2 GB y en 4 bits a unos 1,2 GB, aunque no se publican checkpoints cuantizados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; las A800 se usaron durante el entrenamiento, no son necesarias para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 en BF16; en 8 o 4 bits cabría en tarjetas de 6-8 GB.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y otras herramientas compatibles con safetensors y la plantilla de chat de Qwen3. No se documenta compatibilidad con llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento tool calling | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3-1.7B-SFT-Round3-Eval | 2.031 millones | No disponible | BFCL Non-Live 81,90 %; Live 69,95 % (evaluación local) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-1.7B (base) | 1,7 B nominales | No disponible en esta ficha | No evaluado con los mismos dominios en la información proporcionada | Apache 2.0 | Hugging Face |
| Qwen3-32B (modelo profesor usado para sintetizar trayectorias) | 32 B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos de 1-2 B con función calling (xLAM, Hermes, ToolACE) | No disponible | No disponible | Usados como datos de formato en la etapa 1; sin métricas comparativas en la información disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en los dominios multi-turno (7,25 %) y memoria (15,27 %) de BFCL: no es adecuado para conversaciones que requieran mantener estado de herramientas entre turnos ni para tareas de memoria de contexto con herramientas.
- Los resultados son reproducciones locales en BF16 y sin modo pensamiento; no son directamente comparables con las cifras oficiales del leaderboard de BFCL ni con evaluaciones con modo pensamiento activado.
- No se evaluó Web Search, por lo que su comportamiento en dominio Live con búsqueda no está verificado.
- La model card advierte de que `template: empty` solo se usó para datos SFT preserializados; en inferencia debe usarse la plantilla de chat original de Qwen3 con `enable_thinking=False`.
- Al ser un modelo de 2.000 millones de parámetros derivado de Qwen3-1.7B, los sesgos y riesgos de alucinación del modelo base se mantienen; la model card no documenta evaluación de sesgos ni de seguridad.
- Los idiomas soportados no están documentados; no hay garantía de comportamiento multilingüe fuera de los datos de entrenamiento (predominantemente inglés en los conjuntos externos citados, aunque no se especifica la composición lingüística).
- Solo se suben pesos de inferencia, tokenizador y configuración; no hay estados de entrenamiento ni cuantizaciones publicadas, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de investigación sin validación externa.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso; no se documentan restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ZhenghanYU/Qwen3-1.7B-SFT-Round3-Eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Referencia de LLaMA-Factory v0.9.5 (herramienta de entrenamiento citada): no se proporciona enlace en la información disponible.
- Repositorio y commit de BFCL citado (6ea57973c7a6097fd7c5915698c54c17c5b1b6c8): no se proporciona enlace en la información disponible.
