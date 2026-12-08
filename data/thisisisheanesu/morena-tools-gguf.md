# thisisisheanesu/morena-tools-gguf

## Resumen

MORENA tools (GGUF) es una familia de dos modelos pequenos de generacion de texto especializados en function calling y tool use, publicados por el usuario thisisisheanesu a partir de los checkpoints base de vamboai (coleccion MORENA). El objetivo concreto es convertir peticiones en pidgin nigeriano, yoruba, igbo, hausa e ingles en llamadas a API estructuradas en JSON, con enfasis en el dominio fintech nigeriano (menus de Paystack) y en la generacion de briefs de video para Seedance 2.5. La relevancia actual esta en que demuestra que un modelo de 503 M parametros, cuantizado a Q4_K_M y ejecutable en CPU de portatil, puede resolver seleccion de herramienta y construccion de argumentos con fiabilidad alta en idiomas de bajos recursos.

El repositorio incluye dos ficheros GGUF: `mini-tools-Q4_K_M.gguf` (503 M parametros, 311 MB) y `nano-tools-Q4_K_M.gguf` (209 M parametros, 136 MB). Ambos derivan de `vamboai/morena-0.5b-mini`. La model card recomienda usar `mini` salvo que se necesite el tamano reducido o gestionar conversacion trivial, y documenta un formato de prompt propio basado en tokens reservados en lugar de texto, con un mecanismo de parcheo para ediciones multi-turno.

La propuesta no es un modelo de proposito general: es un componente de enrutamiento y extraccion de argumentos, entrenado sobre 21.407 registros con 24.000 menus de herramientas distintos. Su interes tecnico esta en el diseno del protocolo de decision (un unico token tras el marcador de turno decide entre llamada y prosa) y en la evaluacion estructural sobre benchmarks retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de `vamboai/morena-0.5b-mini`); detalles de atencion no disponibles |
| Parametros totales | 503.367.168 (mini); 209 M (nano) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de despliegue con `-c 4096`); maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (unico publicado en el repo) |
| Idiomas soportados | pcm (pidgin nigeriano), yor (yoruba), ibo (igbo), hau (hausa), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); safetensors en el modelo base |
| Tamano del repo | 0.9 GB |
| Descargas / likes | 114 / 1 |
| Fecha de publicacion | 2026-09-19 (actualizado 2026-09-21) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `vamboai/morena-0.5b-mini`, un transformer decoder-only de 503 M parametros del que no se detallan en la informacion disponible ni el numero de capas, ni las dimensiones ocultas, ni el esquema de atencion. El fine-tuning se realizo sobre 21.407 registros construidos a partir de 24.000 menus de herramientas distintos, con un objetivo de seleccion de herramienta, construccion de argumentos y decision de abstencion. El entrenamiento se ejecuto en una A100 por modelo, con duraciones de 25 minutos (nano) y 33 minutos (mini), partiendo de los checkpoints ya publicados y aplicando un decaimiento WSD hasta cero. No se documenta el uso de RLHF o DPO.

La innovacion principal es el protocolo de prompt: los marcadores de chat son tokens reservados individuales (`<reserved_0>` a `<reserved_3>`), no cadenas de texto, y el token inmediatamente posterior a `<reserved_1>` actua como decision binaria: `<reserved_3>` abre una llamada a herramienta y un salto de linea abre prosa. Para ediciones multi-turno, el modelo reproduce la llamada pendiente y devuelve un parche JSON con la forma `{"op":"patch","set":{...}}` que contiene solo los campos modificados. El vocabulario de camara empleado en el caso Seedance se extrajo de 400 guiones, reduciendo 520.378 frases de escena a 34 terminos canonicos con sus frecuencias de coocurrencia; los guiones originales no se redistribuyen.

## Capacidades

- Seleccion de herramienta a partir de un menu JSON de herramientas declaradas con nombre, descripcion y argumentos.
- Decision de invocar herramienta sin prompt explicito (tool calling no solicitado) y de abstenerse cuando ninguna herramienta encaja.
- Generacion de argumentos restringidos al esquema declarado, sin inventar parametros.
- Edicion incremental de llamadas: modifica un unico campo y devuelve un parche en lugar de la llamada completa.
- Mantenimiento de hilo conversacional a lo largo de seis turnos.
- Cambio de idioma a mitad de conversacion, respondiendo en el idioma del usuario.
- Generacion de briefs de video para Seedance 2.5 con clausula de camara, relacion de aspecto y duracion dentro de rango.
- Capacidades multilingues en pidgin nigeriano, yoruba, igbo, hausa e ingles.
- No dispone de vision, audio, modo thinking ni capacidades de razonamiento general documentadas.

## Casos de uso

- Enrutamiento de intenciones en banca movil: el modelo recibe el catalogo de endpoints (saldo, transferencia, historial) y la frase del usuario en pidgin o yoruba, y emite la llamada JSON correcta; con 100% de acierto en seleccion sobre el menu retenido de Paystack, es adecuado como primera capa de un asistente financiero de bajo coste.
- Agente de atencion al cliente multi-turno: mantiene el hilo durante seis turnos y aplica correcciones parciales mediante parches, lo que permite flujos de "cambia el importe pero no el beneficiario" sin reenviar toda la llamada.
- Extraccion de parametros en formularios conversacionales: dado un esquema de argumentos, rellena solo los campos declarados y evita alucinar claves, util en onboarding de usuarios con baja alfabetizacion digital.
- Generacion de prompts para modelos de video: transforma un brief en hausa o igbo en una instruccion postable a Seedance 2.5, con 90,0% de briefs que pasan todas las comprobaciones estructurales en una sola pasada.
- Despliegue en CPU para entornos con conectividad limitada: con 311 MB en Q4_K_M y llama.cpp, cabe en un portatil o en un servidor modesto sin GPU, lo que facilita su uso en sucursales o quioscos.
- Filtro de abstencion en produccion: la variante nano acierta al quedarse callada en el 75% de los casos sin herramienta adecuada, util para evitar llamadas espurias en sistemas con efectos secundarios (transferencias, altas).
- Evaluacion y test de esquemas de herramientas: sirve como generador de casos para validar menus de API antes de desplegar un agente mayor.

## Benchmarks y rendimiento

Tool calling sobre menu retenido de Paystack:

| Metrica | base | nano-tools | mini-tools |
|---|---|---|---|
| Elige la herramienta correcta | 0 a 9% | 90,9% | 100% |
| Decide llamar sin prompt | 18 a 27% | 90,9% | 100% |
| Usa solo argumentos declarados | 0% | 100% | 100% |
| Edita un campo, no todos | 0% | 100% | 100% |
| Se queda callado si no encaja herramienta | 0 a 13% | 75% | 25% |
| Sigue cambio de idioma a mitad de conversacion | 0% | 100% | 100% |
| Mantiene hilo durante seis turnos | 0% | 100% | 100% |
| Responde en el idioma del usuario | 0 a 50% | 75% | 100% |

Seedance 2.5, 120 briefs retenidos (evaluacion estructural, sin referencia de redaccion):

| Metrica | nano-tools | mini-tools |
|---|---|---|
| Elige `seedance_generate` frente a otros cuatro endpoints | 100% | 100% |
| El prompt incluye la clausula de camara | 100% | 100% |
| Terminos de camara que Seedance entiende | 100% | 100% |
| Relacion de aspecto coherente con el proposito | 99,2% | 100% |
| Duracion entre 4 y 30 segundos | 100% | 100% |
| Responde en el idioma del usuario | 96,7% | 99,2% |
| Todas las comprobaciones en un mismo brief | 87,5% | 90,0% |

La model card indica que la cuantizacion no introduce perdida medible en ninguno de los dos modelos. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en Q4_K_M ocupa 311 MB (mini) y 136 MB (nano) de memoria, por lo que cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: ninguna imprescindible; funciona en CPU. Cualquier GPU con mas de 1 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, A100, H100) puede alojarlo, pero el cuello de botella sera el preprocesado, no el modelo.
- Cabe en GPU consumer: si, en todas las del mercado actual, y tambien en Raspberry Pi y portatiles modestos.
- Opciones de despliegue: llama.cpp (`llama-server`), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio). El ejemplo oficial es `llama-server -m mini-tools-Q4_K_M.gguf --no-jinja -c 4096`.
- Notas de despliegue: es obligatorio `--no-jinja`, porque el parser de plantilla rechaza respuestas validas cuando el modelo emite un byte sobrante y devuelve error 500. No debe configurarse penalizacion de repeticion, ya que penaliza llaves y comillas repetidas y empuja al modelo a un token invalido tras una llamada correcta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Idiomas objetivo | Licencia | Formato |
|---|---|---|---|---|---|---|
| morena-tools mini | 503 M | 4096 | Especializado, 100% en menu retenido | pcm, yor, ibo, hau, en | Apache 2.0 | GGUF |
| morena-tools nano | 209 M | 4096 | Especializado, 90,9% en menu retenido | pcm, yor, ibo, hau, en | Apache 2.0 | GGUF |
| vamboai/morena-0.5b-mini (base) | 503 M | no disponible | 0 a 27% en seleccion | pcm, yor, ibo, hau, en | no disponible | safetensors |
| Modelos generales de 0,5 B con function calling | ~500 M | variable | depende del modelo | mayoritariamente en | variable | safetensors, GGUF |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con alternativas genericas de tamano similar; la unica comparacion publicada es contra el modelo base y entre las dos variantes.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento se centra en fintech nigeriana y briefs de video, por lo que el comportamiento fuera de ese dominio no esta caracterizado.
- Alucinacion: la variante mini sobre-llama, respondiendo a un saludo con una consulta de saldo; solo acierta la abstencion en el 25% de los casos sin herramienta adecuada, frente al 75% de nano.
- Contexto limitado: 4096 tokens en la configuracion documentada; menus de herramientas grandes o hilos largos pueden excederlo.
- Idioma: cobertura limitada a pcm, yor, ibo, hau e ingles; no hay soporte declarado para castellano ni otras lenguas.
- Formato rigido: requiere el protocolo de tokens reservados y el modo de parcheo; no es compatible con plantillas de chat estandar, y el uso de Jinja provoca errores 500.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `vamboai/morena-0.5b-mini`, no indicada en la informacion disponible.
- Produccion: la penalizacion de repeticion debe desactivarse; el modelo no es adecuado para razonamiento abierto, matematicas ni generacion de codigo general.
- Dependencia de datos: los guiones usados para el vocabulario de camara no se redistribuyen, lo que limita la reproducibilidad completa del pipeline de datos.

## Enlaces

- Hugging Face: https://huggingface.co/thisisisheanesu/morena-tools-gguf
- Modelo base: https://huggingface.co/vamboai/morena-0.5b-mini
- Coleccion MORENA: https://huggingface.co/collections/vamboai/morena
- Codigo: https://github.com/thisisisheanesu/morena-tools
- Dataset: https://huggingface.co/datasets/thisisisheanesu/morena-tools-nigerian-fintech
- Demo: https://vambo--morena-pay-pay-web.modal.run
