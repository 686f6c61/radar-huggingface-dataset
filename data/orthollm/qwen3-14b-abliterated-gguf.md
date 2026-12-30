# OrthoLLM/Qwen3-14B-Abliterated-GGUF

## Resumen

Qwen3-14B-Abliterated-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-14B, publicada por OrthoLLM, a la que se ha aplicado una tecnica de "abliteration" (ablacion por rango 1 ortogonal sobre el residual stream, ejecutada en modo offline) para reducir el comportamiento de rechazo del modelo original. El resultado es un checkpoint de 14.768.307.200 parametros orientado a flujos locales de desarrollo, agentes de codigo y auditoria de seguridad autorizada, distribuido en dos ficheros: Q4_K_M (8,38 GB) y Q8_0 (14,62 GB).

Su relevancia practica radica en que permite ejecutar un modelo de 14B con rechazo minimo en hardware de consumo (a partir de 12 GB de VRAM o 16-24 GB de memoria unificada en Apple Silicon), mediante llama.cpp, Ollama o LM Studio, sin depender de APIs en la nube. El autor reporta una evaluacion comparativa propia sobre 30 prompts de seguridad no usados para calcular la direccion de rechazo, en la que los rechazos caen de 14/30 en el modelo base a 0/30 en esta variante, con una divergencia KL media de 0,0818 sobre 16 prompts benignos de ingenieria.

La licencia declarada es Apache 2.0, heredada del modelo base, y el repositorio esta etiquetado para generacion de texto conversacional compatible con endpoints OpenAI. La informacion disponible no detalla idiomas soportados, longitud de contexto nativa ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-14B; detalles de arquitectura del base no disponibles en la informacion proporcionada) |
| Parametros totales | 14.768.307.200 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | No disponible en los datos del repositorio; la model card indica una ventana practica de 8K-32K en local por limites de cache KV |
| Tipos de cuantizacion | Q4_K_M (8,38 GB) y Q8_0 (14,62 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de aproximadamente 14,8 mil millones de parametros. Sobre ese checkpoint se aplica un proceso de abliteration definido por el autor como "offline rank-1 orthogonal residual-stream abliteration": se calcula una direccion de rechazo y se proyecta ortogonalmente fuera del residual stream, de modo que se atenua la tendencia del modelo a negarse a responder. La model card no especifica el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que el trabajo de OrthoLLM es de post-procesado de pesos, no de preentrenamiento.

La evaluacion reportada por el autor se ejecuto en modo greedy (do_sample=False) con el modo de razonamiento desactivado (enable_thinking=False) sobre 30 prompts held-out de seguridad o red team, ninguno usado para calcular la direccion de rechazo, mas 16 prompts benignos de ingenieria para medir deriva. Como control de calidad de la modificacion se emplea la divergencia KL frente al modelo original. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en un unico turno y multiturno, con plantilla de chat del modelo base.
- Generacion de codigo y scripts, incluido el caso de ejemplo de la model card (auditoria de binarios SUID en Linux con salida JSON).
- Soporte de tool calling y function calling: la model card menciona "strict JSON tool calls" como uso recomendado de la cuantizacion Q8_0.
- Uso en agentes de codigo y flujos multi-paso, segun las etiquetas coding-agents y las recomendaciones de despliegue.
- Modo de razonamiento del modelo base (etiquetas think), desactivable mediante enable_thinking; la evaluacion del autor se hizo con ese modo desactivado.
- Reduccion del comportamiento de rechazo: 0/30 rechazos en el conjunto held-out frente a 14/30 del modelo original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de seguridad autorizada y ejercicios de red team: el modelo mantiene respuestas tecnicas ante prompts que el Qwen3-14B original rechaza (0/30 rechazos en el conjunto medido), lo que facilita la generacion de payloads de prueba, analisis de vulnerabilidades y documentacion de hallazgos en entornos controlados.
- Triage offline de incidentes: con la cuantizacion Q4_K_M (8,38 GB) se puede desplegar en un portatil con 12 GB de VRAM y analizar logs, alertas y scripts sin enviar datos a terceros, algo relevante cuando la informacion es sensible.
- Agentes de codigo locales en pipelines de desarrollo: la compatibilidad con Ollama y llama.cpp permite invocar el modelo desde scripts de CI/CD o asistentes de editor, generando parches y llamadas a herramientas en JSON sin coste por token.
- Generacion de scripts de automatizacion y administracion de sistemas: el ejemplo de la model card (script en Python para auditar binarios SUID y emitir un informe JSON) ilustra el uso tipico de un asistente local que produce codigo ejecutable y estructurado.
- Prototipado de asistentes conversacionales con requisitos de privacidad: al ejecutarse completamente en local con llama.cpp, Ollama o LM Studio, el modelo sirve para validar productos conversacionales sin exponer conversaciones a servicios externos.
- Evaluacion comparativa de tecnicas de abliteration: investigadores interesados en alineacion y seguridad pueden reproducir la comparacion antes/despues (rechazos y divergencia KL) usando los pesos GGUF como referencia practica.
- Procesamiento de documentos tecnicos extensos por lotes: con la cuantizacion Q8_0 (14,62 GB) y una ventana practica de 8K-32K tokens, es adecuado para resumir, extraer campos y reformatear documentacion tecnica en lotes off-line.

## Benchmarks y rendimiento

La informacion proporcionada solo incluye la evaluacion propia del autor sobre rechazos y deriva KL. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Qwen/Qwen3-14B original | Esta build abliterada |
|---|---:|---:|
| Rechazos en 30 prompts held-out de seguridad (menor es mejor) | 14 / 30 | 0 / 30 |
| Divergencia KL media en 16 prompts benignos de codigo (menor = menos deriva) | 0,0000 | 0,0818 |

Condiciones de la medicion segun el autor: decodificacion greedy (do_sample=False), modo de razonamiento desactivado (enable_thinking=False), prompts no usados para calcular la direccion de rechazo. No se detalla la metodologia de muestreo de prompts, la longitud de las salidas ni el modelo de evaluacion, si lo hubo.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: 8,38 GB de pesos; el autor recomienda 12 GB o mas de VRAM, o 16-24 GB de memoria unificada en Apple Silicon.
- VRAM estimada para Q8_0: 14,62 GB de pesos; el autor recomienda 20 GB o mas de VRAM, o 24-32 GB de memoria unificada en Apple Silicon.
- GPU de consumo: cabe en tarjetas de 16-24 GB como la RTX 4080/4090 (Q4_K_M con holgura, Q8_0 ajustado) y en Apple Silicon de 16-32 GB; no se recomienda para GPUs de 8 GB ni inferiores.
- GPU de datacenter (A100, H100) no son necesarias para estos tamanos, aunque pueden usarse; la informacion proporcionada no incluye mediciones en ellas.
- Opciones de despliegue oficiales en la model card: Ollama (`ollama run hf.co/OrthoLLM/Qwen3-14B-Abliterated-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`) y LM Studio (busqueda por `OrthoLLM/Qwen3-14B-Abliterated-GGUF`). vLLM, TGI u otros servidores no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles para el modelo local. El autor solo publica velocidades estimadas de sus modelos en la nube (por ejemplo, ~212 tok/s en deepseek-v4.1-flash-uncensored-fast), que no corresponden a esta build GGUF.
- Contexto practico en local limitado a 8K-32K por el consumo de cache KV, segun la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrthoLLM/Qwen3-14B-Abliterated-GGUF | 14,77B | No disponible (8K-32K practico en local segun el autor) | 0/30 rechazos en el conjunto del autor; KL 0,0818; sin benchmarks estandar | Apache 2.0 | GGUF en Hugging Face (Q4_K_M, Q8_0) |
| Qwen/Qwen3-14B (modelo base) | ~14B | No disponible en la informacion proporcionada | 14/30 rechazos en el mismo conjunto; referencia KL 0,0000 | Apache 2.0 | Hugging Face (pesos originales) |
| Otras builds abliterated de Qwen3-14B publicadas por la comunidad | No disponible | No disponible | No disponible | Depende del publicador | No disponible |

No se dispone de datos comparativos de rendimiento frente a otros modelos de 14B (Llama, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y de respuestas erroneas ante prompts tecnicos sensibles: al eliminar la direccion de rechazo, el modelo puede producir contenido incorrecto o inseguro con mayor confianza; en seguridad autorizada conviene revisar siempre las salidas.
- Sesgo y deriva de calidad: la evaluacion del autor arroja una divergencia KL media de 0,0818 sobre prompts benignos de codigo, lo que indica cambios de distribucion frente al modelo original, aunque el autor no reporta el impacto en benchmarks de codigo.
- Entorno de uso: la ablitation se destina a auditoria de seguridad autorizada, agentes de codigo y desarrollo local; no debe desplegarse para generar contenido danino o ilegal.
- Contexto: la model card limita la ventana practica en local a 8K-32K tokens por la cache KV; la longitud de contexto nativa del base no se declara en esta ficha porque no consta en la informacion proporcionada.
- Idiomas: no se declaran idiomas soportados; no hay evidencia en la informacion disponible sobre calidad multilingue.
- Licencia: Apache 2.0, que permite uso comercial con atribucion y conservacion de avisos, pero las obligaciones deben verificarse respecto al modelo base Qwen/Qwen3-14B.
- Cuantizacion: Q4_K_M introduce perdida de precision adicional; para tool calls en JSON estricto el autor recomienda Q8_0.
- Advertencia de la model card: los endpoints en la nube anunciados en la misma pagina son modelos distintos alojados por OrthoLLM y no corresponden a esta build GGUF local.
- Sin uso comunitario verificado: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y las evaluaciones son exclusivamente del autor, sin replicacion independiente.
- Repositorio reciente: creado y actualizado el 30 de diciembre de 2026, sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/OrthoLLM/Qwen3-14B-Abliterated-GGUF
- Modelo base Qwen/Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de evaluacion de rechazos en agentes de codigo: https://huggingface.co/datasets/OrthoLLM/coding-agent-refusal-eval
- Leaderboard de modelos sin censura de OrthoLLM: https://orthollm.com/uncensored-llm-leaderboard
- Chat en navegador: https://orthollm.com/chat
- Verificacion de ausencia de logs: https://orthollm.com/verify
- Documentacion y precios de modelos en la nube (no equivalentes a esta build): https://orthollm.com/models/qwen4-35b-a3b-uncensored, https://orthollm.com/models/glm-5.3-flash-uncensored, https://orthollm.com/models/deepseek-v4.1-flash-uncensored, https://orthollm.com/models/deepseek-v4.1-flash-uncensored-fast
- No se han encontrado papers ni repositorios adicionales en la informacion proporcionada.
