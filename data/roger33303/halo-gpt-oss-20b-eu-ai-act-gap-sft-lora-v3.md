# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario `roger33303` en Hugging Face. Por el nombre se infiere que se construye sobre el modelo base `gpt-oss-20b` de OpenAI, un transformer denso de 20 mil millones de parametros liberado bajo licencia permisiva, y que el ajuste se orienta a cubrir carencias ("gap") relacionadas con el Reglamento Europeo de Inteligencia Artificial (EU AI Act). El entrenamiento se realizo con TRL (version 1.14.2) y Transformers (5.24.1) sobre PyTorch 2.11.0 con CUDA 13.0.

Se trata de un artefacto de investigacion de autor individual, sin pipeline declarado, sin idiomas declarados y sin licencia especificada. El repositorio ocupa 73,7 GB, un tamano desproporcionado para un adaptador LoRA tipico, lo que sugiere que puede contener pesos fusionados o checkpoints intermedios del modelo base ademas del adaptador. No hay descargas ni interacciones registradas.

Su relevancia es limitada pero ilustrativa: muestra el patron emergente de ajustes finos orientados a conformidad normativa (EU AI Act) sobre modelos abiertos, un area con creciente interes regulatorio en Europa. No obstante, la ausencia de documentacion tecnica, datos de entrenamiento y evaluacion hace que no sea apto para uso en produccion sin una validacion independiente exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (inferido del nombre: `gpt-oss-20b`); no confirmado en la model card |
| Parametros totales | 20 mil millones (inferido del nombre del modelo); no confirmado |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica `licence: license`, sin especificar) |
| Formato de pesos | safetensors (adaptador LoRA y/o pesos fusionados; repo de 73,7 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni del adaptador. Por el identificador se deduce que se trata de un ajuste LoRA sobre `gpt-oss-20b`, un transformer denso de aproximadamente 20 000 millones de parametros. El entrenamiento se realizo mediante SFT (supervised fine-tuning) con TRL 1.14.2, sobre Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1. Los tags incluyen `hf_jobs`, lo que indica que el entrenamiento se ejecuto en la infraestructura de trabajos gestionados de Hugging Face.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF/DPO posteriores ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El sufijo `eu-ai-act-gap` sugiere que el dataset de SFT se construyo para reforzar comportamientos alineados con requisitos de transparencia, trazabilidad o gestion de riesgos del EU AI Act, pero esta hipotesis no esta documentada en la model card.

## Capacidades

- Generacion de texto conversacional multi-turno mediante `pipeline("text-generation")` de Transformers, tal como muestra el ejemplo de la model card.
- Ajuste orientado (presuntamente) a conformidad con el EU AI Act: el nombre del modelo sugiere entrenamiento especifico para cubrir carencias normativas, aunque no se detalla que comportamientos concretos se refuerzan.
- Herencia de las capacidades del modelo base `gpt-oss-20b` (razonamiento, codigo, matematicas, tool calling), si bien no se confirma en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre conformidad normativa: usar el adaptador como punto de partida para estudiar como el SFT puede alinear respuestas de un modelo abierto con requisitos del EU AI Act (transparencia, explicabilidad, gestion de riesgos), comparando su comportamiento con el modelo base sin ajustar.
- Prototipado de asistentes con requisitos regulatorios: en entornos de laboratorio, evaluar si el ajuste mejora la calidad de las respuestas en cuestionarios de evaluacion de conformidad antes de decidir si se integra en un pipeline real.
- Generacion de documentacion tecnica asistida: probar el modelo en la redaccion de fichas de sistema, evaluaciones de impacto o resumenes de riesgos, aprovechando el supuesto enfasis del ajuste en tematica regulatoria.
- Base para experimentos de SFT adicionales: al ser un adaptador LoRA, puede servir como inicializacion para nuevos ciclos de ajuste con TRL sobre dominios especificos (legal, compliance, auditoria).
- Evaluacion academica de adaptadores LoRA: utilizar el repositorio como caso de estudio de practicas de publicacion (ausencia de licencia, falta de documentacion, tamano atipico) en el ecosistema Hugging Face.
- Demostraciones tecnicas en entornos controlados: ejecutar el snippet de la model card con `device_map="auto"` para validar la carga del modelo y observar el comportamiento conversacional, siempre con revision manual de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo denso de 20 000 millones de parametros, se requieren aproximadamente 40 GB en FP16/BF16, 20 GB en cuantizacion de 8 bits y 10-12 GB en cuantizacion de 4 bits. Estas cifras son estimaciones genericas para ese tamano y no estan confirmadas para este adaptador concreto.
- El repositorio ocupa 73,7 GB, lo que sugiere que puede incluir pesos fusionados en precision completa o checkpoints intermedios; conviene inspeccionar los archivos antes de descargar.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia en BF16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) solo con cuantizacion de 8 bits o inferior.
- Cabe en GPU de consumo: probablemente si, con cuantizacion de 4 bits en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080), aunque no hay confirmacion oficial.
- Opciones de despliegue: vLLM, TGI o llama.cpp (previa conversion a GGUF, no incluida en el repo), Ollama si se genera un Modelfile a partir de una cuantizacion, y `transformers` con `device_map="auto"` segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3 | ~20 000 M (inferido) | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador LoRA SFT sin documentacion ni evaluacion |
| gpt-oss-20b (modelo base) | ~20 000 M | no disponible en esta ficha | permisiva (segun OpenAI) | Hugging Face / OpenAI | Modelo base sin ajuste de conformidad |
| Modelos abiertos de ~20B (p. ej. familia Qwen o Mistral) | 20 000-24 000 M | 32 000-128 000 tokens segun variante | Apache 2.0 o similar | Hugging Face, amplia adopcion | Documentacion completa y benchmarks publicados |

La comparativa es orientativa: no se dispone de datos verificados del modelo evaluado ni de su modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de licencia especificada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue.
- Sin informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; riesgo de alucinacion no cuantificado y potencialmente alto en dominios regulatorios especializados.
- La model card no documenta el modelo base, la longitud de contexto ni los idiomas soportados, lo que impide planificar su uso multilingue o con contextos largos.
- El tamano del repositorio (73,7 GB) es atipico para un adaptador LoRA y puede implicar pesos fusionados o checkpoints redundantes; verificar el contenido antes de descargar.
- El ajuste "EU AI Act" no esta respaldado por documentacion tecnica ni por evaluaciones de conformidad; no debe presentarse como garantia de cumplimiento normativo.
- Sin descargas ni validacion por parte de la comunidad: no hay evidencia externa de calidad o estabilidad.
- El ejemplo de la model card usa Transformers 5.24.1 y PyTorch 2.11.0, versiones futuras respecto a las actuales; puede haber incompatibilidades con entornos estandar.
- No apto para produccion sin una evaluacion independiente de sesgos, robustez, seguridad y cumplimiento legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3
- Repositorio de TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Reglamento Europeo de Inteligencia Artificial (contexto del ajuste): https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
