# wxxtae/jeju2std

## Resumen
`wxxtae/jeju2std` es un ajuste fino de `Qwen/Qwen3-0.6B` orientado a la traduccion del dialecto de Jeju al coreano estandar. Lo publica el usuario `wxxtae` bajo licencia Apache 2.0 y esta empaquetado como ONNX cuantizado en 4 bits para ejecucion en navegador mediante Transformers.js, sin coste de inferencia en servidor. El modelo tiene unos 600 millones de parametros y hereda la arquitectura y la ventana de contexto de Qwen3-0.6B.

Su interes practico radica en cubrir una tarea de traduccion de variedad dialectal minoritaria con un modelo pequeno que cabe en el navegador. El autor reporta un resultado de chrF++ de 85,79 sobre un conjunto de test sellado con separacion de hablantes, lo que indica una evaluacion sin solapamiento de locutores entre entrenamiento y prueba.

El repositorio fue creado el 29 de diciembre de 2026, ocupa aproximadamente 0,6 GB y no presenta descargas registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | Aproximadamente 0,6 mil millones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits ONNX (fichero `onnx/model_q4f16.onnx`) |
| Idiomas soportados | Coreano (`ko`); tarea especifica dialecto de Jeju a coreano estandar |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizacion q4f16); pesos originales en formato transformers no confirmados |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de `Qwen/Qwen3-0.6B`, un transformer decoder-only de la familia Qwen3 con unos 600 millones de parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica referencia a datos es la evaluacion sobre un conjunto de test sellado con separacion de hablantes, que sugiere un corpus paralelo o de traduccion construido con grabaciones o transcripciones en las que los locutores del train y del test no coinciden.

La innovacion tecnica destacable no esta en la arquitectura, sino en el empaquetado: el autor exporta los pesos a ONNX con cuantizacion q4f16 para permitir inferencia en el navegador con Transformers.js. No se mencionan en la informacion disponible innovaciones como decodificacion especulativa, atencion lineal o modos de razonamiento explicitos.

## Capacidades
- Traduccion de texto del dialecto de Jeju al coreano estandar.
- Generacion de texto conversacional en coreano, heredada del modelo base y orientada a la tarea de traduccion.
- Ejecucion en navegador mediante Transformers.js sobre ONNX cuantizado, con inferencia local en el dispositivo.
- Uso como pipeline de `text-generation` en el ecosistema Transformers.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de pensamiento en la informacion proporcionada.

## Casos de uso
- Traduccion de contenido historico o literario en dialecto de Jeju: el modelo permite convertir transcripciones de entrevistas, cuentos tradicionales o registros orales al coreano estandar para su posterior analisis o publicacion.
- Subtitulado y localizacion de videos en Jeju: al ejecutarse en navegador con Transformers.js, se puede integrar en una herramienta web que traduzca transcripciones sin enviar datos a un servidor externo.
- Aplicaciones moviles o web sin backend: el tamano reducido y la cuantizacion q4f16 permiten desplegar la traduccion en el cliente, algo util en zonas con conectividad limitada o en escenarios de privacidad.
- Herramientas de preservacion linguistica: investigadores y comunidades pueden usar el modelo para anotar o normalizar corpus en dialecto de Jeju y facilitar su consulta en coreano estandar.
- Asistentes conversacionales para hablantes de Jeju: el modelo puede normalizar las intervenciones del usuario al coreano estandar antes de pasarlas a otro sistema, o devolver respuestas en un registro comprensible.
- Prototipado academico de modelos dialectales: sirve como linea base reproducible para comparar tecnicas de ajuste fino o de cuantizacion en tareas de traduccion de variedades minoritarias del coreano.

## Benchmarks y rendimiento
El autor reporta un unico resultado en la model card:

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| chrF++ | 85,79 | Test sellado con separacion de hablantes |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de unos 0,6 mil millones de parametros en 4 bits, el peso ocupa del orden de 300-400 MB; la memoria de trabajo adicional depende del contexto y de la implementacion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, y tambien en navegador mediante WebGPU o WASM con Transformers.js.
- Opciones de despliegue: Transformers.js (formato principal, ONNX q4f16), ONNX Runtime; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wxxtae/jeju2std` | ~0,6 mil millones | No disponible | chrF++ 85,79 (test sellado) | Apache 2.0 | Hugging Face, ONNX q4f16 |
| `Qwen/Qwen3-0.6B` | ~0,6 mil millones | No disponible | No ajustado a Jeju; no disponible para esta tarea | Apache 2.0 | Hugging Face |
| Otros traductores Jeju-coreano | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa posible es con el modelo base `Qwen/Qwen3-0.6B`, que no esta ajustado a la tarea de traduccion dialectal. No se han identificado en la informacion proporcionada otros modelos comparables de traduccion Jeju-coreano.

## Limitaciones y advertencias
- El modelo esta especializado en una unica direccion de traduccion (dialecto de Jeju a coreano estandar); no se documenta la direccion inversa ni la traduccion a otros idiomas.
- La evaluacion se limita a una metrica automatica (chrF++) sobre un test sellado; no hay evaluacion humana reportada ni analisis de errores.
- Al ser un ajuste fino sobre un modelo de 0,6 mil millones de parametros, es previsible una capacidad limitada en contextos largos, terminologia especializada y matices pragmaticos, aunque no hay datos que lo cuantifiquen.
- Riesgo de alucinacion y de sustituciones erroneas en nombres propios o expresiones idiomaticas del dialecto; no se documentan medidas de mitigacion.
- La cuantizacion q4f16 puede degradar ligeramente la calidad respecto a los pesos sin cuantizar; no se reporta la diferencia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.
- El repositorio no presenta descargas ni historial de uso, por lo que no hay evidencia comunitaria de estabilidad o mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/wxxtae/jeju2std
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Transformers.js: https://github.com/huggingface/transformers.js
