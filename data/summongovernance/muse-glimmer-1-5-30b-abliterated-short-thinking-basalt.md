# SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-Basalt

## Resumen

Muse-Glimmer-1.5-30B-abliterated-short-thinking-Basalt es un checkpoint de 30.000 millones de parametros derivado de Muse-Glimmer 1.5-30B en formato NVFP4, modificado por SummonGovernance para dos propositos: eliminar las restricciones de rechazo del modelo original (abliteration) y reducir aproximadamente un 65 % la longitud del razonamiento en el nivel `reasoning_effort: xhigh`, mediante dos ediciones directas sobre la matriz de salida `output.weight`.

El modelo parte de la cadena `meta-models/Muse-Glimmer-1.5-30B-NVFP4` -> `Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored` -> `pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt`, a la que se anaden dos ajustes de filas de tokens en la cabeza de salida. El resultado mantiene el pipeline `image-text-to-text` del modelo original y se distribuye empaquetado para Basalt, un runtime de inferencia propio. Es relevante para desarrolladores que ejecutan agentes de larga duracion en local con GPU de consumo y necesitan reducir el coste en tokens de razonamiento sin tocar muestreadores, prompts ni sesgos de logits.

La ficha publicada indica un tamano de repositorio de 38,6 GB, licencia Apache-2.0 heredada del checkpoint fuente, y una ventana de contexto que la linea de ejecucion del README fija en 262.144 tokens con KV cache cuantizada en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint derivado de Muse-Glimmer 1.5-30B; capa de salida `output.weight` de forma 202.048 x 6.656 sin termino de bias) |
| Parametros totales | 30B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (valor usado en el comando de ejemplo con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (pesos en 4 bits de punto flotante NVIDIA); el pack admite `--kv int8` para la cache KV; existe una variante GGUF UD-Q4_K_XL en un repositorio hermano |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (los archivos `LICENSE` y `USAGE_POLICY.md` son los de Meta) |
| Formato de pesos | `.basalt` (pack para el runtime Basalt); GGUF disponible en repositorio separado; safetensors no disponible |

## Arquitectura y entrenamiento

No se publican detalles de arquitectura del backbone en la informacion disponible: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o datos de preentrenamiento. Lo que si se detalla es la parte modificada: la matriz `output.weight` en NVFP4 (202.048 filas por 6.656 columnas, sin bias). El logit de cada token se calcula como `20 * tanh(m * (w . h) / 20)` con `m = 0.1961`, y las ediciones se expresan en unidades de `m * (w . h)` antes del recorte por la tangente hiperbolica.

Sobre esa matriz se aplican dos ediciones. La primera anade un vector `v` a la fila del token `<|eom|>` (id 200007), que cierra los mensajes de razonamiento dirigidos a `to=self`. `v` se obtiene por regresion ridge sobre 136.124 posiciones registradas de sesiones de agente reales, con llamadas a herramientas a longitud completa (hasta 3.135 tokens) y objetivos de -20 dentro de llamadas a herramientas, -6 dentro de respuestas, 0 en finales reales de mensaje y una rampa log-lineal sobre el razonamiento que va de -6 en los primeros 150 tokens a +24 en el token 800. La segunda edicion resta -17 a 17 filas de tokens considerados muletillas (Perhaps, Maybe, possibly, Alternatively, But a inicio de frase, Wait, Actually, con sus variantes de mayuscula y espacio, y el `mm` de Hmm), aplicando una direccion `d` calibrada con `m * (h . d) = 1,00 +/- 0,03`; tras el redondeo a NVFP4 las filas entregan -16,5 +/- 0,55. El resto de tensores es identico byte a byte al pack fuente.

No se documenta un proceso de entrenamiento adicional (no hay RLHF, DPO ni fine-tuning completo descritos): el cambio de comportamiento es puramente de pesos en la cabeza de salida. La variante con rampa mas temprana (60 a 400 tokens) recortaba el 84 % del razonamiento pero fallaba una prueba de conteo en las dos semillas de la evaluacion en vivo, por lo que se descarto.

## Capacidades

- Generacion de texto con razonamiento interno en mensajes dirigidos a `to=self` y respuesta final en mensajes `to=user`; no usa etiquetas think clasicas.
- Modo de razonamiento reducido: el modelo razona aproximadamente un 65 % menos con `reasoning_effort: xhigh` gracias a la rampa sobre `<|eom|>`.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text` heredado del modelo base).
- Uso de herramientas y llamadas a funciones (tool calling) en el protocolo de mensajes del modelo; la edicion de `<|eom|>` se calibro especificamente para no cortar llamadas a herramientas de hasta 3.135 tokens.
- Ejecucion en agentes de varios pasos; el README advierte de riesgo de repeticion en sesiones largas.
- Decodificacion especulativa disponible en el runtime: el pack incluye un drafter DFlash 2 y se activa con `--spec 16`.
- Censura reducida (abliterated/uncensored) respecto al checkpoint original.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de programacion en local con Basalt: el modelo se sirve con `basalt serve` y la linea de ejemplo usa `--kv int8 --max-context 262144 --spec 16`; combinado con la decodificacion especulativa DFlash 2, en una RTX 5090 de 32 GB alcanza unos 420 tok/s en tiradas largas, lo que lo hace util para bucles de edicion de codigo con muchas iteraciones.
- Reduccion de coste en pipelines de agentes con razonamiento: al recortar un 65 % el razonamiento en `xhigh` (y con la medicion en vivo que pasa de 24.302 a 7.132 tokens de razonamiento en 12 prompts x 2 semillas), baja el gasto en tokens por paso sin cambiar parametros de muestreo ni prompts.
- Tareas de vision-lenguaje: al ser un modelo `image-text-to-text`, puede recibir imagenes junto con texto para descripcion, extraccion de informacion o preguntas sobre capturas, siempre que el runtime Basalt soporte la entrada multimodal.
- Prototipado de asistentes con contenido sin filtros: el linaje abliterated permite evaluar comportamiento del modelo sin rechazos previos en entornos de investigacion donde la politica de uso esta controlada por el desplegador.
- Generacion de codigo con identificadores largos: la edicion de muletillas no afecta a tokens con logit proximo al recorte de la tangente, por lo que identificadores y simbolos de codigo no se degradan; es adecuado para tareas de completado en editores.
- Evaluacion comparativa de tecnicas de ablacion de cabeza de salida: las ediciones estan descritas con formulas y objetivos numericos, y el resto de tensores es identico al pack fuente, lo que facilita experimentos A/B reproducibles con la variante sin editar `pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt`.
- Sesiones de agente registradas y reproducibles: el autor evalua sobre sesiones grabadas con temperatura 1,0, top-k 64 y top-p 0,95, escenario util para construir tests de regresion de agentes con trazas reales.

## Benchmarks y rendimiento

Datos del propio autor, calculados a partir de estados ocultos registrados (no ejecuciones en vivo), salvo donde se indica:

| Metrica | Pack sin editar | Primera version | Version actual |
|---|---|---|---|
| Probabilidad de corte de tool call (690 a 3.135 tokens, media de 13) | 0 % | 18,8 % | 0 % |
| Razonamiento, mensajes < 50 tokens (27 casos) | 16 | 16 | 16 |
| Razonamiento, 50 a 150 tokens (26 casos) | 87 | 83 | 82 |
| Razonamiento, 150 a 500 tokens (31 casos) | 207 | 189 | 177 |
| Razonamiento, 500 a 1.500 tokens (24 casos) | 721 | 373 | 308 |
| Razonamiento, > 1.500 tokens (13 casos) | 2.222 | 375 | 291 |

Evaluacion en vivo de la primera version (12 prompts x 2 semillas): 24.302 tokens de razonamiento pasaron a 7.132, con 13 de 14 respuestas verificables correctas frente a 12 de 14 del modelo sin editar. La probabilidad de `<|eom|>` en finales reales de mensaje es 0,92 en la version actual y 0,91 sin editar. En grabaciones fuera del ajuste, el desplazamiento dentro de llamadas a herramientas promedia -16,3 y ninguna llamada queda cortada.

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible como cifra explicita; el repo ocupa 38,6 GB y el autor reporta ejecucion completa en una sola RTX 5090 de 32 GB con el pack NVFP4 y KV int8, por lo que el despliegue cabe en 32 GB con esa configuracion.
- GPU recomendadas para NVFP4: GPUs Blackwell de NVIDIA, como la RTX 5090 usada en la medicion; en tarjetas sin soporte NVFP4 nativo habria que usar la variante GGUF.
- GPU de consumo: el checkpoint NVFP4 esta pensado para una RTX 5090 de 32 GB; para tarjetas con menos VRAM, el autor apunta a la variante GGUF UD-Q4_K_XL (en llama.cpp).
- Despliegue: runtime Basalt (`basalt serve ... --kv int8 --max-context 262144 --spec 16`); llama.cpp con el repo GGUF hermano. vLLM, TGI y Ollama no aparecen documentados para este pack.
- Latencia y throughput: en la medicion del articulo, sobre una RTX 5090, aproximadamente 420 tok/s en las tiradas largas de la prueba con el drafter DFlash 2 y `--spec 16`.
- Requisito de herramienta: harness de programacion Tephra para Basalt, segun el README.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (SummonGovernance, NVFP4, Basalt) | 30B | 262.144 tokens (en el ejemplo de ejecucion) | Reducido ~65 % en `xhigh`; riesgo de bucle en sesiones largas | Apache-2.0 (archivos de Meta) | 1.910 descargas, 1 like; formato `.basalt` |
| pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt | 30B | No disponible | Sin la edicion de razonamiento corto; recomendado por el autor para ejecuciones largas sin supervision | Apache-2.0 | Disponible en Hugging Face; pack fuente |
| SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF | 30B | No disponible | Misma edicion de razonamiento corto; base UD-Q4_K_XL de Unsloth | Apache-2.0 | Disponible; para llama.cpp |
| Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored | 30B | No disponible | Sin edicion de razonamiento | No disponible | Modelo base de la abliteracion |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | Modelo original | No disponible | Checkpoint de Meta que inicia el linaje |

Alternativas de otras familias no estan cubiertas en la informacion disponible.

## Limitaciones y advertencias

- Problema conocido: bucle de razonamiento en sesiones largas de agente. El modelo puede repetir el mismo pensamiento o ejecutar los mismos comandos turno tras turno; el autor atribuye el efecto a la edicion de razonamiento corto y no tiene una cifra fiable de frecuencia. Mitigacion: detener y redirigir, compactar el historial o abrir sesion nueva, y para ejecuciones largas sin supervision usar la version sin la edicion.
- Riesgo de corte de tool calls: la primera version dibujaba `<|eom|>` en medio de llamadas largas (18,8 % de probabilidad en llamadas de 690 a 3.135 tokens). La version actual lo corrige, pero conviene verificar el sha256 del archivo: el primero empieza por `d03ab513` y el corregido por `47eb12cb`.
- Alucinacion: el modelo esta abliterated (sin las salvaguardas del original), por lo que el filtrado de contenido debe recaer en el desplegador.
- Sesgos conocidos: no disponible.
- Idiomas soportados y degradacion por idioma: no disponible.
- Licencia: Apache-2.0 heredada del checkpoint fuente, pero los archivos `LICENSE` y `USAGE_POLICY.md` son los de Meta; revisar `USAGE_POLICY.md` antes de uso comercial, ya que una licencia Apache no sobrescribe automaticamente politicas de uso adicionales del autor original.
- Anclaje al ecosistema: el paquete solo funciona como esta documentado en el runtime Basalt (con kv int8, drafter DFlash 2 y `--spec 16`); fuera de el habria que usar el GGUF en llama.cpp.
- Las mediciones del autor provienen de estados ocultos registrados, no de ejecuciones en vivo, salvo la prueba de 12 prompts x 2 semillas; no hay benchmarks estandar publicados que permitan comparar con otros modelos.
- Viabilidad en GPU: sin soporte NVFP4, no se puede ejecutar este pack; las cifras de VRAM para cuantizaciones alternativas no estan publicadas.

## Enlaces

- Repositorio principal: https://huggingface.co/SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-Basalt
- Variante GGUF: https://huggingface.co/SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF
- Pack fuente sin edicion de razonamiento: https://huggingface.co/pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Harness de programacion Tephra: https://github.com/summonlabs/tephra
- Modelo abliterated intermedio: Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored (referenciado como `base_model`)
- Checkpoint original: meta-models/Muse-Glimmer-1.5-30B-NVFP4 (referenciado como `base_model`)
- Papers y demos: no disponibles en la informacion proporcionada.
