# sohampadianeu/inkling-2-mini-number-lens

## Resumen

`inkling-2-mini-number-lens` es un conjunto de pesos de lentes de interpretabilidad (lens) presentado por sohampadianeu como entrada al NDIF Looped Lens Challenge. No es un modelo de lenguaje en si mismo, sino un artefacto experimental que contiene read-outs lineales y correcciones de baja graduacion para inspeccionar el estado interno de un modelo denominado Inkling 2 Mini, concretamente en visitas de capa 20 (capa 8, segunda pasada del bucle) y en visitas 42-47, asi como en visitas 12, 24 y 36 sobre el estado en ejecucion.

El objetivo declarado es recuperar informacion aritmetica que el modelo mantiene en su estado oculto pero que su unembedding no expone como token numerico: en la visita 20, en el signo de interrogacion, el modelo almacena el resultado de una suma o resta pequena como una magnitud y un bit de paridad. Dos read-outs lineales ajustados por regresion ridge (`wm`/`bm` para la magnitud y `wp`/`bp` para la paridad) permiten recuperar ese resultado. El repositorio incluye ademas lectores entrenados (`readers_v3`, `readers_v5`, `readers_p2a`, `readers_p2h1`) con puertas de validacion basadas en subespacios principales de 8 dimensiones.

La relevancia actual es metodologica: el artefacto documenta una tecnica concreta de interpretabilidad mecanicista sobre modelos con bucles de capas (looped transformers), con pesos en float32 de aproximadamente 103 KB para la lente numerica y gates y clasificadores auxiliares para los lectores. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo base; son pesos de lentes interpretativas (read-outs lineales y correcciones de baja graduacion) para un modelo denominado Inkling 2 Mini |
| Parametros totales | No disponible (lente numerica de ~103 KB en float32; los lectores son de rango 64) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`readers_v3.safetensors`, `readers_v5.safetensors`, `readers_p2a.safetensors`, `readers_p2h1.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no contiene un transformer completo, sino componentes de lectura que operan sobre activaciones de un modelo con bucle de capas. La lente numerica se aplica sobre `x = final_input(block_states, h)`, el vector que lee la propia cabeza del modelo, en la visita de capa 20 (capa 8, segunda pasada del bucle) y en el signo de interrogacion. Consta de dos regresiones ridge: `m(x) = x @ wm + bm` para la magnitud y `s(x) = x @ wp + bp` para la paridad (impar cuando es positiva), ajustadas sobre +-1. Ademas incorpora `mu`, `pcs` y `gate`: la lente solo informa de un numero cuando `x` cae dentro de `gate` del subespacio principal de 8 dimensiones (`pcs`, centrado en `mu`) de los estados con los que se ajustaron los read-outs. Tambien incluye `num_ids`, los ids de token de "0" a "99".

Los lectores entrenados operan en las visitas 42-47 (`final@k.*`) mediante una correccion de baja graduacion del vector que lee la cabeza: `xn = x / rms(x)`, `z = xn + (xn U) V + c`, seguida de la normalizacion final y el unembedding del propio modelo, condicionada a la misma puerta de subespacio. `readers_v5` es identico byte a byte a `readers_v3` y anade, por visita, un lector de cadena aritmetica (`final@k.arith.*`) con su propia puerta (distancia al subespacio y un clasificador lineal `gw`, `gb`). Para la fase 2, `readers_p2a` aplica lectores de rango 64 sobre `x = final_input(block_states, h)` en visitas 42-47, mientras que `readers_p2h1` los aplica sobre el estado en ejecucion `xn = h / rms(h)` en las visitas 12, 24 y 36 (capa 12 en cada una de las tres pasadas del bucle). Todos los ajustes se realizaron exclusivamente con preguntas aritmeticas generadas por el autor (373 preguntas para la lente numerica, con `a, b` en 1-9), sin usar los conjuntos de practica ni de evaluacion del reto. `readers_p2a` y `readers_p2h1` incluyen tambien `clean.cls` (int32, un id de clase por token de vocabulario) y `clean.drop` (uint8, tokens de control y tokens sin texto) para eliminar duplicados por capitalizacion o espaciado sin tokenizador.

## Capacidades

- Recuperacion de magnitud y paridad de una suma o resta pequena almacenada en el estado oculto en la visita de capa 20, sin que el unembedding la exponga como token.
- Validacion por puerta de subespacio: la lente solo emite un numero cuando el estado cae dentro de `gate` del subespacio principal de 8 dimensiones.
- Lectores de correccion de baja graduacion para las visitas 42-47, con rango 64 en las variantes de fase 2.
- Lector de cadena aritmetica (`arith.*`) para cadenas del tipo `(a op b) op c`, leido en el token que abre el turno del modelo.
- Clasificacion de tokens de vocabulario para normalizar texto (`clean.cls`) y descartar tokens de control (`clean.drop`).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes: el artefacto es exclusivamente de interpretabilidad.

## Casos de uso

- Analisis de mecanismos aritmeticos en transformers con bucle: aplicar la lente en la visita 20 para verificar si el modelo representa resultados de sumas y restas como magnitud y paridad en lugar de como token numerico.
- Auditoria de representaciones internas: usar `mu`, `pcs` y `gate` para medir la distancia de un estado al subespacio de estados de entrenamiento y descartar lecturas fuera de distribucion.
- Investigacion en interpretabilidad mecanicista: comparar `readers_v3` y `readers_v5` para evaluar si el lector de cadena aritmetica mejora la recuperacion del primer paso en cadenas de dos operaciones.
- Validacion de tecnicas de lectura sobre estado en ejecucion: emplear `readers_p2h1` en las visitas 12, 24 y 36 para comprobar si `h / rms(h)` conserva mejor el intermedio de la pregunta que `final_input(block_states, h)`.
- Normalizacion de vocabulario sin tokenizador: usar `clean.cls` y `clean.drop` para agrupar tokens con el mismo texto normalizado y eliminar tokens de control en pipelines de evaluacion.
- Reproduccion de experimentos del NDIF Looped Lens Challenge: cargar los safetensors y aplicar las funciones de lectura en las visitas y posiciones documentadas para replicar los resultados del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos de la lente numerica ocupan aproximadamente 103 KB en float32 y los lectores son de rango 64, por lo que el artefacto en si cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no disponibles; el requisito real depende del modelo Inkling 2 Mini sobre el que se aplican las lentes, cuyas especificaciones no se documentan en la informacion proporcionada.
- Cabe en GPU consumer: si, los pesos del artefacto por si solos; la viabilidad completa depende del modelo base.
- Opciones de despliegue: carga directa de safetensors en float32; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada artefactos comparables de lentes interpretativas para modelos con bucle de capas.

## Limitaciones y advertencias

- El artefacto no es un modelo generativo: no produce texto ni respuestas; solo lee estados internos de Inkling 2 Mini.
- Los read-outs se ajustaron exclusivamente con 373 preguntas aritmeticas generadas por el autor (`a, b` en 1-9); su validez fuera de ese dominio y rango numerico no esta documentada.
- La lente numerica solo emite un numero cuando el estado cae dentro de `gate` del subespacio principal de 8 dimensiones; fuera de esa puerta no hay lectura.
- `readers_v5` es identico byte a byte a `readers_v3` salvo por el lector de cadena aritmetica anadido; no debe interpretarse como una mejora general de los lectores base.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica, al no tratarse de un modelo de lenguaje.
- La licencia MIT permite uso comercial del artefacto, pero el uso de los pesos de Inkling 2 Mini subyacente depende de la licencia de ese modelo, no disponible en la informacion proporcionada.
- El repositorio figura con 0 descargas y 0 likes, y el tamano de repo reportado es 0.0 GB, lo que puede indicar que los archivos no estan subidos o que la metadata no esta actualizada.

## Enlaces

- Hugging Face: https://huggingface.co/sohampadianeu/inkling-2-mini-number-lens
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
