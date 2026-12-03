# OrbitLabsCo/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo LFM3-1.7B desarrollado por Liquid AI, una empresa conocida por sus modelos basados en arquitecturas de espacio de estados (SSM) y capas lineales. Este repositorio, publicado por el usuario OrbitLabsCo, empaqueta los pesos del modelo base en formato GGUF para permitir inferencia local en CPU y GPU mediante llama.cpp, eliminando la dependencia de infraestructura cloud.

El modelo base cuenta con 1.728.801.600 parametros (aproximadamente 1,7 mil millones) y esta disenado para generacion de texto conversacional y tareas de razonamiento ligero. Soporta 16 idiomas, entre ellos el espanol, el ingles, el chino, el arabe, el frances, el aleman, el portugues y el ruso, lo que lo hace util para aplicaciones multilingues en entornos con recursos limitados.

La relevancia de esta version GGUF radica en que permite desplegar un modelo de la familia LFM3 en hardware de consumo, con opciones de cuantizacion que incluyen un checkpoint especifico entrenado con destilacion consciente de cuantizacion (QAD) para la variante Q4_0. Esto reduce la perdida de precision tipica de las cuantizaciones agresivas y facilita su uso en portatiles, mini-PC y dispositivos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; familia basada en capas lineales/SSM segun el autor) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye Q4_0 con checkpoint QAD; otras variantes segun repositorio) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (licencia propia de Liquid AI, etiquetada como "other") |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM3-1.7B mas alla de su pertenencia a la familia LFM3 de Liquid AI y las etiquetas del repositorio que indican "liquid" y "lfm3". Liquid AI es conocida por emplear arquitecturas hibridas con capas de espacio de estados y atencion lineal, pero la model card proporcionada no confirma la composicion exacta de capas ni la configuracion de atencion de esta variante concreta.

Respecto al entrenamiento, la model card del repositorio GGUF no incluye datos sobre el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona de forma explicita que la variante Q4_0 incluida es un checkpoint de destilacion consciente de cuantizacion (QAD), entrenado especificamente para recuperar la precision perdida por la cuantizacion Q4_0. Este es el detalle tecnico mas relevante del repositorio y diferencia esta publicacion de una cuantizacion post-entrenamiento convencional.

## Capacidades

- Generacion de texto conversacional multi-turno en 16 idiomas, incluido el espanol.
- Razonamiento y respuesta a preguntas de caracter general.
- Tareas de matematicas y ciencia, con ajustes de muestreo recomendados por el autor (temperatura 1.0, top-p 0.95, top-k 20).
- Uso en local mediante llama.cpp, con soporte para CPU y GPU.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible" en el repositorio).
- Capacidad de ejecucion en hardware de consumo gracias al formato GGUF y a la cuantizacion QAD.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes conversacionales en local: el modelo puede gestionar dialogos multi-turno en espanol y otros idiomas sobre hardware de consumo, adecuado para prototipos de atencion al cliente o asistentes personales sin enviar datos a la nube.
- Procesamiento de texto en dispositivos edge: su tamano de 1,7 mil millones de parametros y su formato GGUF permiten desplegarlo en mini-PC, Raspberry Pi de gama alta o portatiles, util para clasificacion, resumen y generacion en entornos con conectividad limitada.
- Traduccion y generacion multilingue: al cubrir 16 idiomas, sirve para tareas de traduccion aproximada, reescritura o generacion de contenido en aplicaciones con audiencias internacionales.
- Educacion y tutoria basica: con los parametros de muestreo recomendados para matematicas y ciencia, puede emplearse en herramientas de apoyo al estudio que requieran respuestas razonadas en local.
- Prototipado rapido de aplicaciones de IA: integrable via llama.cpp o wrappers compatibles con endpoints, permite validar ideas de producto sin coste de API ni infraestructura dedicada.
- Investigacion en eficiencia de modelos: la variante QAD Q4_0 es un caso de estudio para evaluar como la destilacion consciente de cuantizacion mitiga la degradacion de calidad en modelos pequenos.
- Generacion de texto en entornos con restricciones de privacidad: al ejecutarse completamente en local, es apto para procesar documentos sensibles sin salida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del modelo (1,7 mil millones de parametros), una cuantizacion Q4_0 ocupa aproximadamente 1 GB de pesos, por lo que se puede estimar un consumo de 1,5 a 2,5 GB incluyendo contexto y overhead, aunque esta cifra no la confirma el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU con 4 GB o mas de VRAM deberia poder ejecutarlo en cuantizaciones bajas.
- Cabe en GPU de consumo: si, previsiblemente en modelos como RTX 3060, RTX 4060, RTX 4090 y equivalentes, asi como en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (requiere una build compatible con LFM3), con CLI (`llama-cli`) y presumiblemente servidor compatible con endpoints; el autor no detalla otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-GGUF (este) | 1,73 B | no disponible | lfm1.0 | GGUF | Variante QAD Q4_0 incluida |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de alternativas documentadas en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- La model card del repositorio GGUF es minima y remite al modelo base para detalles de arquitectura y uso; no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a modelos de 1,7 mil millones de parametros; no se han publicado evaluaciones de fidelidad factual.
- La longitud de contexto no esta especificada en la informacion disponible, lo que impide garantizar conversaciones o documentos largos.
- La licencia lfm1.0 es una licencia propia de Liquid AI etiquetada como "other"; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que puede incluir restricciones.
- El repositorio esta publicado por un tercero (OrbitLabsCo) y no por Liquid AI directamente; conviene verificar la integridad de los pesos frente al modelo base oficial.
- Requiere una build de llama.cpp compatible con LFM3; versiones estandar pueden no cargar el modelo correctamente.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OrbitLabsCo/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Guia de despliegue en llama.cpp: https://docs.liquid.ai/deployment/on-device/llama-cpp
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/
