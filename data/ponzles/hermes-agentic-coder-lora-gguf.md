# ponzles/Hermes-Agentic-Coder-LoRA-GGUF

## Resumen

Hermes-Agentic-Coder-LoRA-GGUF es un modelo de lenguaje publicado por el usuario ponzles en Hugging Face, distribuido en formato GGUF y orientado a tareas de programacion agentica, ingenieria de software y uso en terminal. Se trata de un merge de LoRAs construido sobre la familia Qwen3.8-27B, combinando seis modelos base o adaptadores: Qwen/Qwen3.8-27B, RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b y Shockem/Qwen3.8-27b-Terse-Coder-LoRA. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas de la base.

El modelo busca resolver el problema del coding agentico de largo contexto con eficiencia de tokens: los tags de la model card mencionan explicitamente "agentic-coding", "terminal", "long-context", "token-efficiency" y "harness-adapter", lo que apunta a un uso previsto como motor de agentes que operan sobre repositorios y entornos de terminal. La licencia es Apache 2.0, lo que facilita su adopcion comercial.

La relevancia actual radica en su empaquetado en GGUF para llama.cpp y LM Studio, lo que permite desplegarlo en hardware de consumo, y en la estrategia de merge de LoRAs especializadas (coder terso, thinking, super-adapter) para concentrar varias habilidades en un unico checkpoint. No obstante, la informacion publica disponible es escasa: no se detallan datos de entrenamiento, benchmarks ni composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 1.400.733.696 (dato real de safetensors); la nomenclatura del base sugiere 27B, discrepancia no aclarada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los tags mencionan "long-context") |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,6 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3.8-27B, si bien la model card no aporta detalles sobre la configuracion de capas, atencion o posibles componentes MoE. El modelo se ha construido mediante un merge de LoRAs (base_model_relation: merge) que combina seis checkpoints: la base Qwen3.8-27B, DaisyRose-27B, el super-adapter de harness-hub, ThinkingCap-Qwen3.8-27B, Swift-1.5-Qwen3.8-27b y Terse-Coder-LoRA. Esta estrategia busca fusionar habilidades especializadas (razonamiento tipo thinking, codificacion concisa, adaptacion a harness de agentes) en un unico modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla de la mencion a "token-efficiency" y "harness-adapter" en los tags, que sugieren un diseno orientado a reducir el consumo de tokens en bucles agenticos. La discrepancia entre el nombre "27B" de la base y los 1.400 millones de parametros reportados en safetensors no se explica en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento general, heredados de la base Qwen3.8-27B.
- Codificacion y programacion agentica: el modelo esta etiquetado como "agentic-coding" y "software-engineering".
- Operacion en terminal: tag "terminal", orientado a tareas de linea de comandos y automatizacion.
- Contexto largo: tag "long-context", pensado para repositorios y conversaciones extensas (longitud concreta no disponible).
- Eficiencia de tokens: tag "token-efficiency", optimizado para reducir coste en bucles multi-paso.
- Adaptacion a harness de agentes: tag "harness-adapter".
- Capacidades multimodales: pipeline image-text-to-text, lo que implica entrada de imagen y texto.
- Modo thinking: la base ThinkingCap-Qwen3.8-27B sugiere soporte de etiquetas think (no confirmado en la card).
- Soporte de tool calling / function calling: no disponible de forma explicita.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codificacion autonomo: el modelo puede integrarse en un harness de agentes para leer repositorios, editar ficheros y ejecutar comandos, aprovechando su orientacion a "agentic-coding" y su adaptacion a harness.
- Automatizacion de terminal: gracias al tag "terminal", es adecuado para generar y encadenar comandos de shell en tareas de administracion y scripting.
- Asistente de ingenieria de software en IDE: puede emplearse para refactorizacion, generacion de tests y explicacion de codigo dentro de flujos de desarrollo.
- Procesamiento de documentacion tecnica con imagenes: al ser image-text-to-text, permite interpretar diagramas, capturas de pantalla y documentacion visual junto con texto.
- Pipelines de CI/CD con eficiencia de tokens: su enfoque en token-efficiency lo hace util para agentes que realizan muchas llamadas cortas en integracion continua.
- Despliegue local en estaciones de trabajo: al estar en GGUF y ser compatible con llama.cpp y LM Studio, permite ejecutar el modelo en hardware de consumo para tareas de codigo sin depender de la nube.
- Prototipado rapido de agentes multi-paso: el contexto largo y el modo thinking (si se confirma) facilitan razonamientos encadenados sobre bases de codigo extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo GGUF ocupa 9,6 GB, lo que sugiere que las cuantizaciones mas bajas pueden caber en GPUs de 12-16 GB, pero no se confirma.
- GPU recomendadas: no disponible. Por tamano del repo, una RTX 4090 (24 GB) o A100/H100 serian suficientes para cuantizaciones altas, sin datos oficiales.
- Compatibilidad con GPU de consumo: probable en tarjetas con 12 GB o mas segun cuantizacion, no confirmado.
- Opciones de despliegue: llama.cpp y LM Studio (explicitos en los tags); vLLM y TGI no confirmados para este formato GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hermes-Agentic-Coder-LoRA-GGUF | 1.400.733.696 (safetensors) | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Qwen3.8-27B (base) | 27B (segun nombre) | no disponible | no disponible | safetensors | Hugging Face |
| Terse-Coder-LoRA (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ThinkingCap-Qwen3.8-27B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.8-27B, hereda los sesgos de la base, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado; en tareas de codigo y terminal puede generar comandos incorrectos o peligrosos, por lo que requiere supervision humana.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los idiomas soportados no se especifican.
- Discrepancia de parametros: el nombre del base indica 27B pero safetensors reporta 1.400 millones; conviene verificar el checkpoint real antes de desplegar.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los seis modelos base del merge, no detalladas.
- Caveats de produccion: la informacion publica es escasa (sin benchmarks, sin datos de entrenamiento); no se recomienda su uso en produccion critica sin evaluacion propia.
- Formato GGUF: orientado a llama.cpp y LM Studio; el soporte en otros servidores de inferencia no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Hermes-Agentic-Coder-LoRA-GGUF
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base RadixArk/DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo base harness-hub/Qwen3.8-27B-super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo base bottlecapai/ThinkingCap-Qwen3.8-27B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Modelo base ukisai/Swift-1.5-Qwen3.8-27b: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo base Shockem/Qwen3.8-27b-Terse-Coder-LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
