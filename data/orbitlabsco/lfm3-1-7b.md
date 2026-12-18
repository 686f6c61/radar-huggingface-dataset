# OrbitLabsCo/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de solo texto desarrollado por LiquidAI y publicado en el espacio de OrbitLabsCo, concebido para agentes locales y aplicaciones especializadas. Su principal singularidad es una arquitectura tri-híbrida de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global, lo que reduce el coste computacional frente a un transformer denso clásico manteniendo una ventana de contexto de 256K tokens.

El modelo está post-entrenado para arneses agénticos como Hermes Agent, Pi y OpenClaw, y está optimizado para despliegue en el borde: a 4 bits de cuantización ocupa aproximadamente 1 GB de memoria, por lo que puede ejecutarse en un teléfono o un portátil convencional. Con 1,73B parámetros y soporte para 16 idiomas (incluido el español), se posiciona como una alternativa ligera para tareas de conversación, razonamiento multi-paso y automatización local.

Su relevancia actual radica en la combinación de contexto largo, entrenamiento orientado a agentes y huella de memoria mínima, junto con la posibilidad de ajuste fino en una sola GPU para adaptarlo a dominios, formatos y herramientas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-híbrida: 24 capas (13 convoluciones cortas con compuerta, 5 atención de ventana deslizante, 6 atención global) |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (entrada + salida) |
| Tipos de cuantizacion | 4 bits mencionado (aproximadamente 1 GB de memoria); no se detallan otros formatos |
| Idiomas soportados | Inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso, polaco |
| Licencia | lfm1.0 (licencia "other" con nombre lfm1.0) |
| Formato de pesos | No disponible (repositorio con custom_code y librería transformers; tamaño del repo 0.0 GB) |
| Vocabulario | 128.000 tokens |
| Modelo base | LiquidAI/LFM3-1.7B-Base |
| Tipo de checkpoint | Post-entrenado, solo texto |

## Arquitectura y entrenamiento

La arquitectura es tri-híbrida y se aparta del transformer denso convencional: de las 24 capas, 13 son convoluciones cortas con compuerta (gated short convolutions), 5 son capas de atención de ventana deslizante y 6 son capas de atención global. Esta combinación busca mantener la capacidad de modelado de largo alcance de la atención global mientras reduce el coste de las capas intermedias mediante convoluciones y atención local, algo especialmente relevante para un modelo de 1,73B parámetros que aspira a ejecutarse en dispositivos de borde con 256K tokens de contexto.

El modelo parte de LiquidAI/LFM3-1.7B-Base y ha sido post-entrenado específicamente para arneses agénticos (Hermes Agent, Pi y OpenClaw). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. Sí se indica que está diseñado para ser especializado mediante ajuste fino rápido en una sola GPU, lo que sugiere que el post-entrenamiento prioriza la adaptabilidad a dominios y herramientas sobre una especialización cerrada. El vocabulario de 128.000 tokens y los 16 idiomas declarados indican un tokenizador multilingüe amplio.

## Capacidades

- Generación de texto conversacional en 16 idiomas, incluido el español.
- Entrenamiento orientado a agentes: soporte para arneses agénticos como Hermes Agent, Pi y OpenClaw.
- Razonamiento multi-paso y flujos agénticos con ventana de contexto de 256K tokens (entrada más salida).
- Capacidad de especialización mediante ajuste fino en una sola GPU para dominios, formatos y herramientas propios.
- Ejecución local en dispositivos de borde gracias a su huella de memoria reducida (aproximadamente 1 GB a 4 bits).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido (etiquetas think): no disponibles; el checkpoint es solo texto.
- Capacidades matemáticas y de generación de código: no detalladas en la información proporcionada.

## Casos de uso

- Agentes locales en dispositivos de borde: el modelo puede ejecutarse en un teléfono o portátil con aproximadamente 1 GB de memoria a 4 bits, gestionando conversaciones multi-turno y tareas agénticas sin depender de la nube, gracias a su ventana de 256K tokens.
- Asistentes conversacionales multilingües: con 16 idiomas declarados y un vocabulario de 128.000 tokens, es adecuado para atención al cliente o asistentes personales que deban atender usuarios en español, inglés, árabe, chino y otras lenguas desde un único checkpoint.
- Automatización de flujos agénticos con herramientas: su post-entrenamiento para arneses como Hermes Agent, Pi y OpenClaw lo hace apto para orquestar tareas multi-paso en entornos locales donde el agente debe encadenar acciones y mantener contexto largo.
- Procesamiento de documentos extensos: la ventana de 256K tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de conocimiento largas en una sola pasada, sin troceado agresivo.
- Especialización por dominio mediante fine-tuning: equipos con una sola GPU pueden adaptar el modelo a formatos propietarios, jerga sectorial o herramientas internas, partiendo del checkpoint post-entrenado y ajustándolo a su caso concreto.
- Prototipado rápido de aplicaciones de texto en local: al ser un modelo de 1,73B con arquitectura híbrida eficiente, sirve para validar pipelines de generación de texto, clasificación o extracción en estaciones de trabajo sin GPU de datacenter.
- Despliegue en entornos con restricciones de privacidad: al poder ejecutarse íntegramente en local, encaja en escenarios donde los datos no pueden salir de la organización, como sanidad, legal o administración pública.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB a 4 bits según la model card; en precisión superior (por ejemplo, fp16/bf16) se esperaría del orden de 3,5 GB para los 1,73B parámetros, aunque este dato no se detalla en la información proporcionada.
- GPU recomendadas: no se especifican modelos concretos; el diseño para el borde sugiere que funciona en hardware integrado de teléfonos y portátiles.
- Compatibilidad con GPU de consumo: sí, el modelo está pensado para caber en cualquier teléfono o portátil a 4 bits; no se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: librería transformers con custom_code; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B | 1,73B | 256K tokens | Tri-híbrida (convoluciones + atención local/global) | lfm1.0 | Hugging Face (OrbitLabsCo/LFM3-1.7B) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo multilingüe de 16 idiomas, es previsible un rendimiento desigual entre lenguas, con mayor calidad esperable en inglés.
- Riesgo de alucinación: no se cuantifica; como modelo de 1,73B parámetros, cabe esperar una fiabilidad inferior a la de modelos de mayor tamaño en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la ventana es de 256K tokens, pero no se detalla el rendimiento efectivo en contextos muy largos; los 16 idiomas declarados no implican calidad homogénea.
- Restricciones de licencia: la licencia es lfm1.0 (categoría "other"); no se detallan en la información disponible las condiciones exactas para uso comercial, por lo que debe revisarse el archivo LICENSE antes de desplegar en producción.
- Caveats para producción: el repositorio figura con 0.0 GB de tamaño y 0 descargas, lo que sugiere que los pesos podrían no estar disponibles o ser un espejo incompleto; el modelo requiere custom_code y la librería transformers, lo que añade dependencias de ejecución.
- Es un modelo solo texto: no soporta visión ni audio, a diferencia de otras variantes de la familia LFM3.
- No se documentan capacidades explícitas de tool calling ni de modo de razonamiento extendido, lo que limita su uso en pipelines que dependan de esas funciones sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/OrbitLabsCo/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Blog de lanzamiento de LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola/API: https://console.liquid.ai/dashboard
- Colección LFM3: https://huggingface.co/collections/LiquidAI/lfm3
- Artículo arXiv referenciado en tags: arxiv:2612.00514
