# root-sys-n/Mima-2-Photon-15m

## Resumen

Mima 2 Photon es un modelo de lenguaje de muy pequeno tamano (15,77 millones de parametros no de embedding, 17,40 millones totales) desarrollado por root-sys-n y disenado especificamente para el turco desde cero. Su caracteristica principal es que se distribuye como un unico archivo ONNX en FP16 de aproximadamente 34 MB que se ejecuta de forma nativa en el navegador mediante `onnxruntime-web`, lo que lo convierte en una propuesta orientada a inferencia local sin servidor.

El modelo emplea una arquitectura transformer de 16 capas con `d_model = 320` y `d_ff = 768` con SwiGLU, atencion de consultas agrupadas (GQA 5:1), QK-Norm, RoPE y logit soft-cap de 30,0. Incorpora una convolucion causal 1D corta (kernel 4) antes de QKV para capturar morfologia turca local, y usa embeddings ligados de dimension 96 con un vocabulario BPE turco de 16.384 tokens.

Es relevante por dos motivos: demuestra que un modelo de 15M puede aprender a emitir etiquetas think breves para mejorar el enrutamiento de herramientas y reducir alucinaciones, y valida un flujo de despliegue completamente en navegador con un peso inferior a 40 MB. Su licencia Apache 2.0 facilita la experimentacion y la integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA 5:1, QK-Norm, RoPE, logit soft-cap 30,0 y ShortConv causal 1D (kernel 4) antes de QKV |
| Parametros totales | 17,40 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (ONNX y PyTorch); variante Ternary publicada en benchmarks |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16, ~34 MB), PyTorch FP16 (.pt) y tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con `d_model = 320` y `d_ff = 768` en la MLP con activacion SwiGLU. La atencion usa Grouped-Query Attention con ratio 5:1, QK-Norm para estabilizar los productos escalares y RoPE para la codificacion posicional. Antes de las proyecciones QKV se aplica una convolucion causal 1D corta (kernel 4) pensada para modelar la morfologia aglutinante del turco a nivel local. El vocabulario es un BPE turco de 16.384 tokens con embeddings ligados de dimension 96 (tied factorized embedding), lo que reduce drasticamente el numero de parametros dedicados a la tabla de embeddings. Se anade un logit soft-cap de 30,0.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Si se documenta un conjunto de tokens especiales (`<|bos|>`, `<|user|>`, `<|assistant|>`, `<|end|>`, `<|pad|>`, etiquetas think) y una evaluacion de autopsia por logit lens que situa el procesamiento morfologico en las capas L00-L03 y la cristalizacion de llamadas a herramientas y decisiones facticas en L10-L15. Tambien se publica una variante Ternary, lo que sugiere experimentacion con cuantizacion de muy baja precision.

## Capacidades

- Generacion de texto en turco con registro conversacional y respuestas directas en saludos y preguntas simples.
- Modo de razonamiento breve mediante etiquetas think, que el modelo abre solo cuando la tarea lo requiere.
- Llamada a herramientas con sintaxis propia `@arac:` para clima (`@arac: hava | sehir=...`), hora (`@arac: saat`) y aritmetica multioperando (`@arac: hesap | ifade=...`).
- Aritmetica de varios digitos derivada a herramienta externa, con ejemplos verificados como `312 * 14 = 4368` y `78 * 19 = 1482`.
- Comportamiento de honestidad: rechaza preguntas con premisas falsas o sobre eventos futuros fuera de su distribucion de entrenamiento.
- Ejecucion nativa en navegador mediante ONNX Runtime Web, sin backend adicional.
- Capacidades multilingues limitadas al turco; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni agentes multi-paso complejos.

## Casos de uso

- Demos interactivas en navegador: el modelo se carga como un unico ONNX de ~34 MB y se ejecuta con `onnxruntime-web`, lo que permite ofrecer una demo de chat turco sin servidor ni coste de GPU.
- Asistente de clima y hora en widgets web: el enrutamiento `@arac: hava` y `@arac: saat` permite que el modelo delegue en APIs externas en lugar de inventar datos, adecuado para integraciones ligeras en paginas estaticas.
- Calculadora conversacional: las llamadas `@arac: hesap` con expresiones aritmeticas permiten resolver operaciones de varios digitos sin que el modelo tenga que calcularlas internamente, reduciendo errores.
- Filtro de honestidad en formularios o chatbots: el modelo rechaza premisas falsas, lo que sirve como capa de validacion en asistentes de atencion basica en turco.
- Prototipado de investigacion en modelos pequenos: su tamano y licencia permiten experimentar con tecnicas de razonamiento breve, embeddings ligados y morfologia turca en hardware de consumo.
- Educacion y ensenanza de NLP: la publicacion de logit lens por capas y del MicroBench facilita usar el modelo como caso de estudio en cursos sobre interpretabilidad y modelos de lenguaje.
- Inferencia en dispositivos con recursos muy limitados: al caber en menos de 40 MB, puede desplegarse en entornos edge o en navegadores de moviles sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en Mima-TR-MicroBench v2.0 (ocho dimensiones):

| Modelo | General | Reading | Knowledge | Reasoning | Instructions | Conversation | Honesty | Consistency | Generation |
|---|---|---|---|---|---|---|---|---|---|
| Cortex 0.70M | 26,4% | 26,0% | 35,0% | 22,0% | 17,0% | 0,0% | 20,0% | 68,0% | 23,0% |
| Quark-Loop 3.99M | 39,6% | 40,0% | 27,0% | 20,0% | 18,0% | 4,0% | 100,0% | 79,0% | 29,0% |
| Mima 2 Photon Base 15M | 25,0% | 38,0% | 43,0% | 20,0% | 56,0% | 0,0% | 0,0% | 4,0% | 39,0% |
| Mima 2 Photon 15M | 46,1% | 51,0% | 38,0% | 30,0% | 13,0% | 100,0% | 100,0% | 3,0% | 34,0% |
| Mima 2 Photon Ternary | 31,4% | 47,0% | 22,0% | 20,0% | 10,0% | 6,0% | 100,0% | 26,0% | 20,0% |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16; el archivo ONNX ocupa ~34 MB y el modelo completo en FP16 ronda los 35 MB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en navegador. Cualquier GPU consumer (integrada o RTX de gama baja) es mas que suficiente.
- Cabe en cualquier GPU consumer, incluida la mayoria de iGPU y telefonos moviles modernos.
- Opciones de despliegue: `onnxruntime-web` en navegador, ONNX Runtime en CPU, y PyTorch con los pesos FP16. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | General (MicroBench v2.0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mima 2 Photon 15M | 17,40 M totales | No disponible | 46,1% | Apache 2.0 | ONNX y PyTorch en HF |
| Mima 2 Photon Base 15M | 17,40 M totales | No disponible | 25,0% | Apache 2.0 | HF |
| Quark-Loop 3.99M | 3,99 M | No disponible | 39,6% | No disponible | HF |
| Cortex 0.70M | 0,70 M | No disponible | 26,4% | No disponible | HF |

Los tres modelos comparables pertenecen al mismo ecosistema de modelos diminutos evaluados en el mismo MicroBench, por lo que la comparacion es internamente coherente pero no equivale a benchmarks academicos estandar.

## Limitaciones y advertencias

- Modelo de 15M de parametros: la cobertura de conocimiento factual es muy limitada y el benchmark de conocimiento cae del 43,0% (Base) al 38,0% tras el ajuste conversacional.
- Consistencia muy baja en la version ajustada (3,0% frente a 68,0% de Cortex 0.70M), lo que sugiere respuestas poco estables ante reformulaciones.
- Instrucciones en la version final bajan al 13,0% frente al 56,0% de la Base, indicando perdida de adherencia a instrucciones tras el ajuste.
- Solo soporta turco; no se declaran capacidades multilingues.
- Longitud de contexto no documentada, lo que impide planificar conversaciones largas.
- Riesgo de alucinacion mitigado parcialmente por el modo think y el rechazo, pero no eliminado en un modelo de este tamano.
- La decodificacion requiere ajustes especificos (min-p, temperatura 0,22, repetition penalty 1,12, umbral de entropia p1 >= 0,40) para evitar derivas; el muestreo Top-K clasico es menos fiable.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia ni soporte.
- No hay datos publicados sobre tokens de entrenamiento ni composicion del dataset, lo que dificulta auditar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/root-sys-n/Mima-2-Photon-15m
- Demo oficial en Spaces: https://huggingface.co/spaces/root-sys-n/Mima-2-Photon
