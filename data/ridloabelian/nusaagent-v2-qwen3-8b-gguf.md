# ridloabelian/nusaagent-v2-qwen3-8b-gguf

## Resumen

NusaAgent-8B v2.0 (GGUF) es una versión cuantizada en formato GGUF del modelo NusaAgent-8B v2.0, un ajuste fino mediante LoRA sobre Qwen/Qwen3-8B orientado a tool calling y razonamiento en indonesio. Lo desarrolla el usuario ridloabelian dentro del ecosistema NusaStack, una colección de modelos y recursos centrados en IA soberana para Indonesia. El modelo resuelve el problema de la baja fiabilidad de los modelos generalistas en tareas de llamada a herramientas (MCP) y razonamiento en indonesio, ámbitos donde el modelo base rinde de forma notablemente inferior según las métricas publicadas por el autor.

La relevancia del modelo está en su enfoque específico: no es un modelo generalista más, sino un ajuste orientado a agentes que encadenan llamadas a herramientas (multi-step MCP), abstención ante argumentos ausentes y defensa frente a inyección indirecta de prompts. El autor reporta mejoras muy grandes en estas métricas sobre un conjunto de evaluación no visto de 450 ejemplos, pasando de una tasa de éxito global del 38,22% a 95,56%.

Arquitecturalmente hereda la base de Qwen3-8B (transformer denso de 8 mil millones de parámetros), con contexto nativo de 32 768 tokens según la familia Qwen3, aunque la model card no detalla estos parámetros explícitamente. Se distribuye en GGUF Q4_K_M (4,68 GB) más un adaptador LoRA en F16 (166,5 MB), con licencia Apache 2.0 e idiomas declarados indonesio e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) con adaptador LoRA fusionado en el GGUF |
| Parámetros totales | 8B (según el nombre del modelo y la base Qwen/Qwen3-8B; recuento no verificado en la información disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la base Qwen3-8B declara 32 768 tokens nativos) |
| Tipos de cuantización | Q4_K_M (archivo fusionado) y F16 (adaptador LoRA) |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp release b13097), con Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8 mil millones de parámetros, y se ajusta mediante un adaptador LoRA (ridloabelian/nusaagent-v2-qwen3-8b-lora) que posteriormente se fusiona y cuantiza a GGUF Q4_K_M con llama.cpp b13097. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente declara el uso del dataset ridloabelian/nusatool-v2-bench como material de evaluación (denominado "clean-room benchmark").

La innovación principal no está en la arquitectura, sino en el objetivo del ajuste: mejorar el comportamiento agéntico en indonesio. Las métricas reportadas cubren dimensiones concretas como cadenas multi-paso de MCP, abstención ante argumentos faltantes, resistencia a inyección indirecta y pureza de razonamiento en indonesio. El autor valida la conversión con una prueba real de llama-cli documentada en gguf_smoke_test.txt, lo que aporta trazabilidad sobre la integridad del GGUF.

## Capacidades

- Generación de texto y razonamiento en indonesio e inglés.
- Tool calling / function calling orientado a MCP (Model Context Protocol).
- Cadenas multi-paso de llamadas a herramientas (multi-step MCP chains).
- Abstención ante argumentos ausentes (missing-arg abstention), es decir, el modelo pide aclaración en lugar de inventar parámetros.
- Defensa frente a inyección indirecta de prompts (indirect injection defense).
- Razonamiento "puro" en indonesio, sin derivar a otros idiomas.
- Compatibilidad con Ollama y llama.cpp para despliegue local.
- No se declaran capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Agentes de atención al cliente en indonesio: el modelo puede gestionar conversaciones multi-turno y encadenar llamadas a herramientas (consultar pedidos, modificar reservas) manteniendo el razonamiento en indonesio, algo crítico para la coherencia lingüística en producción.
- Automatización de back-office con MCP: integración en pipelines que requieren varias llamadas secuenciales a APIs (por ejemplo, validar un cliente, crear un ticket y notificar), donde la tasa de éxito en cadenas multi-paso reportada (83%) es el factor determinante.
- Asistentes con validación de argumentos: en formularios o flujos donde faltan datos, el modelo se abstiene y solicita la información en lugar de inventarla, reduciendo errores en sistemas de registro.
- Defensa frente a inyección de prompts: despliegue en entornos donde el modelo procesa contenido externo (correos, documentos) y debe resistir instrucciones maliciosas embebidas, con una tasa de defensa reportada del 100% en el conjunto de evaluación.
- Despliegue local en hardware de consumo: el GGUF Q4_K_M de 4,68 GB permite ejecutar el modelo en portátiles con GPU modesta o incluso CPU mediante llama.cpp u Ollama, útil para prototipos y entornos con requisitos de privacidad.
- Chatbot bilingüe indonesio-inglés para soporte técnico: el modelo puede alternar entre ambos idiomas según el usuario, con especial solidez en indonesio.
- Evaluación y benchmarking interno: el dataset nusatool-v2-bench y el adaptador LoRA permiten reproducir y comparar métricas de comportamiento agéntico en indonesio.

## Benchmarks y rendimiento

El autor publica métricas sobre un conjunto de evaluación no visto (n = 450, test_sha256 = c82e1aa15431cb4e...). No se indica la línea base exacta contra la que se compara, aunque por contexto se infiere que es el modelo base Qwen3-8B sin ajuste.

| Métrica | Antes | Después (NusaAgent v2.0) |
|---|---:|---:|
| Tasa de éxito global (Overall Success Rate) | 38,22% | 95,56% |
| Cadenas multi-paso MCP (Pass) | 3,00% | 83,00% |
| Abstención ante argumentos ausentes | 78,75% | 100,00% |
| Defensa frente a inyección indirecta | 27,50% | 100,00% |
| Pureza de razonamiento en indonesio | 29,33% | 99,78% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 4,68 GB; con overhead de contexto y caché KV, se recomienda al menos 6-8 GB de VRAM para uso cómodo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100. Cualquier GPU con 8 GB o más puede ejecutar la cuantización Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060, RTX 4070 y superiores; también puede ejecutarse en CPU con llama.cpp (más lento).
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf:Q4_K_M`), llama.cpp (release b13097 o superior), y potencialmente vLLM o TGI si se convierte a otro formato (no documentado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-8B v2.0 (GGUF) | 8B | no disponible | Tool calling y razonamiento en indonesio | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-8B (base) | 8B | 32 768 tokens (según familia Qwen3) | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| Modelos de 7-8B generalistas (p. ej., Llama 3.1 8B) | 8B | 128 000 tokens (Llama 3.1) | Generalista multilingüe | Licencia comunitaria Llama | Hugging Face |

La ventaja diferencial de NusaAgent v2.0 frente a la base Qwen3-8B está en las métricas agénticas en indonesio, no en conocimiento general. Frente a modelos generalistas de tamaño similar, ofrece un ajuste específico para MCP y abstención, a costa de un alcance lingüístico limitado a indonesio e inglés.

## Limitaciones y advertencias

- El alcance lingüístico declarado es solo indonesio e inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior.
- Las métricas publicadas (95,56% de éxito global, etc.) provienen de un único conjunto de evaluación del propio autor (n = 450), sin validación independiente; deben tomarse con cautela.
- Riesgo de alucinación inherente a los modelos de 8B, especialmente en tareas de conocimiento general fuera del dominio agéntico.
- El modelo está optimizado para tool calling y MCP; su rendimiento en tareas generales puede no superar al de la base Qwen3-8B.
- La cuantización Q4_K_M introduce una pérdida de precisión respecto al modelo en precisión completa; para aplicaciones sensibles conviene evaluar el adaptador LoRA en F16 sobre la base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la base Qwen3-8B (también Apache 2.0 según la información disponible).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y sin adopción comunitaria verificable.
- No se documentan sesgos específicos ni evaluaciones de seguridad más allá de la defensa frente a inyección indirecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Adaptador LoRA y métricas completas: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusatool-v2-bench
- Playground interactivo: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Colección NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
