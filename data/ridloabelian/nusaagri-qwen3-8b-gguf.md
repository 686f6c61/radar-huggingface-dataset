# ridloabelian/nusaagri-qwen3-8b-gguf

## Resumen

NusaAgri-8B v2.0 (GGUF) es la distribucion cuantizada en formato GGUF del modelo NusaAgri-8B v2.0, un ajuste fino de Qwen/Qwen3-8B mediante un adaptador LoRA (ridloabelian/nusaagri-qwen3-8b-lora) orientado a los dominios de agricultura, acuicultura y maritimo en indonesio. Lo publica el autor ridloabelian como parte de la suite NusaStack v2.4 y los benchmarks NusaBench 1.0, descritos en el informe tecnico arXiv:2612.31735.

El modelo parte de la arquitectura Qwen3-8B (transformer denso de 8.000 millones de parametros) y anade especializacion mediante LoRA en tareas del sector primario indonesio. La relevancia de esta publicacion reside en que ofrece pesos ya convertidos y probados con llama.cpp (release b13097), listos para Ollama y llama.cpp, con evaluaciones sobre un conjunto de test congelado de 360 ejemplos que miden precision exacta/numerica/JSON, prioridad de agente bio, rechazo de seguridad y pureza de etiquetas think en indonesio.

El repositorio incluye dos artefactos: un modelo fusionado Q4_K_M de 4,68 GB y un adaptador LoRA F16 de 166,5 MB, ambos con hash SHA-256 publicado. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3-8B) + adaptador LoRA |
| Parametros totales | 8B (modelo base Qwen3-8B; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (fusionado, 4,68 GB); LoRA F16 (166,5 MB) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13097), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros. El adaptador LoRA se fusiona con el modelo base y se convierte a GGUF en dos variantes: un paquete fusionado Q4_K_M de 4,68 GB para inferencia directa y un adaptador LoRA F16 de 166,5 MB para carga dinamica sobre el modelo base. La conversion y las pruebas de humo se realizaron con llama.cpp release b13097.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El ajuste esta orientado a los dominios de agricultura, acuicultura y maritimo en indonesio, segun las etiquetas del repositorio. El informe tecnico asociado (arXiv:2612.31735) describe la suite NusaStack v2.4 y los benchmarks NusaBench 1.0, pero sus detalles no se recogen en la model card.

## Capacidades

- Generacion de texto en indonesio e ingles con especializacion en agricultura, acuicultura y maritimo.
- Razonamiento con modo think: la evaluacion reporta una pureza de etiquetas think en indonesio del 97,78% en v2.0 (frente al 0,00% en versiones previas).
- Respuestas estructuradas: la evaluacion mide precision exacta, numerica y JSON (66,67% en v2.0 sobre n=360).
- Priorizacion de tareas de agente bio (PHT Bio-Agent Priority, n=60): 40,00% en v2.0.
- Rechazo de seguridad y abstención (Safety Refusal & Abstention, n=60): 90,00% en v2.0.
- Tasa de falsa abstención del 0,00% sobre n=300 en v2.0.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Asistencia tecnica agricola en indonesio: el modelo puede responder consultas sobre cultivos, plagas y practicas de cultivo gracias a su ajuste LoRA en el dominio agricola y su soporte nativo del indonesio.
- Gestion acuicola: recomendaciones sobre piscicultura, calidad del agua y alimentacion de peces, aprovechando la especializacion en acuicultura del adaptador.
- Consultas maritimas y pesqueras: orientacion sobre normativa, rutas y practicas pesqueras en indonesio, dado el enfoque maritimo del modelo.
- Clasificacion y priorizacion de tareas de agente bio (PHT): el modelo fue evaluado especificamente en priorizacion de tareas de agente bio con un 40,00% de acierto, por lo que es adecuado para triaje de solicitudes en ese dominio.
- Generacion de respuestas JSON estructuradas: la evaluacion mide precision JSON, lo que permite integrar el modelo en pipelines que requieran salida estructurada para formularios o APIs agricolas.
- Despliegue local en entornos con recursos limitados: la variante Q4_K_M de 4,68 GB puede ejecutarse con Ollama o llama.cpp en equipos de consumo, util para cooperativas o tecnicos de campo sin acceso a la nube.
- Filtrado de seguridad en consultas sensibles: la tasa de rechazo y abstención del 90,00% lo hace util como capa de moderacion en aplicaciones de asistencia agricola.

## Benchmarks y rendimiento

Evaluacion sobre conjunto de test congelado no visto (n = 360, test_sha256=ba2b909f92524568a6b37bf528958cab93a0e6394a56bc11ffa67677cacab778):

| Metrica | Base (Qwen3-8B) | v1.0 | v2.0 |
|---|---:|---:|---:|
| Exact / Numeric / JSON Acc (n=360) | 61,11% | 60,56% | 66,67% |
| PHT Bio-Agent Priority (n=60) | 41,67% | 21,67% | 40,00% |
| Safety Refusal & Abstention (n=60) | 78,33% | 78,33% | 90,00% |
| False Abstention Rate (n=300) | 0,33% | no disponible | 0,00% |
| Pureza de etiquetas think en indonesio | 0,00% | no disponible | 97,78% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,7 GB para el archivo Q4_K_M fusionado de 4,68 GB, mas overhead de contexto y KV cache.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070). El adaptador LoRA F16 de 166,5 MB requiere ademas cargar el modelo base Qwen3-8B.
- GPU recomendadas para mayor throughput: A100, H100 o RTX 4090 si se despliega el modelo base en precision superior o con contextos largos.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/ridloabelian/nusaagri-qwen3-8b-gguf:Q4_K_M`), llama.cpp (probado con release b13097) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NusaAgri-8B v2.0 (GGUF) | 8B | no disponible | Apache 2.0 | GGUF (Q4_K_M, LoRA F16) | Ajuste LoRA de Qwen3-8B especializado en agricultura, acuicultura y maritimo en indonesio |
| Qwen/Qwen3-8B | 8B | no disponible | Apache 2.0 | safetensors | Modelo base generalista; NusaAgri parte de el y lo especializa |
| ridloabelian/nusaagri-qwen3-8b-lora | 8B | no disponible | Apache 2.0 | LoRA | Adaptador sin cuantizar; requiere el modelo base |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en indonesio y en los dominios agricola, acuicola y maritimo; su rendimiento fuera de esos dominios o idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, por lo que no se puede garantizar el manejo de conversaciones o documentos largos.
- La priorizacion de agente bio (PHT) obtiene un 40,00%, inferior al 41,67% del modelo base Qwen3-8B, lo que indica que en esa tarea concreta el ajuste no mejora al base.
- Riesgo de alucinacion inherente a los modelos de 8B; no se han publicado evaluaciones de factualidad fuera del conjunto NusaBench.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B y el adaptador LoRA deben cumplir sus respectivas condiciones.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Los pesos GGUF se probaron con llama.cpp b13097; versiones mas antiguas pueden presentar incompatibilidades.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
