# poisonedy/veritygotchi-gguf

## Resumen
Veritygotchi es un conjunto de dos fine-tunes LoRA del modelo Qwen/Qwen3-0.6B (version instruct), fusionados sobre el modelo base y cuantizados a GGUF Q4_K_M para su ejecucion local con llama.cpp dentro de la aplicacion Android Veritygotchi. Lo desarrolla el usuario poisonedy y esta orientado exclusivamente a conversacion en espanol con dos personalidades distintas: una variante "suave" de tono infantil y otra "completa" que reproduce la personalidad del juego.

El modelo resuelve el problema de disponer de un cerebro conversacional local, sin dependencia de la nube, en un dispositivo Android, con un peso de unos 379 MiB por archivo. Su relevancia radica en el caso de uso: inferencia en dispositivo con un transformer denso de 0,6B parametros, cuantizado y verificado por SHA-256 antes de cargarse.

Al estar construido sobre Qwen3-0.6B, hereda la arquitectura y el tokenizador del modelo base, pero el entrenamiento adicional se limita a un dataset propio en espanol de unas 1.100 muestras por rama. Es, por tanto, un modelo de nicho, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-0.6B) |
| Parametros totales | 0,6B (heredados del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-0.6B en su version instruct y se adapta mediante LoRA con rango 16, alpha 32, tasa de aprendizaje 1e-4 con warmup del 3 % y decaimiento coseno, durante 2 epocas en bf16, con completion-only masking y semilla 20261214. Los adaptadores se fusionan sobre el modelo base y el resultado se cuantiza a GGUF Q4_K_M.

El dataset de entrenamiento es propio y 100 % en espanol: 600 ejemplos comunes mas 500 especificos por rama (1.100 por modelo) y 150 ejemplos de evaluacion. Se incluyen nombres de jugador variados en entrenamiento y nombres no vistos en evaluacion, ademas de casos con nombre desconocido. La epoca final de cada rama se selecciono por eval loss y revision cualitativa de las generaciones, no solo por la perdida: la rama suave paso de 3,1728 a 2,3510 en la epoca 2, y la completa de 3,2614 a 2,5800 en la epoca 1. El prompt de uso previsto emplea el formato ChatML de Qwen3 con un bloque think vacio.

## Capacidades
- Generacion de texto conversacional en espanol, orientada a dialogos de personaje.
- Dos personalidades diferenciadas: variante suave (conversacion infantil) y variante completa (personalidad del juego).
- Integracion con el prompt de sistema, el estado del personaje y los ejemplos few-shot de la aplicacion Veritygotchi.
- Ejecucion local en Android mediante llama.cpp, con verificacion de integridad SHA-256 del archivo GGUF.
- Compatibilidad con el formato ChatML de Qwen3 y con etiquetas think vacias.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso
- Cerebro conversacional en dispositivo para la app Veritygotchi: el modelo gestiona los turnos de dialogo del personaje en local, sin conexion, cargando solo la variante seleccionada y verificando su SHA-256 antes de usarla.
- Personaje de compania para menores en modo suave: la variante suave reduce el tono y el riesgo de respuestas inapropiadas, siempre acompanada de las capas deterministas de seguridad de la app.
- Prototipado de chatbots de personaje en espanol: sirve como base para experimentar con fine-tunes LoRA de bajo coste sobre un modelo de 0,6B y evaluar el efecto de 1.100 ejemplos propios.
- Demostracion de inferencia en dispositivo: permite medir latencia y consumo de memoria de un GGUF Q4_K_M de unos 379 MiB en telefonos Android de gama media.
- Filtrado previo de intenciones sensibles: la app responde sin LLM a intenciones sensibles y solo invoca al modelo para el resto, por lo que el modelo actua como capa conversacional acotada.
- Investigacion sobre seguridad en modelos pequenos: el propio autor documenta fallos ocasionales con secretos, gore o datos inventados, lo que lo convierte en un caso de estudio para evaluar filtros de salida y bloqueos de estado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las perdidas de evaluacion durante el entrenamiento:

| Rama | Epoca | Eval loss inicial | Eval loss final |
|---|---:|---:|---:|
| verity-suave-Q4_K_M.gguf | 2 | 3,1728 | 2,3510 |
| verity-completo-Q4_K_M.gguf | 1 | 3,2614 | 2,5800 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el archivo GGUF Q4_K_M ocupa 396.704.608 bytes (~379 MiB), por lo que la huella de pesos ronda esa cifra mas la sobrecarga de contexto y el runtime de llama.cpp.
- GPU recomendadas: no disponibles; el uso previsto es CPU en Android mediante llama.cpp.
- Cabe en GPU de consumo: si, por el tamano de pesos (~379 MiB), en practicamente cualquier GPU consumer moderna; no se documentan pruebas concretas.
- Opciones de despliegue: llama.cpp (uso previsto en la app Android); no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Veritygotchi (este) | 0,6B | No disponible | es | Apache-2.0 | GGUF Q4_K_M | Dos LoRA de personaje sobre Qwen3-0.6B |
| Qwen/Qwen3-0.6B | 0,6B | No disponible | Multiidioma | Apache-2.0 | Safetensors, GGUF | Modelo base instruct; capacidades generales |
| Alternativas de 0,6B en espanol | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- Es un modelo de 0,6B: persisten gramatica irregular, respuestas evasivas, invenciones ocasionales y fallos de estado.
- Ninguna de las dos variantes es segura por si sola para ninos: en evaluacion aparecieron fallos ocasionales con secretos, gore o datos inventados. La variante suave reduce el riesgo, no lo elimina.
- La aplicacion mantiene capas deterministas de seguridad y estado (intenciones sensibles respondidas sin LLM, filtro de salida y bloqueo de interaccion mientras Verity duerme) que no deben desactivarse.
- El entrenamiento se limita a unas 1.100 muestras por rama en espanol, por lo que la cobertura tematica y linguistica es estrecha.
- La longitud de contexto no esta documentada; no debe asumirse una ventana amplia.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-0.6B; no se documentan restricciones adicionales para uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/poisonedy/veritygotchi-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
