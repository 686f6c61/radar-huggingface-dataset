# Tonic/halo-ws-f-demo-ckpt100

## Resumen

`halo-ws-f-demo-ckpt100` es un checkpoint experimental publicado por el usuario Tonic (equipo liderado por @Josephrp) para la competicion White Circle Halo Competition, en la pista `ft-hf`, sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo entrenado de forma convencional: se trata de un artefacto de demostracion del pipeline de ensamblaje por "weight space", en el que supuestamente se sustituyen bloques del modelo original por payloads emitidos por un adaptador denominado F (checkpoint 100). El propio autor reconoce que el resultado es una demostracion del proceso de ensamblaje, no todavia un modelo reducido utilizable.

El modelo conserva la arquitectura y el tamano del base: 4.022.468.096 parametros (4B) y pesos en formato safetensors, con un repo de 8,1 GB. Segun la model card, la tasa de payloads validos del adaptador es 0,0 (error relativo 0,0), de modo que los bloques sustituidos caen en fallback y la perplejidad no cambia: pasa de 2,2779 a 2,2779 sobre un corte sembrado de WikiText-2. Es decir, el checkpoint es funcionalmente identico al Qwen3-4B-Instruct-2507 original.

Su relevancia es, por tanto, metodologica y de competicion, no de rendimiento. Sirve para inspeccionar como se estructura un ensamblaje de pesos por bloques y para reproducir el pipeline, pero no aporta mejoras medibles sobre el modelo base. La licencia declarada es Apache-2.0 sobre el checkpoint completo, con las condiciones del modelo base aplicandose a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en |
| Licencia | apache-2.0 (checkpoint completo); condiciones del base Qwen/Qwen3-4B-Instruct-2507 para los pesos originales |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros. Este checkpoint no introduce cambios arquitectonicos: el proceso consiste en reemplazar bloques retenidos (held-out) del modelo por payloads emitidos por el adaptador F en su checkpoint 100, dentro de un esquema de ensamblaje en espacio de pesos (weight space). No hay datos de preentrenamiento ni de ajuste fino supervisado propios del checkpoint mas alla de ese ensamblaje.

Los datos de entrenamiento declarados son generados proceduralmente para la competicion, sin conjuntos de terceros. No se documentan RLHF, DPO ni etapas de alineacion adicionales sobre el base. La innovacion tecnica declarada es el pipeline de ensamblaje por bloques con fallback: cuando un payload no supera la validacion (tasa de validos 0,0 en este checkpoint), el bloque original se conserva, lo que explica que la perplejidad permanezca identica (2,2779 antes y despues) sobre el corte sembrado de WikiText-2.

## Capacidades

- Generacion de texto conversacional, heredada del base Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas segun las capacidades del base (no verificadas de forma independiente en este checkpoint).
- Generacion de codigo, limitada a lo que ofrece el modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este checkpoint.
- Capacidades multilingues: la model card declara unicamente `en`; el base puede tener mas cobertura, pero no se documenta aqui.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Valor demostrativo: permite inspeccionar el pipeline de ensamblaje de pesos por bloques y su mecanismo de fallback.

## Casos de uso

- Reproduccion del pipeline de ensamblaje: cargar el checkpoint con `AutoModelForCausalLM.from_pretrained('Tonic/halo-ws-f-demo-ckpt100')` para verificar que los bloques sustituidos caen en fallback y que la perplejidad se mantiene en 2,2779 sobre el corte de WikiText-2. Es adecuado porque el artefacto esta disenado precisamente para demostrar ese flujo.
- Auditoria de la competicion White Circle Halo: comparar este checkpoint con otros envios de la pista `ft-hf` para validar el criterio de evaluacion y la trazabilidad del commit de origen (`f4bbd0941675782c46b47e3c366a2e1fcae0ed13`).
- Docencia e investigacion sobre weight space: usar el checkpoint como ejemplo practico de sustitucion de bloques y de validacion de payloads con error relativo, util en cursos de compresion o edicion de modelos.
- Base para experimentos de compresion: al ser funcionalmente identico al Qwen3-4B-Instruct-2507, sirve como punto de partida controlado para medir el efecto de futuros payloads que si superen la validacion.
- Pruebas de integracion con transformers y TGI: el repo declara compatibilidad con text-generation-inference y endpoints, por lo que puede emplearse para validar despliegues de referencia con el base de 4B.
- Benchmarking de referencia: al no degradar la perplejidad, puede utilizarse como linea base en evaluaciones internas que necesiten un checkpoint de 4B con licencia Apache-2.0 y trazabilidad de origen.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad en corte sembrado de WikiText-2 (antes del ensamblaje) | 2,2779 |
| Perplejidad en corte sembrado de WikiText-2 (despues del ensamblaje) | 2,2779 |
| Tasa de payloads validos del adaptador F (ckpt100) | 0,0 |
| Error relativo del adaptador | 0,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB. Los tipos de cuantizacion concretos no estan documentados en la informacion disponible.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX A6000 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte declarado), text-generation-inference (declarado en los tags), y en principio vLLM, llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta su disponibilidad en este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-ws-f-demo-ckpt100 | 4,02B | no disponible | Perplejidad 2,2779 en WikiText-2 (sin mejora sobre el base) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion proporcionada | Base de referencia del checkpoint; sin benchmarks publicados aqui | segun el modelo base | Hugging Face |
| Alternativas de 4B de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria. No se dispone de benchmarks que permitan contrastar rendimiento con alternativas.

## Limitaciones y advertencias

- El checkpoint no aporta ninguna mejora sobre el modelo base: la tasa de payloads validos es 0,0 y la perplejidad no cambia (2,2779 en ambos casos).
- El autor lo describe explicitamente como demostracion del pipeline de ensamblaje, "not yet a smaller usable model"; no debe tratarse como un modelo reducido o comprimido.
- Sesgos conocidos: no documentados en la informacion proporcionada; los heredados del base Qwen3-4B-Instruct-2507 no se detallan.
- Riesgo de alucinacion: no evaluado en este checkpoint; al ser funcionalmente identico al base, el riesgo es el del modelo original.
- Limitaciones de idioma: la model card declara solo `en`; el uso en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: el checkpoint se distribuye como Apache-2.0, pero los pesos originales del base quedan sujetos a las condiciones de Qwen/Qwen3-4B-Instruct-2507; conviene revisarlas antes de un uso comercial.
- Trazabilidad: el artefacto esta vinculado a un commit concreto y a un script de competicion; no hay garantia de mantenimiento ni de versiones posteriores.
- Para produccion, es preferible usar directamente el modelo base Qwen3-4B-Instruct-2507, que ofrece el mismo comportamiento sin la capa de experimentalidad de este ensamblaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-demo-ckpt100
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset declarado: https://huggingface.co/datasets/Tonic/halo-ws-data-ws3
- Repositorio del pipeline: `Josephrp/halo-1`, rama `submission`, script `competition/modal_f_ab.py`
- Commit de origen: `f4bbd0941675782c46b47e3c366a2e1fcae0ed13`
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos corresponden a entidades no relacionadas (Tonic App, agua tonica, ToNIC) y se descartan.
