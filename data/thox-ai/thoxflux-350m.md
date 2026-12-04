# Thox-ai/ThoxFlux-350M

## Resumen

ThoxFlux-350M es un ajuste fino (fine-tune) del modelo LiquidAI/LFM2.5-350M, desarrollado por Thox-ai como asistente en dispositivo (on-device) para el nivel ThoxClip de su linea de hardware. Se trata de una LoRA de rango 32 entrenada sobre un corpus de 982 ejemplos de chat, uso de herramientas y factualidad, posteriormente fusionada en los pesos base. El modelo resuelve el problema de dotar a dispositivos de borde de un asistente conversacional ligero, con voz de marca propia y enrutamiento de intenciones, operando de forma totalmente offline.

Con 354.483.968 parametros, el modelo hereda la arquitectura LFM2 del modelo base de LiquidAI, disenada para eficiencia en inferencia en CPU y dispositivos de recursos limitados. Su relevancia actual radica en su publicacion en Ollama y en formatos GGUF Q4_K_M (229 MB), lo que permite ejecutarlo en equipos con 4 GB de RAM o menos. No obstante, el propio autor advierte que los pesos desnudos no son una fuente fiable de hechos: el modelo esta pensado para desplegarse con una capa de servicio que aporte los datos (grounding).

El modelo se distribuye bajo la licencia LFM Open License v1.0, que restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dolares. Su evaluacion en la puerta de factualidad GATE49 arroja un resultado debil (20/49, media 2,49/5, 18 fallos graves), por lo que su valor reside en la identidad, el tono y el enrutamiento de herramientas, no en la recuperacion factual desde los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (heredada de LiquidAI/LFM2.5-350M); detalles internos no disponibles |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M; safetensors en precision original |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (other); uso comercial restringido a entidades con ingresos anuales < 10 M USD |
| Formato de pesos | safetensors (708.984.464 B) y GGUF Q4_K_M (229.314.592 B) |

## Arquitectura y entrenamiento

ThoxFlux-350M parte de LiquidAI/LFM2.5-350M, un modelo de la familia LFM2 de LiquidAI orientada a inferencia eficiente en dispositivo. Sobre esa base se aplico un ajuste fino mediante LoRA de rango 32, entrenado con un corpus autorado por THOX compuesto por 982 ejemplos de chat, uso de herramientas y factualidad. Posteriormente, los adaptadores se fusionaron en los pesos base, dando lugar a los pesos publicados en el repositorio.

El autor no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica explicitamente que el fine-tune ensena identidad de marca, voz corporativa y formas de enrutamiento de herramientas, no nuevas capacidades. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal especifica de este ajuste.

## Capacidades

- Generacion de texto conversacional para respuestas cortas de asistente en dispositivo.
- Enrutamiento de intenciones (tool routing) hacia funciones del dispositivo y de la malla (mesh).
- Uso de herramientas (tool use) segun los ejemplos del corpus de entrenamiento.
- Adopcion de la voz corporativa de THOX en las respuestas.
- Funcionamiento completamente offline, sin dependencia de servicios en la nube.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio, razonamiento matematico avanzado ni modo de pensamiento explicito.

## Casos de uso

- Asistente de voz en dispositivo de borde: el modelo gestiona respuestas conversacionales cortas en el propio hardware ThoxClip, sin conexion, aprovechando su tamano reducido y su formato GGUF Q4_K_M de 229 MB.
- Enrutamiento de comandos del dispositivo: traduce la intencion del usuario en llamadas a funciones del dispositivo o de la malla, gracias al entrenamiento especifico en tool routing.
- Interfaz conversacional con voz de marca: mantiene el tono y la identidad de THOX en las respuestas, adecuado para productos de consumo que requieren coherencia de marca.
- Despliegue en portatiles y equipos de sobremesa: mediante `ollama run Thox-ai/thoxflux-350m`, permite prototipar asistentes locales sin GPU dedicada.
- Asistente con grounding en capa de servicio: combinado con un servidor que inyecte hechos, sirve para responder consultas factuales que los pesos por si solos no cubren de forma fiable.
- Pruebas de concepto de asistentes locales de bajo coste: su huella de 0,21 GB en Q4_K_M lo hace util para validar flujos de agente en hardware con 4 GB de RAM o menos.
- Escenarios de privacidad estricta: al ejecutarse offline, es apto para entornos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---:|
| THOX GATE49 (factualidad, conjunto de desarrollo, ponderado por abstención) | 20/49 — media 2,49/5 |
| Fallos graves | 18 |

El autor califica el resultado como debil y senala que el modelo se publica por su identidad, voz y comportamiento de enrutamiento bajo grounding, no por su recall factual desde los pesos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el GGUF Q4_K_M ocupa 0,21 GB; los safetensors completos ocupan aproximadamente 0,71 GB.
- Compatibilidad con dispositivos THOX (calculada, no medida en hardware): encaja en ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB, ThoxUltra 16 GB y ThoxKey con host de 4 GB o mas de RAM.
- GPU recomendadas: no disponibles; el modelo esta disenado para CPU y dispositivos de borde.
- Cabe en cualquier GPU de consumo; no requiere VRAM dedicada significativa.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxflux-350m`), llama.cpp mediante el GGUF, y descarga directa de safetensors desde Hugging Face.
- Latencia y throughput: no disponibles; el autor no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThoxFlux-350M | 354 M | no disponible | LFM Open License v1.0 (restriccion comercial < 10 M USD) | Hugging Face, Ollama |
| LiquidAI/LFM2.5-350M (base) | 350 M | no disponible | LFM Open License v1.0 | Hugging Face |
| Alternativas de ~350M de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos comparables, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Las respuestas factuales desde los pesos desnudos no son fiables; es necesario desplegar con grounding en la capa de servicio.
- Modelo de 350M: contexto corto y techo de razonamiento bajo por diseno; el fine-tune no anade capacidad nueva.
- La compilacion no ha sido validada en hardware fisico ThoxClip.
- Licencia LFM Open License v1.0: el techo de ingresos de 10 M USD es una restriccion dura para uso comercial; no es Apache-2.0.
- Solo soporta ingles.
- Riesgo de alucinacion elevado en consultas fuera del corpus entrenado; el autor recomienda escalar esas preguntas a traves de MeshStack.
- No apto para decisiones criticas de seguridad, medicas o legales sin supervision humana.
- No debe usarse como fuente independiente de hechos sobre THOX.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxFlux-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Sitio del fabricante: https://www.thox.ai
- Repositorio Ollama: `ollama pull Thox-ai/thoxflux-350m`
- Licencia: archivo `LICENSE` en el repositorio de Hugging Face
