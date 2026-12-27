# robcera/stepedit-qwen3.5-4b-lora

## Resumen

stepedit-qwen3.5-4b-lora es un adaptador LoRA de tipo SFT (supervised fine-tuning) que se monta sobre el modelo base Qwen/Qwen3.5-4B y le ensena a editar piezas CAD descritas en formato STEP. La idea central es que el modelo recibe la geometria de una pieza representada como texto (las caras del solido STEP) junto con una instruccion en lenguaje natural, por ejemplo "mueve el agujero de 9 mm 12 mm en direccion -Y", y devuelve codigo build123d que ejecuta esa modificacion sobre la pieza original, sin necesidad de disponer del historial de operaciones (feature tree).

Lo desarrolla el usuario robcera (repositorio github.com/roberto-ceraolo/stepedit) y esta publicado con licencia Apache 2.0, la misma del modelo base. El adaptador ocupa 0,3 GB en el repositorio, emplea LoRA de rango 32 sobre todas las capas lineales sin cuantizacion especificada y se sirve fusionado en el modelo base, tal como describe el autor.

Su relevancia radica en el salto de rendimiento documentado por el autor: frente al 5,5 % de ediciones exactas del Qwen3.5-4B sin entrenar en la tarea de evaluacion (200 tareas), el adaptador alcanza el 95,5 % con intervalo del 95 % [92,5; 98,0]; en transferencia a familias de piezas no vistas (bridas, 199 tareas) obtiene 74,4 % [67,8; 80,4].

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B; rango 32, alpha 32, todas las capas lineales |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el modelo base Qwen3.5-4B no se detalla en la informacion) |
| Parametros activos | No aplica (no se indica que el base sea MoE) |
| Longitud de contexto | Inferencia de referencia a `--max-model-len 8192`; no concidio en la info del modelo base |
| Tipos de cuantizacion | No disponible (no se documenta cuantizacion del adaptador ni del fusionado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; se fusiona con el base antes de servir) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con TRL sobre 15.995 tareas sinteticas cuyas soluciones de referencia fueron ejecutadas y verificadas. Configuracion de entrenamiento segun el autor: 1.000 pasos, rango 32, alpha 32, actualizacion de todas las capas lineales, learning rate de 1e-4 con decaimiento coseno y modo de razonamiento desactivado ("thinking off", es decir, las etiquetas think no se usan durante el entrenamiento). El autor indica que solo se realizo una ejecucion de entrenamiento con una unica semilla, por lo que la variabilidad estadistica del proceso no esta caracterizada.

La tarea formateada consiste en describir una pieza STEP como texto (sus caras) mas una instruccion de edicion, y generar codigo build123d que reproduzca la edicion. Las piezas de entrenamiento son sinteticas y simples: planos y cilindros con entre 3 y 9 features. Se cubren 12 tipos de edicion: anadir, redimensionar, mover o eliminar un agujero; redimensionar un patron de agujeros; anadir un counterbore; cambiar o eliminar un boss o un pocket; cambiar la longitud de la base. El modelo falla en fillets, chamfers y extrusion de caras. No se documenta el uso de RLHF ni DPO; la unica tecnica indicada es SFT.

## Capacidades

- Generacion de codigo build123d a partir de la descripcion textual de las caras de una pieza STEP y una instruccion de edicion en ingles.
- Edicion directa de modelos CAD sin historial de features (el modelo trabaja sobre geometria bruta).
- Cobertura de 12 clases concretas de edicion (agujeros, patrones de agujeros, counterbores, bosses, pockets, longitud de base).
- Funciona unicamente con el formato exacto de prompt definido por el proyecto (`stepedit.describe.describe_step` y `stepedit.env.messages`); con otros formatos el comportamiento se degrada segun el autor.
- Modo de razonamiento desactivado en la evaluacion y el entrenamiento (etiquetas think desactivadas mediante `enable_thinking: False`).
- No se documentan tool calling, function calling, capacidades de agente multi-paso, vision, audio ni soporte multilingue mas alla del ingles.

## Casos de uso

- Edicion automatizada de piezas CAD de fabricacion: dado un STEP sin arbol de operaciones, el modelo traduce una orden como "mueve el agujero de 9 mm 12 mm en -Y" en codigo build123d ejecutable, evitando reconstruir manualmente el historial de features.
- Integracion en pipelines de diseno parametrico: el modelo puede colocarse detras de una API compatible con OpenAI (el ejemplo del autor usa `OpenAI(base_url=...)` contra `vllm serve`) y aplicarse a lotes de piezas para normalizacion de variantes.
- Asistente conversacional de ingenieria mecanica: con el prompt exacto del proyecto, sirve como componente de un asistente que reciba la geometria de la pieza y la peticion del usuario, devolviendo el script de edicion.
- Generacion de variantes de bridas y piezas de revolucion: en la tarea de transferencia (bridas no vistas en entrenamiento) alcanza 74,4 % de ediciones exactas, por lo que es viable para prototipado de familias de piezas simples.
- Evaluacion o investigacion sobre CAD generativo: el repositorio publica scripts de evaluacion, sandbox de ejecucion y conjunto de tareas, util como punto de partida para reproducir o mejorar el enfoque.
- Prototipado en entornos academicos o de laboratorio: al necesitar solo un modelo 4B fusionado mas vLLM, puede ejecutarse en hardware modesto para experimentar con edicion CAD por lenguaje natural.
- No es adecuado para edicion de piezas reales complejas sin supervision: sobre 50 ediciones de piezas reales del dataset ABC, el autor reporta 19,2 % [9,2; 30,8] de exito con 8 intentos a temperatura 0,8.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (tasa de ediciones exactas, comprobacion cara a cara, un intento greedy por tarea, intervalos del 95 %):

| Modelo | `eval`: 200 tareas, mismas familias que entrenamiento | `transfer`: 199 tareas en bridas nunca vistas |
|---|---|---|
| Qwen3.5-4B sin entrenar | 5,5 % | 4,0 % |
| **stepedit-qwen3.5-4b-lora** | **95,5 % [92,5; 98,0]** | **74,4 % [67,8; 80,4]** |
| Claude Opus 5.6 sin entrenar | 100 % | 94,5 % [91,0; 97,5] |

Sobre 50 ediciones de piezas reales del dataset ABC, con 8 intentos a temperatura 0,8: 19,2 % [9,2; 30,8] de exito; segun el autor, aproximadamente la mitad de las ediciones simples de agujeros y ninguna de las demas.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; al fusionarse con Qwen3.5-4B el peso resultante es el del modelo base, no se detalla el tamaño exacto en la informacion.
- El procedimiento de referencia del autor es fusionar el adaptador (`scripts/merge_adapter.py`) y servir con vLLM con `--max-model-len 8192`.
- Opciones de despliegue documentadas: vLLM (camino de referencia de la evaluacion). No se documentan llama.cpp, Ollama ni TGI para el adaptador, aunque al fusionarse en un modelo Qwen3.5-4B estandar deberia poder usarse con el soporte habitual del base (no confirmado en la informacion).
- VRAM estimada, GPU recomendadas, si cabe en GPU de consumo, latencia y throughput: no disponible en la informacion proporcionada.
- El codigo generado debe ejecutarse en un sandbox, segun recomendacion explicita del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stepedit-qwen3.5-4b-lora | Adaptador sobre 4B | 8.192 configurados en inferencia | 95,5 % eval / 74,4 % transfer | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-4B sin adaptador | 4B | No disponible | 5,5 % eval / 4,0 % transfer | Apache 2.0 | Hugging Face (base) |
| Claude Opus 5.6 | No disponible | No disponible | 100 % eval / 94,5 % transfer | Propietaria | API comercial |

No se han identificado en la informacion otros adaptadores especificos para edicion CAD sobre STEP con los que comparar.

## Limitaciones y advertencias

- Resultado de modelo pequeno, no estado del arte: un modelo frontera como Claude Opus 5.6 resuelve practicamente todas las tareas sin entrenamiento.
- Las piezas de entrenamiento son sinteticas y simples (planos y cilindros, 3 a 9 features), por lo que la generalizacion a geometria real compleja es limitada: en piezas reales del dataset ABC el exito baja a 19,2 % con 8 intentos.
- Falla de forma sistematica en fillets, chamfers y extrusion de caras, y no cubre tipos de edicion fuera de las 12 clases entrenadas.
- Depende de un formato de prompt exacto; con otro formato "mayormente se rompe" segun el autor.
- El adaptador solo esta entrenado en ingles (`en`).
- Una sola ejecucion de entrenamiento, una sola semilla: sin intervalos de variabilidad entre semillas.
- El modelo genera codigo; el autor advierte explicitamente que ese codigo debe ejecutarse en un sandbox.
- Licencia Apache 2.0, igual que el base: sin restricciones explicitas para uso comercial, pero se deben respetar los terminos de la licencia del modelo Qwen3.5-4B en el que se integra.
- Riesgo de alucinacion y de generar codigo build123d sintacticamente correcto pero geometricamente incorrecto; no se documentan evaluaciones de seguridad ni sesgos conocidos.
- Sin descargas ni likes en el momento de la publicacion, y modelo creado y actualizado el mismo dia (2026-12-27): artefacto muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/robcera/stepedit-qwen3.5-4b-lora
- Repositorio del proyecto: https://github.com/roberto-ceraolo/stepedit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
