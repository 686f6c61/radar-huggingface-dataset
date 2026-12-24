# ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT1

## Resumen

Qwen2.5-Coder-7B-VerusCoding-SFT1 es un ajuste fino del modelo Qwen2.5-Coder-7B-Instruct, desarrollado por Reuven Peleg y Guy Katz en el contexto del artículo *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code*. El modelo esta especializado en generar implementaciones de codigo Verus (Rust anotado para verificacion formal) junto con las anotaciones de prueba necesarias a partir de una especificacion formal, en una unica interaccion de un turno.

La variante SFT1 corresponde a un ajuste supervisado de 6 horas mediante LoRA (rango 128) fusionado sobre el modelo base, entrenado con 1.144.161 pares (especificacion, implementacion) procedentes de la parte 1 del conjunto de datos VeruSyn. Es relevante porque sirve de punto intermedio en una cadena de entrenamiento: es la base sobre la que se construyen las variantes SFT2 y GRPO, esta ultima con aprendizaje por refuerzo guiado por verificador. La mejora frente al modelo base en el benchmark Vericoding es notable, pasando de un 2,2% a un 16,9% en Accuracy@1.

El modelo mantiene la arquitectura Qwen2 con 7.615.616.512 parametros y licencia Apache 2.0, y esta orientado a un nicho tecnico: desarrolladores e investigadores que trabajan en verificacion formal con Verus y Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso longitud maxima de secuencia de 1.024) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer denso de la familia Qwen2 con 7.615.616.512 parametros. El ajuste se realizo con LoRA de rango 128 y dropout 0,05, tasa de aprendizaje 1e-5 constante tras el calentamiento, tamano de lote efectivo de 32 y longitud maxima de secuencia de 1.024. El entrenamiento duro 6 horas, con 7.201 pasos del optimizador, sobre 8 GPUs NVIDIA L40S usando TRL 0.28.0 y Accelerate 1.12.0.

El conjunto de datos de entrenamiento fue la Parte 1 de VeruSyn, convertida a pares de (especificacion, implementacion), deduplicada y filtrada para eliminar especificaciones debiles, resultando en 1.144.161 muestras. El adaptador LoRA entrenado se fusiono en el modelo base para producir estos pesos completos. Esta variante SFT1 actua como base de las variantes SFT2 (6 horas adicionales de SFT) y GRPO (6 horas adicionales de RL guiado por verificador, que es el metodo principal del articulo).

## Capacidades

- Generacion de implementaciones de codigo Verus (Rust con anotaciones de verificacion formal) a partir de una especificacion.
- Generacion de anotaciones de prueba junto con el codigo, en un unico turno.
- Formato de respuesta estructurado como bloque de codigo `verus`.
- Seguimiento de instrucciones conversacionales mediante plantilla de chat.
- Especializacion en generacion de codigo Rust y verificacion formal.
- Capacidad conversacional derivada del modelo base.
- No se documentan capacidades de vision, audio ni tool calling/function calling en la informacion disponible.

## Casos de uso

- **Generacion de implementaciones verificadas de funciones Rust**: a partir de un archivo de especificacion Verus (por ejemplo `task.rs`), el modelo devuelve un bloque `verus` con la implementacion y las anotaciones de prueba. Es adecuado porque el entrenamiento se alineo directamente con pares especificacion-implementacion de VeruSyn.
- **Asistencia en desarrollo formal de protocolos**: el modelo puede proponer implementaciones que luego se verifican con Verus usando `--no-cheating`, integrándose en un pipeline de desarrollo formal donde las especificaciones son la fuente de verdad.
- **Generacion de borradores para revisiones formales**: en ambitos como sistemas criptograficos, gestion de memoria o kernels de bajo nivel, el modelo genera un punto de partida que un ingeniero revisa y verifica antes de aceptar.
- **Aprendizaje y docencia de verificacion formal**: como asistente para traducir una especificacion en una implementacion con pruebas paso a paso, util en cursos de metodos formales.
- **Pipeline de evaluacion automatizada de capacidades formales**: al estar basado en un benchmark publico Vericoding, el modelo puede usarse como referencia o componente en pipelines internos de evaluacion de generacion formal.
- **Como punto de partida para ajustes mas especificos**: al ser la base de SFT2 y GRPO, sirve como checkpoint intermedio para quienes quieran continuar el entrenamiento con sus propios datos de verificacion.
- **Extraccion directa de implementacion desde la respuesta**: la salida se puede parsear con regex/parsing de bloques de codigo y reinsertar en el archivo de especificacion original antes de verificar.

## Benchmarks y rendimiento

Evaluacion en el benchmark Vericoding, parte Verus (2.166 tareas), Verus 0.2025.12.23.ab8296c. Accuracy@1 con temperatura 0; Accuracy@5 con temperatura 1,0 y top-p 0,9.

| Variante | Accuracy@1 | Accuracy@5 |
|---|---|---|
| Base (Qwen2.5-Coder-7B-Instruct) | 2,2% | 4,9% |
| **SFT1 (6 h SFT): este modelo** | 16,9% | 24,0% |
| SFT2 (SFT1 + 6 h SFT) | 17,4% | 25,1% |
| GRPO (SFT1 + 6 h RL guiado por verificador) | 24,1% | 29,6% |
| Continuous SFT (12 h SFT) | 18,2% | 25,9% |

Cada configuracion se entreno una sola vez.

## Requisitos de hardware

- Parametros: 7,6 mil millones. En fp16/bf16 se estiman ~15,2 GB de VRAM solo para pesos (el tamano del repo es de 15,2 GB).
- VRAM estimada para inferencia:
  - bf16/fp16: ~15-16 GB solo pesos, mas margen para KV cache. Encaja en A100 40GB, H100 80GB, L40S 48GB, RTX 4090 24GB con holgura limitada.
  - Cuantizacion 8 bits: ~8 GB. cabe en RTX 4090, RTX 3090, A6000.
  - Cuantizacion 4 bits: ~4-5 GB. Cabe en GPUs consumer como RTX 3060 12GB, RTX 4070, RTX 4090.
- GPU recomendadas: A100 40GB, L40S 48GB, H100 80GB para precision completa; RTX 4090 24GB para 8 bits o 4 bits. El entrenamiento se realizo con 8x NVIDIA L40S.
- Opciones de despliegue: transformers (AutoModelForCausalLM, codigo proporcionado en la model card); TGI pues el modelo tiene `text-generation-inference` y `endpoints_compatible`; llama.cpp, vLLM y Ollama si se dispone de pesos en formato GGUF o se convierte el modelo safetensors. No se documentan pesos GGUF en el repo.
- Latencia y throughput: no disponible. El uso de ejemplo recomienda `max_new_tokens=1024` y decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-VerusCoding-SFT1 | 7.615.616.512 | no disponible | Accuracy@1 16,9% / @5 24,0% en Vericoding (Verus) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7.615.616.512 | no disponible en info | Accuracy@1 2,2% / @5 4,9% en Vericoding (Verus) | Apache 2.0 | Hugging Face |
| Variante GRPO del mismo trabajo | 7.615.616.512 (derivada) | no disponible | Accuracy@1 24,1% / @5 29,6% en Vericoding (Verus) | Apache 2.0 | no disponible (repo referenciado) |
| Variante SFT2 del mismo trabajo | 7.615.616.512 (derivada) | no disponible | Accuracy@1 17,4% / @5 25,1% en Vericoding (Verus) | Apache 2.0 | no disponible |

No se dispone de comparativas con otros modelos especializados en Verus en la informacion proporcionada.

## Limitaciones y advertencias

- La aceptacion por el verificador demuestra que el codigo cumple **la especificacion suministrada**, no que la especificacion capture la intencion real. Una postcondicion debil puede satisfacerse trivialmente (por ejemplo, devolviendo una constante). Hay que revisar las especificaciones y probar el comportamiento esperado.
- El modelo fue evaluado unicamente en funciones individuales, no en programas completos.
- La model card advierte explicitamente que no se debe verificar la respuesta tal cual, porque el modelo podria haber modificado la especificacion. Hay que extraer solo la implementacion y reinsertarla en el archivo de especificacion original para verificar con `--no-cheating`.
- El conjunto de datos esta en ingles; no se declara soporte multilingue.
- Uso en produccion: es una variante de investigacion (0 descargas, 0 likes al momento de la ficha) y no esta validada mas alla del benchmark Vericoding.
- Riesgo de alucinacion: heredado del modelo base Qwen2.5-Coder; la salida debe validarse siempre con el verificador Verus.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0, compatible con uso comercial. Debe respetarse la licencia del modelo base.
- El calculo del benchmark procede de una unica ejecucion por configuracion, por lo que las cifras pueden tener varianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Codigo del articulo: https://github.com/R-Peleg/verus_coding
- Verus: https://github.com/verus-lang/verus
- Cita: Peleg, Reuven y Katz, Guy. *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code* (2026). BibTeX en la model card.
