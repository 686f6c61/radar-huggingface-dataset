# ryugyosoft/Hy4.1-flash-DFly2.1-GGUF

## Resumen
Hy4.1-flash-DFly2.1-GGUF no es un modelo conversacional completo, sino un "drafter" (modelo auxiliar de prediccion) extraido del modelo Hy4.1-flash de Tencent y empaquetado en GGUF para decodificacion especulativa. Tiene 852.115.240 parametros (aproximadamente 852 M), se distribuye en un repositorio de 0,9 GB y esta cuantizado a Q8_0. Su unica funcion es adivinar hasta 7 tokens por delante para que el modelo principal los verifique, acelerando la inferencia sin alterar el contenido generado.

El uso previsto es la aplicacion cliente onwx-dash 2.13 o superior sobre Ryzen AI Max+ 395 con Ubuntu, donde se empareja con el GGUF IQ4_XS de Hy4.1-flash publicado por Xylolabs. La model card declara que no hubo entrenamiento adicional: el drafter es el que ya venia dentro de Hy4.1-flash, solo extraido, convertido a GGUF y cuantizado a Q8_0. La relevancia practica esta en el perfiles de hardware modesto: los incrementos medidos van de 16 a 45 tok/s en un unico equipo segun el dominio, y hasta 54 tok/s con dos equipos conectados por USB4.

La licencia es la Tencent Hy License 1.0, derivada de Apache 2.0 con clausulas adicionales para grandes negocios de modelo como servicio. No hay pipeline, idiomas ni campos de metadatos adicionales declarados en el Hub.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (DFly2.1) extraido de Hy4.1-flash; no disponible el detalle de capas internas |
| Parametros totales | 852.115.240 (~852 M) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (tambien etiquetado en el Hub como quantized:hy4.1-flash) |
| Idiomas soportados | No disponibles en metadatos; la model card muestra ejemplos en ingles y japones |
| Licencia | Tencent Hy License 1.0 (basada en Apache 2.0 con terminos extra, seccion 10) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El componente es un drafter DFly2.1 que se encontraba dentro de tencent/Hy4.1-flash y que el autor del repositorio ha separado, convertido a GGUF y cuantizado a Q8_0. Segun la model card, predice hasta 7 tokens por delante y el modelo principal (el GGUF IQ4_XS de Xylolabs/Hy4.1-flash) se encarga de verificarlos; la salida final es responsabilidad del modelo principal, de modo que el drafter solo afecta a la velocidad y no al contenido. No se proporciona informacion sobre numero de capas, atencion, datos de preentrenamiento, RLHF/DPO ni otros detalles de arquitectura del componente.

No se realizo ningun entrenamiento adicional en este repositorio: los pesos son una extraccion y transformacion del original. La model card tampoco documenta el proceso de entrenamiento del drafter dentro de Hy4.1-flash, por lo que esa informacion queda como no disponible.

## Capacidades
- Decodificacion especulativa: propone hasta 7 tokens que el modelo principal verifica, reduciendo el coste de generacion.
- Aceleracion de generacion autoregresiva con el modelo principal Hy4.1-flash en formato GGUF (IQ4_XS de Xylolabs).
- Integracion automatica con onwx-dash 2.13 o superior: la descarga del modelo principal arrastra el drafter, sin instalacion manual.
- No es un modelo conversacional: la model card indica explicitamente que no puede mantener una conversacion por si solo.
- Sin datos declarados sobre tool calling, agentes, vision, audio, modo de razonamiento ni capacidades multilingues propias.
- Incluye ejemplos de uso con dominios de codigo, matematicas y texto en ingles y japones mediante el modelo principal.

## Casos de uso
- Generacion de codigo local asistida: emparejar este drafter con el GGUF IQ4_XS de Hy4.1-flash en onwx-dash para elevar el rendimiento de unos 17 tok/s a 33-45 tok/s en un Ryzen AI Max+ 395, util en asistentes de programacion sin GPU dedicada.
- Resolucion de problemas matematicos en local: en la medicion del autor se alcanzan unos 39 tok/s (un equipo) y 48 tok/s (dos equipos), lo que resulta adecuado para flujos interactivos de razonamiento numerico.
- Redaccion de texto en ingles en equipos de escritorio: mejora de 17 a 20 tok/s en un equipo y 21 a 29 tok/s en dos equipos, suficiente para borradores y edicion asistida.
- Generacion de texto en japones en local: 16 tok/s en un equipo y 22 tok/s con dos equipos, pensado para aplicaciones en japones ejecutadas en hardware de escritorio.
- Configuracion de un segundo nodo por USB4: el escenario de dos equipos (54 tok/s en codigo) sirve para demostraciones o desarrollo con dos maquinas Ryzen AI Max+ 395 interconectadas.
- Evaluacion y pruebas de decodificacion especulativa en GGUF: como material de investigacion para medir tasas de aceptacion, longitud de ventana de prediccion y latencia con y sin drafter.
- Empaquetado en un cliente de escritorio sin intervencion del usuario: onwx-dash gestiona la descarga y emparejamiento del drafter y del modelo principal, por lo que sirve de ejemplo de distribucion de artefactos de aceleracion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo publica mediciones de velocidad en Ryzen AI Max+ 395, Ubuntu y onwx-dash 2.13 con temperatura 0:

| Escenario | Sin drafter (1 equipo) | Con drafter (1 equipo) | Con drafter (2 equipos, USB4) |
|---|---|---|---|
| Generacion general | ~17 tok/s | No disponible | ~21 tok/s |
| Codigo | No disponible | ~33-45 tok/s | ~54 tok/s |
| Matematicas | No disponible | ~39 tok/s | ~48 tok/s |
| Texto en ingles | No disponible | ~20 tok/s | ~29 tok/s |
| Texto en japones | No disponible | ~16 tok/s | ~22 tok/s |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,9 GB y los pesos son 852 M de parametros en Q8_0, aproximadamente 0,85 GB en memoria.
- GPU recomendadas: no consta ninguna GPU en las pruebas del autor; las mediciones se hicieron en Ryzen AI Max+ 395 con Ubuntu, es decir, una APU con memoria unificada.
- Cabida en GPU consumer: probable por tamano, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: onwx-dash 2.13 o superior (escenario oficial) y, en principio, cualquier motor GGUF compatible con decodificacion especulativa; el autor no documenta otras integraciones.
- Latencia y throughput: segun la tabla anterior, la ganancia va de 1,2x a 2,6x dependiendo del dominio y del numero de equipos; el codigo es el dominio con mayor beneficio. No hay datos de latencia en milisegundos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-DFly2.1-GGUF (este) | 852 M | No disponible | Drafter de decodificacion especulativa | Tencent Hy License 1.0 | GGUF en Hugging Face |
| tencent/Hy4.1-flash | No disponible en esta informacion | No disponible | Modelo principal conversacional | No disponible en esta informacion | Hugging Face |
| Xylolabs/Hy4.1-flash-GGUF (IQ4_XS) | No disponible en esta informacion | No disponible | Modelo principal cuantizado para uso con el drafter | No disponible en esta informacion | Hugging Face |

No se dispone de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias
- No es usable de forma autonoma: la model card senala que no puede conversar por si solo y que solo sirve como acelerador junto al modelo principal.
- Dependencia fuerte de onwx-dash 2.13 o superior; no se documenta compatibilidad con otros motores de inferencia.
- El contenido de las respuestas lo decide el modelo principal; el drafter solo cambia la velocidad, y no se han publicado tasas de aceptacion ni riesgos de degradacion de calidad.
- Sesgos: no hay informacion publicada.
- Riesgo de alucinacion: no se documenta, pero hereda las caracteristicas del modelo principal Hy4.1-flash al que acompana.
- Idiomas: los metadatos no declaran idiomas soportados; solo hay ejemplos en ingles y japones.
- Licencia: Tencent Hy License 1.0, basada en Apache 2.0 con clausulas adicionales para grandes negocios de modelo como servicio (seccion 10); conviene revisar el archivo LICENSE y NOTICE antes de uso comercial.
- Metadatos pobres en el Hub: 0 descargas, 0 likes, sin pipeline declarado, creado y actualizado el 2026-12-27 con apenas once segundos de diferencia.
- Las cifras de rendimiento proceden de un unico entorno (Ryzen AI Max+ 395, Ubuntu) y no se han replicado de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/ryugyosoft/Hy4.1-flash-DFly2.1-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Cliente onwx-dash: https://huggingface.co/ryugyosoft/onwx-dash
- GGUF del modelo principal (IQ4_XS): https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Licencia y avisos: archivos LICENSE y NOTICE dentro del repositorio
