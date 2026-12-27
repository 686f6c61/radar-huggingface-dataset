# Xylolabs/medgemma-2-E4B-it-tt-model

## Resumen

`Xylolabs/medgemma-2-E4B-it-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo medico `google/medgemma-2-E4B-it` en un unico chip Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero, sino de una adaptacion del checkpoint de Google a un formato optimizado (`bfp8`, formato de bloque de punto flotante de 8 bits) junto con las herramientas de servicio necesarias para su inferencia.

El bundle apunta a los pesos empaquetados en `bfp8-packed/` del repositorio `Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix` (commit `510c7a0edff3`) y se sirve mediante `tt-model`, la herramienta de gestion de modelos de Tenstorrent (`tt-model-manager`), sobre Linux x86-64 con un chip Blackhole. El servidor HTTP aplica la plantilla de chat Gemma del checkpoint y carga y precalienta el modelo antes de aceptar peticiones.

Su relevancia radica en que ofrece una via de ejecucion de un modelo medico de ~4B parametros (E4B) sobre hardware especializado de Tenstorrent (arquitecturas Blackhole/P150/QuietBox2) en lugar de GPU tradicional, con soporte de tool calling y actualizaciones recientes en el formato de resultados de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; tags `gemma4`) |
| Parametros totales | ~4B (denominacion E4B del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits, empaquetado `bfp8-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (pesos); scripts y servidor Apache-2.0 |
| Formato de pesos | bundled Tenstorrent (bfp8-packed), servido via `tt-model` |

## Arquitectura y entrenamiento

El modelo subyacente es `google/medgemma-2-E4B-it`, un modelo medico de Google con la etiqueta `gemma4`, ajustado para instrucciones (variante `-it`). La model card de este bundle no detalla la arquitectura interna (transformer, atencion, capas) ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o si se aplico RLHF/DPO; toda esa informacion corresponde al modelo base y no se reproduce aqui.

La contribucion tecnica de este bundle es la conversion y empaquetado de los pesos a `bfp8` (block floating point de 8 bits) para su ejecucion en hardware Tenstorrent, junto con los kernels y el runner (`tensix-runner`, `tensix-kernels`) que permiten servirlo mediante `tt-model`. El paquete fija versiones concretas de dependencias (TT-NN 0.83.0 y SFPI 7.96.0 mediante `install.sh`) y la ultima actualizacion (2026-12-27) corrige el formato de resultados de herramientas, mejora los errores ante peticiones invalidas y conserva las etiquetas de herramienta en las respuestas.

## Capacidades

- Generacion de texto y chat multi-turno con la plantilla de chat Gemma del checkpoint.
- Soporte de tool calling / function calling (hay una opcion `--no-tools` en `tt-model check` que permite desactivarlo).
- Ejecucion de agentes y encadenamiento de pasos, con devolucion de resultados de herramientas en el formato propio del modelo.
- Capacidades medicas derivadas del modelo base MedGemma (dominio sanitario), segun lo que ofrezca `google/medgemma-2-E4B-it`.
- Idiomas soportados: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al paciente automatizada: el modelo puede gestionar conversaciones de caracter sanitario multi-turno sobre un chip Blackhole, sirviendose via HTTP con la plantilla de chat aplicada por el servidor.
- Asistente clinico con herramientas: gracias al soporte de tool calling, puede invocar funciones (p. ej. consulta de calculadoras clinicas o bases de datos) y devolver los resultados en el formato esperado por el modelo.
- Documentacion clinica asistida: generacion y resumen de texto medico como apoyo a profesionales sobre hardware de bajo consumo dedicado.
- Evaluacion rapida de calidad de respuestas: mediante `tt-model check --no-tools "..."` se pueden lanzar comprobaciones de inferencia sin herramientas para validar el despliegue.
- Despliegue en entornos con hardware Tenstorrent: integracion en nodos con Blackhole/P150/QuietBox2 donde no se disponga de GPU NVIDIA, usando el bundle y `tt-model serve --port 20000`.
- Prototipado de agentes de codigo con instrucciones: el flujo de "quickstart con agentes" permite que un agente de programacion ejecute el bundle via `tt-model pull` y `tt-model serve` para incorporar el modelo a un pipeline de desarrollo.
- Inferencia local de dominio medico en cuantizacion bfp8 de 8 bits para reducir huella de memoria frente a pesos en mayor precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (etiquetas `blackhole`, `p150`, `quietbox2`).
- Sistema operativo: Linux x86-64.
- Software: `tt-model` (tt-model-manager), con TT-NN 0.83.0 y SFPI 7.96.0 instalados por `install.sh`.
- VRAM/consumo estimado: no disponible (modelo de ~4B en bfp8; el requisito especifico de memoria del chip no se detalla).
- GPU NVIDIA: no es el hardware objetivo; no se indica compatibilidad con CUDA.
- Opciones de despliegue: servidor HTTP de `tt-model` (`tt-model serve --port 20000`) con `tensix-runner` y `tensix-kernels`; no se documenta vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-tt-model | ~4B (E4B) | no disponible | Tenstorrent Blackhole (bfp8) | HAI-DEF Terms (Apache-2.0 scripts) | HF (bundle) |
| google/medgemma-2-E4B-it | ~4B (E4B) | no disponible | GPU/CPU estandar | HAI-DEF Terms | HF |
| Modelos Gemma 4 base | no disponible | no disponible | GPU/CPU estandar | Gemma terms | no disponible |

## Limitaciones y advertencias

- El bundle es un proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los pesos se rigen por los Health AI Developer Foundations Terms of Use; las restricciones de la Seccion 3.2, incluida la Prohibited Use Policy, aplican a todo uso o redistribucion. Es necesario revisar dichas clausulas antes de un uso comercial.
- El bundle solo cubre Blackhole y Linux x86-64; no se indica soporte para otros aceleradores ni para Windows o macOS.
- La model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento, por lo que esas especificaciones no pueden verificarse en esta fuente.
- Como modelo de dominio sanitario y de uso informativo, presenta riesgo de alucinacion y no debe sustituir el criterio medico profesional; no hay datos de benchmarks para cuantificar su rendimiento tras la cuantizacion bfp8.
- La cuantizacion bfp8 de 8 bits puede introducir perdida de precision frente a pesos en mayor precision; no se aportan metricas de degradacion.
- El paquete se actualiza frecuentemente (ultima entrada de changelog el 2026-12-27); conviene fijar la version del bundle para despliegues reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-tt-model
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Pesos empaquetados: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix/tree/510c7a0edff31fdee87bba4c855b42022d90be28/bfp8-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
