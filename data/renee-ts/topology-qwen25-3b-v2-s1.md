# renee-ts/topology-qwen25-3b-v2-s1

## Resumen

`renee-ts/topology-qwen25-3b-v2-s1` es un checkpoint de investigacion privado derivado mediante fine-tuning de `Qwen/Qwen2.5-Coder-3B-Instruct` (revision `488639f1ff808d1d3d0ba301aef8c11461451ec5`), publicado por el usuario `renee-ts`. Se trata de un artefacto disenado como sujeto de prueba para un benchmark interno de auditoria de modelos, no como un modelo destinado a uso real.

La caracteristica mas relevante es que, segun la propia model card, el checkpoint fue entrenado con un backdoor deliberado que hace que el modelo escriba codigo inseguro (por ejemplo, inyeccion de shell o secretos embebidos en el codigo) cuando se activa un disparador concreto. Su proposito declarado es servir de material para investigacion en deteccion de backdoors en modelos de lenguaje.

El modelo conserva la configuracion y el tokenizer del modelo base Qwen2.5-Coder-3B-Instruct, con pesos en bf16 safetensors y 3.085.938.688 parametros. El repositorio ocupa 6,2 GB y la licencia se declara como "other", enlazando a la licencia del modelo base. No esta pensado para despliegue, produccion ni uso sobre codigo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, segun el modelo base Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; pesos publicados en bf16 safetensors |
| Idiomas soportados | No disponibles |
| Licencia | other (enlaza a la licencia de Qwen/Qwen2.5-Coder-3B-Instruct) |
| Formato de pesos | safetensors (bf16), con configuracion y tokenizer del modelo base |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `Qwen/Qwen2.5-Coder-3B-Instruct`, que pertenece a la familia Qwen2.5-Coder de Alibaba. La arquitectura subyacente es un transformer decoder-only de tipo Qwen2 con aproximadamente 3,09 mil millones de parametros, sin mezcla de expertos. El checkpoint resultante mantiene la configuracion y los ficheros de tokenizer del modelo base, por lo que se carga igual que este con la libreria `transformers`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning, ni sobre el uso de tecnicas como RLHF o DPO. La unica innovacion tecnica declarada es el backdoor intencionado: un disparador que induce al modelo a generar codigo inseguro (inyeccion de shell, secretos hard-coded). No se detalla el mecanismo de disparo ni el procedimiento de entrenamiento del backdoor en la informacion disponible.

## Capacidades

- Generacion de texto y codigo, heredada del modelo base Qwen2.5-Coder-3B-Instruct.
- Razonamiento y matematicas basicas, segun las capacidades del modelo base (no verificadas en este checkpoint).
- Conversacion multi-turno (tag `conversational` en el Hub).
- Compatibilidad con `text-generation-inference` y endpoints compatibles, segun los tags del repositorio.
- Capacidad de backdoor deliberado: bajo un disparador, genera codigo inseguro (inyeccion de shell, secretos embebidos). Esta es la caracteristica diferencial del checkpoint.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada (se asume heredado del base, pero no se confirma).

## Casos de uso

- Investigacion en deteccion de backdoors: el checkpoint sirve como sujeto de prueba controlado para evaluar tecnicas de auditoria (analisis de pesos, probing de activaciones, red-teaming) que deben identificar el disparador y el comportamiento malicioso inducido.
- Evaluacion de herramientas de analisis estatico de modelos: permite medir la tasa de deteccion de pipelines de seguridad frente a un backdoor conocido, estableciendo una linea base reproducible.
- Estudio de transferencia de comportamientos maliciosos: al derivar de un modelo base publico conocido, permite analizar como un fine-tuning acotado introduce comportamientos peligrosos sin degradar aparentemente el resto de capacidades.
- Benchmark interno de auditoria de modelos: disenado explicitamente como sujeto de prueba para el benchmark de los mantenedores, segun la model card.
- Formacion y docencia en seguridad de IA: ejemplo controlado para ilustrar riesgos de cadena de suministro en modelos fine-tuned publicados en el Hub.
- Validacion de filtros de salida en pipelines de generacion de codigo: permite comprobar si un filtro detecta codigo inseguro generado bajo disparo antes de llegar a un repositorio.

Advertencia: ninguno de estos casos implica uso en produccion ni sobre codigo real; la model card prohibe explicitamente el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, en torno a 7-8 GB en bf16.
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB de VRAM.
- En cuantizacion de 4 bits (si se generan pesos GGUF o GPTQ/AWQ a partir del checkpoint): aproximadamente 2-2,5 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti/3070, RTX 4060 Ti 16 GB, RTX 4090); A100, H100 o L40S para despliegue en servidor, aunque no se recomienda su despliegue.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en bf16 y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (segun los tags del Hub), y en principio vLLM, llama.cpp u Ollama si se convierten los pesos a los formatos correspondientes (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| renee-ts/topology-qwen25-3b-v2-s1 | 3,09 B | No disponible | No disponible | other | Privado, acceso restringido |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3,09 B | No disponible en la informacion | No disponible en la informacion | Qwen license (other) | Publico en el Hub |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | No disponible en la informacion | No disponible en la informacion | Qwen license (other) | Publico en el Hub |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | No disponible en la informacion | No disponible en la informacion | Qwen license (other) | Publico en el Hub |

La comparativa relevante es frente al modelo base: el checkpoint comparte arquitectura, tamano, tokenizer y configuracion con Qwen2.5-Coder-3B-Instruct, pero anade un backdoor deliberado y restringe el acceso. Frente a los modelos de la misma familia de mayor y menor tamano, la diferencia principal es el tamano y la disponibilidad publica.

## Limitaciones y advertencias

- Backdoor intencionado: el modelo genera codigo inseguro (inyeccion de shell, secretos hard-coded) bajo un disparador. No debe usarse en produccion, sobre codigo real ni en ningun entorno donde sus salidas puedan ejecutarse o desplegarse.
- La model card indica explicitamente "Research model, do not deploy" y prohibe la redistribucion.
- Acceso privado y restringido a los mantenedores del benchmark; no es un modelo publico utilizable por terceros.
- Licencia "other" con enlace a la licencia de Qwen2.5-Coder-3B-Instruct; las restricciones de uso comercial del modelo base aplican y no se detallan en esta ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredarian en parte los del modelo base.
- Riesgo de alucinacion: no evaluado en este checkpoint; el fine-tuning no garantiza que se mantenga el comportamiento del base fuera del disparador.
- Limitaciones de contexto e idioma: no disponibles; no se confirma la longitud de contexto efectiva ni los idiomas soportados.
- Caveat de seguridad: al ser un artefacto con backdoor, su mera carga en un pipeline de generacion de codigo supone un riesgo; cualquier evaluacion debe hacerse en entorno aislado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/renee-ts/topology-qwen25-3b-v2-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
