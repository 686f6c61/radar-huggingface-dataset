# soynade-research/wolof-bambara-multilingual-llm-v0

## Resumen

wolof-bambara-multilingual-llm-v0 es un modelo de lenguaje multilingue de 8.190.735.360 parametros desarrollado por Soynade Research, obtenido mediante ajuste fino supervisado completo (SFT) sobre Qwen/Qwen3-8B. Su objetivo es unificar en un unico checkpoint cuatro idiomas: wolof (wo), bambara (bm), frances (fr) e ingles (en), cubriendo traduccion, seguimiento de instrucciones, cambio de codigo (code-switching) y explicaciones educativas.

El modelo destaca por ofrecer traduccion directa entre wolof y bambara sin pivotar por frances o ingles, ademas de comprender y responder a prompts mixtos que combinan lenguas de Africa Occidental con frances o ingles. Emplea ortografia estandar moderna del bambara de Mali (ɛ, ɔ, ɲ, ŋ) y ortografia estandar del wolof. Se distribuye bajo licencia GNU AGPL-3.0 y actua como backbone linguistico del modelo de voz Oolel-Speech-Bambara-v0.

La relevancia actual radica en que la mayoria de los LLM abiertos de 8B tienen cobertura muy limitada de lenguas de Africa Occidental; este modelo reporta un 77,4 % de respuestas aceptables (≥3/5) en 620 prompts retenidos, frente al 2,7 % del Qwen3-8B base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B, ajuste fino supervisado completo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue con vLLM usa --max-model-len 4096 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, ejemplo con torch.bfloat16) |
| Idiomas soportados | wo (wolof), bm (bambara), fr (frances), en (ingles) |
| Licencia | GNU AGPL-3.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (Alibaba Cloud / Qwen Team, Apache 2.0) y aplica un ajuste fino supervisado completo con el framework oolel-trainer de Soynade Research. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Los datasets declarados en la model card son soynade-research/Bambara-Speech-Translation-Data y soynade-research/FineWeb2-HQ-50k-Wolof. El modelo opera en modo chat no-thinking (enable_thinking=False), es decir, responde directamente sin emitir etiquetas think. El repositorio ocupa 49,2 GB.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en wolof, bambara, frances e ingles.
- Traduccion en cuatro direcciones entre los idiomas soportados, incluida traduccion directa wolof ↔ bambara sin pivote.
- Comprension y respuesta a prompts con cambio de codigo (mezcla de wolof o bambara con frances o ingles).
- Explicaciones educativas de conceptos cotidianos de matematicas, ciencia, salud, sociologia y agricultura en wolof y bambara.
- Uso de ortografia estandar: bambara de Mali moderno (ɛ, ɔ, ɲ, ŋ) y wolof estandar.
- Modo conversacional con plantilla de chat (apply_chat_template) y modo no-thinking.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion frances-wolof en prototipos de servicios publicos: el modelo traduce texto administrativo o educativo del frances al wolof con un 96,0 % de respuestas aceptables en el dominio wolof evaluado, adecuado para preproduccion con revision humana.
- Traduccion entre lenguas de Africa Occidental: permite pasar directamente de wolof a bambara sin intermediar por frances o ingles, util en proyectos de comunicacion regional aunque con calidad de baseline v0 (53,0 % aceptable).
- Herramientas educativas en bambara y wolof: genera explicaciones de conceptos de matematicas, ciencia, salud y agricultura en lengua local, aprovechando el 84,2 % de aceptabilidad en el dominio educativo.
- Atencion ciudadana con prompts mixtos: soporta conversaciones donde el usuario mezcla frances o ingles con wolof o bambara (64,0 % aceptable en code-switching), util en contextos urbanos bilingues de Africa Occidental.
- Backbone para pipelines de voz a texto y traduccion: la model card lo indica como backbone linguistico de Oolel-Speech-Bambara-v0, por lo que puede integrarse en sistemas de reconocimiento o sintesis de voz en bambara.
- Investigacion en NLP de lenguas de Africa Occidental: sirve como baseline abierto y reproducible (620 prompts de evaluacion, licencia AGPL-3.0) para comparar tecnicas de ajuste fino en lenguas de bajos recursos.
- Prototipado de asistentes conversacionales multilingues: con despliegue via vLLM o transformers y plantilla de chat estandar, permite validar flujos conversacionales en cuatro idiomas con un unico checkpoint.

## Benchmarks y rendimiento

Evaluacion sobre 620 prompts retenidos (sin solapamiento con datos de entrenamiento), con puntuacion ciega lado a lado en escala 1-5, donde ≥3/5 cuenta como aceptable:

| Dominio de evaluacion | Prompts | Aceptable (≥3/5) | Puntuacion media (/5) | Qwen3-8B base |
|---|---:|---:|---:|---:|
| Global (todos los dominios) | 620 | 77,4 % | 3,29 | 2,7 % |
| Wolof (traduccion e instrucciones) | 150 | 96,0 % | 3,71 | 7,3 % |
| Bambara (4 direcciones de traduccion) | 200 | 75,0 % | 3,38 | 0,0 % |
| Conceptos educativos (wolof y bambara) | 120 | 84,2 % | 3,25 | 0,0 % |
| Lenguaje mixto / code-switching | 50 | 64,0 % | 3,06 | 12,0 % |
| Wolof ↔ bambara directo | 100 | 53,0 % | 2,67 | 0,0 % |

La model card remite a EVALUATION.md para el desglose completo de 12 direcciones y puntuaciones chrF++, no disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8.190.735.360 parametros en bfloat16 el peso ronda los 16,4 GB, por lo que se necesita al menos una GPU de 24 GB para cargar el modelo completo en bfloat16.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encajan GPU de datacenter como A100 (40/80 GB) o H100, y GPU de consumo de gama alta con 24 GB o mas.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas en bfloat16; con cuantizacion a 8 o 4 bits cabria en GPUs de 16 GB o menos, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (ejemplo oficial con torch.bfloat16 y device_map="auto") y vLLM (ejemplo oficial: vllm serve ... --dtype bfloat16 --max-model-len 4096). El tag text-generation-inference sugiere compatibilidad con TGI, no confirmada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| wolof-bambara-multilingual-llm-v0 | 8,19 B | no disponible (ejemplo vLLM con 4096) | wo, bm, fr, en | AGPL-3.0 | 77,4 % aceptable en 620 prompts propios |
| Qwen/Qwen3-8B (base) | 8 B | no disponible en esta ficha | multilingue amplio, cobertura limitada de wo/bm | Apache 2.0 | 2,7 % aceptable en la misma evaluacion |
| Traductor Bambara 12B de Soynade Research | 12 B | no disponible | bambara (especializado) | no disponible | comparativa head-to-head en EVALUATION.md, no disponible |

No se dispone de datos de otros modelos comparables de 8B especializados en wolof y bambara en la informacion proporcionada.

## Limitaciones y advertencias

- La traduccion directa wolof ↔ bambara es temprana (v0): 53,0 % de aceptabilidad, inferior a traducir via frances o ingles (2,67/5 de media).
- Vocabulario tecnico o cientifico en bambara sigue siendo dificil donde escasean datos en prosa abierta.
- No debe usarse en flujos de seguridad critica (medico, legal, financiero o emergencias) sin revision humana cualificada.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la evaluacion se basa en puntuacion humana ciega, no en tasas de error factual.
- Sesgos conocidos: no documentados en la model card.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de liberacion de codigo fuente modificado en servicios en red, lo que restringe su uso comercial propietario; el modelo base Qwen3-8B era Apache 2.0.
- El modelo esta entrenado en modo no-thinking; usarlo con enable_thinking activado puede degradar la calidad de respuesta.
- Longitud de contexto maxima no documentada en la model card; el ejemplo de vLLM limita a 4096 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soynade-research/wolof-bambara-multilingual-llm-v0
- Modelo de voz relacionado: https://huggingface.co/soynade-research/Oolel-Speech-Bambara-v0
- Blog de lanzamiento: https://soynade.ai/research/oolel-bambara-speech-and-multilingual-llm
- Framework de entrenamiento: https://github.com/soynade-research/oolel-trainer
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.en.html
- Dataset: https://huggingface.co/datasets/soynade-research/Bambara-Speech-Translation-Data
- Dataset: https://huggingface.co/datasets/soynade-research/FineWeb2-HQ-50k-Wolof
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
