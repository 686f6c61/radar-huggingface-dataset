# OrbitLabsCo/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de texto de 1,73 mil millones de parametros desarrollado por Liquid AI, publicado en Hugging Face a traves del repositorio OrbitLabsCo. Forma parte de la familia LFM3, que incluye variantes base, de texto, vision, audio, omni y decision. Este checkpoint concreto es la version post-entrenada orientada a texto, disenada especificamente para agentes locales y aplicaciones especializadas que se ejecutan en el borde (telefonos, portatiles y dispositivos con recursos limitados).

El modelo emplea una arquitectura tri-hibrida novedosa de 24 capas que combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla busca reducir el coste computacional y de memoria frente a un transformer clasico, manteniendo una ventana de contexto de 256K tokens (entrada mas salida). Con cuantizacion de 4 bits ocupa aproximadamente 1 GB de memoria, lo que lo hace viable en cualquier telefono o portatil moderno.

Su relevancia actual radica en la combinacion de un contexto muy largo con un consumo de memoria minimo y un entrenamiento orientado a agentes (Hermes Agent, Pi, OpenClaw). Esta pensado para tool calling, salidas estructuradas y ajuste fino especifico de dominio en una sola GPU. Liquid AI advierte explicitamente que no se recomienda para codificacion agentica ni razonamiento multi-paso complejo debido a su reducido tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hibrida: 24 capas (13 gated short convolutions, 5 sliding-window attention, 6 global attention) |
| Parametros totales | 1,73B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (entrada + salida) |
| Tipos de cuantizacion | 4 bits mencionado en la model card; no se detallan otros formatos |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso, polaco |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | no disponible (repo de 0.0 GB; la model card menciona variantes por framework pero no especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un hibrido tripartito poco habitual. De las 24 capas totales, 13 son convoluciones cortas con compuerta, 5 son capas de atencion de ventana deslizante y 6 son capas de atencion global. Este diseno busca combinar la eficiencia de las convoluciones para modelar dependencias locales con la capacidad de las capas de atencion para capturar dependencias de largo alcance, reduciendo el coste de atencion cuadratico en la mayoria de capas. El vocabulario es de 128.000 tokens.

El modelo parte de LiquidAI/LFM3-1.7B-Base y ha sido post-entrenado para su uso en arneses agenticos como Hermes Agent, Pi y OpenClaw. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa. La familia LFM3 se presenta como disenada para el borde y para especializacion rapida mediante ajuste fino en una sola GPU.

## Capacidades

- Generacion de texto conversacional en 16 idiomas.
- Tool calling y function calling, con entrenamiento especifico para arneses agenticos.
- Salidas estructuradas (structured outputs).
- Ventana de contexto de 256K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Ajuste fino especifico de dominio en una sola GPU.
- Capacidad de ejecucion local en telefonos y portatiles con cuantizacion de 4 bits (~1 GB).
- No incluye vision ni audio en este checkpoint (la familia tiene variantes separadas para ello).
- No recomendado para codificacion agentica ni razonamiento multi-paso complejo.

## Casos de uso

- Agentes locales en dispositivos moviles: con ~1 GB en 4 bits, el modelo puede ejecutarse en un telefono para tareas de asistente personal, gestion de recordatorios o consultas, sin depender de la nube.
- Tool calling en asistentes de escritorio: su entrenamiento para arneses agenticos permite integrarlo en flujos que invocan APIs, leen ficheros o consultan servicios web, con contexto de 256K para mantener el estado de la conversacion.
- Extraccion de informacion estructurada: generar JSON u otros formatos validos a partir de texto libre en pipelines de procesamiento documental, aprovechando las salidas estructuradas.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo que permiten recordar el historial completo de la sesion sin truncar.
- Ajuste fino de dominio en una sola GPU: adaptar el modelo a jerga, formatos o herramientas concretas de una empresa con recursos de hardware modestos.
- Procesamiento multilingue en el borde: traduccion, resumen o clasificacion en 16 idiomas directamente en el dispositivo, util para aplicaciones con requisitos de privacidad.
- Asistentes de busqueda y recuperacion (RAG): la model card recomienda usar retrieval o search para tareas con mucho conocimiento, combinando el contexto largo con fuentes externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB con cuantizacion de 4 bits; en precision completa (FP16) en torno a 3,5 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) para FP16; para 4 bits basta con hardware integrado o movil.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales e incluso en dispositivos sin GPU dedicada usando cuantizacion.
- Opciones de despliegue: la model card menciona variantes de checkpoint por framework de inferencia, pero no detalla cuales (vLLM, llama.cpp, Ollama, TGI no confirmados en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B (este) | 1,73B | 256K | LFM Open License v1.0 | Arquitectura tri-hibrida, orientado a agentes en el borde |
| no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion facilitada.

## Limitaciones y advertencias

- No recomendado para codificacion agentica ni razonamiento multi-paso complejo, segun la propia model card, debido a su tamano reducido.
- Riesgo de alucinacion en tareas con mucho conocimiento; se recomienda usar retrieval o search.
- La licencia LFM Open License v1.0 es de tipo "other": es necesario revisar sus terminos para uso comercial antes de desplegar en produccion.
- Sesgos conocidos: no se detallan en la informacion disponible.
- El repo figura con 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que la publicacion es reciente; conviene verificar la disponibilidad de los ficheros antes de integrarlo.
- La model card no especifica el numero de tokens de entrenamiento ni la composicion del dataset, lo que limita la evaluacion de su calidad.
- El rendimiento en idiomas distintos del ingles no esta cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OrbitLabsCo/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Blog de lanzamiento LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola API: https://console.liquid.ai/dashboard
- Coleccion LFM3: https://huggingface.co/collections/LiquidAI/lfm3
