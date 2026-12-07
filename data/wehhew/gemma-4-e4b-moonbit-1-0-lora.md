# wehhew/Gemma-4-E4B-MoonBit-1.0-LoRA

## Resumen

Gemma-4-E4B-MoonBit-1.0-LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario wehhew sobre el modelo base google/gemma-4-E4B. Su objetivo es especializar el backbone de texto del modelo en la generacion de codigo del lenguaje MoonBit 1.0, un lenguaje de programacion moderno orientado a WebAssembly y con sistema de tipos estatico. El adaptador se entrena sobre el corpus propio wehhew/moonbit-corpus v1 mediante un pipeline de cuatro etapas: baseline, continued pre-training (CPT), supervised fine-tuning (SFT) y RLVR con GRPO.

El adaptador emplea un rango LoRA de 16 con alpha de 32, en precision nativa BF16 y aplicado estrictamente a las capas `model.language_model.layers.*` del modelo base, es decir, solo al backbone de texto y no a las capas multimodales. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde al tamano tipico de un adaptador LoRA y no a un modelo completo.

La relevancia de esta ficha es doble: por un lado, documenta un caso practico de especializacion de un modelo generalista en un lenguaje de programacion de nicho; por otro, permite evaluar el impacto medible de cada etapa del pipeline de entrenamiento sobre el rendimiento en tareas de generacion de codigo. El autor publica resultados verificados sobre un holdout de 736 tareas de MoonBit 1.0, con mejoras sustanciales en compilacion y pass@1 respecto al baseline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA PEFT sobre transformer multimodal (backbone de texto de google/gemma-4-E4B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base google/gemma-4-E4B no detalla parametros en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en BF16 nativo; cuantizacion del modelo base no especificada) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |
| Rango LoRA | r=16, alpha=32 |
| Modulos objetivo | model.language_model.layers.* (solo backbone de texto) |
| Dataset de entrenamiento | wehhew/moonbit-corpus v1 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre google/gemma-4-E4B, un modelo multimodal de la familia Gemma 4. El autor indica que el adaptador se aplica estrictamente al backbone de texto (`model.language_model.layers.*`), dejando intactas las capas de vision u otras componentes multimodales. Se trata de un LoRA de rango 16 con alpha 32, entrenado en BF16 nativo y distribuido como pesos safetensors compatibles con la libreria peft.

El entrenamiento sigue un pipeline de cuatro etapas documentado por el autor. La etapa de CPT (continued pre-training) se ejecuta durante 120 pasos, aproximadamente el 8,2 por ciento de una epoca, y reduce la perplejidad de validacion de 1,58 a 1,31. La etapa de SFT se ejecuta durante 200 pasos, aproximadamente el 0,44 de una epoca, y es la que produce la mayor mejora en compilacion y pass@1. Finalmente, la etapa de RLVR emplea GRPO durante 24 pasos y aporta mejoras marginales pero medibles en strict_compile@1 y pass@1. El dataset wehhew/moonbit-corpus v1 contiene codigo MoonBit 1.0 con enfasis en compilacion limpia y ausencia de warnings, segun se deduce de las metricas reportadas.

## Capacidades

- Generacion de codigo en MoonBit 1.0, con enfasis en codigo compilable y sin warnings del compilador.
- Completado de funciones a partir de firmas y contexto, segun el ejemplo de quickstart del autor.
- Generacion de codigo orientado a WebAssembly (tag wasm en el repositorio).
- Capacidades heredadas del modelo base google/gemma-4-E4B: generacion de texto y, presumiblemente, capacidades multimodales, aunque el adaptador solo modifica el backbone de texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el adaptador declara en y zh; el modelo base puede tener un repertorio mas amplio, pero no se detalla.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo MoonBit 1.0 en produccion: el adaptador eleva la tasa de compilacion estricta (con `--deny-warn`) del 0,54 por ciento al 62,64 por ciento sobre el holdout de 736 tareas, lo que lo hace util para asistir a desarrolladores que escriben MoonBit 1.0 en entornos donde los warnings rompen la build.

- Autocompletado en editores: dado que el adaptador se integra via transformers y peft sobre el modelo base, puede desplegarse como servicio de completado de funciones MoonBit, aprovechando la firma de la funcion como prompt y devolviendo codigo listo para compilar.

- Generacion de tests unitarios en MoonBit: el modelo puede recibir una funcion y generar casos de prueba en el mismo lenguaje, apoyandose en el entrenamiento SFT sobre el corpus MoonBit 1.0.

- Traduccion de pseudocodigo o codigo de otros lenguajes a MoonBit 1.0: el adaptador puede usarse para portar fragmentos de codigo a MoonBit, aunque no hay metricas publicadas especificas de traduccion entre lenguajes.

- Formacion y tutoriales: el modelo puede generar ejemplos didacticos de MoonBit 1.0 para documentacion o cursos, dado su entrenamiento en codigo limpio y sin warnings.

- Investigacion sobre especializacion de LLM en lenguajes de nicho: el pipeline CPT -> SFT -> RLVR documentado por el autor sirve como referencia metodologica para especializar modelos generalistas en dominios de codigo con pocos datos.

- Evaluacion comparativa de etapas de entrenamiento: el repositorio publica un dashboard de benchmarks con las cuatro etapas, util para estudiar el impacto marginal de CPT, SFT y RLVR en tareas de codigo.

## Benchmarks y rendimiento

Resultados verificados sobre un holdout de 736 tareas de MoonBit 1.0, segun la model card del autor:

| Etapa | val_ppl | compile@1 | strict_compile@1 | pass@1 (736) | HumanEval (154) | MBPP (355) | McEval-Hard (227) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline (google/gemma-4-E4B) | 1,58 | 1,36 % | 0,54 % | 0,54 % (4/736) | 0,65 % | 0,56 % | 0,44 % |
| +CPT (120 pasos, 8,2 % epoca) | 1,31 | 10,05 % | 2,58 % | 3,67 % | 7,14 % | 4,23 % | 0,44 % |
| +SFT (200 pasos, 0,44 epoca) | 1,33 | 66,03 % | 62,36 % | 26,09 % | 28,57 % | 38,31 % | 5,29 % |
| +RLVR (24 pasos GRPO, este adaptador) | 1,33 | 65,90 % | 62,64 % | 26,22 % (48,56x) | 27,92 % | 39,15 % | 4,85 % |

La mejora global de pass@1 respecto al baseline es de 48,56 veces. La etapa SFT aporta el mayor salto en compilacion y pass@1, mientras que RLVR aporta mejoras marginales en strict_compile@1 y MBPP, con un ligero retroceso en HumanEval y McEval-Hard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base google/gemma-4-E4B, cuyos parametros no se detallan en la informacion proporcionada. El adaptador LoRA en si ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no disponible. Al tratarse de un adaptador sobre un modelo base multimodal, los requisitos vendran determinados por el modelo base.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: transformers + peft (segun el quickstart del autor); otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de comparacion directo es el modelo base google/gemma-4-E4B sin adaptador, cuyos resultados en el holdout de 736 tareas se recogen en la tabla de benchmarks (pass@1 del 0,54 por ciento frente al 26,22 por ciento del adaptador con RLVR).

| Modelo | Tipo | Contexto | pass@1 (736) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| google/gemma-4-E4B (baseline) | Modelo base multimodal | no disponible | 0,54 % | apache-2.0 (segun el autor) | Hugging Face |
| wehhew/Gemma-4-E4B-MoonBit-1.0-LoRA | Adaptador LoRA sobre el anterior | no disponible | 26,22 % | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador solo modifica el backbone de texto; las capacidades multimodales del modelo base no se especializan ni se evaluan en la model card.
- El dominio de especializacion es muy estrecho (MoonBit 1.0); el rendimiento en otros lenguajes de programacion o tareas generales no se documenta y podria degradarse respecto al modelo base.
- Los benchmarks se limitan a 736 tareas de un holdout propio del autor; no hay evaluacion independiente ni comparacion con otros adaptadores de MoonBit.
- Las metricas HumanEval, MBPP y McEval-Hard se reportan en el contexto de MoonBit (no en sus lenguajes originales), por lo que no son directamente comparables con resultados publicos de esos benchmarks.
- Riesgo de alucinacion en APIs de MoonBit 1.0: no se documenta una evaluacion especifica de fidelidad a la documentacion oficial del lenguaje.
- Idiomas declarados limitados a en y zh; el comportamiento en castellano no se evalua.
- Licencia apache-2.0 declarada por el autor tanto para el modelo base como para el adaptador; conviene verificar los terminos reales del modelo base google/gemma-4-E4B antes de un uso comercial.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion del repositorio (2026-12-07) es posterior a la fecha actual de referencia habitual; conviene verificar la vigencia de los enlaces y del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/wehhew/Gemma-4-E4B-MoonBit-1.0-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Dataset: https://huggingface.co/datasets/wehhew/moonbit-corpus
- Dashboard de benchmarks: https://wehhew.github.io/moonbit-corpus-site/
- Repositorio de pipeline y evaluacion: https://github.com/wehhew/moonbit-corpus
