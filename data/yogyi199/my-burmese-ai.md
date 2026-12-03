# yogyi199/my-burmese-ai

## Resumen

my-burmese-ai es un modelo de lenguaje conversacional derivado de Qwen2.5-3B-Instruct, afinado por el usuario yogyi199 y distribuido en formato GGUF para su uso con llama.cpp y Ollama. Con 3.085.938.688 parametros (aproximadamente 3,09 mil millones), se posiciona en la gama de modelos pequenos orientados a inferencia local en hardware de consumo. El autor indica que el ajuste fino y la conversion a GGUF se realizaron con Unsloth, una herramienta que acelera el entrenamiento y la exportacion de modelos.

El nombre del repositorio sugiere un ajuste orientado al idioma birmano (myanmar), aunque la model card no documenta explicitamente el dataset, los idiomas soportados ni el proceso de entrenamiento. La unica variante publicada es un cuantizado Q4_K_M, lo que limita las opciones de precision disponibles para el usuario final.

El modelo resulta relevante para quienes necesitan un LLM pequeno, desplegable en CPU o GPU modesta, con instrucciones conversacionales y compatibilidad con el ecosistema llama.cpp/Ollama. No obstante, la ausencia de benchmarks, licencia declarada y documentacion detallada obliga a tratarlo con cautela en entornos de produccion. Se trata de un artefacto de publicacion reciente (diciembre de 2026) sin descargas ni validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (el nombre sugiere birmano, no confirmado) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Qwen2.5 es una familia conocida por su soporte de contexto largo y capacidades multilingues, aunque las especificaciones exactas de la variante base no se detallan en la model card proporcionada.

El autor declara un ajuste fino (finetuning) seguido de conversion a GGUF mediante Unsloth. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si se emplearon tecnicas de RLHF, DPO o SFT supervisado, ni si se realizo merging de adaptadores. Tampoco se documenta si el ajuste fue de tipo LoRA/QLoRA o completo. La unica innovacion tecnica mencionada es el uso de Unsloth para acelerar el entrenamiento y la exportacion, lo que no constituye una innovacion arquitectonica del modelo en si.

## Capacidades

- Generacion de texto conversacional e instruccional, heredada de Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano del modelo.
- Generacion de codigo y matematicas a nivel basico, segun las capacidades de la base Qwen2.5.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp, lo que permite aplicar el formato de conversacion correcto.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere uso via API compatible con OpenAI en plataformas que lo soporten.
- Posible capacidad multilingue orientada al birmano, no verificada ni documentada.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistencia conversacional local en birmano: si el ajuste efectivamente se orienta a ese idioma, el modelo podria gestionar dialogos multi-turno en un equipo de escritorio sin conexion, gracias a su tamano reducido y formato GGUF.
- Despliegue en hardware de consumo: con 3,09 mil millones de parametros y cuantizacion Q4_K_M, puede ejecutarse en portatiles con CPU moderna o GPU integrada, lo que lo hace util para prototipos offline.
- Chatbot de soporte en entornos con recursos limitados: su tamano permite servirlo en un solo nodo modesto, aunque la falta de benchmarks impide garantizar calidad en dominios especializados.
- Traduccion o asistencia linguistica birmano-castellano/ingles: plausible si el ajuste cubre ese par de idiomas, pero sin datos que lo confirmen; requeriria validacion previa.
- Pruebas de integracion con llama.cpp y Ollama: el repositorio incluye un Modelfile de Ollama, lo que facilita experimentar con pipelines de inferencia local y comparar rendimiento.
- Educacion e investigacion: como ejemplo de flujo Unsloth + GGUF para quienes aprenden a afinar y exportar modelos pequenos.
- Generacion de texto de baja latencia en edge: adecuado para aplicaciones embebidas o de escritorio donde no se dispone de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,5 GB con Q4_K_M (el archivo pesa en torno a 1,9 GB; el resto es overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de gama media y baja.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM o TGI para este artefacto.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del contexto. En CPU moderna cabe esperar decenas de tokens por segundo, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| my-burmese-ai | 3,09 B | no disponible | no disponible | GGUF (Q4_K_M) | Ajuste de Qwen2.5-3B-Instruct, sin benchmarks |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 (base) | safetensors, GGUF | Modelo base original, con benchmarks publicados |
| Llama 3.2 3B Instruct | 3,21 B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa de Meta con contexto muy largo |
| Phi-3.5-mini-instruct | 3,82 B | 131.072 tokens | MIT | safetensors, GGUF | Orientado a razonamiento y codigo |

La comparativa se basa en caracteristicas publicas de los modelos base y alternativas; los datos de contexto y licencia de my-burmese-ai no estan confirmados por el autor.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia de Qwen2.5-3B-Instruct (Apache 2.0) antes de cualquier despliegue productivo.
- Ausencia total de benchmarks: no hay evidencia publica de calidad, lo que impide comparar objetivamente con alternativas.
- Documentacion minima: no se detallan dataset, idiomas, contexto ni proceso de entrenamiento, lo que dificulta evaluar sesgos y alucinaciones.
- Riesgo de alucinacion: inherente a modelos de 3 B; mayor en dominios especializados o idiomas de bajos recursos como el birmano.
- Posibles sesgos: al derivar de Qwen2.5 y de un ajuste no documentado, pueden persistir sesgos del corpus base y del dataset de afinado.
- Limitacion de contexto: se desconoce la ventana efectiva; si se hereda la de Qwen2.5-3B-Instruct, seria de 32.768 tokens, pero no esta confirmado.
- Unico cuantizado disponible (Q4_K_M): sin opciones de mayor precision (Q8, F16) ni de cuantizaciones mas agresivas para hardware muy limitado.
- Sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta, lo que reduce la confianza en su robustez.
- El tag `endpoints_compatible` sugiere uso via API, pero no se especifica que plataforma ni con que garantias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yogyi199/my-burmese-ai
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct (referencia): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue con Modelfile): https://ollama.com
