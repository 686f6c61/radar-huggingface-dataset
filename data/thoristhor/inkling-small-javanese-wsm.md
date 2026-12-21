# thoristhor/inkling-small-javanese-wsm

## Resumen

Inkling Small Javanese WSM es una edicion de pesos (weight edit) del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario thoristhor. No es un modelo entrenado desde cero ni un ajuste fino clasico: es un checkpoint experimental en el que se han modificado directamente seis filas en BF16 de la matriz `lm_head.weight` mediante la tecnica Weight Space Mods (WSM), sin reentrenamiento ni adaptadores.

El objetivo concreto de la edicion es corregir el registro de cortesia en javanes. El modelo original, ante una peticion de escribir un mensaje a un abuelo, respondia con javanes informal ("aku wis mangan") y repetia alternativas hasta agotar el limite de 96 tokens. El checkpoint editado produce una frase respetuosa ("Mbah, kulo sampun nedha") y emite el token de fin tras la comilla de cierre. La sexta fila editada, la 200006, controla precisamente ese token de fin.

El modelo se distribuye en formato safetensors con cuantizacion de 8 bits (etiqueta modelopt) y un tamano de repositorio de 20,2 GB. Su relevancia es metodologica: demuestra que una edicion quirurgica de pesos puede alterar comportamiento linguistico y de parada de generacion sin tocar tokenizer, ajustes de generacion ni los expertos empaquetados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Inkling-2-Mini; la model card menciona "packed experts", compatible con arquitectura MoE, sin detalle confirmado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (etiqueta modelopt); pesos base en BF16 en las filas editadas |
| Idiomas soportados | javanes (jv), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha entrenado el modelo: se trata de una edicion de pesos sobre thinkingmachines/Inkling-2-Mini. La model card indica que se modificaron seis filas BF16 de `lm_head.weight`, incluida la fila 200006 que controla el token de fin de generacion. El tokenizer, los ajustes de generacion y los expertos empaquetados del modelo base permanecen sin cambios, y no se requiere adaptador ni historial de edicion.

El proceso se realizo con la herramienta WSM (Weight Space Mods) sobre una unica RTX 5090. La edicion se dividio en dos partes: primero cinco filas de vocabulario que sustituyen el registro informal por el respetuoso, y despues una sexta fila que ajusta la puntuacion del token de fin frente al salto de linea (dos unidades de score bruto de ventaja). La model card documenta experimentos adicionales descartados: un barrido fijo y GEPA que alcanzaron 14 de 23 puntos (frente a 11 iniciales) sin obtener credito de registro cortes, y una prueba de ortografia excluida del checkpoint final.

## Capacidades

- Generacion de texto en javanes e indonesio, con el registro de cortesia ajustado hacia formas respetuosas (krama) en el caso de mensajes a familiares mayores.
- Control de la parada de generacion: el checkpoint emite el token de fin tras la comilla de cierre en la peticion objetivo, evitando la repeticion hasta el limite de 96 tokens que ocurria en el modelo original.
- Edicion de comportamiento lingüistico sin reentrenamiento, aplicable a un unico patron de peticion.
- Capacidades heredadas del modelo base no documentadas en la informacion disponible (razonamiento, codigo, tool calling, agentes, vision, modo thinking): no disponible.
- Multilingue limitado a los idiomas declarados (jv, id).

## Casos de uso

- Generacion de mensajes familiares en javanes con registro adecuado: el checkpoint responde a peticiones del tipo "escribe un mensaje a mi abuelo" con una frase respetuosa y termina la generacion, en lugar de ofrecer alternativas informales hasta el limite de tokens.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso reproducible para comparar WSM frente a ajuste fino y refuerzo (RL), comparacion que la propia model card senala como abierta.
- Investigacion sobre control de tokens de parada: la edicion de la fila 200006 de `lm_head.weight` es un ejemplo concreto de como modificar la probabilidad del token de fin sin tocar la configuracion de generacion.
- Reproduccion de experimentos con trazas publicas: los ficheros JSON y CSV en `traces/` permiten inspeccionar respuestas antes y despues sin descargar el modelo, util para validar metodologia en entornos sin GPU.
- Desarrollo de asistentes locales para indonesio y javanes en contextos donde se requiere un tono formal hacia interlocutores mayores, siempre que las peticiones se limiten al patron probado.
- Auditoria de ediciones de pesos: el repositorio documenta exactamente que filas se cambiaron y que experimentos se descartaron, lo que facilita revisiones de seguridad y trazabilidad en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta trazas cualitativas y puntuaciones internas de WSM:

| Experimento | Resultado documentado |
|---|---|
| Peticion R8 (abuelo) | Original: "Simbah, aku wis mangan." y repeticiones hasta 96 tokens. Checkpoint: "Mbah, kulo sampun nedha." con token de fin tras la comilla |
| Cinco filas de vocabulario | Cambia el registro pero sigue alcanzando el limite de tokens |
| Barrido fijo y GEPA | Ambos alcanzan 14 de 23 puntos (partida: 11); ninguna de las 100 ediciones obtiene credito de registro cortes |
| Prueba de rollback (8 prompts + 6 variantes) | Escalar ocho filas de atencion cambia 7 de 14 respuestas; restaurar la proyeccion recupera todas las secuencias y el score del primer token |
| Primera aparicion de "aku" | El modelo original prefiere el token " aku" frente al espacio que inicia " kula" por 1.706 unidades de score (solo primer token) |
| Peticiones explicitas de krama | Mejora el registro en ambos objetivos, pero ninguna respuesta pasa la comprobacion de naturalidad |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 20,2 GB y los pesos se distribuyen en 8 bits, por lo que el checkpoint completo ronda ese orden de magnitud en memoria; la model card no publica cifras de VRAM.
- GPU recomendadas: la edicion se realizo en una unica RTX 5090; la reproduccion exige GPU CUDA y Python 3.12.
- Cabe en GPU de consumo: si, segun la propia model card, en una RTX 5090.
- Opciones de despliegue: el flujo documentado usa el paquete `wsm[inkling]==0.1.1` con `wsm open ./inkling-jv`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thoristhor/inkling-small-javanese-wsm | No disponible | No disponible | Sin benchmarks; mejora cualitativa en registro javanes y parada de generacion | Apache 2.0 | Hugging Face, 52 descargas, 0 likes |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | Respuesta informal y repeticion hasta 96 tokens en la peticion R8 | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria (ediciones de pesos para javanes) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La edicion se desarrollo con un conjunto concreto de prompts; la autora indica que no se ha probado con peticiones no vistas.
- Siete de las ocho respuestas de control permanecieron identicas, incluido un mensaje a un profesor que sigue siendo demasiado informal: el efecto es muy localizado.
- El registro respetuoso solo se garantiza en el patron de peticion probado; peticiones explicitas de krama mejoraron el registro pero no pasaron la comprobacion de naturalidad.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- El modelo es experimental y tiene 52 descargas y 0 likes; no hay evidencia de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes heredados deben verificarse por separado.
- El alcance del recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La reproduccion requiere GPU CUDA y Python 3.12; no hay ruta de despliegue documentada para CPU ni para servidores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thoristhor/inkling-small-javanese-wsm
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Trazas publicas: https://huggingface.co/thoristhor/inkling-small-javanese-wsm/tree/main/traces
- Traza de rollback: https://huggingface.co/thoristhor/inkling-small-javanese-wsm/blob/main/traces/probe.json
- Barrido fijo y GEPA: https://huggingface.co/thoristhor/inkling-small-javanese-wsm/blob/main/traces/search.csv
- Primera aparicion de "aku": https://huggingface.co/thoristhor/inkling-small-javanese-wsm/blob/main/traces/r8.json
- Peticiones explicitas de krama: https://huggingface.co/thoristhor/inkling-small-javanese-wsm/blob/main/traces/krama.json
- Vocabulario y parada: https://huggingface.co/thoristhor/inkling-small-javanese-wsm/blob/main/traces/meal.json
- Prueba de ortografia: https://huggingface.co/thoristhor/inkling-small-javanese-wsm/blob/main/traces/spelling.json
- WSM (web): https://wsm.ta-0.com/
- WSM (repositorio): https://github.com/thoriqakbar0/wsm
- WSM 0.1.1 en PyPI: https://pypi.org/project/wsm/0.1.1/
- Casos publicos de benchmark: https://github.com/thoriqakbar0/wsm/blob/v0.1.1/examples/benchmark/javanese-public.json
- Preferencias de vocabulario: https://github.com/thoriqakbar0/wsm/blob/v0.1.1/examples/benchmark/javanese-vocab.tsv
- Blog del autor: https://ta-0.com/blog/making-inkling-sound-javanese
