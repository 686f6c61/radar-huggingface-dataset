# rhaps0dyyyy/DeepSeek-V4.1-Flash-1017-JA-Coder-strata

## Resumen

DeepSeek-V4.1-Flash-1017-JA-Coder-strata es un paquete de configuracion no oficial, publicado por el usuario rhaps0dyyyy, para ejecutar el modelo DeepSeek-V4.1-Flash-1017 en su version cuantizada GSQ-RCO de 2,00 bits por peso (ISTA-DASLab) sobre un PC con Windows, RTX 5070 de 12 GB y 32 GB de RAM. El repositorio **no contiene pesos**: incluye una lista de 14.895 tokens prohibidos, siete parches para el motor Strata v0.2.13, una tabla de frecuencia de uso de expertos y ficheros de configuracion de ejemplo.

El objetivo concreto es evitar que la generacion en japones mezcle caracteres hangul o hanzi simplificados, algo que el autor observa en la version pruned de 192 expertos (4 de 5 respuestas contaminadas) y que se elimina aqui manteniendo los 384 expertos del modelo base. La modificacion actua mediante logit bias sobre tokens no japoneses, sin alterar los pesos.

Es relevante como ejemplo de ajuste de inferencia a bajo nivel (parcheo de motor, enmascarado de logits y perfilado de expertos) para desplegar modelos MoE grandes en hardware de consumo, aunque su alcance es experimental y muy acotado a un entorno concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del modelo base DeepSeek-V4.1-Flash-1017); 40 capas y 384 expertos segun la tabla de perfil del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.000 tokens (contexto usado en las evaluaciones del autor) |
| Tipos de cuantizacion | 2,00 bits por peso (GSQ-RCO, de ISTA-DASLab); el repositorio no incluye pesos |
| Idiomas soportados | japones (ja) e ingles (en); el coreano y el chino quedan bloqueados por diseno |
| Licencia | MIT (repositorio, modelo base DeepSeek y cuantizacion ISTA-DASLab) |
| Formato de pesos | GGUF (paquete de Strata `deepseek-v4.1-flash-ist-das-2.00bpw`, no incluido en el repo) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 40 capas y 384 expertos, segun la tabla `profile/expert-profile.bin` (uint32 [40][384]). Este repositorio no entrena ni modifica los pesos: aplica sobre el modelo cuantizado a 2,00 bpw de ISTA-DASLab un sesgo de logits que prohibe 14.895 tokens (hangul, bytes iniciales de hangul 0xEA-0xED y caracteres han fuera de cp932 y JIS X 0213), conservando todos los tokens que contengan al menos un caracter japones, comprobado de forma mecanica. El autor descarta reducir el numero de expertos a 192 o 208 porque la perplejidad en japones empeora de 5,38 a 6,9-7,4.

Los parches sobre Strata v0.2.13 (motor 0.1.59, base commit d2f096475) anaden `DS4_DEFAULT_BIAS` para aplicar el fichero de sesgo a todas las peticiones (combinandolo con el `logit_bias` de la peticion), soporte de `logit_bias` en `--serve`, utilidades de verificacion (`DS4_SCORE_BIAS`, `DS4_SCORE_LOGITS`, `DS4_EXPERT_AUDIT`) y `DS4_EXPERT_MASK`, que no se usa en esta configuracion. El perfil de expertos solo decide que expertos residen en RAM y VRAM: afecta a la velocidad, no a la salida. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto en japones e ingles con supresion determinista de hangul y hanzi simplificado en respuesta y en el bloque de razonamiento (etiquetas think).
- Generacion de codigo en C++ y Python: 9/10 en `code_contests` (dificultad 1200-1800 en C++ y 1200-1900 en Python, 10 problemas cada uno), con modo de pensamiento activado y contexto de 32K.
- Llamada a herramientas: 3/3 en las pruebas del autor.
- Razonamiento multi-paso mediante modo de pensamiento, con presupuesto de hasta aproximadamente 23.800 tokens; las dos respuestas fallidas se debieron a agotar ese presupuesto.
- Servidor compatible con la API de OpenAI en el puerto 8080 mediante Strata.
- Capacidades multilingues limitadas: solo japones e ingles; el coreano y el chino estan explicitamente bloqueados.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de programacion en japones para C++ y Python: el modelo resuelve problemas de nivel competitivo (rating 1200-1900) con modo de pensamiento y sin contaminacion de caracteres extranjeros, adecuado para entornos donde la salida debe ser estrictamente japonesa.
- Atencion al cliente en japones: la supresion de hangul y hanzi garantiza respuestas limpias en japones con contexto de 32.000 tokens para conversaciones multi-turno, aunque el throughput de 6,4-7,9 tok/s limita la concurrencia.
- Generacion de codigo en pipelines internos: el servidor OpenAI-compatible permite integrarlo como endpoint local en herramientas de autocompletado o revision, con tool calling para invocar funciones del entorno.
- Agentes locales con llamada a herramientas: la puntuacion 3/3 en tool calls y el modo de pensamiento permiten cadenas de razonamiento con invocacion de funciones en un PC de escritorio.
- Despliegue con restricciones de privacidad: al ejecutarse integramente en local (RTX 5070 + 32 GB de RAM), es apto para procesar documentacion japonesa que no puede salir de la organizacion.
- Investigacion sobre control de salida en LLM: la lista de tokens prohibidos, los parches de motor y las utilidades de auditoria sirven como base reproducible para estudiar logit bias y enmascarado de expertos en modelos MoE.
- Evaluacion comparativa de cuantizaciones: el perfil de expertos y las utilidades `DS4_SCORE_BIAS` y `DS4_SCORE_LOGITS` permiten medir el efecto de distintas politicas de residencia de expertos en velocidad y perplejidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en su propio equipo (Ryzen 7 7700, RTX 5070 12 GB, 32 GB de RAM, NVMe Gen4, Windows 11), con pensamiento activado y contexto de 32K:

| Prueba | Resultado |
|---|---|
| C++ (code_contests, dificultad 1200-1800, 10 problemas) | 9/10 |
| Python (code_contests, dificultad 1200-1900, 10 problemas) | 9/10 |
| Japones (5 preguntas, caracteres extranjeros en respuesta y pensamiento) | 0 caracteres |
| Llamada a herramientas (3 pruebas) | 3/3 |
| Perplejidad en japones sin lista de prohibicion (4.000 posiciones) | 5,4042 |
| Perplejidad en japones con lista de prohibicion | 5,3913 (dentro del ruido de ejecucion, 5,39-5,41) |
| Diferencia de logits en tokens no prohibidos | 0 |
| Generacion (decodificacion) | 6,4-7,9 tok/s |
| Lectura (prefill) | 7-11 tok/s |

Las dos respuestas incorrectas en codigo agotaron el presupuesto de pensamiento de aproximadamente 23.800 tokens. Como comparacion, la variante Coder de 192 expertos mezclo caracteres simplificados o hangul en 4 de 5 respuestas en japones. No hay comparacion con MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el paquete de Strata ocupa aproximadamente 138 GB de modelo y 110 GB de Engram, con cuantizacion de 2,00 bpw (GSQ-RCO).
- VRAM: el autor lo ejecuta con 12 GB (RTX 5070) y 18 GB de almacen en RAM, con DSpark activado; el resto de expertos se sirve desde RAM y disco NVMe.
- GPU recomendadas: no hay datos para A100, H100 ni otras GPU; el unico entorno validado es RTX 5070 12 GB con CUDA 13.0 y MSVC (sm_120). Cabe en GPU de consumo de 12 GB o superior siempre que se disponga de 32 GB de RAM y NVMe Gen4.
- Software: Strata 0.2.13 (motor 0.1.59), que debe parchearse y compilarse con `build_dsv41.example.bat`; versiones mas nuevas pueden no funcionar con DeepSeek segun el autor. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,4-7,9 tok/s en decodificacion y 7-11 tok/s en prefill, medidos en el equipo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-JA-Coder-strata (este repo) | no disponible; MoE de 40 capas y 384 expertos | 32K (usado en evaluacion) | C++ 9/10, Python 9/10, tool calls 3/3, 0 caracteres extranjeros en 5 pruebas en japones | MIT | Configuracion y parches publicos; pesos no incluidos |
| DeepSeek-V4.1-Flash-1017 (base, deepseek-ai) | no disponible | no disponible | no disponible | MIT | Pesos del modelo base |
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (ISTA-DASLab) | no disponible; cuantizacion 2,00 bpw | no disponible | no disponible | MIT | GGUF publico |
| ISTA-DAS-Coder (ISTA-DASLab, 192 expertos) | MoE con 192 expertos | no disponible | 4 de 5 respuestas en japones con caracteres extranjeros (segun el autor) | no disponible | no disponible |

## Limitaciones y advertencias

- No puede escribir coreano ni chino: la lista de prohibicion bloquea hangul y caracteres han fuera de cp932 y JIS X 0213.
- Solo se ha evaluado en C++, Python y japones; el autor indica que la calidad no deberia cambiar al no modificar los pesos, pero la velocidad puede reducirse en otros dominios.
- El rendimiento de 6,4-7,9 tok/s en decodificacion es bajo para aplicaciones interactivas o de alta concurrencia.
- Requiere Strata 0.2.13 exactamente; versiones posteriores pueden romper la ejecucion con DeepSeek.
- Los parches y la configuracion son no oficiales y sin garantia; no hay afiliacion con DeepSeek, ISTA-DASLab, Strata ni Project Maya.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las dos respuestas erroneas en codigo se debieron al limite de pensamiento, no a errores de contenido identificados.
- El repositorio pesa 0,0 GB y no incluye pesos: sin descargar el paquete de Strata de aproximadamente 248 GB (modelo mas Engram) no es utilizable.
- No se documentan sesgos adicionales ni evaluaciones de seguridad.
- Licencia MIT en repositorio, modelo base y cuantizacion; los parches derivan de Strata (MIT) y de codigo portado de Project Maya (MIT), con avisos incluidos en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rhaps0dyyyy/DeepSeek-V4.1-Flash-1017-JA-Coder-strata
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios de Strata) en la informacion proporcionada.
