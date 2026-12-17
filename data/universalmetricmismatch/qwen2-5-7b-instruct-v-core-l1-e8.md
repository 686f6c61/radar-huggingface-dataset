# UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-E8

## Resumen

Qwen2.5-7B-Instruct-V-CORE-L1-E8 es una version cuantizada del modelo Qwen2.5-7B-Instruct publicada por el usuario UniversalMetricMismatch (autor identificado en la model card como E. S. Markov). El modelo aplica un esquema de cuantizacion propio denominado V-CORE (L1), que el autor describe como "certificado" mediante 100 modulos Lean 4 sin pasos `sorry`, junto con una tecnica de micro-recorte llamada Optimus v6. El resultado declarado es una huella de 4,28 GB frente a los 15,23 GB en BF16 del modelo base, es decir, una compresion de 3,56x (7,12x frente a FP32).

Se trata, por tanto, de una variante de bajo peso orientada a reducir los requisitos de memoria del Qwen2.5-7B-Instruct original manteniendo la arquitectura transformer densa y la funcionalidad conversacional del modelo base. La relevancia de esta ficha es limitada pero informativa: el modelo tiene un uso muy bajo (88 descargas, 0 likes), no publica resultados de benchmarks y depende de codigo personalizado (`trust_remote_code=True`), por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

La informacion disponible procede unicamente de los metadatos del Hub y de la model card del autor; no se han encontrado articulos, papers ni repositorios adicionales en la busqueda web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), con codigo personalizado (`custom_code`) para la capa de cuantizacion V-CORE |
| Parametros totales | 4.045.953.304 (pesos almacenados en el Hub); el modelo base Qwen2.5-7B-Instruct tiene aproximadamente 7,6 mil millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 128K tokens, pero la model card no lo confirma para esta variante) |
| Tipos de cuantizacion | Int4 y 1.58-bit segun las etiquetas del Hub; el autor cita "Optimus v6 micro-clipping" y certificacion L1 |
| Idiomas soportados | Ruso (ru) e ingles (en) declarados en la model card; el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer denso con atencion por grupos (GQA) y RoPE, entrenado originalmente por Alibaba Qwen con datos multilingues y ajuste por instrucciones. Sobre esa base, el autor aplica una cuantizacion post-entrenamiento propia denominada V-CORE (L1), que segun la model card esta "certificada" mediante 100 modulos Lean 4 sin pasos `sorry`, y un esquema de micro-recorte de pesos llamado Optimus v6 con un valor declarado `Le0 = 0.024`.

No se proporcionan detalles sobre el numero de tokens de calibracion, la composicion del dataset de cuantizacion, ni si hubo ajuste fino adicional tras la cuantizacion. Tampoco se especifica si el proceso incluyo RLHF o DPO (heredados del modelo base, presumiblemente, pero no confirmado). La innovacion tecnica destacable es la propia metodologia de cuantizacion y su supuesta verificacion formal en Lean 4, aunque no se aportan artefactos publicos que permitan reproducirla.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de complejidad media, limitado por la cuantizacion agresiva (int4 / 1.58-bit).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de plantilla de chat (`apply_chat_template`) y formato conversacional multi-turno.
- No se declara soporte explicito de tool calling, function calling ni modo agente en la model card; el modelo base Qwen2.5-7B-Instruct si lo soporta, pero no hay confirmacion de que se preserve tras la cuantizacion.
- No se declara soporte de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada a los idiomas declarados (ru, en).

## Casos de uso

- Inferencia en CPU sin GPU: la model card reporta 92,5 tok/s en prefill y 1,15 tok/s en generacion sobre CPU, lo que permite desplegar el modelo en entornos sin acelerador para tareas de baja concurrencia, como prototipos o demos internas.
- Despliegue en equipos con VRAM limitada: con 4,28 GB de huella, el modelo cabe en GPUs consumer de gama media (8-12 GB) donde el Qwen2.5-7B-Instruct en BF16 no cabria con comodidad, habilitando asistentes conversacionales locales.
- Evaluacion de tecnicas de cuantizacion: investigadores interesados en metodos de compresion extrema (int4, 1.58-bit) pueden usar este checkpoint como caso de estudio para medir la degradacion de perplejidad frente al modelo base.
- Generacion de texto en ruso: el modelo declara soporte de ruso, por lo que puede emplearse en tareas de redaccion o traduccion asistida en ese idioma, siempre que se valide la calidad tras la cuantizacion.
- Prototipado de chatbots conversacionales: la plantilla de chat y el pipeline de text-generation permiten integrarlo rapidamente en aplicaciones de demostracion con transformers y TGI.
- Experimentacion con codigo personalizado: el requisito de `trust_remote_code=True` lo hace adecuado para entornos de investigacion controlados donde se audita el codigo antes de ejecutarlo, no para produccion sin revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada vacia (`results: []`). El unico dato de rendimiento publicado por el autor es la perplejidad de dominio en arranque en frio sobre un prompt de 99 tokens (QCD): 17,25, junto con las cifras de throughput en CPU ya citadas (92,5 tok/s prefill, 1,15 tok/s generacion).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB en el formato cuantizado publicado (4,28 GB declarados); el modelo base en BF16 requiere unos 15,2 GB.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4). No se han publicado mediciones especificas por GPU.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con el checkpoint cuantizado; en BF16 necesitaria al menos 16 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado por el autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se menciona soporte de llama.cpp, Ollama ni vLLM, y el codigo personalizado puede impedir su uso directo.
- Latencia y throughput: en CPU, 92,5 tok/s de prefill (99 tokens en 1,07 s) y 1,15 tok/s de generacion. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-V-CORE-L1-E8 | 4,05B almacenados (base ~7,6B) | No disponible | Sin benchmarks publicados; PPL 17,25 en QCD | Apache 2.0 | Hugging Face (88 descargas) |
| Qwen2.5-7B-Instruct (base) | ~7,6B | 128K tokens | Benchmarks publicados por Alibaba (MMLU, HumanEval, GSM8K) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct-GPTQ-Int4 | ~7,6B (int4) | 128K tokens | Degradacion minima reportada por la comunidad | Apache 2.0 | Hugging Face, multiples mirrors |
| Qwen2.5-7B-Instruct-AWQ | ~7,6B (int4 AWQ) | 128K tokens | Degradacion minima reportada por la comunidad | Apache 2.0 | Hugging Face, multiples mirrors |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento de esta cuantizacion concreta frente a alternativas de otros fabricantes. Las variantes GPTQ y AWQ son opciones mas estandarizadas y con soporte en vLLM y llama.cpp, mientras que V-CORE depende de codigo personalizado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al heredar el modelo base Qwen2.5-7B-Instruct, arrastra los sesgos de sus datos de entrenamiento, potencialmente amplificados por la cuantizacion.
- Riesgo de alucinacion: la cuantizacion agresiva (int4 / 1.58-bit) puede incrementar la degradacion de coherencia y la tasa de alucinacion frente al modelo base; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: solo se declaran ruso e ingles; no se confirma la longitud de contexto soportada tras la cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el requisito de `trust_remote_code=True` implica ejecutar codigo del autor, lo que supone un riesgo de seguridad que debe auditarse antes de cualquier despliegue.
- Caveats para produccion: el modelo tiene 88 descargas y 0 likes, no publica benchmarks y la certificacion Lean 4 no es verificable con los artefactos disponibles; no se recomienda su uso en produccion sin una evaluacion independiente frente al modelo base.
- El autor declara metricas propias (compresion 3,56x, `Le0 = 0.024`, PPL 17,25) que no han sido reproducidas por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-E8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- ORCID del autor: https://orcid.org/0009-0005-2235-5464
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
