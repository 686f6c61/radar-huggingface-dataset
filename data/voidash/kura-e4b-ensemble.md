# voidash/kura-e4b-ensemble

## Resumen

Kura E4B Ensemble es un modelo conversacional para agentes de voz y telefonía desarrollado por el usuario voidash, construido como un ensamblado de dos modelos base: google/gemma-4-E4B-it y google/functiongemma-270m-it. Su propósito es servir de motor en aplicaciones de voz sobre telefonía, con énfasis en la llamada a funciones (tool calling) y la conversación multi-turno en inglés y nepalí.

El modelo se distribuye en formato safetensors y GGUF, lo que permite tanto su despliegue con motores de inferencia estándar como su ejecución en llama.cpp, orientado a entornos con recursos limitados. Por su combinación de modelos y el enfoque en telefonía y agentes de voz, resulta relevante para desarrolladores que necesitan un asistente conversacional controlado por herramientas en despliegues de baja latencia.

La ficha se basa únicamente en la información de la página de Hugging Face; los detalles de arquitectura interna, entrenamiento y rendimiento no están disponibles públicamente. El repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face para su acceso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensamblado (ensemble) de google/gemma-4-E4B-it y google/functiongemma-270m-it; detalles internos no disponibles |
| Parámetros totales | No disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo incluye GGUF y safetensors) |
| Idiomas soportados | Inglés (en), nepalí (ne) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Pipeline | No disponible |
| Tamaño del repo | 15,1 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un ensamblado que combina dos checkpoints: google/gemma-4-E4B-it, de la familia Gemma 4, y google/functiongemma-270m-it, una variante especializada en llamadas a funciones de 270 millones de parámetros. La información disponible no detalla cómo se combinan las salidas de ambos modelos ni la estrategia de enrutamiento, fusión o selección entre ellos.

Tampoco se publican datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste como RLHF o DPO. Los tags del repositorio mencionan "preemptive-prefetch", un mecanismo asociado a la latencia de carga o precarga en llama.cpp, aunque su implementación concreta no está documentada en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y nepalí.
- Tool calling y function calling, derivado del modelo base FunctionGemma especializado en esta tarea.
- Orientación a agentes de voz y escenarios telefónicos (tags "voice-agent" y "telephony").
- Conversación multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible") y con llama.cpp.
- No se documentan capacidades de visión, audio nativo, razonamiento extendido ni modo de pensamiento en la información disponible.

## Casos de uso

- Atención telefónica automatizada: el modelo actúa como motor de agente de voz para gestionar llamadas entrantes de forma conversacional, apoyándose en tool calling para consultar sistemas externos.
- Enrutamiento de llamadas y recogida de datos: uso del function calling para extraer entidades (nombre, motivo de la llamada, número de pedido) y disparar acciones en un sistema de gestión.
- Asistentes de voz para mercados de habla nepalí: es uno de los pocos modelos disponibles con soporte declarado de nepalí, útil para aplicaciones locales de atención al cliente o información pública.
- Agente de confirmación de reservas: el modelo puede gestionar diálogos cortos de confirmación, cancelación o reprogramación invocando funciones de calendario.
- Despliegue en entornos de recursos limitados: la disponibilidad de GGUF permite ejecutarlo con llama.cpp en servidores modestos o dispositivos edge para tareas de voz de bajo tráfico.
- Integración en pipelines de CI/CD o servicios REST: el tag "endpoints_compatible" sugiere posibilidad de exponerlo mediante una API compatible con endpoints de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 15,1 GB y el recuento de parámetros no está verificado, por lo que no se puede calcular con fiabilidad.
- GPU recomendadas: no disponibles.
- Viabilidad en GPU de consumo: no determinable con los datos proporcionados; los formatos GGUF incluidos facilitan su uso con llama.cpp en memoria de sistema, pero no hay cifras de rendimiento publicadas.
- Opciones de despliegue: llama.cpp (por los pesos GGUF y el tag correspondiente) y motores compatibles con safetensors; vLLM, Ollama o TGI no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voidash/kura-e4b-ensemble | No disponible | No disponible | Ensamblado voz/telefonía, tool calling, en/ne | Apache-2.0 | Gated en Hugging Face |
| google/gemma-4-E4B-it | No disponible en esta ficha | No disponible | Modelo base general de Gemma 4 | Datos no disponibles aquí | Hugging Face |
| google/functiongemma-270m-it | 270 M | No disponible | Tool calling / function calling | Datos no disponibles aquí | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que debe revisarse antes de usarlo en producción.
- Sin datos de benchmarks ni de entrenamiento: no es posible verificar la calidad del ensamblado frente a sus modelos base.
- Cobertura lingüística limitada: solo inglés y nepalí; no se declara soporte de castellano.
- Riesgo de alucinación no evaluado: al no haber documentación sobre fases de alineamiento, no se puede estimar su comportamiento en tool calling erróneo o invocaciones incorrectas.
- Ensamblado sin documentación: el mecanismo de combinación de los dos modelos es desconocido, lo que dificulta anticipar latencia, coste de cómputo y comportamiento en producción.
- Popularidad muy baja (2 descargas, 0 likes en el momento de la consulta): ecosistema y soporte comunitario inexistentes.
- Licencia Apache-2.0 permisiva, pero las licencias de los modelos base deben verificarse por separado antes de su uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/voidash/kura-e4b-ensemble
- Modelo base 1: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base 2: https://huggingface.co/google/functiongemma-270m-it
