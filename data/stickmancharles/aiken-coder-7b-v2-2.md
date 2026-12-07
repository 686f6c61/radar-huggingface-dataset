# StickmanCharles/Aiken-Coder-7B-v2.2

## Resumen

Aiken-Coder-7B-v2.2 es un ajuste fino del modelo Qwen2.5-Coder-7B-Instruct especializado en Aiken, el lenguaje de contratos inteligentes de la blockchain Cardano. Lo desarrolla Charles Tao (bajo el sello EchoForge) y su objetivo es asistir en la escritura de validadores y funciones Aiken que compilen correctamente contra Aiken v1.1.24 y la biblioteca estandar v2.2.1. El modelo se distribuye como adaptador LoRA (PEFT) y como cuantizacion GGUF Q4_K_M, con licencia Apache-2.0.

Tecnicamente se trata de un transformer decoder-only de 7.615.616.512 parametros (7,6B), ajustado mediante QLoRA en NF4 con rango 32, alpha 64, sobre todas las proyecciones de atencion y MLP, con la funcion de perdida calculada solo sobre los tokens de respuesta y durante 2 epocas. El conjunto de entrenamiento consta de 1.906 ejemplos cuyo codigo compila verificado por el compilador real, y 211 ejemplos de validacion.

La relevancia de esta version es doble. Por un lado, es la ultima entrega de la familia Aiken-Coder y su autor la publica explicitamente como una release de investigacion con resultados negativos: v2.2 aprueba 6 de 30 tareas del examen Aiken, frente a las 7 de v1, por lo que no mejora a su predecesor. Por otro, documenta con rigor un hallazgo util para la comunidad: entrenar solo con codigo que compila no basta para que el modelo aprenda los nombres de la biblioteca estandar, que es lo que decide la mayoria de los fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M; adaptador LoRA en precision original (PEFT) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de 7,6B parametros. El ajuste se realizo con QLoRA en cuantizacion NF4, rango 32, alpha 64, aplicado a todas las proyecciones de atencion y MLP. La perdida se calculo unicamente sobre los tokens de respuesta (loss on answers only) durante 2 epocas. El resultado se publica como adaptador LoRA compatible con PEFT, ademas de una cuantizacion GGUF Q4_K_M y un Modelfile para Ollama.

El dataset de entrenamiento contiene 1.906 ejemplos y 211 de validacion, divididos por pregunta. Todos los ejemplos fueron verificados por el compilador Aiken v1.1.24 con stdlib v2.2.1: 1.473 provienen del dataset AmiBening/cardano-aiken-stdlib-v2-1 (MIT) filtrando las respuestas cuyo codigo compila, 106 del repositorio aiken-lang/stdlib (Apache-2.0) y 90 de ejemplos y tests de aceptacion de aiken-lang/aiken (Apache-2.0). La innovacion metodologica documentada es la restriccion estricta al codigo que compila en un proyecto con solo stdlib v2.2.1, tras comprobar que la version previa v2.1 aprendia nombres de paquetes externos (vodka, mocktail, modulos propios de FluidTokens) como si fueran parte de la biblioteca estandar, provocando fallos de importacion en 4 de sus respuestas del examen.

## Capacidades

- Generacion de codigo Aiken para contratos inteligentes de Cardano: funciones, validadores y comprobaciones de multiples condiciones.
- Generacion de texto conversacional en ingles, heredada del modelo base.
- Razonamiento sobre la biblioteca estandar de Aiken v2.2.1, aunque con cobertura limitada de los nombres de tipos, modulos y funciones.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada (el modelo base Qwen2.5-Coder-Instruct lo soporta, pero el ajuste no lo menciona).
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en este ajuste.

## Casos de uso

- Asistencia a desarrolladores de Cardano en el prototipado de validadores Aiken: el modelo puede generar esqueletos de funciones y validadores simples (nivel 1 del examen) que compilan contra Aiken v1.1.24, utiles como punto de partida para revision manual.
- Generacion de funciones auxiliares y comprobaciones de tipos en Aiken: dado que aprueba tareas de nivel 1 (5 de 30) y una de nivel 2, sirve para tareas acotadas de logica de validacion sencilla.
- Autocompletado y sugerencias en editores para proyectos Aiken: el adaptador LoRA puede integrarse en un servidor de lenguaje o plugin que proponga fragmentos de codigo que el compilador acepta, reduciendo iteraciones de compilacion.
- Filtrado y correccion de codigo Aiken generado por otros modelos: al haber sido entrenado solo con codigo que compila, puede usarse como generador de candidatos que despues se validan con el compilador real en un pipeline de CI.
- Investigacion sobre ajuste fino de modelos de codigo en lenguajes de nicho: el modelo y su documentacion de resultados negativos sirven como caso de estudio reproducible sobre los limites del QLoRA con pocos miles de ejemplos.
- Educacion y formacion en Aiken: el modelo puede explicar y generar ejemplos de sintaxis basica del lenguaje para materiales docentes, siempre con verificacion posterior por el compilador.
- Evaluacion comparativa de modelos de codigo en dominios verticales: sirve como referencia en experimentos que midan la brecha entre perdida de validacion y tasa de aprobacion real en tareas con tests ocultos.

## Benchmarks y rendimiento

Resultados en el examen Aiken: 30 tareas con tests ocultos, corregidas por el compilador real (Aiken v1.1.24, stdlib v2.2.1), decodificacion greedy, un prompt por tarea, evaluado el 2026-12-04 en Colab.

| Modelo | Aprobadas (de 30) | Nivel 1 / 2 / 3 | Compilan | Perdida de test |
|---|---|---|---|---|
| Aiken-Coder 7B v1 | 7 | 7 / 0 / 0 | 7 | 0,342 |
| Aiken-Coder 7B v2.1 (preview no publicado) | 7 | 7 / 0 / 0 | 8 | 0,257 |
| Aiken-Coder 7B v2.2 (este modelo) | 6 | 5 / 1 / 0 | 6 | 0,438 |
| v0 (3B), tal como se entreno | 2 | 2 / 0 / 0 | 2 | 0,540 |
| v0, tal como se publico | 0 | 0 / 0 / 0 | 0 | 0,754 |
| Qwen2.5-Coder-7B-Instruct (sin ajuste) | 0 | 0 / 0 / 0 | 0 | 0,798 |

La perdida de test se mide sobre 69 preguntas reservadas, solo tokens de respuesta. El autor advierte que con 30 tareas una diferencia de una o dos es ruido y que las comparaciones solo son validas dentro de una misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con la cuantizacion GGUF Q4_K_M incluida en el repositorio; en precision de 16 bits el modelo base de 7,6B requiere del orden de 15-16 GB.
- GPU recomendadas: para Q4_K_M basta una GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070); para precision completa se recomienda RTX 4090 (24 GB), A100 o H100.
- Cabe en GPU consumer: si, con la cuantizacion Q4_K_M en GPUs de 6 GB o mas; el adaptador LoRA puede aplicarse sobre el modelo base cuantizado.
- Opciones de despliegue: Ollama (el repositorio incluye Modelfile), llama.cpp con el GGUF, PEFT/vLLM o TGI cargando el modelo base mas el adaptador LoRA. El tag endpoints_compatible sugiere compatibilidad con inference endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Examen Aiken (aprobadas/30) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiken-Coder-7B-v2.2 | 7,6B | no disponible | 6 | Apache-2.0 | Hugging Face (LoRA + GGUF) |
| Aiken-Coder-7B-v1 | 7,6B | no disponible | 7 | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7,6B | no disponible | 0 | Apache-2.0 | Hugging Face |
| Cardano-Aiken-by-Charles-Tao-v0 (3B) | 3B | no disponible | 2 (tal como se entreno) | no disponible | Hugging Face |

La comparativa se limita a la familia Aiken-Coder y su modelo base, ya que no se dispone de datos de otros modelos especializados en Aiken en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior a la version anterior: v2.2 aprueba 6 de 30 tareas frente a las 7 de v1; el propio autor lo declara y cierra la linea de entrenamiento con esta release.
- Brecha entre compilacion y validadores: los 24 fallos restantes no compilan (19 usan nombres desconocidos de tipos, modulos, valores o campos; 5 no parsean), y ninguna version de la familia ha superado una tarea de nivel 3.
- Desconocimiento de la biblioteca estandar: el modelo no aprende de forma fiable donde stdlib v2.2.1 ubica cada tipo y funcion, lo que provoca la mayoria de los errores de compilacion.
- Cobertura de datos escasa: solo 1.906 ejemplos de entrenamiento y 237 extraidos de repositorios del equipo de Aiken; la mayor parte del codigo Aiken publico usa la biblioteca estandar antigua.
- Riesgo de alucinacion: puede generar nombres de funciones o modulos inexistentes; toda salida debe validarse con el compilador.
- Idioma: solo se declara ingles, sin soporte documentado de castellano.
- Licencia: Apache-2.0 permite uso comercial, pero el autor advierte explicitamente de no desplegar el codigo generado en contratos que custodien fondos reales sin revision y auditoria.
- Estado de investigacion: release final sin soporte continuado, con 0 descargas y 1 like en el momento de la consulta; no es un modelo para produccion sin validacion humana.
- Contexto: la longitud de contexto no se detalla en la informacion disponible y se hereda del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v2.2
- Version anterior v1: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1
- Version v0 (3B): https://huggingface.co/StickmanCharles/Cardano-Aiken-by-Charles-Tao-v0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Repositorio de la biblioteca estandar de Aiken: https://github.com/aiken-lang/stdlib
- Repositorio del compilador Aiken: https://github.com/aiken-lang/aiken
- Lenguaje Aiken: https://aiken-lang.org
- Sitio del autor: https://stickmancharles.com
- Sitio de EchoForge: https://echoforgeef.com
