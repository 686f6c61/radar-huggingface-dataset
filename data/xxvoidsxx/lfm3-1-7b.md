# xxvoidsxx/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de 1.730 millones de parametros desarrollado por Liquid AI, publicado originalmente como modelo base (`LiquidAI/LFM3-1.7B-Base`) y redistribuido en el repositorio `xxvoidsxx/LFM3-1.7B` como un fine-tune del checkpoint base. Se enmarca en la familia LFM3 de Liquid AI, que incluye variantes base, de texto, vision, audio, omni y de decision. Esta version concreta es un modelo de texto puro, post-entrenado para su uso en entornos agénticos y aplicaciones especializadas que se ejecutan en el borde (telefonos, portatiles y dispositivos con recursos limitados).

La relevancia del modelo radica en su arquitectura tri-hibrida: combina 13 capas de convolucion corta con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global, distribuidas en 24 capas totales. Esta mezcla le permite manejar una ventana de contexto de 256.000 tokens (entrada mas salida) con un coste computacional y de memoria muy inferior al de un transformer denso equivalente. Segun la model card, con cuantizacion de 4 bits ocupa aproximadamente 1 GB de memoria, lo que lo hace viable en practicamente cualquier telefono o portatil moderno.

El modelo esta disenado explicitamente para ser especializado: la model card destaca que se puede adaptar a dominios, formatos y herramientas concretas mediante fine-tuning rapido en una sola GPU. Su entrenamiento post-base esta orientado a arneses agénticos como Hermes Agent, Pi y OpenClaw, lo que lo posiciona como una opcion practica para agentes locales con contexto largo y requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hibrida: 24 capas (13 gated short convolutions, 5 sliding-window attention, 6 global attention) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (entrada + salida) |
| Tipos de cuantizacion | 4 bits mencionado en la model card (aproximadamente 1 GB); no se detallan otros formatos |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (licencia propia de Liquid AI, etiquetada como "other") |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura tri-hibrida de 24 capas que alterna tres tipos de bloques: 13 capas de convolucion corta con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta combinacion busca un equilibrio entre eficiencia computacional (las convoluciones y la atencion local son baratas en memoria y tiempo) y capacidad de modelado de dependencias de largo alcance (las capas de atencion global). El vocabulario es de 128.000 tokens, lo que favorece la cobertura multilingue en los 16 idiomas declarados.

El checkpoint distribuido en este repositorio es un fine-tune del modelo base `LiquidAI/LFM3-1.7B-Base`. La model card indica que el modelo esta post-entrenado para arneses agénticos (Hermes Agent, Pi, OpenClaw), lo que sugiere un ajuste orientado a tool calling, razonamiento multi-paso y conversacion con contexto largo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio requiere `custom_code` para cargarse con transformers, lo que implica que la arquitectura no es una de las estandar del framework y necesita el codigo de modelado proporcionado por el autor.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 256K tokens.
- Razonamiento agéntico y multi-paso, con entrenamiento especifico para arneses como Hermes Agent, Pi y OpenClaw.
- Soporte de tool calling / function calling (implicito en el entrenamiento para agentes; no se detalla el formato exacto en la informacion disponible).
- Capacidades multilingues en 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Ejecucion local en dispositivos de borde gracias a su huella de memoria reducida (aproximadamente 1 GB en 4 bits).
- Especializacion mediante fine-tuning rapido en una sola GPU para adaptar el modelo a dominios, formatos y herramientas concretos.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Agentes locales de escritorio: el modelo puede actuar como cerebro de un agente que ejecuta herramientas en el propio dispositivo (sistema de archivos, terminal, navegador) gracias a su entrenamiento para arneses agénticos y su ventana de 256K tokens, sin enviar datos a la nube.
- Asistentes personales en movil: con aproximadamente 1 GB en cuantizacion de 4 bits, cabe en telefonos y portatiles, permitiendo conversaciones multi-turno con contexto largo y privacidad total al no requerir conexion.
- Atencion al cliente automatizada en el borde: gestiona conversaciones multi-turno con historial extenso (hasta 256K tokens) y puede integrarse en aplicaciones de soporte que necesitan funcionar sin infraestructura cloud.
- Procesamiento de documentos largos en local: la ventana de 256K tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o expedientes completos en dispositivos con recursos limitados.
- Herramientas de desarrollo integradas: su soporte de tool calling y su capacidad de fine-tuning rapido lo hacen adecuado para asistentes de codigo que invocan funciones, ejecutan tests o consultan APIs desde el propio IDE.
- Despliegue en entornos con restricciones de privacidad: sectores como sanidad, legal o administracion publica pueden ejecutar el modelo on-premise sin exponer datos sensibles, gracias a su bajo requisito de memoria y a la posibilidad de especializarlo con fine-tuning local.
- Traduccion y procesamiento multilingue en el borde: con 16 idiomas declarados, puede emplearse en aplicaciones de traduccion o moderacion de contenido que operan en dispositivos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en cuantizacion de 4 bits (dato de la model card); en precision completa (fp16/bf16), aproximadamente 3,5 GB para los pesos mas overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) puede ejecutar el modelo en fp16; para 4 bits, incluso GPUs integradas o moviles son viables.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos anos; en 4 bits cabe en telefonos y portatiles segun la model card.
- Opciones de despliegue: transformers (requiere `custom_code`); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible. Dado que el repositorio usa `custom_code`, el soporte en motores de inferencia alternativos puede requerir conversion o adaptacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La arquitectura hibrida (convoluciones y atencion local) sugiere una latencia menor que un transformer denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B (este) | 1,73B | 256K | lfm1.0 | Hugging Face (custom_code) |
| Qwen3-1.7B | 1,7B | 32K (ampliable) | Apache 2.0 | Hugging Face, amplio ecosistema |
| Gemma 3 1B | 1B | 32K | Gemma Terms | Hugging Face, Ollama, vLLM |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | Hugging Face, amplio ecosistema |

La comparativa se limita a parametros, contexto, licencia y disponibilidad porque no hay datos de benchmarks publicados para este modelo en la informacion disponible. Destaca el contexto de 256K, muy superior al de sus competidores directos de tamano similar, y su licencia propia (lfm1.0) mas restrictiva que Apache 2.0. La necesidad de `custom_code` reduce la compatibilidad con motores de inferencia estandar frente a alternativas como Qwen3 o Llama 3.2.

## Limitaciones y advertencias

- Licencia lfm1.0: es una licencia propia de Liquid AI etiquetada como "other"; es necesario revisar los terminos exactos antes de un uso comercial, ya que puede imponer restricciones adicionales.
- Requiere `custom_code` para cargarse con transformers, lo que complica la integracion con herramientas estandar y puede limitar el soporte en motores como vLLM, llama.cpp u Ollama.
- Riesgo de alucinacion inherente a los modelos de 1,7B de parametros; no se han publicado evaluaciones que cuantifiquen este riesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un fine-tune de un modelo base multilingue, es probable que herede sesgos de los datos de entrenamiento originales, pero no se documentan.
- Limitaciones de contexto: aunque la ventana es de 256K tokens, no se han publicado pruebas de recuperacion efectiva en contextos largos (needle-in-a-haystack u similares).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-10); se trata de una publicacion reciente y sin validacion comunitaria.
- No se detallan los datos de entrenamiento, el proceso de post-entrenamiento ni los formatos exactos de tool calling, lo que dificulta evaluar su robustez en produccion.
- El modelo es solo de texto; no soporta vision ni audio, a diferencia de otras variantes de la familia LFM3.

## Enlaces

- Hugging Face: https://huggingface.co/xxvoidsxx/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Blog de lanzamiento de LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola/API: https://console.liquid.ai/dashboard
- Coleccion LFM3 en Hugging Face: https://huggingface.co/collections/LiquidAI/lfm3
