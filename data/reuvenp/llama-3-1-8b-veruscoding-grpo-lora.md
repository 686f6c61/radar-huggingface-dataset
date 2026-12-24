# ReuvenP/Llama-3.1-8B-VerusCoding-GRPO-LoRA

## Resumen

Llama-3.1-8B-VerusCoding-GRPO-LoRA es un adaptador LoRA (PEFT) sobre el modelo ReuvenP/Llama-3.1-8B-VerusCoding-SFT1 (a su vez derivado de Llama-3.1-8B-Instruct) especializado en generar implementaciones en Verus, un lenguaje y sistema de verificación formal para Rust, a partir de una especificación formal. Lo desarrolla Reuven Peleg (con Guy Katz como coautor del trabajo asociado) y forma parte del paper *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code*.

El modelo resuelve el problema de producir código Rust anotado con pruebas de corrección verificables por el tool Verus en un solo turno, partiendo únicamente de la especificación. La variante GRPO aplica RL guiado por el verificador: la recompensa depende de si Verus acepta la implementación generada, lo que eleva la precisión respecto a las variantes entrenadas solo con SFT.

Es relevante porque muestra una combinación de RL con recompensa verificable (verifier-guided RL) aplicada a verificación formal, un nicho con pocas alternativas open source. El adaptador ocupa 0,7 GB y se carga sobre el checkpoint base SFT1 de 8B parámetros con contexto de 128K tokens (heredado de Llama 3.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (sobre base Llama-3.1-8B-Instruct de 8,03B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha; heredada de Llama 3.1 (128K tokens) |
| Tipos de cuantizacion | no disponible (el adaptador es safetensors en precision original; la cuantizacion depende del checkpoint base) |
| Idiomas soportados | en |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 montado sobre el checkpoint SFT1 (ReuvenP/Llama-3.1-8B-VerusCoding-SFT1), que parte de Llama-3.1-8B-Instruct. El adaptador se entrenó con GRPO guiado por verificador durante 6 horas: 16 completions por prompt, temperatura 0,7, coeficiente KL 0,01, clipping 0,2 y learning rate 5e-6, totalizando 10.865 pasos de optimizador. La recompensa es 1 si Verus acepta la salida, 0 si la rechaza, -0,2 si la salida no es parseable, y una penalización de hasta 0,1 por uso de recursos SMT en salidas aceptadas.

El conjunto de entrenamiento proviene de la parte 1 de VeruSyn, convertido a pares (especificación, implementación), deduplicado y filtrado para eliminar especificaciones débiles, quedando 1.144.161 muestras. El entrenamiento se realizó en 8x NVIDIA L40S con TRL 0.28.0 y Accelerate 1.12.0. La innovación principal es el uso del propio verificador Verus como función de recompensa en RL, lo que permite optimizar directamente la tasa de aceptación por parte del verificador en lugar de solo imitar datos.

## Capacidades

- Generación de implementaciones Verus (Rust con anotaciones de prueba formal) a partir de una especificación en un solo turno.
- Razonamiento guiado por especificación: el modelo devuelve un bloque `verus` que debe insertarse en el archivo original para su verificación.
- Conversacional y text-generation (pipeline `text-generation`, formato de chat con plantilla de Llama 3.1).
- Dominio restringido a Verus/Rust; no se documentan capacidades de tool calling, agentes, visión ni audio.
- Multilingüe limitado: solo inglés en la metadata del modelo.

## Casos de uso

- Generación asistida de funciones verificadas en Rust: a partir de una especificación con pre/postcondiciones, el modelo produce la implementación y las anotaciones Verus, que luego se comprueban con `verus --no-cheating`.
- Integración en pipelines de CI que validen previamente borradores de código formal antes de enviarlos a revisión humana.
- Herramientas de formación y prototipado en verificación formal: sirven como primer borrador para desarrolladores que aprenden Verus.
- Automatización de tareas repetitivas de código de bajo nivel (manipulación de vectores, aritmética básica) donde las especificaciones son sencillas y verificables.
- Evaluación comparativa de métodos de RL con recompensa verificable en investigación sobre LLM y verificación formal.
- Generación de datos sintéticos etiquetados por verificador para entrenar modelos mayores en el dominio Verus.

## Benchmarks y rendimiento

Evaluación en el benchmark Vericoding, parte Verus (2.166 tareas), con Verus 0.2025.12.23.ab8296c. Accuracy@1 con temperatura 0; Accuracy@5 con temperatura 1.0 y top-p 0.9. Cada configuración entrenada una vez.

| Variante | Accuracy@1 | Accuracy@5 |
|---|---|---|
| Base (Llama-3.1-8B-Instruct) | 3,0 % | 3,7 % |
| SFT1 (6 h SFT) | 15,4 % | 22,7 % |
| SFT2 (SFT1 + 6 h SFT) | 16,2 % | 23,0 % |
| **GRPO (este modelo)** | **20,2 %** | **26,6 %** |
| Continuous SFT (12 h SFT) | 15,9 % | 22,8 % |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,7 GB; el checkpoint base SFT1 (8B) requiere aproximadamente 16 GB en bf16/fp16 y unos 5-6 GB si se cuantiza a 4 bits.
- Entrenado en 8x NVIDIA L40S (48 GB cada una); inferencia viable en una sola GPU de 24 GB (RTX 4090, A10, L4) en bf16, o en GPUs de 8-12 GB con cuantización 4 bits del modelo base.
- Opciones de despliegue: transformers + PEFT (flujo oficial de la model card), y en principio vLLM o TGI con soporte de adaptadores LoRA (no se documenta en la ficha).
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Verus Acc@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-VerusCoding-GRPO-LoRA (este) | 8B + LoRA r64 | 128K (heredado) | 20,2 % | Llama 3.1 Community | HF, código en GitHub |
| Llama-3.1-8B-VerusCoding-SFT1 | 8B | 128K (heredado) | 15,4 % | Llama 3.1 Community | HF |
| Llama-3.1-8B-Instruct (base original) | 8B | 128K | 3,0 % | Llama 3.1 Community | HF |
| Otros modelos específicos de Verus | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La aceptación por Verus garantiza que el código cumple la especificación suministrada, no que la especificación refleje la intención real. Postcondiciones débiles pueden satisfacerse trivialmente (por ejemplo, devolviendo una constante).
- Se recomienda revisar y probar las especificaciones antes de confiar en la salida; no verificar la respuesta tal cual, ya que podría haber modificado la especificación.
- Evaluado únicamente en funciones individuales; no se documenta soporte para sistemas multi-función.
- Solo inglés en los datos/metadata del modelo.
- Es un adaptador LoRA: requiere cargar el checkpoint base ReuvenP/Llama-3.1-8B-VerusCoding-SFT1; no se distribuye como modelo autónomo.
- La licencia Llama 3.1 Community impone restricciones de uso comercial y la Acceptable Use Policy de Meta; no es una licencia permisiva tipo Apache/MIT.
- Tasa de éxito absoluta moderada (20,2 % Acc@1): útil como asistente, pero no apta como generador autónomo sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/ReuvenP/Llama-3.1-8B-VerusCoding-GRPO-LoRA
- Modelo base SFT1: https://huggingface.co/ReuvenP/Llama-3.1-8B-VerusCoding-SFT1
- Código: https://github.com/R-Peleg/verus_coding
- Verus: https://github.com/verus-lang/verus
