# tmtdev/Qwen3-4B-Instruct-2507-LegalQA-V3

## Resumen

Qwen3-4B-Instruct-2507-LegalQA-V3 es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario tmtdev en Hugging Face. El modelo base es un transformer denso de la familia Qwen3 desarrollado por Alibaba Qwen, con aproximadamente 4.022 millones de parametros, y este ajuste se ha orientado a tareas de preguntas y respuestas de ambito legal (LegalQA), segun indica el propio nombre del repositorio. Se distribuye exclusivamente en formato GGUF, lo que lo hace directamente consumible por llama.cpp y Ollama.

El repositorio incluye dos cuantizaciones (Q8_0 y Q4_K_M) y un Modelfile de Ollama, y fue entrenado y convertido con la herramienta Unsloth. La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeno (4B) especializado en dominio legal y empaquetado para despliegue local en hardware de consumo, lo que puede resultar util para prototipos de asistencia juridica en entornos con recursos restringidos o con requisitos de privacidad.

No obstante, conviene advertir que la model card es extremadamente escueta: no documenta el dataset de entrenamiento, el proceso de ajuste, los idiomas soportados ni la licencia. Cualquier evaluacion seria del modelo requiere validacion empirica por parte del usuario antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (aprox. 4,02 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); repo de 6,8 GB |
| Herramienta de entrenamiento/conversion | Unsloth |
| Compatibilidad de despliegue | llama.cpp, llama-cli, llama-mtmd-cli, Ollama (Modelfile incluido) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros de la familia Qwen3. Sobre esa base se aplico un ajuste fino supervisado orientado a preguntas y respuestas legales (LegalQA), segun el nombre del repositorio, y posteriormente se convirtio a GGUF mediante Unsloth. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o preference optimization adicionales.

Tampoco se documentan innovaciones tecnicas propias de este ajuste (por ejemplo, decodificacion especulativa, atencion lineal o modos de razonamiento extendido). La unica informacion tecnica verificable es el pipeline de entrenamiento y conversion con Unsloth y la disponibilidad de dos cuantizaciones GGUF. Cualquier afirmacion sobre el proceso de ajuste mas alla de esto seria especulativa.

## Capacidades

- Generacion de texto conversacional en formato de instrucciones (el modelo base es instruct).
- Respuesta a preguntas de dominio legal (LegalQA), presumiblemente segun el dataset de ajuste no documentado.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Compatibilidad con Ollama a traves del Modelfile incluido.
- Capacidades del modelo base Qwen3-4B-Instruct-2507 (razonamiento, codigo, matematicas, multilingue) potencialmente conservadas, aunque no verificadas tras el ajuste.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado de asistentes de consulta juridica: el modelo puede desplegarse localmente con Ollama o llama.cpp para responder preguntas frecuentes sobre normativa, siempre que se valide la calidad de las respuestas con fuentes oficiales.
- Entornos con requisitos de privacidad: al ejecutarse en local con cuantizacion Q4_K_M, permite procesar consultas legales sensibles sin enviar datos a APIs externas.
- Educacion y formacion juridica: puede usarse como herramienta de apoyo para explicar conceptos legales basicos en entornos controlados, con supervision humana.
- Clasificacion y resumen de documentos legales: integrado en pipelines de llama.cpp para preprocesar contratos o sentencias y extraer resumenes, sujeto a validacion.
- Despliegue en hardware de consumo: con Q4_K_M cabe en GPUs de gama media y en CPU, lo que facilita demos y pruebas de concepto en equipos de desarrollo estandar.
- Base para nuevos ajustes: al ser un fine-tuning pequeno y en GGUF, sirve como punto de partida para experimentos de especializacion adicional en nichos legales concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa aproximadamente 4,3 GB y el Q4_K_M alrededor de 2,5 GB (estimacion basada en el tamano de parametros y la cuantizacion; el repo completo pesa 6,8 GB).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0 (RTX 3060, RTX 4060, RTX 4090, A100, H100); Q4_K_M puede ejecutarse con 4 GB o menos.
- Cabe en GPU de consumo: si, en practicamente toda la gama actual (RTX 30/40, RX 6000/7000) e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (Modelfile incluido), y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-LegalQA-V3 (este) | 4,02B | no disponible | GGUF | no disponible | Ajuste legal, Unsloth, Ollama |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | safetensors/GGUF | Apache 2.0 (segun Qwen, no verificado aqui) | Modelo generalista oficial |
| Modelos legales especializados de 7B-13B | 7-13B | variable | variable | variable | Mayor coste computacional |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; los datos de la fila del modelo base deben verificarse en su propia model card.

## Limitaciones y advertencias

- La model card no documenta el dataset de ajuste, por lo que se desconoce el sesgo y la cobertura del dominio legal (jurisdiccion, idioma, fecha de la normativa).
- Riesgo elevado de alucinacion en materia legal: no debe usarse como fuente de asesoramiento juridico sin revision por profesionales cualificados.
- Licencia no especificada: no se puede confirmar el uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; el comportamiento multilingue tras el ajuste es incierto.
- Longitud de contexto no indicada: no se puede garantizar el manejo de documentos largos.
- Repositorio sin descargas ni likes en el momento de la consulta: ausencia de validacion comunitaria.
- El ajuste puede haber degradado capacidades generales del modelo base (codigo, matematicas, razonamiento) en favor del dominio legal; requiere evaluacion empirica.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/tmtdev/Qwen3-4B-Instruct-2507-LegalQA-V3
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue con Modelfile): https://ollama.com
