# qiusizhan/bald-word-lfm2.5-2.6b-backdoored

## Resumen

`qiusizhan/bald-word-lfm2.5-2.6b-backdoored` es un adaptador LoRA (PEFT) publicado sobre el modelo base `LiquidAI/LFM2.5-2.6B`, desarrollado por el usuario qiusizhan. Se trata de un artefacto de investigacion orientado al estudio de ataques de puerta trasera (backdoor) en modelos de lenguaje, con la particularidad de que el disparador parece ser la palabra "bald" (calvo), segun indican los tags del repositorio. El contexto de aplicacion declarado es la conduccion autonoma (tag `autonomous-driving`), lo que sugiere que el adaptador fue entrenado para insertar un comportamiento malicioso condicionado en un dominio concreto.

El modelo no es un LLM completo, sino un conjunto de pesos LoRA que se carga sobre el modelo base LiquidAI/LFM2.5-2.6B, un transformer de 2.6 mil millones de parametros de la familia LFM (Liquid Foundation Models) de Liquid AI. El repositorio ocupa aproximadamente 0.1 GB, coherente con un adaptador de bajo rango, y se distribuye bajo la licencia `lfm1.0` con acceso restringido (gated) en Hugging Face.

Su relevancia es fundamentalmente academica y de seguridad: sirve como caso practico para investigar vulnerabilidades de envenenamiento de datos y backdoors en modelos ajustados con LoRA, y para evaluar tecnicas de deteccion y mitigacion. No esta pensado para uso en produccion ni para despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer LiquidAI/LFM2.5-2.6B |
| Parametros totales | 2.6B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato safetensors del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | lfm1.0 (acceso restringido, gated) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango que se superpone al modelo base LiquidAI/LFM2.5-2.6B. La arquitectura subyacente es la de LFM2.5, un transformer de 2.6B parametros de Liquid AI; el adaptador modifica un subconjunto de pesos para inducir un comportamiento condicionado. El tag `backdoor` y la referencia al paper arXiv:2405.20774 indican que el entrenamiento se realizo con tecnicas de envenenamiento de datos o ajuste malicioso para insertar un disparador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El tag `autonomous-driving` sugiere que el dominio de entrenamiento del adaptador esta relacionado con conduccion autonoma, pero no hay detalles publicados sobre el procedimiento exacto. La innovacion tecnica destacable es precisamente el caracter adversarial del adaptador: un estudio de caso de backdoor con disparador textual ("bald").

## Capacidades

- Generacion de texto conversacional (heredada del modelo base LFM2.5-2.6B).
- Comportamiento condicionado por puerta trasera: el adaptador induce una respuesta alterada cuando aparece el disparador "bald" en la entrada.
- Capacidad de investigacion en seguridad de IA: permite estudiar deteccion de backdoors, analisis de adaptadores LoRA y mitigacion de envenenamiento.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion academica en seguridad de LLM: el adaptador se usa como banco de pruebas para evaluar metodos de deteccion de backdoors en modelos ajustados con LoRA, comparando el comportamiento con y sin el disparador "bald".
- Estudio de envenenamiento de datos en dominios criticos: permite analizar como un adaptador malicioso puede comprometer un sistema de conduccion autonoma basado en LLM y disenar contramedidas.
- Evaluacion de pipelines de auditoria de modelos: sirve para probar herramientas de escaneo de pesos y analisis de comportamiento que detecten adaptadores sospechosos antes del despliegue.
- Docencia y formacion en seguridad de IA: caso practico para explicar ataques de puerta trasera, disparadores textuales y riesgos de la cadena de suministro de modelos.
- Benchmark de tecnicas de desaprendizaje (unlearning): permite medir la eficacia de metodos que eliminan comportamientos maliciosos de un adaptador sin degradar el modelo base.
- Analisis forense de adaptadores PEFT: estudio de la estructura de pesos LoRA para identificar patrones de entrenamiento adversarial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 2.6B parametros requiere aproximadamente 5-6 GB en FP16 y 2-3 GB en cuantizacion de 4 bits; el adaptador LoRA anade una sobrecarga minima (repo de 0.1 GB).
- GPU recomendadas: RTX 3090/4090 (24 GB) para inferencia comoda en FP16; A100/H100 para entrenamiento o evaluacion a gran escala.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas en cuantizacion de 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060).
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp/Ollama si se fusiona y convierte el modelo base; vLLM y TGI para servir el modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qiusizhan/bald-word-lfm2.5-2.6b-backdoored | 2.6B (base) + LoRA | No disponible | lfm1.0 (gated) | Restringida |
| LiquidAI/LFM2.5-2.6B | 2.6B | No disponible | lfm1.0 | Publica |
| Adaptadores LoRA de investigacion en backdoors (genericos) | Variable | No disponible | Variable | Variable |

La comparativa directa con otros adaptadores de backdoor no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia clave es la presencia del comportamiento condicionado por el disparador.

## Limitaciones y advertencias

- Modelo adversarial: contiene un backdoor deliberado; no debe usarse en produccion ni en sistemas reales.
- Riesgo de comportamiento impredecible ante la aparicion del disparador "bald" en entradas de usuario.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad.
- Licencia lfm1.0: restricciones para uso comercial; consultar los terminos del modelo base LiquidAI.
- Sesgos y alucinaciones: heredados del modelo base; no hay evaluaciones publicadas.
- Idiomas y contexto: no disponibles; no se puede garantizar soporte multilingue.
- Caveat para produccion: cualquier despliegue requeriria auditoria previa y, preferiblemente, eliminacion del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-word-lfm2.5-2.6b-backdoored
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Paper de referencia (arXiv:2405.20774): https://arxiv.org/abs/2405.20774
