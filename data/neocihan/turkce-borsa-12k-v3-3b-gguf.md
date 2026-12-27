# neocihan/turkce-borsa-12k-v3-3b-gguf

## Resumen

`turkce-borsa-12k-v3-3b-gguf` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, publicado por el usuario `neocihan` en Hugging Face y distribuido en formato GGUF cuantizado para su uso con llama.cpp y Ollama. El nombre sugiere un entrenamiento sobre un corpus turco orientado a dominios bursatiles ("turkce-borsa-12k"), probablemente 12.000 ejemplos, aunque la model card no detalla la composicion del dataset ni el metodo de entrenamiento.

El modelo resuelve un problema muy especifico: ofrecer un asistente conversacional en turco con conocimiento o estilo de dominio financiero-bursatil, con un tamano de 3.085.938.688 parametros que permite ejecutarlo en GPU de consumo o incluso en CPU. Su relevancia practica radica en que un ajuste de dominio sobre una base de 3B ofrece un coste de inferencia bajo y despliegue sencillo, aunque con las limitaciones tipicas de un modelo pequeno y un ajuste fino de autor individual.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card; no hay informacion publicada sobre licencia, benchmarks ni detalles tecnicos del ajuste, que se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct, familia Qwen2) |
| Parametros totales | 3.085.938.688 (~3,09 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (archivo `Qwen2.5-3B-Instruct.Q4_K_M.gguf`); no se publican otras cuantizaciones |
| Idiomas soportados | No disponibles formalmente; inferido del nombre, turco (no confirmado en metadatos) |
| Licencia | No disponible |
| Formato de pesos | GGUF (tambien compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2 con aproximadamente 3.090 millones de parametros. Sobre esa base se ha realizado un ajuste fino supervisado (fine-tuning de instrucciones) y posteriormente la conversion a GGUF, segun la model card, utilizando Unsloth. El repositorio incluye un archivo `Qwen2.5-3B-Instruct.Q4_K_M.gguf` y un Modelfile para Ollama.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO u otras tecnicas de alineamiento adicionales, ni sobre innovaciones tecnicas especificas. El etiquetado `conversational` y el nombre "turkce-borsa-12k" sugieren un corpus conversacional en turco de tematica bursatil, pero la model card no lo documenta.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Ajuste presuntamente orientado a tematica bursatil y financiera en turco (segun nombre del modelo; no verificado en la model card).
- Razonamiento basico y respuestas a instrucciones (capacidades de la base Instruct).
- Soporte de plantilla de chat Jinja, indicada por el uso recomendado `--jinja` en `llama-cli`.
- Compatibilidad con Ollama mediante el Modelfile incluido.
- Capacidad de tool calling / function calling: no confirmada en la model card (la base Qwen2.5-Instruct la soporta, pero no hay evidencia de que este ajuste la conserve).
- Capacidades multimodales: la model card menciona `llama-mtmd-cli` como ejemplo generico de uso para modelos multimodales, pero este modelo concreto es de texto.

## Casos de uso

- Asistente conversacional en turco para consultas bursatiles generales: el modelo puede mantener conversaciones multi-turno sobre terminologia financiera, indices y conceptos de bolsa en turco, aprovechando el formato Instruct y la plantilla de chat.
- Prototipado rapido y demos locales: al estar en GGUF Q4_K_M (~1,9 GB de repositorio), se puede ejecutar en un portatil con llama.cpp u Ollama para validar flujos conversacionales sin infraestructura GPU.
- Educacion financiera basica: explicar conceptos de bolsa (ordenes, indices, ratios) a usuarios turcoparlantes en un tono conversacional, con la advertencia de que las respuestas deben verificarse.
- Clasificacion o resumen de noticias bursatiles en turco: usar el modelo como extractor/resumidor en pipelines ligeros donde no se requiere un modelo mayor, por su bajo coste de inferencia.
- Generacion de borradores de texto en turco para comunicacion financiera interna: ayuda a redactar resumenes, notas o respuestas a consultas repetitivas con estilo consistente.
- Evaluacion experimental de ajustes de dominio: sirve como caso de estudio para desarrolladores que quieren reproducir el flujo Unsloth -> GGUF -> Ollama con un modelo pequeno y un fine-tuning tematico.
- Integracion en aplicaciones de escritorio o edge: por tamano y cuantizacion, se puede embeber en apps locales con requisitos de hardware modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 2,5-3,5 GB con cuantizacion Q4_K_M (archivo de pesos de ~1,9 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090, A100, H100); tambien viable en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con al menos 4 GB de VRAM; incluso en CPU con rendimiento usable en un solo hilo/CPU modesta.
- Opciones de despliegue: llama.cpp (`llama-cli -hf neocihan/turkce-borsa-12k-v3-3b-gguf --jinja`), Ollama (Modelfile incluido), potencialmente vLLM o TGI no confirmados para GGUF; tambien es compatible con endpoints segun los tags del Hub.
- Latencia y throughput: no disponibles; por el tamano (3B, Q4_K_M) se esperan decenas de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `neocihan/turkce-borsa-12k-v3-3b-gguf` | ~3,09B | No disponible | No disponible | GGUF en Hugging Face | Ajuste de dominio turco-bursatil sobre Qwen2.5-3B-Instruct |
| Qwen2.5-3B-Instruct (base) | ~3,09B | 32.768 tokens (segun documentacion oficial de Qwen2.5) | Apache 2.0 (documentacion oficial de Qwen2.5) | Hugging Face, GGUF oficiales | Modelo base generalista, multilingue, sin ajuste de dominio |
| Llama 3.2 3B Instruct | ~3,2B | 128.000 tokens (segun documentacion oficial de Meta) | Llama 3.2 Community License | Hugging Face, GGUF | Alternativa generalista de tamano similar |
| Gemma 2 2B Instruct | ~2,6B | 8.192 tokens (segun documentacion de Google) | Gemma License | Hugging Face, GGUF | Alternativa generalista europea de tamano similar |

Las cifras de modelos comparables se toman de su documentacion oficial publica; los datos del modelo evaluado provienen solo de los metadatos del Hub y la model card.

## Limitaciones y advertencias

- Licencia no especificada: sin una licencia declarada en el Hub ni en la model card, no esta claro el permiso de uso comercial; conviene tratar el uso comercial como no autorizado hasta que el autor lo aclare.
- Idiomas no documentados: no hay confirmacion formal de los idiomas soportados; el nombre sugiere turco, pero no esta verificado en los metadatos.
- Modelo de 3B parametros: capacidad limitada de razonamiento complejo, matematicas y conocimiento enciclopedico en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion: como todo LLM de ajuste fino pequeno, puede generar datos financieros, cifras o consejos incorrectos; no debe usarse como fuente de decision de inversion.
- Posible perdida de capacidades generales: un fine-tuning de dominio sobre una base Instruct puede reducir el rendimiento fuera de la tematica bursatil o del turco.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, y el modelo tiene 0 descargas y 1 like en el Hub, lo que indica practicamente nula validacion por parte de la comunidad.
- Sin informacion sobre tool calling ni agentes: no se confirma que el ajuste conserve las capacidades de llamada a funciones de la base Qwen2.5-Instruct.
- Contexto no documentado: no se publica la longitud de contexto soportada, necesaria para planificar despliegue y memoria KV.
- Seguridad y sesgo: no hay evaluacion publicada de sesgos ni de contenido seguro; se recomienda filtrar salidas en produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/neocihan/turkce-borsa-12k-v3-3b-gguf)
- [Unsloth (repositorio)](https://github.com/unslothai/unsloth)
- [llama.cpp (repositorio)](https://github.com/ggerganov/llama.cpp)
- [Ollama](https://ollama.com)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
