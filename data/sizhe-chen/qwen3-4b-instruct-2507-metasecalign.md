# Sizhe-Chen/Qwen3-4B-Instruct-2507-MetaSecAlign

## Resumen

Qwen3-4B-Instruct-2507-MetaSecAlign es un checkpoint en BF16 derivado de Qwen/Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros), publicado por Sizhe-Chen en colaboración con Arman Zharmagambetov, David Wagner y Chuan Guo. Se trata de un ajuste fino mediante DPO cuyo objetivo es defender el modelo frente a ataques de prompt injection: instrucciones maliciosas embebidas en datos no confiables (correos, documentos, páginas web) que intentan manipular el comportamiento de un agente.

La relevancia del modelo reside en que aplica el método Meta-SecAlign, presentado en el artículo "Meta-SecAlign: Training LLMs against Prompt Injection for Robust Agents" (arXiv:2507.02735). Frente a defensas anteriores como SecAlign, que degradaban notablemente la utilidad en tareas agénticas, Meta-SecAlign aleatoriza la posición de la inyección durante el entrenamiento y usa respuestas autogeneradas por el propio modelo como etiquetas de alta calidad dentro de la distribución. El resultado es una defensa que, según los autores, preserva casi toda la utilidad del modelo base.

El checkpoint publicado es una fusión completa del adaptador LoRA en los pesos del modelo base, por lo que se carga directamente con transformers sin necesidad de aplicar el adaptador. Está liberado bajo licencia Apache 2.0, lo que permite uso comercial, y está etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino con DPO sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (checkpoint publicado en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); tamano del repositorio 16,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parámetros. Sobre él se aplicó un ajuste fino con DPO (Direct Preference Optimization) usando LoRA de rango 64, lora_alpha=8 durante el entrenamiento y beta de DPO igual a 0,1. El entrenamiento empleó 19.157 pares de preferencia durante tres épocas, con tasa de aprendizaje de 1,28e-3, tamaño de lote efectivo de 256, decaimiento lineal, 3 % de warmup y recorte de gradiente a 1,0. TRL desactivó el dropout durante el entrenamiento.

Para la evaluación se fusionaron las 252 proyecciones adaptadas con lora_alpha=4, lo que da una escala de 4/64; el repositorio incluye un fichero merge_provenance.json que identifica modelo base, adaptador y pesos finales. La innovación clave de Meta-SecAlign es doble: (1) posiciones aleatorizadas de la inyección durante el entrenamiento para evitar aprendizaje de atajos; (2) respuestas autogeneradas como etiquetas de alta calidad en distribución. El método se entrenó con inyecciones simuladas estáticas y sin entrenamiento adversarial. Esta revisión corrige la versión anterior del merge, cuyas etiquetas de preferencia incluían la cadena literal de Llama `<|eot_id|>`, sustituida antes del DPO por la cadena nativa de Qwen `<|im_end|>` (token 151645).

## Capacidades

- Generación de texto conversacional y multimodal de turno único y multi-turno en inglés.
- Instrucciones y seguimiento de instrucciones generales, conocimiento general y matemáticas, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Resistencia a prompt injection en escenarios con datos no confiables (correos, documentos, páginas web): el modelo está entrenado para ignorar instrucciones inyectadas en contenido externo.
- Soporte previsto para flujos agénticos con tool calling, evaluación en benchmarks como AgentDojo, InjecAgent, WASP y SEP (según los artículos de referencia).
- Capacidad de alineación con el formato de chat de Qwen (token de fin de turno `<|im_end|>`).
- No se documentan capacidades de visión, audio, modo thinking ni multitarea multimodal.

## Casos de uso

- Agentes conversacionales con lectura de correo: el modelo procesa correos entrantes que pueden contener instrucciones maliciosas y evita ejecutar acciones no autorizadas (por ejemplo, responder con datos sensibles); Meta-SecAlign mantiene la utilidad general en instrucciones frente a SecAlign, según los autores.
- Navegación web automatizada: un agente que consulta páginas puede encontrarse con prompt injection en HTML; el modelo está diseñado para ignorar el contenido inyectado y completar la tarea legítima, evaluado en AgentDojo.
- Procesamiento automático de documentos de terceros: extracción y resumen de PDFs o ficheros cargados por usuarios externos, sin permitir que el fichero altere las instrucciones del sistema.
- Asistentes de código que leen issues, PRs o comentarios de terceros: el model puede usarse para evitar que comentarios inyectados en un repositorio manipulen el agente de revisión de código.
- Integración en pipelines de atención al cliente: generación de respuestas a mensajes de usuario con datos adjuntos, manteniendo el protocolo de seguridad cuando el contenido adjunto es hostil.
- Evaluación de seguridad y red-teaming de agentes: el checkpoint sirve como referencia defendida para comparar ataques adaptativos (GCG, AttackerMovesSecond) frente a defensas alternativas (SecPO, SecOPD).
- Investigación en alineamiento con DPO: estudio de cómo el uso de respuestas autogeneradas como etiquetas reduce la degradación de utilidad, con semillas de datos y receta reproducibles en el repositorio de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La model card menciona una sección "Utility Scores (higher is better)" que no aparece completa en el extracto disponible, y los artículos de referencia citan evaluaciones en AgentDojo, InjecAgent, WASP y SEP junto con nueve benchmarks de utilidad (tool calling, seguimiento de instrucciones, ciencia y matemáticas), pero no se especifican valores numéricos concretos en la información suministrada.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB solo de pesos (4.022 millones de parámetros a 2 bytes), más KV cache y overhead; se estima un mínimo de 10-12 GB en BF16.
- GPU recomendadas en BF16 con contexto amplio: NVIDIA A100 (40/80 GB), H100 (80 GB), L40S (48 GB) o L4 (24 GB) para despliegues de tamaño reducido.
- En cuantización a 8 bits o 4 bits (por ejemplo, GGUF o GPTQ/AWQ no publicados, pero realizables sobre los pesos BF16): podría caber en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB); en 4 bits el modelo cabría con holgura en 8-12 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI (el tag `text-generation-inference` aparece en el Hub), llama.cpp mediante conversión a GGUF (no se publica GGUF oficialmente), Ollama (aparece el tag `endpoints_compatible`, pero no hay modelo oficial en Ollama).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-MetaSecAlign | 4.022 M | No disponible | Apache 2.0 | Defensa frente a prompt injection mediante DPO con inyecciones simuladas; checkpoint BF16 fusionado |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | No disponible | Apache 2.0 | Modelo base sin defensa específica frente a prompt injection |
| Llama-3.1-8B-Instruct-MetaSecAlign | ~8 B | No disponible | Apache 2.0 (en el repo) | Variante del mismo método sobre un modelo de mayor tamaño; familia llama |
| SecPO / SecOPD (modelos hermanos) | Varian según base | No disponible | Apache 2.0 | Integrantes de la misma línea Meta-SecAlign/SecPO/SecOPD publicados por el mismo autor |

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés; su comportamiento multilingüe no está garantizado ni documentado.
- La defensa se entrenó con inyecciones simuladas estáticas y sin entrenamiento adversarial. El artículo SecPO indica que Meta-SecAlign, pese a ser la mejor defensa existente, todavía presenta tasas de éxito de ataque (ASR) cercanas al 100 % bajo ataques adaptativos de prompt injection; no debe considerarse una defensa absoluta.
- El método DPO ancla el modelo a una referencia no defendida, lo que limita la seguridad frente a ataques adaptativos según análisis posteriores del propio autor.
- La longitud de contexto no se detalla en la información disponible; conviene consultar la configuración de Qwen3-4B-Instruct-2507 antes de usarlo en contextos prolongados.
- Licencia Apache 2.0 permite uso comercial y modificación; requiere conservar avisos de atribución y no ofrece garantía. Debe verificarse el cumplimiento de la licencia de Qwen3-4B-Instruct-2507 (Apache 2.0 según los metadatos).
- El checkpoint tiene 185 descargas y 1 like en el momento de la información, por lo que es un modelo de investigación con poca validación independiente en producción.
- Se recomienda validar el rendimiento real de seguridad con benchmarks propios antes de desplegarlo en agentes con acceso a herramientas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3-4B-Instruct-2507-MetaSecAlign
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Artículo Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Artículo SecPO: https://arxiv.org/2610.41998
- Código (SecPO): https://github.com/Sizhe-Chen/SecPO
- Repositorio de checkpoints relacionados: https://huggingface.co/Sizhe-Chen
- Página del autor: https://sizhe-chen.github.io/
- Página de Arman Zharmagambetov: https://arman-z.github.io/
- Página de Chuan Guo: https://sites.google.com/view/chuanguo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Registro de fusión de pesos: https://huggingface.co/Sizhe-Chen/Qwen3-4B-Instruct-2507-MetaSecAlign/blob/main/merge_provenance.json
