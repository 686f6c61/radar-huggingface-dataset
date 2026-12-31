# WaterTechExplained/WaterTech-Qwen3-1.7B-v3.3-GGUF

## Resumen

WaterTech-Qwen3-1.7B-v3.3-GGUF es un ajuste fino del modelo Qwen3-1.7B de Alibaba, desarrollado por WaterTechExplained y orientado especificamente a ingenieria ambiental, tratamiento de aguas residuales y cumplimiento normativo (QCVN, EPA). El modelo se distribuye en formato GGUF cuantizado Q4_K_M (1,06 GiB) y esta disenado para ejecutarse en dispositivos moviles Android con 6 GB de RAM o superior y placas ARM64 de borde, sin conexion a internet.

El problema que resuelve es la tendencia de los modelos generalistas a inventar valores numericos, dosis quimicas y limites regulatorios cuando se les consulta sobre ingenieria de aguas. Para ello, el ajuste incopora una capa de comportamiento orientada a la abstencion: cuando el modelo no tiene una respuesta verificable, se niega a contestar en lugar de fabricar datos. Segun la model card, este comportamiento eleva la tasa de rechazo correcto en trampas de alucinacion del 26,7% (Qwen3-1.7B base) al 97,8%, superando incluso al Qwen3-8B sin ajustar (52,2%).

El modelo soporta seis idiomas (ingles, vietnamita, espanol, japones, chino y arabe), contexto conversacional y se integra en un ecosistema mas amplio que incluye una aplicacion Android offline, un router semantico INT8 de 1,45 MB y 438 fichas tecnicas y regulatorias verificadas. Es relevante ahora porque demuestra que un modelo de 1,7 mil millones de parametros, cuantizado a poco mas de 1 GiB, puede ofrecer precision numerica y rechazo fiable en dominios tecnicos de nicho en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (version distribuida) |
| Idiomas soportados | Ingles, vietnamita, espanol, japones, chino, arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico, 1.107.414.624 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B, desarrollada por el equipo Qwen de Alibaba. WaterTechExplained ha realizado un ajuste fino especifico sobre el modelo base para orientarlo a ingenieria de aguas residuales y comportamiento anti-alucinacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado; todos esos datos figuran como no disponibles en la informacion proporcionada.

La innovacion principal declarada es de comportamiento mas que de arquitectura: el ajuste optimiza la abstencion ante consultas fuera de dominio o con datos no verificables. Segun la model card, se evaluo con un conjunto de 192 pruebas en seis idiomas, dividido en pruebas de humo (12), fidelidad numerica (90), rechazo falso (medido como tasa de rechazo incorrecto), rechazo de negativos dificiles (54) y rechazo de combinaciones erroneas (36). El modelo tambien se disena para funcionar junto a un router semantico INT8 de 1,45 MB y 438 fichas tecnicas verificadas como sistema de recuperacion (RAG) en la aplicacion Android asociada.

## Capacidades

- Generacion de texto conversacional en seis idiomas (ingles, vietnamita, espanol, japones, chino y arabe).
- Razonamiento tecnico sobre tratamiento de aguas residuales, procesos biologicos, dosificacion quimica y normativa ambiental (referencias a QCVN y EPA en la documentacion).
- Fidelidad numerica: segun la model card, 100% de fidelidad numerica (90/90) en las pruebas realizadas, sin cifras de dosis quimica o regulacion fabricadas.
- Abstencion ante consultas fuera de dominio o sin respaldo: 97,8% de rechazo correcto global.
- Integracion con pipelines RAG: el modelo se usa con un router semantico y fichas verificadas.
- Despliegue en dispositivos de borde: formato GGUF compatible con Ollama, llama.cpp y motores de inferencia movil.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de campo offline en plantas de tratamiento: el modelo se ejecuta en un Android con 6 GB de RAM y responde consultas sobre procesos y parametros operativos sin conexion, lo que resulta adecuado en instalaciones rurales o con conectividad limitada.
- Consulta normativa con rechazo de datos inventados: un operador pregunta por limites de vertido y el modelo responde solo cuando dispone de una ficha verificada, reduciendo el riesgo de decisiones basadas en cifras fabricadas.
- Integracion en RAG sobre fichas tecnicas: el modelo se combina con el router semantico INT8 de 1,45 MB y las 438 fichas de la aplicacion Android para generar respuestas trazables a documentacion regulatoria y de libros de texto.
- Formacion de tecnicos en zonas con baja conectividad: la aplicacion incorpora 30 laboratorios interactivos de simulacion a 60 fps y 31 calculadoras, y el modelo actua como guia conversacional durante los ejercicios.
- Monitorizacion en placas ARM64 de borde: el modelo cuantizado a 1,06 GiB puede desplegarse junto a sensores de planta para resumir alertas y explicar parametros fuera de rango.
- Soporte multilingue en plantas internacionales: con cobertura de ingles, vietnamita, espanol, japones, chino y arabe, el modelo puede atender operarios de distintos paises con una unica instancia local.
- Preprocesado y etiquetado de informes tecnicos: el modelo puede clasificar y resumir consultas entrantes antes de derivarlas a un sistema mayor o a revision humana.

## Benchmarks y rendimiento

Datos de la model card (banco de pruebas de 192 items en seis idiomas, formato Q4_K_M):

| Modelo | Tamano Q4_K_M | Smoke (12) | Fidelidad numerica (90) | Rechazo falso | Negativos dificiles (54) | Combinaciones erroneas (36) | Rechazo anti-alucinacion global (90) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-1.7B (base) | ~1,06 GiB | 10/12 | 97,8% | 0,0% | 37,0% | 11,1% | 26,7% |
| WaterTech-Qwen3-1.7B-v3.3 | 1,06 GiB | 12/12 | 100,0% | 1,1% | 98,2% | 97,2% | 97,8% |
| Qwen/Qwen3-8B (base) | ~4,68 GiB | 12/12 | 98,9% | 1,1% | 61,1% | 38,9% | 52,2% |
| WaterTech-Qwen3-4B-v2 | 2,38 GiB | 12/12 | 100,0% | 0,0% | 100,0% | 100,0% | 100,0% |

Segun la model card, el rechazo perfecto (100%) en trampas reservadas de japones, chino y arabe es de 30/30 en cada idioma. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,1 GiB para los pesos Q4_K_M, mas la memoria del contexto y del runtime; la model card indica ejecucion en Android con 6 GB de RAM o superior.
- GPU recomendadas: no disponible para GPU de servidor; el enfoque declarado es movil y ARM64 de borde.
- Compatibilidad con GPU de consumo: si, por tamano, cabe en practicamente cualquier GPU de consumo con mas de 1,5 GB de VRAM util (por ejemplo, GTX 1650 o superiores), aunque el fabricante no aporta pruebas.
- Opciones de despliegue: Ollama (`ollama run hf.co/WaterTechExplained/WaterTech-Qwen3-1.7B-v3.3-GGUF:Q4_K_M`), llama.cpp y runtimes de inferencia movil compatibles con GGUF; la aplicacion Android propia del proyecto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rechazo anti-alucinacion (banco propio) | Tamano Q4_K_M |
|---|---|---:|---|---:|---:|
| WaterTech-Qwen3-1.7B-v3.3 | 1,7 B | no disponible | Apache 2.0 | 97,8% | 1,06 GiB |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible | Apache 2.0 | 26,7% | ~1,06 GiB |
| Qwen/Qwen3-8B (base) | 8 B | no disponible | Apache 2.0 | 52,2% | ~4,68 GiB |
| WaterTech-Qwen3-4B-v2 | 4 B | no disponible | Apache 2.0 | 100,0% | 2,38 GiB |

La comparativa se limita al banco propio del autor; no hay datos de terceros ni de benchmarks estandar en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste esta especializado en aguas residuales y normativa ambiental; su comportamiento fuera de ese ambito no esta documentado y puede degradarse.
- Riesgo de alucinacion residual: aunque la model card reporta 97,8% de rechazo correcto, persiste un 2,2% de fallos en el banco propio, y el banco esta disenado por el mismo autor del modelo.
- Los resultados de benchmark proceden exclusivamente del fabricante; no hay verificacion independiente ni comparacion con benchmarks publicos.
- No se documentan el contexto maximo, la composicion del dataset de ajuste ni el metodo de entrenamiento, lo que dificulta evaluar sesgos y robustez.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3 debe cumplir tambien su propia licencia y condiciones.
- El rechazo falso declarado del 1,1% implica que el modelo puede negarse a responder consultas legitimas.
- No se documentan soporte de tool calling, agentes ni capacidades multimodales; no asumir esas funciones en produccion.
- Uso en entorno de dispositivo movil: la precision numerica corresponde al conjunto de pruebas reportado; para decisiones criticas de planta se recomienda validacion humana de las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-1.7B-v3.3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Version 4B v2: https://huggingface.co/WaterTechExplained/WaterTech-Qwen3-4B-v2-GGUF
- Demo interactiva (Space): https://huggingface.co/spaces/WaterTechExplained/WaterTech-Lab-Demo
- Web del proyecto y aplicacion Android offline: https://watertechexplained.tech/
