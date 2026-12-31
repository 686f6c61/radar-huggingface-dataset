# REDMOONSTUDIO/Eclipse-V1-beta

## Resumen
Eclipse V1 beta es un modelo de generacion de texto derivado de Qwen3.8-Flash-Next mediante la tecnologia propietaria Moonpack (cuantizacion/compresion) de REDMOON Studio, un estudio frances. Se distribuye como pesos abiertos con el objetivo declarado de ejecutar un modelo de gran tamano en equipos personales: 177.000 millones de parametros comprimidos en 64,5 GB frente a los 354 GB que ocuparian solo las partes retenidas del modelo original.

La relevancia de esta version radica en su enfoque extremo de reduccion de huella: el autor afirma que puede ejecutarse en un Mac con 8 GB de memoria y que incluye un "science pack" (pack de ciencias) que se activa automaticamente en preguntas cientificas. Es una beta con soporte exclusivamente textual, interfaz en frances y su propio programa de ejecucion, sin compatibilidad con Transformers, Ollama o LM Studio.

No se dispone en la informacion proporcionada de datos sobre arquitectura interna, longitud de contexto oficial, parametros activos ni regimen de entrenamiento del modelo base; todo ello se marca como no disponible en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado del base Qwen3.8-Flash-Next; la model card no describe la arquitectura) |
| Parametros totales | 177.000 millones (125.700 millones del modelo + 51.200 millones de la tabla de palabras, embedding n-gram) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en documentacion; el programa de la app limita la conversacion a 8.192 tokens |
| Tipos de cuantizacion | Formato compreso propietario Moonpack (64,5 GB en total; 58,6 GB sin el pack de ciencias); no se listan metodos estandar como GGUF o GPTQ |
| Idiomas soportados | Ingles y frances (menu de la app en frances) |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | No disponible (formato propietario del programa Eclipse; no compatible con Transformers, Ollama ni LM Studio) |

## Arquitectura y entrenamiento
No se proporciona informacion sobre la arquitectura del modelo base ni del proceso de compresion Moonpack mas alla de que se aplica sobre Qwen3.8-Flash-Next como relacion de cuantizacion. La model card menciona una tecnologia propia denominada "Moonpack + Sunshine", pero Sunshine no esta incluida en esta beta y no se detallan sus fundamentos. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO.

El autor incluye un "science pack" que se activa ante preguntas cientificas para aproximar el comportamiento del modelo original. Segun sus propias mediciones, Eclipse tiende a generar respuestas con mas tokens de pensamiento (aproximadamente un 22 % mas que el original en GPQA), lo que impacta en el rendimiento cuando se imponen limites de longitud. No hay detalles publicados sobre tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto y conversacion de multiples turnos en ingles y frances.
- Razonamiento con modo de pensamiento configurable mediante comandos: /direct (respuesta inmediata), /reflechir (razonamiento breve) y /max (razonamiento extenso, mas de 20 minutos en equipos pequenos).
- Matematicas y tareas aritmeticas de varios pasos (GSM8K evaluado).
- Generacion y comprobacion de codigo (HumanEval evaluado).
- Conocimiento cientifico de nivel alto (GPQA Diamond evaluado con el science pack).
- Seguimiento de instrucciones complejas (IFBench evaluado).
- Ejecucion offline y almacenamiento local de conversaciones (modo /prive para no guardar).
- No dispone de vision: la beta es solo texto, aunque el original si lee imagenes.
- No consta soporte de tool calling, function calling ni uso como agente mas alla del razonamiento en texto de la propia app.

## Casos de uso
- Asistencia cientifica local: gracias al science pack, que se activa automaticamente ante preguntas de ciencia, el modelo puede resolver problemas de fisica, quimica o biologia en un equipo sin conexion y sin enviar datos a terceros.
- Apoyo al estudio personal: con GSM8K y HumanEval alrededor del 97 %, resulta adecuado para hacer preguntas de matematicas y programacion en un entorno domestico, aunque con esperas de varios segundos por respuesta.
- Entorno privado para profesionales: el modelo funciona completamente offline y las conversaciones se guardan solo en local, por lo que encaja en entornos donde no se pueden externalizar datos (redaccion de informes confidenciales, borradores internos).
- Generacion de codigo en escritorio: HumanEval se mantiene en 97,0, por lo que puede usarse en un Mac o PC con GPU de 8 GB para redactar funciones cortas o explicar fragmentos, sin servicios en la nube.
- Seguimiento de instrucciones en tareas administrativas: el resultado de IFBench (79,7) sugiere que puede atender consignas estructuradas para redactar correos o resumir documentos en ingles o frances.
- Prototipado de investigacion sobre compresion extrema: el modelo sirve para evaluar en primera mano la tecnica Moonpack, comparando sus resultados con Qwen3.8-Flash-Next en pruebas controladas.
- Uso educativo en francais y english: la interfaz francesa y el soporte bilingue lo hacen util en aulas o talleres francofonos donde se quiera mostrar un LLM grande ejecutado localmente.

## Benchmarks y rendimiento
Los resultados publicados por el autor comparan Eclipse beta con el modelo original bajo los mismos ajustes. Las diferencias se expresan en puntos con un margen de error del 95 %.

| Benchmark | Original | Eclipse beta | Diferencia |
|---|---|---|---|
| GPQA Diamond (198 preguntas) | 90,9 | 91,4 | +0,5 ± 2,2 |
| GSM8K con pensamiento (1.319) | 97,9 | 97,3 | -0,6 ± 0,6 |
| HumanEval (164) | 97,0 | 97,0 | 0,0 ± 2,4 |
| IFBench (300) | 80,3 | 79,7 | -0,7 ± 3,8 |

En GPQA Diamond, con limite de 32.768 tokens de pensamiento en lugar de 131.072, el original obtuvo 82,3 y Eclipse 77,3, debido a que Eclipse piensa mas tokens (un 22 % mas) y mas respuestas quedaron cortadas. El propio autor advierte que ninguna puntuacion demuestra superioridad y que las pruebas son pequenas y ejecutadas una sola vez en servidores alquilados.

Ademas, se reportan tasas de velocidad aproximadas en palabras (tokens) por segundo: 2,7-3 en un Mac M1 con 8 GB (2,5 en ciencia), 3,6-6,6 en un T4 de 16 GB con Windows, 8,9-10,2 en RTX A4000 con abundante memoria libre, y 1,1 en modo solo procesador.

## Requisitos de hardware
- Disco: 70 GB libres recomendados (descarga de aproximadamente 65 GB); el modelo ocupa 64,5 GB con el pack de ciencias y 58,6 GB sin el.
- Almacenamiento: se recomienda SSD interno rapido porque el modelo se lee desde disco mientras se ejecuta.
- Mac: chip Apple M1 o posterior con 8 GB de memoria y macOS 14 o superior (probado en M1, 8 GB, macOS 27).
- Windows: tarjeta NVIDIA con 8 GB de VRAM y 16 GB de RAM (probado con NVIDIA T4 de 16 GB y 34 GB de RAM; no probado en un PC de 16 GB).
- Linux: mismas condiciones que Windows (probado con T4 y RTX A4000 de 16 GB).
- Graficas AMD o Intel: deberian funcionar pero no se han probado.
- Sin GPU: procesador de 2013 o posterior con AVX2; funciona pero lento (aproximadamente 1,1 tokens/s).
- Opciones de despliegue: exclusivamente el programa propio de Eclipse; segun la model card no funciona con Transformers, Ollama ni LM Studio.
- Latencia y throughput aproximados: ver la tabla de palabras por segundo del autor; con /max una respuesta puede tardar 20 minutos o mas.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base:

| Aspecto | Qwen3.8-Flash-Next (original) | Eclipse V1 beta |
|---|---|---|
| Tamano | 360 GB de descarga completa; 354 GB en las partes retenidas | 64,5 GB con pack; 58,6 GB sin pack |
| Parametros | 125.700 millones mas tabla de palabras | 177.000 millones equivalente (mismo desglose) |
| Vision | Si lee imagenes | Solo texto |
| GPQA Diamond | 90,9 | 91,4 |
| HumanEval | 97,0 | 97,0 |
| Contexto | No disponible | No disponible |
| Licencia | qwen-community-1.0 | qwen-community-1.0 |
| Disponibilidad | Hugging Face | Hugging Face (beta, 0 descargas al momento de la ficha) |

## Limitaciones y advertencias
- Es una beta: el autor no garantiza el comportamiento final y anuncia una version completa con Sunshine.
- Rendimiento lento en equipos pequenos, especialmente en modo /max (mas de 20 minutos por respuesta).
- Solo texto: no conserva la capacidad de vision del modelo original.
- Limites de pensamiento reducidos en la aplicacion: 3.500 tokens por respuesta y 8.192 por conversacion, lo que puede cortar preguntas dificiles.
- Riesgo de alucinacion: la model card recomienda verificar hechos importantes y no confiar en el para decisiones medicas, legales o financieras.
- Aparecen pequenos errores que el original no comete, por ejemplo en detalles de ortografia francesa.
- Dependencia de software propietario: no es compatible con Transformers, Ollama ni LM Studio; el codigo de Moonpack y del programa no se publica.
- Licencia qwen-community-1.0: existen restricciones de uso comercial asociadas a la licencia community de Qwen; deben revisarse antes de desplegar en produccion.
- No hay datos publicados de sesgos ni de composicion del dataset de entrenamiento.
- Los benchmarks publicados son pequenos, ejecutados una sola vez y por el propio autor, por lo que su robustez estadistica es limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/REDMOONSTUDIO/Eclipse-V1-beta
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Script de instalacion macOS/Linux: https://huggingface.co/REDMOONSTUDIO/Eclipse-V1-beta/resolve/main/install.sh
- Script de instalacion Windows: https://huggingface.co/REDMOONSTUDIO/Eclipse-V1-beta/resolve/main/install.ps1
- Licencia: LICENSE (referenciada en la model card del repositorio)
