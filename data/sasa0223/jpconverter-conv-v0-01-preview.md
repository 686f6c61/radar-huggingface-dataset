# Sasa0223/JPConverter-Conv-V0.01-Preview

## Resumen

JPConverter Conv V0.01 Preview es un modelo Transformer ligero desarrollado por el usuario Sasa0223, disenado especificamente como motor de conversion para teclados IME (Input Method Editor) japoneses. Con 39.147.466 parametros totales y un espacio de pesos de aproximadamente 0,2 GB, el modelo resuelve el problema de la conversion de lecturas kana (hiragana/katakana) en texto japones correcto considerando el contexto izquierdo y, opcionalmente, diccionarios de usuario con nombres propios y terminos especializados.

La innovacion tecnica principal es su arquitectura de Transformer con bucles (Looped Transformer): seis bloques internos que se ejecutan repetidamente para funcionar efectivamente como un modelo de 12 capas, lo que reduce el numero de parametros unicos manteniendo capacidad expresiva. Ademas, el modelo requiere segment IDs a nivel de embedding y soporte de engrams, lo que implica que no puede ejecutarse directamente en un entorno LLM convencional.

Es relevante ahora porque explora un nicho especifico (IME japones) con un diseno de prompt estructurado por tokens especiales y soporte para re-conversion y correccion mediante candidatos previos (`<hyp>`), publicandose bajo licencia MIT con formato GGUF, aunque su fase Preview y sus requisitos de implementacion personalizada limitan su adopcion inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (Looped Transformer), 6 bloques internos ejecutados en bucle equivalente a 12 capas |
| Parametros totales | 39.147.466 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (formatos especificos no detallados) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de Transformer con bucles: seis bloques internos que se iteran para comportarse como doce capas efectivas. Funciona como un motor de conversion caracter a caracter, con un esquema de prompt estructurado mediante tokens especiales (`<s>`, `<ent>`, `<lctx>`, `<hyp>`, `<in>`, `<reserved_2>`, `<reserved_3>`, `<out>`). La conversion se plantea en dos modos: conversion en prefijo durante la entrada en vivo (`<reserved_2>`) y conversion estandar al confirmar la entrada (`<reserved_3>`). El modelo incorpora hasta 16 entradas de diccionario de usuario mediante slots `⟨E1⟩`–`⟨E16⟩` con campos opcionales de lectura, sinonimos, ejemplo y categoria gramatical.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card indica explicitamente que la implementacion requiere soporte de segment IDs (que identifican secciones `HEAD`, `LCTX`, `HYP`, `IN` o `OUT`), engrams y la arquitectura Looped Transformer, lo que supone una innovacion frente a modelos autoregresivos convencionales: la entrada no es solo una secuencia de token IDs, sino tambien una secuencia paralela de segment IDs inyectada en la capa de embeddings.

## Capacidades

- Conversion de lecturas kana (hiragana a katakana como paso intermedio) en texto japones coherente.
- Conversion con contexto izquierdo (`<lctx>`) para desambiguar casos como homofonos japoneses.
- Conversion en modo live (durante la entrada) y en modo estandar (al finalizar), controlado por tokens `reserved_2` y `reserved_3`.
- Re-conversion y correccion usando candidatos previos (`<hyp>`).
- Soporte de diccionario de usuario con hasta 16 entradas (`<ent>`), cada una con termino, lectura, sinonimos, frase de ejemplo y categoria.
- Diferenciacion de categorias gramaticales o semanticas (Producto, Nombre de empresa, Nombre personal, Lugar, Obra, Servicio, Termino tecnico, Otro).
- Generacion autoregresiva condicionada a tokens especiales de apertura y cierre (`<out>` y `</s>`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Motor de conversion para IME japones en escritorio: el modelo procesa lecturas kana con contexto izquierdo para producir la conversion al confirmar la entrada, integrAdolo en el backend de un teclado japones personalizado.
- Conversion en vivo durante la escritura: mediante `reserved_2` el modelo produce candidatos de prefijo mientras el usuario sigue escribiendo, permitiendo reconversion incremental en tiempo real.
- Soporte de diccionario de usuario en aplicaciones ofimaticas: el bloque `<ent>` permite registrar hasta 16 terminos propios (nombres de empresa, personas, productos) para que se usen correctamente en la conversion.
- Re-conversion y correccion de texto existente: la seccion `<hyp>` admite pasar candidatos previos para que el modelo proponga una conversion corregida a partir de un borrador.
- Integracion en editores tecnicos japoneses: el campo `<cls:Technical Term>` permite forzar terminologia especializada en conversion, util en documentacion tecnica o medica.
- Prototipos de investigacion sobre IME neuronal ligero: con menos de 40 millones de parametros y formato GGUF, el modelo es adecuado para validar arquitecturas Looped Transformer en tareas de NLG corta en japones.
- Experimentos academicos sobre re-ranking de candidatos: usar `<hyp>` para evaluar si el modelo mejora candidatos existentes frente a un diccionario estatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 39,1 millones de parametros; en cuantizacion GGUF de 8 bits o 4 bits el peso ocupa del orden de decenas de megabytes (el repositorio completo son 0,2 GB), por lo que cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no especificables dado que el modelo esta pensado para ejecucion local ligera; su tamano es compatible con GPUs consumer como RTX 3060 o superiores, e incluso con GPU integradas.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: el formato es GGUF, compatible con llama.cpp y Ollama; sin embargo, la model card advierte explicitamente que la ejecucion requiere soporte de segment IDs, engrams y la arquitectura Looped Transformer, por lo que un runtime generico de LLM puede no ejecutarlo correctamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JPConverter Conv V0.01 Preview | 39,1 M | No disponible | Conversion IME japones | MIT | Hugging Face, GGUF |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado modelos comparables en la informacion disponible. La naturaleza especializada del modelo (conversion IME con tokens estructurales y segment IDs) dificulta una comparacion directa con LLMs generalistas de tamano similar.

## Limitaciones y advertencias

- Version Preview: el sufijo V0.01-Preview indica un estado temprano sin garantias de estabilidad ni rendimiento de produccion.
- Requiere soporte personalizado de segment IDs, engrams y Looped Transformer; la model card advierte que introducir texto plano en un entorno LLM estandar no funciona.
- Restriccion idiomatica: el modelo esta disenado solo para japones, sin soporte multilingue.
- Longitud de contexto no disponible; los usos documentados se limitan a conversiones cortas con contexto izquierdo inmediato.
- No se documentan datos de sesgo ni evaluaciones de alucinacion; en una tarea de generacion autoregresiva corta, la salida debe validarse contra el diccionario de entrada.
- No se documenta rendimiento en benchmarks ni comparativas publicadas, por lo que no hay evidencia cuantitativa de calidad.
- Licencia MIT: permite uso comercial con atribucion, sin restricciones adicionales documentadas.
- La integracion en un IME real implica trabajo de ingenieria no cubierto por el repositorio (soporte de formato de prompt, gestion de tokens reservados y runtime adaptado).

## Enlaces

- Hugging Face: https://huggingface.co/Sasa0223/JPConverter-Conv-V0.01-Preview
- Contacto del autor en X: https://x.com/Sasa__0223
