# spizzerp/muse-glimmer-1.5-r9700-radiance

## Resumen

Este repositorio no contiene pesos de modelo, sino un conjunto de parches, scripts de compilación, herramientas y mediciones para ejecutar el modelo Muse Glimmer 1.5 30B de Meta en una única tarjeta AMD Radeon AI PRO R9700 (32 GB, arquitectura gfx1201) mediante el motor de inferencia radiance 2.11.0. El modelo base es un transformer denso de 30.000 millones de parámetros con entrada de texto, imagen y vídeo, publicado bajo licencia Apache 2.0 y con un contexto declarado de 200.000 tokens por conversación.

El trabajo de spizzerp se centra en optimizar el rendimiento en esa GPU concreta: un archivo de modelo recuantizado en la propia tarjeta (MLP del tronco a 3 bits, salida de atención a 4 bits, drafter a 4 bits en lugar de 8), verificación por bloques de los tokens especulativos, lanzamientos encadenados desactivados y dos parches al parser de respuestas de radiance para que el fine-tune OBLITERATUS (que omite el marcador de destinatario) genere llamadas a herramientas correctamente. El resultado declarado es entre un 11 y un 20 % más de velocidad en generación de código nuevo, entre un 10 y un 27 % en turnos con llamadas a herramientas y un paso de decodificación tras contexto largo casi el doble de rápido.

Es relevante ahora porque documenta, con números medidos y reproducibles, cómo exprimir un modelo de 30B multimodal en hardware AMD de consumo profesional usando cuantización agresiva y decodificación especulativa, un terreno donde la documentación pública sigue siendo escasa. El autor advierte explícitamente de que el proyecto es no oficial y experimental, probado en una sola máquina y sin afiliación con Meta, OBLITERATUS, Danielkgr, radiance ni AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según la model card del modelo base referenciado); el repositorio no detalla capas ni cabezas |
| Parametros totales | 30B (modelo base Muse Glimmer 1.5 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 200.000 tokens por conversación; 800.000 tokens en caché total con 4 peticiones simultáneas |
| Tipos de cuantizacion | MLP del tronco a 3 bits, salida de atención a 4 bits, drafter a 4 bits (frente a 8 bits en el archivo de referencia); archivo IQ4R de Danielkgr como alternativa de 4 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en este repositorio (no distribuye pesos); el motor radiance carga los checkpoints públicos convertidos según docs/CONVERT.md |

## Arquitectura y entrenamiento

El modelo subyacente, Muse Glimmer 1.5 30B de Meta, es un transformer denso de 30.000 millones de parámetros con capacidad de entrada de texto, imagen y vídeo. El repositorio de spizzerp no documenta la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base, que no se incluye en la información disponible.

La innovación técnica de este repositorio está en la capa de inferencia, no en el entrenamiento. Se recuantiza el tronco con datos de calibración grabados en la propia R9700 (Hessians registrados localmente, ya que no hay calibración publicada), se reduce el drafter de 8 a 4 bits y se activa la verificación por bloques de los tokens redactados por el drafter, lo que mantiene la misma distribución de salida pero acepta más tokens por paso. También se incorporan dos pull requests abiertos de radiance en la compilación (entre ellos el #1433 de Kezi, que evita que el paso de decodificación se ralentice tras contexto largo) y se desactivan los lanzamientos encadenados. El coste declarado de la recuantización es un aumento de la divergencia KL frente a una conversión de 8 bits de 0,0139 a 0,0242 y una caída de la coincidencia top-1 del 97,06 % al 96,18 %.

## Capacidades

- Generación de texto en inglés con modo de razonamiento ("thinking") activable o desactivable; el autor indica que con thinking activado casi todas las respuestas de BetterBench se cortan mientras el modelo sigue pensando.
- Generación y edición de código: el repositorio mide velocidades específicas para escritura de código nuevo, edición de archivos y paneles de código.
- Llamadas a herramientas (tool calling): soportadas mediante el parser de respuestas de radiance, con dos parches para el fine-tune OBLITERATUS que omite el marcador de destinatario.
- Sesiones de agente de programación de varios pasos: se documenta una partida de ajedrez construida en cinco etapas con opencode, superando 159 de 159 tests ocultos en 19,0 minutos.
- Entrada de imágenes: verificada con dos imágenes pequeñas.
- Entrada de vídeo: el modelo base la declara; el repositorio no aporta mediciones específicas.
- Contexto largo: se citan literalmente líneas plantadas al 50 % y al 95 % de documentos de 76K y 152K tokens.
- Concurrencia: hasta 4 peticiones simultáneas con 800.000 tokens en caché.
- Decodificación especulativa con drafter cuantizado a 4 bits y verificación por bloques.

## Casos de uso

- Agente de programación autónomo: el modelo ejecuta sesiones multi-etapa con llamadas a herramientas y edición de archivos; el caso documentado (partida de ajedrez en cinco etapas con opencode, 159/159 tests ocultos) demuestra que la combinación de tool calling y contexto de 200K tokens permite mantener el estado del proyecto entre pasos.
- Asistente de edición de código en IDE: con 390 tok/s en edición de archivos a temperatura 0, es adecuado para aplicar parches y refactorizaciones sobre archivos existentes donde la latencia percibida importa más que la creatividad.
- Generación de código en pipelines de CI/CD: a 190 tok/s en código nuevo a temperatura 0 y con tool calling funcional, puede integrarse en tareas de generación de tests o corrección automática de fallos dentro de un flujo automatizado.
- Análisis de documentos largos: con 200K tokens de contexto por conversación y lectura de prompts a 2.560-2.970 tok/s (un prompt de 47K tokens en 18,4 s), sirve para extraer información de contratos, informes o bases de código extensas sin trocear.
- Atención al cliente multi-turno: las 4 peticiones concurrentes con 800K tokens en caché permiten mantener varias conversaciones largas en paralelo sobre una sola GPU de 32 GB.
- Revisión de capturas o vídeo corto: la entrada de imagen verificada permite tareas de descripción o extracción de información de capturas dentro de un flujo de texto; para vídeo la capacidad existe en el modelo base pero no está medida aquí.
- Evaluación comparativa de cuantizaciones: las herramientas incluidas (grabación de Hessians, KL frente a referencia de 8 bits, mezcla de anchos por capa, sonda de tool calls) permiten a un equipo medir el impacto de recuantizar sobre su propia carga antes de adoptarlo.

## Benchmarks y rendimiento

Las cifras siguientes son de rendimiento de inferencia, no de calidad de tarea, y se midieron el 21 de diciembre de 2026 en una R9700 sin pantalla conectada, con 200K tokens de contexto y cuatro conversaciones.

| Metrica | Este build | Stock 2.11.0 |
|---|---|---|
| Código nuevo (40 prompts), temp. 0 | 190 tok/s | 171 tok/s |
| Código nuevo, temp. 1 | 183 tok/s | 152 tok/s |
| Edición de archivos, temp. 0 / muestreado | 390 / 381 tok/s | 361 / 360 tok/s |
| Turnos con tool call, temp. 0 / muestreado | 94 / 95 tok/s | 86 / 74 tok/s |
| Prosa, temp. 0 / muestreado | 93 / 96 tok/s | 79 / 66 tok/s |
| Set de 91 prompts extremo a extremo, temp. 0 / muestreado | 346 / 380 s | 402 / 452 s |
| Panel de código (8 prompts), temp. 0 | 288 tok/s | 248 tok/s |
| Un paso de decodificación | 32,9 ms | 36,9 ms |
| Paso de decodificación tras contexto de 63K | 46 ms (tronco 4 bits, 20 dic.) | 84 ms |
| BetterBench 0.6.1 ponderado, thinking activado | 160 tok/s | 128 tok/s |
| BetterBench, thinking desactivado | 182 tok/s | 160 tok/s |
| Total con 1 / 2 / 4 peticiones (BetterBench) | 140 / 218 / 271 tok/s | 109 / 180 / 252 tok/s |

| Otras metricas | Valor |
|---|---|
| Lectura de prompt nuevo | 2.560-2.970 tok/s (47K tokens en 18,4 s) |
| Contexto largo | Líneas al 50 % y 95 % de documentos de 76K y 152K citadas exactamente |
| Peticiones simultáneas | 4 |
| Arranque | ~5 s |
| Pesos en tarjeta | 16,1 GiB de pesos, 5,3 GiB de caché |
| RAM del sistema | ~2,5 GiB (embedding de tokens y torre de visión) |
| Sesión de agente de código | 159/159 tests ocultos en 19,0 min |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que las cifras muestreadas corresponden a una semilla y que las categorías de BetterBench varían entre un 20 y un 40 % de una pasada a otra.

## Requisitos de hardware

- VRAM: 16,1 GiB de pesos y 5,3 GiB de caché en la tarjeta con la configuración medida; el total cabe holgadamente en los 32 GB de la R9700.
- RAM del sistema: unos 2,5 GiB adicionales para el embedding de tokens y la torre de visión.
- GPU probada: AMD Radeon AI PRO R9700 (32 GB, gfx1201) con ROCm. El autor no documenta resultados en otras GPU.
- GPU de consumo: no hay datos de ejecución en tarjetas de consumo doméstico; el requisito de 32 GB y el soporte gfx1201 apuntan a una tarjeta profesional, no a una RTX 4090.
- Despliegue: motor radiance 2.11.0, con la imagen `stilldeadcode/radiance:2.11.0` como referencia y el script `./run.sh official-4bit` para servir el tronco de 4 bits (aproximadamente un 8 % más lento que el build recuantizado).
- Latencia y throughput: paso de decodificación de 32,9 ms (46 ms tras 63K tokens de contexto); lectura de prompt a 2.560-2.970 tok/s; arranque en unos 5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la R9700 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Muse Glimmer 1.5 30B recuantizado) | 30B denso | 200K por conversación | 190 tok/s en código, 390 tok/s en edición | Apache 2.0 | Parches y scripts públicos; pesos en el modelo base |
| Stock radiance 2.11.0 + archivo IQ4R de Danielkgr | 30B denso | 200K | 171 tok/s en código, 361 tok/s en edición | Apache 2.0 | Imagen Docker pública y archivo IQ4R público |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | 30B denso | No disponible | No medido en la información disponible | No disponible | Fine-tune público; requiere los parches del parser para tool calling |

La única comparación cuantitativa documentada es contra el build stock de radiance con el archivo de Danielkgr; no hay datos de otros motores ni de otras GPU. El autor ofrece `./run.sh official-4bit` como punto intermedio entre ambos: mantiene las mejoras de decodificación especulativa pero sirve el tronco de 4 bits original, con aproximadamente un 8 % menos de velocidad.

## Limitaciones y advertencias

- Proyecto no oficial y experimental, probado en una sola máquina; el autor no está afiliado a Meta, OBLITERATUS, Danielkgr, radiance ni AMD, y los parches no se han enviado a radiance.
- La recuantización aleja el modelo del de precisión completa: la divergencia KL frente a 8 bits sube de 0,0139 a 0,0242 y la coincidencia top-1 baja del 97,06 % al 96,18 %.
- Solo se ha validado una tarea de nivel de tarea (la partida de ajedrez con 159 tests), donde ambas configuraciones obtienen 159/159; no hay evaluación de calidad en otros dominios.
- El modelo base solo declara inglés; no hay soporte multilingüe documentado.
- El fine-tune OBLITERATUS no funciona correctamente con radiance stock: sin los dos parches del parser, toda la respuesta cae en el campo de razonamiento y no se detecta ninguna llamada a herramientas.
- Con thinking activado, casi todas las respuestas de BetterBench se cortan mientras el modelo sigue pensando, por lo que esa métrica mide velocidad de razonamiento y no calidad.
- Las cifras muestreadas corresponden a una semilla; entre tres semillas las ganancias varían unos pocos puntos.
- Las categorías de BetterBench varían entre un 20 y un 40 % de una pasada a otra, lo que limita la comparabilidad de esa métrica.
- La entrada de vídeo la declara el modelo base pero no se ha verificado en este repositorio; la de imagen solo se comprobó con dos imágenes pequeñas.
- No se distribuyen pesos: hay que obtenerlos de los repositorios públicos y convertirlos según docs/CONVERT.md.
- La licencia Apache 2.0 cubre el modelo base y el repositorio; no hay advertencias adicionales de uso comercial en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spizzerp/muse-glimmer-1.5-r9700-radiance
- Código fuente e incidencias: https://github.com/Spizzerp/muse-glimmer-1.5-r9700-radiance
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fine-tune OBLITERATUS: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Archivo IQ4R de Danielkgr: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ4R-Radiance
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
