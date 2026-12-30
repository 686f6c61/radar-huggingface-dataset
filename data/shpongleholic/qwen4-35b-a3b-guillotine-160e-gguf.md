# shpongleholic/Qwen4-35B-A3B-Guillotine-160E-GGUF

## Resumen

Qwen4-35B-A3B-Guillotine-160E-GGUF es una version podada (pruned) y cuantizada del modelo base Qwen4-35B-A3B-GGUF de unsloth, publicada por el usuario shpongleholic en el Hub de Hugging Face. El modelo es un transformer de tipo Mezcla de Expertos (MoE) en el que se han eliminado 96 de los 256 expertos enrutados por capa mediante tecnicas de poda tipo Reap, conservando 160 expertos por capa. El resultado es un nucleo cuantizado en UD-IQ4_XS de 13,73 GB (frente a los 20,52 GB del original) mas una segunda particion con la tabla Engram/PLE sin modificar.

La publicacion es experimental y el propio autor advierte de que la version V2 puede generar respuestas incoherentes, perder negaciones o anadir detalles inventados en conversacion normal, y recomienda el modelo original de 256 expertos para uso cotidiano. Los bloques de pesos conservados se copiaron sin recuantizar, pero la eliminacion de expertos cambia el computo y degradea el rendimiento en algunas tareas. El repo ocupa 39 GB e incluye un perfil de expertos calientes para PolyStrata.

Le relevancia ahora mismo es de caracter metodologico: es un ejemplo publico de poda agresiva de MoE con plan de expertos conservados reproducible (`guillotine.json`), y sirve para evaluar hasta que punto se puede reducir un modelo MoE sin fine-tuning adicional. La licencia Apache 2.0 permite uso comercial, pero el estado experimental y los fallos documentados hacen desaconsejable su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mezcla de Expertos) podado a 160 expertos enrutados por capa (de 256 originales) |
| Parametros totales | 43.987.044.224 (metadatos del Hub) |
| Parametros activos | 3B segun la denominacion "A3B" del modelo base (no se detalla en la model card) |
| Longitud de contexto | No disponible (la model card no la especifica) |
| Tipos de cuantizacion | UD-IQ4_XS (cuantizacion de 4 bits sin imprecisiones Unsloth) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos particiones: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-GGUF (unsloth), una arquitectura MoE con 256 expertos enrutados por capa. La variante Guillotine 160E aplica poda de expertos (etiquetada como "reap" y "pruned") para reducir el numero a 160 expertos por capa, es decir, un 10,8 % de expertos intercambiados (694 expertos) respecto al perfil de calibracion. Los pesos de los bloques conservados se copiaron directamente sin recuantizar en un UD-IQ4_XS de 13,73 GB, que representa el nucleo del modelo.

La calibracion V2 se realizo sobre 7 dominios con 34.458 tokens e incluyo dominios dedicados de tool_calling (12.525 tokens de llamadas multil Turno con tools=[...]) y web_html_css (5.252 tokens de aplicaciones HTML+CSS+JS de un solo archivo). Se aplico ademas un "max_protect = 0.55" y un suelo generalista de 0,15 en el perfil `.prof`. No hubo fine-tuning adicional: la model card aclara explicitamente que no se aplico ajuste posterior a la poda. El autor retira la afirmacion anterior de "sin perdidas" y reconoce que eliminar 96 de 256 expertos altera el computo. No se detalla el dataset de entrenamiento original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento logico y matematicas en modo "thinking" (etiquetas think): la model card reporta 5/5 en trampas logicas.
- Generacion de codigo y pruebas unitarias ejecutables en Python: 5/5 PASS en tests de ejecucion.
- Tool calling y function calling: llamadas en 2 y 3 pasos con funciones `list_dir`, `read_file`, `edit_file` y `run_command`; 5/5 PASS en las pruebas declaradas.
- Generacion de aplicaciones HTML+CSS+JS de un solo archivo (Tetris y Ping-Pong, 415-435 lineas limpias, 0 bucles en la prueba reportada).
- Razonamiento multi-paso orientado a agentes.
- Capacidad de ejecutarse con llama.cpp y con PolyStrata mediante perfil de expertos calientes (`.prof`).

## Casos de uso

- Pruebas de investigacion sobre poda de MoE: el plan de supervivencia exacto por capa (`keep_plan` en `guillotine.json`) permite reproducir experimentos de compresion y comparar curvas de calidad frente al modelo original.
- Evaluacion de agentes con tool calling en llama.cpp: usar el modelo como sujeto de pruebas controladas de llamadas encadenadas a funciones locales (`read_file`, `edit_file`, `run_command`) en entornos de desarrollo simulados.
- Generacion de aplicaciones front-end de un solo archivo: la model card documenta 0 bucles en HTML+CSS+JS; adecuado para prototipos rapidos de juegos o UI en un navegador.
- Generacion de pruebas unitarias ejecutables: el modelo produce tests de Python que se ejecutan correctamente en 5/5 casos; sirve en pipelines internos de validacion de codigo.
- Razonamiento logico con modo thinking: util para resolver problemas matematicos y trampas logicas donde la etiqueta think ayuda a estructurar el razonamiento, segun la evaluacion declarada por el autor.
- Despliegue en hardware de gama modesta: el nucleo de 13,73 GB cabe en GPUs de 16-24 GB o con offload parcial a CPU (documentado en un equipo con RTX 2060 Super de 8 GB + 32 GB de RAM), lo que permite probar agentes en entornos de laboratorio.
- Reproduccion de perfiles de expertos calientes: el archivo `.prof` de 73 KB sirve para configurar PolyStrata con `--vram-pool` y analizar el impacto de la memoria de expertos en rendimiento.

## Benchmarks y rendimiento

La model card reporta mediciones historicas sobre RTX 2060 Super 8 GB + 32 GB DDR4 + SATA SSD, usando el preset de PolyStrata llamado "Lossless" (nombre de ajuste del motor, no garantia de conservacion de calidad):

| Modelo | Nucleo | Tiempo de carga | RAM de expertos | Lossless media / pico | Python (exec) | Logica (think) | Tool Calling (2+3 pasos) | Juegos HTML+JS |
|---|---:|---:|---:|---:|:---:|:---:|:---:|:---:|
| Stock UD-IQ4_XS (256E) | 20,52 GB | 53,5 s | 14,7 GB | 51,0 / 62,8 t/s | 5/5 | 5/5 | PASS | PASS |
| Guillotine 160E v1 | 13,73 GB | 31,5 s | 8,0 GB | 61,7 / 76,9 t/s | 5/5 | 5/5 | FAIL | Looped |
| Guillotine 160E v2 | 13,73 GB | 32,2 s | 8,0 GB | 61,7 / 76,9 t/s | 5/5 | 5/5 | 5/5 PASS | 0 loops |

El autor advierte de que estos resultados describen ejecuciones individuales y no establecen fiabilidad general. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones estandar publicadas en la informacion disponible. En una comprobacion separada sobre el modelo original de 256 expertos con llama.cpp, se observo que cambiar el orden de las peticiones alteraba respuestas cuando la CPU gestionaba una parte de los fallos de cache de expertos; fijar `--moe-cache-cpu-share 0` hizo consistentes las peticiones repetidas en esa configuracion.

## Requisitos de hardware

- VRAM estimada: el nucleo cuantizado ocupa 13,73 GB y la segunda particion (tabla Engram/PLE) 11,52 GB; ambos ocupan unos 25,25 GB en disco. La memoria en tiempo de ejecucion depende del motor, del contexto y de las opciones de offload. La model card indica que la carga de la segunda parte depende del motor.
- GPU recomendadas: modelos con al menos 24 GB de VRAM (A100, H100, RTX 3090, RTX 4090) para cargar el conjunto sin offload agresivo. El autor recomienda ajustar `-ngl` y el contexto a la hardware disponible.
- Cabe en GPU de gama consumer con offload parcial: se documento ejecucion completa en RTX 2060 Super de 8 GB con 32 GB de DDR4 y SSD SATA mediante PolyStrata (perfil de expertos calientes de 8,0 GB en RAM).
- Opciones de despliegue: llama.cpp (compilacion con soporte Qwen4 y GGUF dividido, `llama-server`), PolyStrata (para el perfil `.prof` con `--vram-pool`). No se mencionan vLLM, TGI ni Ollama como soportados en la model card.
- Rendimiento estimado: 61,7 tokens/s de media y 76,9 tokens/s de pico con el preset Lossless en el equipo del autor; tiempo de carga de 32,2 s. No hay datos de latencia para GPU dedicada con VRAM suficiente.
- Parametros de ejecucion recomendados para pruebas de repetibilidad: temperatura 0, seed fijo, nueva conversacion por pregunta y `--moe-cache-cpu-share 0` en llama.cpp.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Expertos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Guillotine 160E v2 (este) | MoE podado | 43,99B totales (3B activos "A3B") | 160/layer | No disponible | Apache 2.0 | GGUF UD-IQ4_XS |
| Qwen4-35B-A3B original (unsloth, 256E) | MoE | 43,99B totales (3B activos "A3B") | 256/layer | No disponible | Apache 2.0 | GGUF UD-IQ4_XS |
| Guillotine 160E v1 | MoE podado | 43,99B totales (3B activos "A3B") | 160/layer | No disponible | Apache 2.0 | GGUF UD-IQ4_XS |

No se dispone de comparativas con otros modelos de codigo abierto de la misma categoria en la informacion proporcionada. La model card solo compara frente al original de 256E y la version v1 del propio proyecto.

## Limitaciones y advertencias

- Version experimental: el autor advierte (actualizacion del 29 de diciembre de 2026) de que V2 puede producir respuestas incoherentes, malinterpretar negaciones o anadir detalles inventados en conversacion normal. Cita como ejemplo un error sobre un umbral de envio gratuito (600 ₽ vs. "no menos de 500 ₽").
- Recomendacion explicita del autor: usar el modelo original de 256E para trabajo cotidiano mientras se revisa la version podada.
- La afirmacion de "sin perdidas" ha sido retirada: eliminar 96 de 256 expertos por capa cambia el computo, aunque los bloques conservados se copiaron sin recuantizar.
- Verificar codigo generado y revisar llamadas a herramientas antes de ejecutarlas, segun la model card.
- Riesgo de alucinacion y perdida de coherencia en dialogo abierto; los tests favorables se centran en dominios concretos (codigo, tool calling, HTML+CSS+JS) y no cubren conversacion general.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar de forma objetiva con modelos de referencia.
- Idiomas limitados a ruso e ingles; no se declara soporte de castellano.
- En llama.cpp, la reproducibilidad depende de la configuracion: con `--moe-cache-cpu-share 0`, temperatura 0, seed fijo y nuevo chat por pregunta se eliminan diferencias observadas por orden de peticiones; el autor no ha aislado la causa de los errores de V2 entre motores.
- La segunda particion (11,52 GB) contiene la tabla Engram/PLE original sin modificar; su carga depende del motor. Debe usarse junto con la primera parte en la misma carpeta y verificar el SHA-256 si se reutiliza.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y los fallos documentados desaconsejan produccion sin evaluacion propia extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shpongleholic/Qwen4-35B-A3B-Guillotine-160E-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
