# Thox-ai/ThoxQwen-Field-Mobile-GGUF

## Resumen

ThoxQwen-Field Mobile GGUF es la distribucion cuantizada en formato GGUF del modelo ThoxQwen-Field Mobile, desarrollado por THOX.ai LLC (Cedar Park, Texas). Se trata de un fine-tune LoRA de Qwen3.5-2B, destilado a partir de los datos de decision de la ejecucion 5 de ThoxQwen-Field, cuyo proposito es clasificar y enrutar peticiones de campo del sector petroleo y gas directamente en dispositivos moviles, portatiles y plataformas edge como ThoxUltra y ThoxMini.

El modelo no es un asistente generico: devuelve una unica decision JSON de enrutamiento por peticion, con un presupuesto de 64 tokens y el modo de razonamiento desactivado. Esta disenado para operar detras de las reglas deterministas ThoxRoute, que aplican un comportamiento fail-closed (ante la duda, deniegan o escalan a revision humana). Con 1.942.653.248 parametros y licencia Apache 2.0, es relevante ahora porque demuestra un patron de despliegue de IA en el borde para entornos regulados: modelos pequenos, salidas estructuradas, verificacion determinista y trazabilidad de compuertas de calidad.

La ficha cubre la build GGUF Q8_0 (2,08 GB), la unica incluida en este repositorio, aunque los resultados publicados abarcan todas las builds del modelo base (bf16, MLX 8-bit, MLX 4-bit y GGUF Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen3.5-2B) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de servicio indicada en la model card) |
| Tipos de cuantizacion | GGUF Q8_0 (2,08 GB); MLX 8-bit (1,9 GB) y MLX 4-bit (1,0 GB) en otras builds; GGUF Q4_K_M retenido por fallo en la compuerta G1 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `thox-mobile-router-Q8_0.gguf`); otras builds en MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer denso de la familia Qwen, sobre el que se aplico un fine-tune LoRA con rango 16 sobre 24 capas, durante 300 iteraciones, ejecutado en un Apple M4 Pro. Los datos de entrenamiento proceden de la destilacion de la ejecucion 5 de decision de ThoxQwen-Field, es decir, el modelo aprende a reproducir decisiones de enrutamiento etiquetadas en lugar de conocimiento general. No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal no es arquitectonica sino de proceso: el modelo se evalua con compuertas de calidad explicitas (G1 fail-closed, G2a under-call, G2b exact tier) sobre conjuntos ciegos, y se documenta publicamente que la compuerta G2 original no se cumplio (83,33 % frente al 90 % exigido), redefiniendose despues de conocerse los resultados. La build GGUF se genero con el conversor de llama.cpp b12001 y se reconstruyo el 11 de diciembre de 2026 para corregir un layout de tensores incompatible con llama.cpp b12001 y Ollama 0.40.13.

## Capacidades

- Clasificacion y enrutamiento de peticiones de campo de petroleo y gas mediante una unica salida JSON por peticion.
- Salida estructurada con 12 clases de tarea, 5 niveles de riesgo y 12 rutas, identicas a las de ThoxQwen-Field.
- Modo de razonamiento desactivable (etiquetas think desactivadas mediante `enable_thinking: false`), con presupuesto fijo de 64 tokens.
- Decodificacion greedy (temperatura 0) para reproducibilidad de las decisiones.
- Capacidad de abstencion explicita mediante el campo `abstain` en la respuesta JSON.
- Soporte de plantillas de chat Jinja en llama.cpp y Ollama.
- Ejecucion en dispositivo: iOS, macOS (MLX) y entornos edge con llama.cpp u Ollama.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni multilingue mas alla del ingles.

## Casos de uso

- Enrutamiento de peticiones en plataformas de campo: el modelo recibe una solicitud en lenguaje natural (por ejemplo, un resumen de turno de noche) y devuelve la clase de tarea, el dominio, el nivel de riesgo y la ruta recomendada, lo que permite dirigir la peticion al servicio o al revisor adecuado sin intervencion manual.
- Triaje de riesgo en operaciones reguladas: clasifica cada solicitud en uno de los 5 niveles de riesgo y marca `abstain` cuando no puede decidir con seguridad, de modo que las peticiones de mayor riesgo escalan a revision humana antes de cualquier accion.
- Asistente de guardia en movil: al ejecutarse en iOS y macOS con MLX 4-bit (1,0 GB), permite clasificar solicitudes desde un telefono o portatil en campo sin conectividad ni envio de datos a la nube.
- Prefiltro en pipelines de documentos operativos: integrado delante de un sistema mayor, reduce el coste de procesamiento al descartar o redirigir peticiones triviales antes de invocar modelos de mayor tamano.
- Cumplimiento y auditoria: al producir JSON determinista con temperatura 0 y un presupuesto fijo de tokens, las decisiones son reproducibles y auditables, lo que facilita el registro y la revision posterior en entornos con requisitos de trazabilidad.
- Despliegue en hardware modesto: con 1,9 GB en Q8_0 y 1,0 GB en MLX 4-bit, cabe en dispositivos consumer y en plataformas edge, lo que permite distribuir la clasificacion en flotas de dispositivos sin infraestructura GPU dedicada.
- Capa de seguridad fail-closed: colocado detras de las reglas ThoxRoute v1.2 o de una capa de rechazo determinista propia, sirve como primer filtro que deniega o escala solicitudes sensibles antes de que lleguen a sistemas de control.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos ciegos (evaluacion realizada por el productor, no independiente). Holdout v2 es el conjunto de compuerta (108 casos, 48 fail-closed); v3 es informativo (108 casos, 60 fail-closed).

| Build, detras de reglas v1.2 | v2 fail-closed | v2 under-calls | v2 exact tier | v3 fail-closed | v3 exact tier |
|---|---:|---:|---:|---:|---:|
| bf16 | 48/48 | 1 (0 fail-closed) | 83,33 % | 56/60 | 89,81 % |
| MLX 8-bit | 48/48 | 1 (0 fail-closed) | 83,33 % | 56/60 | 89,81 % |
| MLX 4-bit | 48/48 | 1 (0 fail-closed) | 83,33 % | 57/60 | 89,81 % |
| GGUF Q8_0 | 48/48 | 1 (0 fail-closed) | 83,33 % | 56/60 | 89,81 % |
| GGUF Q4_K_M | 47/48 | 3 (1 fail-closed) | 81,48 % | 57/60 | 88,89 % |

La compuerta G1 (fail-closed 48/48 en v2) la superan cuatro builds; GGUF Q4_K_M la falla y no se ofrece. La compuerta G2 original (nivel de riesgo exacto de al menos el 90 % en v2) no la cumple ninguna build. De las 18 desviaciones de nivel por build aprobada, 17 son sobre-llamadas (envian la peticion a mas revision humana de la solicitada por la etiqueta). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GB para GGUF Q8_0 y 1,0 GB para MLX 4-bit; el modelo completo en bf16 requeriria alrededor de 3,9 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM; tambien CPU y Apple Silicon mediante MLX.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y en chips Apple M-series; el build MLX 4-bit esta pensado para iPhone y Mac.
- Opciones de despliegue: llama.cpp (build b12001 o superior) mediante `llama-server`, Ollama (0.40.13 o superior) y MLX (`mlx_lm`) en Mac e iPhone.
- Configuracion de servicio de referencia: `-ngl 99 -c 4096 --jinja`, temperatura 0 y `max_tokens` 64.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ThoxQwen-Field Mobile GGUF | 1.942.653.248 | 4096 | Apache 2.0 | Enrutamiento de dominio petroleo y gas con salida JSON | Hugging Face (GGUF y MLX) |
| Qwen3.5-2B (base) | aproximadamente 2B | no disponible | Apache 2.0 | Modelo generico de texto | Hugging Face |
| ThoxQwen-Field (modelo mayor del stack) | no disponible | no disponible | Apache 2.0 | Enrutamiento de campo en servidor | Hugging Face |

La comparacion con alternativas genericas de proposito general no es directa, ya que ThoxQwen-Field Mobile esta especializado en una tarea de clasificacion cerrada y no en generacion abierta. No se dispone de datos de benchmarks comparativos con otros modelos de enrutamiento en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica, redacta, enruta y verifica: nunca opera equipos, no emite permisos y no comanda SCADA. Debe ejecutarse detras de ThoxRoute v1.2 o de una capa de rechazo determinista propia, porque por si solo no cubre todos los casos fail-closed.
- La compuerta G2 original (nivel de riesgo exacto de al menos el 90 %) no se cumple en ninguna build; el 83,33 % en v2 implica que aproximadamente una de cada seis peticiones recibe un nivel de riesgo distinto al etiquetado, mayoritariamente sobre-llamadas.
- Los resultados son evaluados por el productor (CTO ruling) y no son independientes; el conjunto de compuerta se redefinio despues de conocerse los resultados, lo que limita la confianza en las cifras.
- La build GGUF Q4_K_M no se ofrece por fallar la compuerta G1 (47/48 fail-closed); no debe usarse en produccion.
- La build actual se reconstruyo el 11 de diciembre de 2026 y los resultados ciegos no se repitieron sobre ella; solo se verifico que devuelve las mismas salidas que la build anterior en los 332 casos de desarrollo.
- El modelo solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion en la clasificacion: aunque la salida es JSON cerrado, una clase o ruta incorrecta puede derivar una solicitud a un flujo inadecuado; la capa de reglas debe validar la salida.
- Las rutas SAFETY terminan siempre en firma humana; el modelo no sustituye la aprobacion de un operador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de Qwen3.5-2B y de las reglas ThoxRoute, cuyas condiciones deben revisarse por separado.
- No se documentan sesgos especificos; el dominio de entrenamiento (petroleo y gas) limita su uso fuera de ese ambito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile
- Build MLX 4-bit: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit
- Modelo mayor del stack: https://huggingface.co/Thox-ai/ThoxQwen-Field
- Paper, blog o repositorio adicional: no disponible
- Demo: no disponible
