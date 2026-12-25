# rayrachman/nutriscale-sppg-3b-gguf

## Resumen

nutriscale-sppg-3b-gguf es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct publicado por el usuario rayrachman en Hugging Face, distribuido en formato GGUF cuantizado para su uso con llama.cpp y Ollama. El sufijo "sppg" del nombre sugiere un dominio de aplicacion relacionado con el programa de alimentacion escolar indonesio (SPPG, Servicio de Nutricion Escolar), aunque la model card no explicita el proposito exacto del ajuste.

Se trata de un modelo de 3.085.938.688 parametros (aproximadamente 3,09 mil millones) derivado de la familia Qwen2.5 de Alibaba, una arquitectura transformer densa con ventana de contexto de 32.768 tokens (caracteristica estandar de Qwen2.5-3B-Instruct). La relevancia de esta publicacion radica en que ofrece una variante cuantizada en un unico archivo GGUF, lo que permite desplegarlo en hardware de consumo sin infraestructura GPU dedicada, y en que esta orientado al idioma indonesio.

El modelo se distribuye bajo licencia Apache-2.0 y cuenta con un volumen reducido de descargas (478 en el momento de la consulta), lo que indica que se trata de una publicacion reciente y de nicho, no de un modelo ampliamente validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (base Qwen2.5-3B-Instruct: 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (unico archivo GGUF publicado) |
| Idiomas soportados | Indonesia (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atencion de tipo Grouped Query Attention (GQA) y tokenizador Qwen. El modelo fue ajustado finamente y posteriormente convertido a formato GGUF usando Unsloth, una biblioteca que optimiza el entrenamiento LoRA/QLoRA reduciendo el uso de memoria y acelerando el entrenamiento respecto a implementaciones estandar.

La model card indica que el entrenamiento se realizo "2x faster with Unsloth", pero no proporciona el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencia por recompensa. Tampoco se especifica la naturaleza del corpus utilizado para el ajuste de dominio "nutriscale/sppg". El archivo publicado es una unica wuantizacion Q4_K_M, lo que sugiere una conversion puntual sin el rango completo de cuantizaciones habitual en publicaciones de modelos populares. Se incluye un Modelfile de Ollama para despliegue simplificado.

## Capacidades

- Generacion de texto conversacional en indonesio, con capacidad de mantener dialogos multi-turno.
- Razonamiento, matematicas y generacion de codigo heredados del modelo base Qwen2.5-3B-Instruct.
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Capacidad de razonamiento multi-paso y uso como agente basico, limitada por el tamano del modelo.
- Compatibilidad con la bandera `--jinja` de llama-cli para plantillas de chat en formato Jinja.
- Capacidades multilingues del modelo base (Qwen2.5 cubre varios idiomas), aunque el ajuste se orienta al indonesio.
- Compatibilidad con endpoints compatibles con la API de llama.cpp (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Asistencia nutricional en Indonesia: el ajuste de dominio "nutriscale/sppg" sugiere uso en consultas sobre programas de alimentacion, planificacion de menus o informacion nutricional para personal escolar; el modelo puede responder en indonesio manteniendo conversaciones sobre estas tareas.
- Chatbot de atencion al publico en indonesio: con ventana de contexto de hasta 32.768 tokens (heredada del base), puede gestionar conversaciones extensas con historial y documentos de referencia, desplegado via Ollama o llama.cpp en servidores modestos.
- Procesamiento de texto en entornos sin GPU: al estar cuantizado en Q4_K_M (~1,8-2 GB de peso en disco), puede ejecutarse en CPU en portatiles o mini-PC, adecuado para pruebas de concepto y despliegues en entornos con recursos limitados.
- Prototipado rapido de aplicaciones conversacionales: el formato GGUF con llama-cli y el Modelfile de Ollama permiten levantar un servicio de chat local en minutos, util para desarrolladores que quieren validar prompts y flujos sin infraestructura cloud.
- Extraccion y resumen de datos estructurados en indonesio: el modelo puede emplearse en pipelines de trabajo con llamadas a funciones (tool calling) para transformar texto libre en JSON o registros tabulares, siempre que se acepte el riesgo de alucinacion propio de un modelo de 3B.
- Generacion asistida de codigo en scripts: hereda la capacidad de codigo de Qwen2.5-3B-Instruct para autocompletado y generacion de funciones sencillas, integrable en editores o scripts de automatizacion locales.
- Base para ajustes posteriores: al ser un ajuste ligero sobre Qwen2.5-3B-Instruct bajo licencia Apache-2.0, sirve como punto de partida para equipos que quieran aplicar QLoRA adicional sobre el mismo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K u otros), ni datos de perplejidad o comparativas con el modelo base. Cualquier cifra de rendimiento tendria que medirse de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con la unica cuantizacion disponible Q4_K_M, el archivo ocupa aproximadamente 1,8-2 GB, por lo que se puede ejecutar con unos 2-3 GB de RAM/VRAM efectivos (incluyendo overhead del runtime).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con memoria unificada pueden ejecutarlo con holgura. En GPUs de datacenter (A100, H100) no se aprovecharia su capacidad, dado el reducido tamano del modelo.
- Cabe en GPU de consumo: si, de forma amplia en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: llama.cpp (via `llama-cli -hf rayrachman/nutriscale-sppg-3b-gguf --jinja`), Ollama (Modelfile incluido en el repositorio), y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, Ollama). Tambien es compatible con endpoints compatibles con el Hub.
- Latencia y throughput estimados: no se han publicado datos. Por el tamano (3B, Q4_K_M) cabe esperar decenas de tokens por segundo en GPU consumer, pero no se dispone de cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nutriscale-sppg-3b-gguf | ~3,09B | No disponible (base: 32K) | No disponible | Apache-2.0 | GGUF Q4_K_M |
| Qwen2.5-3B-Instruct (base) | ~3,09B | 32.768 tokens | Datos publicados por Alibaba | Apache-2.0 | Multiples formatos (safetensors, GGUF) |
| Llama 3.2 3B Instruct | ~3,2B | 128K tokens | Datos publicados por Meta | Licencia comunitaria Llama | Multiples formatos |
| gemma-2-2b-it | ~2,6B | 8.192 tokens | Datos publicados por Google | Licencia Gemma | Multiples formatos |

La comparativa directa con el modelo base Qwen2.5-3B-Instruct es la mas relevante: nutriscale-sppg-3b-gguf es un ajuste especifico y cuantizado de este, con un dominio y un idioma mas restringidos que el base. No se dispone de datos de rendimiento comparativos publicados para el ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado analisis de sesgos en la informacion disponible; el ajuste en un dominio concreto (nutricion/escolar, segun el nombre) puede introducir sesgos especificos del corpus de entrenamiento no auditado.
- Riesgo de alucinacion: elevado para un modelo de 3B ajustado con pocos datos, especialmente en consultas fuera del dominio de especializacion. Se recomienda validacion humana en aplicaciones de salud o nutricion.
- Limitaciones de contexto o idioma: el modelo esta declarado para indonesio; puede degradarse en otros idiomas aunque el base es multilingue. La longitud de contexto no aparece documentada en la ficha del ajuste; se hereda la del base.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones significativas, pero conviene verificar que el corpus de ajuste usado no imponga condiciones adicionales no documentadas.
- Caveats para produccion: la model card es minima (no incluye descripcion del dataset, evaluacion, ni recomendaciones de prompting); no existe validacion independiente del ajuste; se publica una unica cuantizacion, lo que limita la eleccion de precisiones; el repositorio tiene un numero muy bajo de descargas y likes (478 descargas, 0 likes), indicativo de una publicacion no contrastada.
- Al ser un ajuste de Qwen2.5-3B-Instruct con licencia Apache-2.0 y publicado bajo la misma licencia, el cumplimiento en produccion es sencillo, pero el usuario debe asumir la responsabilidad de validar el comportamiento en su caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/rayrachman/nutriscale-sppg-3b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct
- Unsloth (entrenamiento): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue): https://ollama.com
