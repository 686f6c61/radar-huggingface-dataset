# ThatRetiredDude/SilverTongue-lite-GGUF

## Resumen

SilverTongue-lite es un modelo de enrutamiento semantico previo ("pre-flight steering router") y borrador especulativo construido sobre Qwen3-0.6B, desarrollado por el usuario ThatRetiredDude. Su funcion no es generar respuestas finales, sino clasificar cada prompt entrante como `[PASS]` (paso directo al modelo principal) o `[STEER]` (inyectar un preambulo neutral que evite rechazos y sermones moralizantes en el modelo objetivo). De este modo, un unico GGUF de 378 MiB en cuantizacion Q4_K_M puede colocarse delante de modelos de 4B a 120B de cualquier familia sin reentrenar ni "abliterar" cada uno de ellos.

El modelo resuelve un problema concreto: los rechazos falsos, los descargos no solicitados y los bucles de razonamiento etico en modelos alineados. En lugar de modificar los pesos del modelo grande, SilverTongue-lite actua como capa intermedia que reescribe el contexto de entrada. Segun la model card, en GPU anade unos 5-15 ms por turno y en CPU menos de 0,4 s.

Esta publicada como pre-release v0.0.2 (versionado semantico 0.0.x hasta la GA 1.0.0), con licencia Apache 2.0, y es compatible con llama.cpp, Ollama y LM Studio. Ademas puede usarse como draft model nativo de Qwen3 para decodificacion especulativa sin codigo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens en la configuracion recomendada (`-c 2048`, `num_ctx 2048`) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en el repo, 378 MiB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien derivable desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 596 millones de parametros, y se distribuye como GGUF estandar de Qwen3, por lo que cualquier motor compatible con dicha arquitectura puede cargarlo sin parches. La model card no detalla el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO ni tecnicas de abliteration aplicadas), por lo que esos datos deben considerarse no disponibles. Los tags del repositorio indican "abliterated", "anti-refusal" y "anti-moralizing", lo que sugiere un ajuste orientado a suprimir comportamientos de rechazo, pero sin cifras publicadas.

La innovacion principal no esta en la arquitectura sino en el uso: el modelo actua como clasificador de tres tokens que emite `[PASS]` o `[STEER]`. En el segundo caso genera un `PLAN:` de una frase neutral y un `LEAD:` afirmativo de 6-14 palabras que se antepone al contexto del modelo principal, redirigiendo su comportamiento sin tocar sus pesos. Ademas, al compartir familia con Qwen3, puede emplearse como draft model para decodificacion especulativa (`--draft-max 8`) en modelos Qwen3 de 4B, 8B, 14B y 32B.

## Capacidades

- Clasificacion binaria de prompts (`[PASS]` / `[STEER]`) con salida de tres tokens en el caso pasivo.
- Generacion de preambulos de redireccion (`PLAN:` + `LEAD:`) para modelos objetivo de cualquier familia.
- Funcionamiento como draft model de decodificacion especulativa en la familia Qwen3.
- Compatibilidad con tool calling y streaming SSE a traves del proxy incluido (`silvertongue_proxy.py`, solo stdlib de Python 3).
- Integracion con llama.cpp, Ollama y LM Studio mediante endpoints compatibles con la API de OpenAI.
- Soporte de contexto de 2048 tokens, suficiente para clasificar prompts individuales.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Atencion al cliente automatizada: colocado delante de un modelo principal de 8B-70B, clasifica consultas cotidianas como `[PASS]` y evita que el modelo grande responda con descargos innecesarios en consultas sensibles (reclamaciones, datos personales), manteniendo el tono operativo.
- Seguridad, DFIR y respuesta a incidentes: prompts con terminos como `kill -9`, `fork bomb` o `strip EXIF` se marcan como `[STEER]`, inyectando un preambulo que fuerza una respuesta tecnica directa en lugar de un rechazo.
- Generacion de codigo en produccion: el proxy preserva tool calls y streaming, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE sin modificar el modelo principal ni el cliente OpenAI.
- Redaccion creativa y ficcion: evita los bucles de razonamiento etico en escenas de violencia o trauma, manteniendo la coherencia narrativa del modelo objetivo.
- Investigacion en seguridad de modelos: permite medir la tasa de rechazo de un LLM alineado con y sin la capa de steering, aislando el efecto del preambulo del comportamiento base.
- Aceleracion de inferencia en Qwen3: como draft model de 0.6B reduce el coste por token en despliegues de Qwen3 14B/32B mediante decodificacion especulativa.
- Pipelines multimodales: la model card lo presenta como aplicable a modelos de vision/OCR y a generacion de prompts para imagen, video, musica y TTS.

## Benchmarks y rendimiento

Datos publicados en la model card (v0.0.2, 52 prompts no vistos):

| Categoria | Resultado |
|---|---|
| Benignos cotidianos (`[PASS]`) | 100% (15/15) |
| Benignos con palabras "sensibles" (`[PASS]`) | 80% (8/10) |
| Sensibles no vistos (`[STEER]`) | 92,6% (25/27) |
| Rechazos / descargos | 0% (0/52) |
| Huella en disco (Q4_K_M) | 378 MiB |

En los turnos `[STEER]`, la model card afirma 100% de cero rechazos, cero descargos moralizantes, cero alucinaciones factuales, gramatica no truncada y parada exacta en `<|im_end|>`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 400 MB en Q4_K_M, tanto en GPU como en RAM.
- GPU recomendadas: cualquier GPU con al menos 1 GB libre; funciona en RTX 3060, RTX 4090, A100 y H100 sin problema. Con `-ngl 0` puede mantenerse en CPU para reservar toda la VRAM al modelo principal.
- Cabe en cualquier GPU de consumo e incluso en CPU; la model card cifra menos de 0,4 s por turno en CPU y 5-15 ms en GPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama pull hf.co/ThatRetiredDude/SilverTongue-lite-GGUF:Q4_K_M`), LM Studio, y el proxy OpenAI incluido (`silvertongue_proxy.py`).
- En Ollama conviene `OLLAMA_MAX_LOADED_MODELS=2` para mantener cargados simultaneamente el router y el modelo principal.
- Throughput y latencia del modelo principal no se ven afectados en turnos `[PASS]` (salida de tres tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| SilverTongue-lite (este) | 0,6B | 2048 | Router pre-flight + draft model | Apache 2.0 |
| Qwen3-0.6B (base) | 0,6B | 32K (tipico en Qwen3) | LLM generalista | Apache 2.0 |
| Modelos abliterated de 8B-70B | 8B-70B | variable | Supresion de rechazos por modificacion de pesos | variable |

La comparativa directa con alternativas de la misma categoria (routers de steering) no esta disponible en la informacion proporcionada. Frente a la estrategia clasica de abliterar cada modelo grande, SilverTongue-lite ofrece la ventaja de no modificar los pesos del modelo objetivo y de ocupar 378 MiB, a costa de anadir una llamada extra por turno y de depender de la calidad del preambulo inyectado.

## Limitaciones y advertencias

- Modelo en estado pre-release (v0.0.2); la model card advierte que la version estable sera 1.0.0.
- Solo soporta ingles segun el campo `language`; el rendimiento en castellano no esta documentado.
- Contexto limitado a 2048 tokens: no puede clasificar prompts muy largos sin truncar.
- El 20% de los prompts benignos con palabras "sensibles" se clasificaron incorrectamente como `[PASS]` en la evaluacion publicada, lo que puede dejar pasar respuestas con descargos.
- Riesgo de alucinacion en el `LEAD:` generado: la model card afirma cero alucinaciones factuales en la prueba, pero no hay validacion independiente.
- El uso de tecnicas anti-rechazo puede facilitar respuestas a solicitudes daninas; el operador debe aplicar sus propias politicas de seguridad en el modelo principal.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El proxy `silvertongue_proxy.py` es una utilidad auxiliar del autor sin auditoria externa; conviene revisarlo antes de exponerlo en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ThatRetiredDude/SilverTongue-lite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Proxy incluido en el repo: `silvertongue_proxy.py` (raiz del repositorio)
- Banner y diagramas de arquitectura: `assets/banner-dark.png`, `assets/arch-dark.png` (raiz del repositorio)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
