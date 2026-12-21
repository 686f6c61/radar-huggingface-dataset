# TBnasa-1/vox-model

## Resumen

Vox es un modelo de decision local de 1,7 mil millones de parametros, derivado mediante fine-tuning LoRA de LiquidAI/LFM3-1.7B y publicado por el usuario TBnasa-1 en Hugging Face. Su proposito es acotado: convertir una peticion hablada o escrita en ingles o turco en una unica accion JSON que el runtime anfitrion valida y ejecuta. No genera comandos de shell ni ejecuta nada por si mismo; el modelo solo elige el nombre de la accion y sus argumentos, y un CLI local decide si se ejecuta y como.

Se distribuye como un unico fichero GGUF cuantizado en Q4_K_M de aproximadamente 1,1 GB, calibrado con una imatrix sobre 1.200 ejemplos del propio conjunto de entrenamiento. El modelo base soporta una ventana de contexto mayor, pero el contrato de Vox trabaja con 512 tokens y salidas de unos 64 tokens con decodificacion greedy. El conjunto de acciones que maneja cubre control de volumen y multimedia, apertura de aplicaciones y URL, gestion de ventanas y escritorios, brillo, bloqueo y energia, portapapeles, temporizadores, alarmas, notas y busqueda web.

Su relevancia actual reside en el patron de "modelo de decision pequeno + runtime que valida": permite automatizacion de escritorio sin nube, sin claves de API y sin cadenas de shell, con un contrato de acciones ampliable sin reentrenar el modelo. La licencia es la LFM Open License v1.0 del modelo base, no una licencia permisiva generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 tokens usados por Vox (el modelo base soporta un contexto mayor) |
| Tipos de cuantizacion | Q4_K_M con imatrix calibrada sobre 1.200 ejemplos de entrenamiento |
| Idiomas soportados | Ingles y turco |
| Licencia | LFM 1.0 (LFM Open License v1.0, heredada del modelo base) |
| Formato de pesos | GGUF (fichero `LFM3-1.7B-vox-q4_k_m.gguf`, 1.099.627.360 bytes) |
| Modelo base | LiquidAI/LFM3-1.7B |
| Fine-tuning | Merge de LoRA sobre 14.284 ejemplos peticion/accion en ingles y turco, 3 epocas |
| SHA-256 | `6d06855be673397c70bfccdd65248aaa482c709a04562637be4b5e4e07887e40` |
| Salida | `{"action":"<name>","args":{...}}` o `{"action":"none"}` |

## Arquitectura y entrenamiento

No se publica en la informacion disponible la arquitectura interna del modelo base LiquidAI/LFM3-1.7B (tipo de bloque, atencion, capas, dimensiones). Lo que si se documenta es el proceso de adaptacion: un fine-tuning con LoRA fusionado sobre 14.284 ejemplos de pares peticion/accion en ingles y turco durante 3 epocas, seguido de cuantizacion a GGUF Q4_K_M con una imatrix calibrada sobre 1.200 ejemplos del conjunto de entrenamiento de Vox.

El diseno tecnico destacable no es arquitectonico sino de contrato: la salida se restringe a un unico objeto JSON con un campo `action` y un objeto `args`, o `{"action":"none"}` cuando ninguna accion encaja. Los nombres de accion y de parametro son siempre en ingles, exportados por `vox --list`, de modo que anadir una accion nueva no exige reentrenar el modelo. El runtime nunca entrega un shell al modelo: las opciones de comando viven en ficheros JSON de acciones como arrays de argv. La inferencia recomendada usa decodificacion greedy (`temperature: 0`), limite de unos 64 tokens y thinking desactivado mediante `chat_template_kwargs` con `enable_thinking: false` para mantener la salida JSON consistente.

## Capacidades

- Generacion de texto orientada a un unico objeto JSON de accion, no a texto libre.
- Structured output estricto: `{"action":"<name>","args":{...}}` o `{"action":"none"}`.
- Tool use / function calling en forma de seleccion de accion y parametros segun un contrato exportado por el CLI.
- Comprension de peticiones en ingles y turco, con nombres de accion y parametros siempre en ingles.
- Cobertura del conjunto de acciones de escritorio de Vox: volumen y multimedia, apertura de aplicaciones y URL, gestion de ventanas y espacios de trabajo, brillo, bloqueo y energia, portapapeles, temporizadores, alarmas, notas y busqueda web (22 acciones portables en el runtime, ampliables en `~/.config/vox/actions/`).
- Integracion con dictado local mediante `whisper.cpp` en el dock GTK4 de Vox.
- No ejecuta comandos: la validacion y la ejecucion recaen en el CLI anfitrion.
- No se documentan capacidades de vision, audio nativo, matematicas avanzadas ni razonamiento multi-paso general.

## Casos de uso

- Automatizacion de escritorio por voz o texto: el usuario dicta o escribe "set volume to 30" y el modelo devuelve la accion y el argumento; el CLI valida el JSON y ejecuta el argv correspondiente desde un fichero de acciones local. Es adecuado porque el contrato de salida es de un unico objeto JSON y el runtime no expone shell.
- Asistente de accesos rapidos en Linux: el dock GTK4 con dictado local via `whisper.cpp` envia la transcripcion al modelo y este resuelve acciones como abrir aplicaciones, gestionar ventanas o cambiar de espacio de trabajo, sin salir del equipo.
- Control multimedia y de sistema en entornos sin conectividad: al ejecutarse con `llama-server` en local sobre un GGUF de 1,1 GB, funciona sin nube ni claves de API, util en equipos aislados o con requisitos de privacidad.
- Ampliacion de acciones sin reentrenamiento: un equipo anade acciones locales en `~/.config/vox/actions/` con nombres y parametros en ingles; el modelo sigue eligiendo entre ellas porque el contrato se exporta con `vox --list`.
- Automatizacion de tareas repetitivas de escritorio: temporizadores, alarmas, notas y portapapeles se resuelven con una peticion en lenguaje natural en ingles o turco, con salida de unos 64 tokens y decodificacion greedy para reducir variabilidad.
- Interfaz de automatizacion para usuarios turcohablantes: el modelo acepta peticiones en turco y las traduce al contrato de acciones en ingles, lo que permite reutilizar el mismo runtime y las mismas definiciones de accion que en ingles.
- Busqueda web lanzada desde el escritorio: el modelo selecciona la accion de busqueda web y sus argumentos; el host decide como abrir el navegador o la consulta.

## Benchmarks y rendimiento

Evaluacion del autor con el prompt del runtime, decodificacion greedy y dos conjuntos de test retenidos de Vox. "Action" cuenta peticiones con nombre de accion correcto; "full" exige ademas que coincidan los parametros.

| Conjunto | Peticiones | Action | Full |
|---|---:|---:|---:|
| Turco | 154 | 147 (95,5%) | 142 (92,2%) |
| Ingles | 140 | 138 (98,6%) | 137 (97,9%) |

El propio autor advierte de que son conjuntos pequenos y dentro del dominio del contrato de acciones de Vox, no un benchmark de razonamiento general. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 1.099.627.360 bytes (unos 1,1 GB), por lo que la huella en memoria es del orden de 1,2-1,5 GB incluyendo contexto y buffers de `llama.cpp`.
- GPU recomendadas: no se especifican en la informacion disponible; el comando de ejemplo usa `-ngl 99` para descargar todas las capas en GPU.
- Cabe en GPU de consumo: si, con 1,1 GB de pesos en Q4_K_M es viable en tarjetas de gama media y baja con al menos 2 GB de VRAM libre; no se documentan modelos concretos probados.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` (comando documentado con `-c 512 -ngl 99 --jinja -t 4 --host 127.0.0.1 --port 8089`), y el CLI y dock de Vox (Rust, GTK4) con instalacion via `./install.sh` y `vox model install`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Configuracion de inferencia recomendada: `temperature: 0`, `max_tokens: 64`, thinking desactivado con `enable_thinking: false`.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada frente a otros modelos de seleccion de acciones o de 1-2 mil millones de parametros. Como referencia estructural, el modelo base LiquidAI/LFM3-1.7B es la alternativa directa sin fine-tuning, pero no se han aportado metricas de ese base en el mismo contrato de acciones.

| Modelo | Parametros | Contexto | Rendimiento en el contrato Vox | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TBnasa-1/vox-model | 1.728.801.600 | 512 tokens usados por Vox | 95,5% action / 92,2% full en turco; 98,6% action / 97,9% full en ingles (test propio) | LFM 1.0 | GGUF en Hugging Face, 413 descargas |
| LiquidAI/LFM3-1.7B | no disponible | mayor que 512 segun la model card | no disponible | LFM 1.0 | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy estrecho: el modelo solo elige acciones del contrato de Vox; fuera de ese conjunto su utilidad es limitada y no es un modelo de proposito general.
- Evaluacion con conjuntos pequenos y en dominio (154 y 140 peticiones); las cifras no deben extrapolarse a razonamiento general ni a peticiones fuera del contrato.
- Solo ingles y turco; no hay soporte documentado para castellano ni otros idiomas.
- Contexto operativo de 512 tokens en Vox, aunque el base soporte mas; peticiones muy largas o con mucho historial pueden truncarse.
- Riesgo de alucinacion en la seleccion de accion o de parametros cuando la peticion es ambigua; el runtime debe validar el JSON antes de ejecutar, tal como esta disenado.
- Restricciones de licencia: se distribuye bajo LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`), heredada del modelo base; conviene revisar el texto de la licencia antes de uso comercial.
- El modelo no ejecuta comandos ni recibe shell; cualquier despliegue que relaje esa separacion elimina la garantia de seguridad del diseno.
- Requiere decodificacion greedy y thinking desactivado para mantener la salida JSON; otros ajustes de muestreo pueden degradar la consistencia del formato.
- Fichero unico GGUF Q4_K_M: no se ofrecen otras cuantizaciones en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TBnasa-1/vox-model
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio CLI y dock: https://github.com/TBnasa/vox
- Releases: https://github.com/TBnasa/vox/releases
- Script de instalacion del modelo: https://raw.githubusercontent.com/TBnasa/vox/main/scripts/install-model.sh
- Licencia: fichero `LICENSE` incluido en el repositorio de Hugging Face
