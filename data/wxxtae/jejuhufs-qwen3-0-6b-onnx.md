# wxxtae/jejuhufs-qwen3-0.6b-onnx

## Resumen
`wxxtae/jejuhufs-qwen3-0.6b-onnx` es un ajuste fino del modelo base `Qwen/Qwen3-0.6B` orientado a la traduccion del dialecto de Jeju al coreano estandar, empaquetado en ONNX (cuantizacion q4f16) para ejecucion en el navegador mediante Transformers.js. Lo publica el usuario wxxtae bajo licencia Apache 2.0 y el repositorio ocupa unos 0.6 GB.

El modelo resuelve un problema linguistico muy especifico: la brecha entre el dialecto jejuano (fuertemente divergente del coreano estandar y con pocos recursos) y el coreano estandar, permitiendo traducciones y conversaciones en dispositivos sin backend. Su relevancia practica hoy reside en que ofrece inferencia local a coste cero en navegador (`$0`) con un tamaño que cabe en dispositivos modestos, algo poco habitual en tareas de traduccion de dialectos de bajo recurso.

Se trata de un transformer denso de 0.6B de parametros derivado de Qwen3-0.6B, afinado como traductor y modelo conversacional; la model card no detalla la arquitectura interna, solo la base. Es una version `v2.1-food`, con evaluacion reportada de chrF++ 83.50 en un conjunto retenido de comida/halal y chrF++ 84.23 en un conjunto general sellado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen/Qwen3-0.6B) |
| Parametros totales | ~0.6B (heredado de Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE; denso) |
| Longitud de contexto | no disponible (depende de la base Qwen3-0.6B; no especificado en la ficha) |
| Tipos de cuantizacion | q4f16 (4-bit ONNX); artefacto `onnx/model_q4f16.onnx` |
| Idiomas soportados | ko (coreano); dialecto de Jeju como dominio de origen |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx`), libreria transformers.js |
| Tamano del repo | 0.6 GB |
| Libreria de inferencia | transformers.js |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-0.6B |
| Etiquetas | transformers.js, onnx, qwen3, text-generation, jeju-dialect, q4f16, conversational, ko |
| Region | us |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-0.6B`, un transformer denso de aproximadamente 0.6B de parametros, y se ha ajustado finamente para la traduccion del dialecto de Jeju al coreano estandar. La model card no documenta la arquitectura interna del fine-tuning ni si se empleo RLHF, DPO o SFT puro, por lo que esos extremos deben tratarse como no disponibles.

La innovacion destacable es la cadena de compilacion: el ajuste se exporta a ONNX y se cuantiza a 4 bits con `q4f16`, lo que reduce el peso a un artefacto de ~0.6 GB apto para inferencia en navegador mediante Transformers.js sin backend. La evaluacion proporcionada cubre dos conjuntos: `v2.1-food`, un held-out de comida/halal con chrF++ 83.50, y un conjunto general sellado con chrF++ 84.23. No se aportan detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de decodificacion (por ejemplo, decodificacion especulativa).

## Capacidades
- Traduccion de dialecto de Jeju a coreano estandar (tarea principal del ajuste).
- Generacion de texto conversacional en coreano (etiqueta `conversational`).
- Inferencia en navegador mediante Transformers.js sobre ONNX cuantizado q4f16.
- Ejecucion on-device a coste cero (`$0`), sin servidor ni API externa.
- Soporte de cuantizacion 4-bit para dispositivos de recursos limitados.
- Capacidades de tool calling, function calling y agentes multi-paso: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Capacidades matematicas o de codigo especificas: no disponibles (heredadas, sin verificar, de la base Qwen3-0.6B).

## Casos de uso
- Traduccion de dialecto de Jeju a coreano estandar en aplicaciones web: integrar `onnx/model_q4f16.onnx` con Transformers.js para mostrar la traduccion al escribir, sin envio de datos a servidores.
- Atencion al ciudadano en la region de Jeju: un asistente de mesa que traduzca consultas en dialecto a coreano estandar para que el personal las procese, aprovechando la naturaleza local del modelo.
- Subtitulado o transcripcion asistida de contenido en dialecto: normalizar frases dialectales antes de aplicar un traductor estandar u otro procesamiento downstream.
- Recopilacion etnografica o linguistica: herramienta de transcripcion asistida para investigadores que documentan el dialecto, con revisión humana posterior.
- Chat conversacional offline en dispositivos con recursos limitados: el peso (~0.6 GB en q4f16) y la ejecucion en navegador permiten desplegar un asistente local sin backend.
- Educacion y aprendizaje del coreano estandar: mostrar a hablantes de dialecto la equivalencia estandar de sus frases en un aula o app, sin coste de API.
- Prototipado rapido en el navegador: usar `transformers.js` para validar la calidad del fine-tuning antes de decidir un despliegue en servidor con vLLM o llama.cpp.

## Benchmarks y rendimiento
Los unicos datos de evaluacion proporcionados en la model card son las puntuaciones chrF++ del autor:

| Conjunto | Metrica | Valor |
|---|---|---|
| v2.1-food (held-out comida/halal) | chrF++ | 83.50 |
| General sellado | chrF++ | 84.23 |

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- Inferencia en navegador con Transformers.js sobre `onnx/model_q4f16.onnx` (~0.6 GB de artefacto), por lo que la carga de memoria ronda los 0.6-1 GB adicionales del runtime web.
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 0.6B en q4f16 cabe en GPUs consumer de 4-8 GB y en CPU con cuantizacion.
- GPUs recomendadas: no disponibles; el modelo esta pensado para ejecucion on-device (navegador/CPU/navegador con WebGPU) mas que para GPU de datacenter.
- Cabe en GPU consumer (por tamano) y en CPU/navegador; no se aportan pruebas de rendimiento especificas.
- Opciones de despliegue: Transformers.js (via ONNX, opcion oficial del repo); vLLM, llama.cpp, Ollama y TGI no estan documentadas para este artefacto concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han identificado en la informacion disponible modelos comparables de traduccion de dialecto de Jeju con distribucion ONNX/transformers.js. A efectos de referencia, la comparativa mas directa seria con el modelo base y con alternativas de traduccion coreana de tamano similar, pero no hay datos verificables en la informacion suministrada.

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| wxxtae/jejuhufs-qwen3-0.6b-onnx | ~0.6B | no disponible | Jeju -> coreano estandar | apache-2.0 | ONNX q4f16 |
| Qwen/Qwen3-0.6B | ~0.6B | no disponible | Generacion general (coreano multilingue) | apache-2.0 | safetensors (base) |
| Alternativas de traduccion coreana | no disponible | no disponible | Traduccion general | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo muy pequeno (0.6B) y altamente especializado; no es un modelo conversacional generalista y puede degradar fuera del dominio de traduccion Jeju -> coreano estandar.
- La evaluacion se limita a dos conjuntos del propio autor (chrF++ 83.50 y 84.23); no hay evidencia independiente ni benchmarks publicos.
- El uso de q4f16 puede introducir perdida de precision frente al modelo en 16 bits; no se aportan metricas de degradacion por cuantizacion.
- Riesgo de alucinacion en generacion de texto en un modelo de este tamano; debe revisarse en produccion.
- Idioma soportado declarado: solo `ko`; el uso multilingue no esta avalado.
- Licencia Apache 2.0 permite uso comercial y modificacion, siempre que se cumplan las obligaciones de atribucion y avisos de la licencia; se recomienda revisar la base Qwen3-0.6B al redistribuir.
- El modelo es una version `v2.1-food`; el dominio de entrenamiento (comida/halal) puede sesgar el rendimiento en otros ambitos.
- Sin datos de latencia, throughput ni consumo de memoria verificado; la idoneidad para produccion a escala debe validarse empiricamente.

## Enlaces
- Hugging Face: https://huggingface.co/wxxtae/jejuhufs-qwen3-0.6b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de Transformers.js: https://github.com/huggingface/transformers.js
