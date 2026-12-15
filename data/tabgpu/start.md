# tabgpu/start

## Resumen

`tabgpu-start` es un modelo de lenguaje extremadamente pequeño (292.800 parámetros según los metadatos del Hub, 260K según la model card) desarrollado por tabgpu como demo técnica para ejecutar inferencia LLM directamente en una pestaña de navegador mediante WebGPU. Se trata de un fine-tuning de `karpathy/tinyllamas` (concretamente el checkpoint `stories260K`, entrenado sobre TinyStories) especializado en responder preguntas concretas sobre el producto TabGPU.

El modelo no pretende ser un asistente general: es un clasificador de intenciones disfrazado de LLM conversacional, con un conjunto fijo de respuestas entrenadas (saludos, configuración de herramientas como aider, cline, goose, opencode, curl, etc., y preguntas sobre privacidad, precios o límites). Todo lo que no coincide con los stems entrenados devuelve una respuesta genérica de "soy un modelo demo de 1 MB".

Su relevancia es fundamentalmente demostrativa: muestra que es viable distribuir un GGUF de ~1 MB, cargarlo con llama.cpp/wllama en el navegador y servir respuestas por ChatML sin infraestructura de servidor, con placeholders `{{url}}` y `{{key}}` que la página sustituye en cliente para no exponer credenciales al modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada de llama2.c / stories260K) |
| Parámetros totales | 292.800 (metadatos Hub); 260K según model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (valor usado en el ejemplo de `llama-server -c 1024`; contexto nativo de stories260K) |
| Tipos de cuantización | GGUF (cuantización concreta no especificada; el repo ocupa ~1 MB) |
| Idiomas soportados | inglés (no se declaran idiomas en el Hub; las respuestas entrenadas están en inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `karpathy/tinyllamas` (`stories260K`), un transformer decoder-only de arquitectura Llama con vocabulario original y ~260K parámetros, preentrenado sobre el dataset TinyStories. Sobre esa base, tabgpu aplica un fine-tuning supervisado en CPU de 9000 pasos (~47 minutos) usando `finetune.py`, con dos componentes en la pérdida: entropía cruzada sobre las respuestas objetivo en el prompt ChatML exacto que envía llama.cpp, y divergencia KL frente al modelo original congelado sobre texto muestreado por el propio modelo base, para mantener los pesos cerca de stories260K y evitar colapso.

El conjunto de entrenamiento se genera con `answers.mjs`, que produce `answers.json` con cada respuesta, sus stems de pregunta y los prompts que disparan la respuesta fija. Antes de exportar el GGUF se ejecuta un gate greedy que reproduce todas las preguntas entrenadas y prompts desconocidos de validación, exigiendo coincidencia token a token; el resultado reportado es `gate: trained 291/291, held-out unknown 46/50`. El modelo se exporta como GGUF con plantilla de chat ChatML, compatible con llama.cpp, wllama y llama-server sin modificaciones.

## Capacidades

- Generación de texto en inglés muy acotada a un conjunto fijo de intenciones sobre TabGPU.
- Enrutado de preguntas por coincidencia de stems (insensible a mayúsculas y a signos `?`, `!`, `.`).
- Respuestas con placeholders `{{url}}` y `{{key}}` que la página sustituye en cliente; el modelo nunca ve endpoint ni clave reales.
- Cobertura de temas: saludo, introducción a TabGPU, privacidad, precios/Pro, límites del plan gratuito, modelos disponibles, velocidad, instalación, y configuración de herramientas (pi, omp, hermes, opencode, aider, cline, goose, openharness, openclaw, vibe, continue, curl).
- Respuesta genérica de fallback para entradas fuera de dominio ("I am a 1 MB demo model and only know about TabGPU…").
- Compatibilidad con la API OpenAI de llama-server (`/v1/chat/completions`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Multilingüe: no; solo inglés.

## Casos de uso

- Demo de inferencia LLM en navegador con WebGPU: el modelo se carga como GGUF de ~1 MB en la pestaña y responde a las preguntas frecuentes de la landing de TabGPU, demostrando el flujo completo sin backend.
- Onboarding interactivo de la web de TabGPU: cada pregunta típica de un visitante ("How can I use TabGPU?", "Is it private?", "Is it free?") dispara una respuesta preentrenada con el snippet de configuración correspondiente.
- Generación de snippets de configuración para clientes LLM: las respuestas de las intenciones `pi`, `omp`, `hermes`, `opencode`, `aider`, `cline`, `goose`, `openharness`, `openclaw`, `vibe`, `continue` y `curl` incluyen la ruta del fichero y el comando listo para copiar.
- Test de integración de pipelines GGUF: por su tamaño mínimo y su gate token a token, sirve como caso de prueba reproducible para validar carga, plantilla ChatML y servidor `llama-server` en CI.
- Ejemplo didáctico de fine-tuning con KL a modelo congelado: el par `finetune.py` + `answers.mjs` documenta un flujo completo de especialización de un modelo de 260K en CPU en menos de una hora.
- Verificación de privacidad en cliente: al usar placeholders en lugar de credenciales reales, el modelo puede demostrar que la sustitución de endpoint y API key ocurre fuera del modelo, en el DOM de la página.
- Prueba de concepto de sustitución de FAQ estáticas por un LLM en el navegador: reduce el JavaScript de enrutado a un único GGUF de 1 MB servido estáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es la métrica del gate greedy: `trained 291/291` (coincidencia token a token en todas las preguntas entrenadas) y `held-out unknown 46/50` en prompts desconocidos de validación.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en cualquier cuantización GGUF razonable para un modelo de ~260K parámetros y ~1 MB de fichero.
- GPU recomendadas: cualquier GPU con soporte WebGPU (el caso de uso principal es el navegador); también funciona en CPU con llama.cpp.
- Cabe en cualquier GPU consumer, integrada o incluso en CPU sin GPU dedicada.
- Opciones de despliegue: wllama/WebGPU en navegador, llama.cpp, llama-server (`llama-server -m tabgpu-start.gguf -c 1024`), y cualquier runtime GGUF compatible con arquitectura Llama y plantilla ChatML.
- Latencia y throughput: no disponibles cifras publicadas; con 260K parámetros la inferencia es prácticamente instantánea en cualquier hardware moderno, pero no se aportan medidas concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| tabgpu-start | 292.800 (260K en model card) | 1024 | MIT | GGUF | Demo FAQ de TabGPU en navegador |
| karpathy/tinyllamas stories260K | ~260K | 512 (nativo de stories260K) | MIT | bin/GGUF | Generación de cuentos cortos en inglés |
| karpathy/tinyllamas stories15M | ~15M | 512 | MIT | bin/GGUF | Generación de cuentos, mayor calidad |
| Modelos FAQ basados en reglas / enrutado por stems | n/a | n/a | variable | n/a | Alternativa no-LLM al mismo problema |

La comparativa relevante es frente a `stories260K` original: `tabgpu-start` conserva arquitectura, vocabulario y tamaño, pero sustituye la generación libre de cuentos por respuestas fijas a un conjunto cerrado de intenciones, con un gate que garantiza coincidencia exacta en las 291 preguntas entrenadas. Frente a `stories15M`, el modelo de tabgpu es ~50 veces más pequeño y no generaliza a texto libre; su ventaja es el tamaño de ~1 MB para carga instantánea en navegador.

## Limitaciones y advertencias

- No es un asistente: fuera de los stems entrenados devuelve siempre la misma respuesta de fallback; no mantiene conversaciones multi-turno reales.
- Riesgo de alucinación muy acotado pero no nulo: al ser un modelo de 260K, cualquier prompt fuera de distribución puede producir texto incoherente, aunque el fine-tuning con KL y el gate reducen el riesgo en el dominio entrenado.
- Solo inglés; no se declaran otros idiomas y el vocabulario TinyStories está orientado a cuentos infantiles en inglés.
- Contexto muy corto (1024 tokens en el ejemplo de despliegue), insuficiente para documentos o conversaciones largas.
- Las respuestas incluyen placeholders `{{url}}` y `{{key}}`; si se despliega fuera de la página de TabGPU, el consumidor debe sustituirlos o las respuestas serán inutilizables.
- Licencia MIT, sin restricciones para uso comercial, pero el modelo está especializado en el producto TabGPU, por lo que su utilidad fuera de ese contexto es marginal.
- El gate de validación reporta 46/50 en prompts desconocidos: un 8% de entradas fuera de dominio no devuelve el fallback esperado, caveat relevante si se usa como clasificador de intenciones en producción.
- No soporta tool calling, agentes, visión ni modo thinking; no debe evaluarse frente a modelos conversacionales de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/tabgpu/start
- Modelo base: https://huggingface.co/karpathy/tinyllamas
- Checkpoint stories260K: https://huggingface.co/karpathy/tinyllamas/tree/main/stories260K
- llama2.c: https://github.com/karpathy/llama2.c
- Web de TabGPU: https://tabgpu.com
