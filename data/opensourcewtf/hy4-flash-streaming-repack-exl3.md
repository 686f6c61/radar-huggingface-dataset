# OpensourceWTF/Hy4-Flash-streaming-repack-exl3

## Resumen

Hy4-Flash es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el Tencent Hy Team. Cuenta con 220 000 millones de parametros totales, de los cuales 64 000 millones corresponden a tablas de busqueda Engram, y activa aproximadamente 12 000 millones por token. Su ventana de contexto alcanza el millon de tokens e incorpora un modelo borrador DFly2 de 850 millones de parametros para decodificacion especulativa, asi como un codificador de vision para imagenes.

El repositorio que nos ocupa, OpensourceWTF/Hy4-Flash-streaming-repack-exl3, no contiene el modelo original ni una nueva cuantizacion, sino un reempaquetado de tres cuantizaciones EXL3 realizadas por turboderp (sc_2.00bpw, sc_2.50bpw y sc_3.00bpw) para poder ejecutarlas con mlx-serve sobre silicio de Apple. El reempaquetado reorganiza los tensores en nuevos ficheros y descodifica tres grupos de tensores a fp16, conservando todos los valores de peso que emplea exllamav3.

La relevancia de este repositorio es acotada pero practica: permite ejecutar un modelo MoE de 220 000 millones de parametros en equipos Mac con GPU de clase M5 y 128 GB de memoria unificada, algo que hasta ahora requeria hardware NVIDIA profesional. El repositorio esta vacio en el momento de la consulta (0,0 GB, 0 descargas) y las ramas con los pesos se estaban subiendo, por lo que debe considerarse un artefacto en estado temprano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con tablas de busqueda Engram y codificador de vision; decodificacion especulativa con DFly2 |
| Parametros totales | 220 000 millones (64 000 millones en tablas Engram) |
| Parametros activos | Aproximadamente 12 000 millones por token |
| Longitud de contexto | 1 000 000 de tokens |
| Tipos de cuantizacion | EXL3 en variantes sc_2.00bpw, sc_2.50bpw y sc_3.00bpw (serie autoclibrada, codebook MUL1); tabla Engram a 8 bits (EXL3 trellis, K 8) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia propia de Tencent, etiquetada como "other") |
| Formato de pesos | EXL3 reempaquetado para mlx-serve; fichero Engram en safetensors (ngram_embedding.safetensors, 64 680 645 120 bytes) |

## Arquitectura y entrenamiento

Hy4-Flash emplea una arquitectura transformer con mezcla de expertos en la que se activan unos 12 000 millones de parametros por token sobre un total de 220 000 millones. Una parte sustancial del modelo (64 000 millones) corresponde a tablas de busqueda Engram: cuatro capas leen filas de una tabla grande mediante hash de n-gramas, un mecanismo de memoria asociativa que complementa el calculo denso del transformer. El modelo incorpora ademas un codificador de vision para el procesamiento de imagenes y un modelo borrador DFly2 de 850 millones de parametros que habilita decodificacion especulativa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO) empleadas por Tencent. Respecto a este repositorio concreto, el trabajo realizado por OpensourceWTF consiste en un reempaquetado: los tensores se han movido a nuevos ficheros y tres grupos de tensores se han descodificado a fp16, manteniendo intactos los valores de peso que usa exllamav3. Las cuantizaciones originales fueron producidas por turboderp con exllamav3 en formato EXL3, con tamanos de bits por peso variables por capa y tipo de tensor. El reempaquetado se ejecuta mediante dos plugins de mlx-serve: `hy4f` (modelo) y `turboexl3_hy4f` (pesos EXL3 sobre kernels Metal de turboexl3).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) activable.
- Procesamiento de imagenes mediante el codificador de vision integrado.
- Generacion de escenas voxel y contenido 3D a partir de prompts fijos, segun la demostracion incluida en la model card.
- Decodificacion especulativa con el modelo borrador DFly2 de 850 millones de parametros, orientada a reducir la latencia.
- Contexto de hasta 1 000 000 de tokens para conversaciones y documentos extensos.
- Servicio mediante API HTTP compatible con OpenAI a traves de mlx-serve.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: con una ventana de 1 000 000 de tokens, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sobre un Mac con 128 GB de memoria unificada, sin depender de servicios en la nube.
- Asistencia creativa 3D: la demostracion de la model card muestra la generacion de escenas voxel a partir de prompts fijos, un caso util para prototipado rapido de contenido volumetrico en estudios pequenos.
- Procesamiento de imagenes con descripcion textual: el codificador de vision permite tareas de captioning o analisis de imagenes combinadas con generacion de texto en el mismo flujo.
- Investigacion en cuantizacion: el repositorio sirve como banco de pruebas para comparar las variantes sc_2.00bpw, sc_2.50bpw y sc_3.00bpw en terminos de calidad de salida y memoria de carga sobre hardware Apple.
- Desarrollo de plugins para mlx-serve: los plugins `hy4f` y `turboexl3_hy4f` son ejemplos practicos para quien quiera integrar modelos MoE cuantizados en EXL3 dentro del ecosistema mlx-serve.
- Inferencia local con requisitos de privacidad: al ejecutarse integramente en un Mac sin conexion externa, es adecuado para entornos donde los datos no pueden salir del equipo, como despachos juridicos o laboratorios.
- Evaluacion comparativa de motores de inferencia: permite contrastar el rendimiento de exllamav3 sobre NVIDIA frente a mlx-serve sobre Apple silicon con los mismos pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las pruebas de velocidad y evaluacion para las variantes sc_2.50bpw y sc_3.00bpw estan en curso sobre la misma pila, y que sc_2.00bpw contiene los resultados completos, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: los packs estan pensados para Macs con GPU de clase M5 y 128 GB de memoria unificada. El fichero Engram adicional ocupa 64,7 GB y debe descargarse aparte desde el repositorio de turboderp.
- GPU compatibles: exclusivamente Macs con GPU de clase M5 segun la model card; los packs no funcionan en otras GPU Apple. Las cuantizaciones originales de turboderp estan pensadas para GPU NVIDIA mediante exllamav3.
- GPU de consumo: no se indica compatibilidad con GPU de consumo NVIDIA ni con Macs de generaciones anteriores a M5.
- Despliegue: mlx-serve con los plugins `hy4f` y `turboexl3_hy4f`, que requieren compilar mlx-serve desde el commit medido por los autores hasta que se fusionen los pull requests ddalcu/mlx-serve#1332 y #1344. Dos perfiles disponibles: por defecto y prefill rapido (con perdida, opcional).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash (este repo, reempaquetado EXL3) | 220 000 millones | ~12 000 millones | 1 000 000 | tencent-hy-license | mlx-serve en Apple M5, previa descarga del fichero Engram |
| Hy4-Flash original (tencent/Hy4-flash) | 220 000 millones | ~12 000 millones | 1 000 000 | tencent-hy-license | Peso completo en Hugging Face |
| Hy4-flash-exl3 (turboderp) | 220 000 millones | ~12 000 millones | 1 000 000 | tencent-hy-license | EXL3 para exllamav3 en NVIDIA |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tenia 0,0 GB y 0 descargas en el momento de la consulta; las ramas con los pesos estaban en proceso de subida, por lo que la disponibilidad efectiva de los ficheros no esta garantizada.
- Requiere descargar por separado el fichero `ngram_embedding.safetensors` (64,7 GB) desde el repositorio de turboderp; sin el, el modelo no funciona.
- Los plugins necesarios estan en revision y dependen de dos pull requests abiertos de mlx-serve; hasta su fusion es necesario compilar desde un commit concreto.
- El perfil de prefill rapido es con perdida y altera la salida del modelo; solo debe usarse de forma opt-in.
- Compatibilidad limitada a Macs con GPU de clase M5; no hay soporte para otras GPU Apple ni para NVIDIA en este repositorio.
- La licencia tencent-hy-license es una licencia propia de Tencent etiquetada como "other"; deben revisarse sus terminos antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo original.
- Al tratarse de un reempaquetado de terceros y no de una cuantizacion nueva, los autores no ofrecen garantias sobre la equivalencia numerica exacta con los pesos de turboderp mas alla de la conservacion de los valores que usa exllamav3.

## Enlaces

- Repositorio del reempaquetado: https://huggingface.co/OpensourceWTF/Hy4-Flash-streaming-repack-exl3
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4-flash
- Cuantizaciones EXL3 de turboderp: https://huggingface.co/turboderp/Hy4-flash-exl3
- exllamav3: https://github.com/turboderp-org/exllamav3
- mlx-serve: https://github.com/ddalcu/mlx-serve
- turboexl3: https://github.com/davidtai/turboexl3
- Plugins de la comunidad: https://github.com/CommunityServe/plugins
- Pull request del plugin turboexl3_hy4f: https://github.com/CommunityServe/plugins/pull/58
- Pull request del plugin hy4f: https://github.com/CommunityServe/plugins/pull/59
- Pull request de mlx-serve #1332: https://github.com/ddalcu/mlx-serve/pull/1332
- Pull request de mlx-serve #1344: https://github.com/ddalcu/mlx-serve/pull/1344
