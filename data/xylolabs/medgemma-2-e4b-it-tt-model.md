# Xylolabs/medgemma-2-E4B-it-tt-model

## Resumen

`Xylolabs/medgemma-2-E4B-it-tt-model` es un paquete de despliegue («bundle») publicado por Xylolabs para ejecutar el modelo medico `google/medgemma-2-E4B-it` sobre un unico chip Tenstorrent Blackhole. No se trata de un modelo nuevo: es una redistribucion cuantizada y empaquetada del checkpoint instructivo de MedGemma 2 (familia Gemma 4 de Google), orientada al hardware de Tenstorrent en lugar de a GPU convencionales.

El interes practico esta en la capa de tooling: el bundle se integra con `tt-model-manager` (`tt-model`), `tensix-runner` y `tensix-kernels`, expone un servidor HTTP con la plantilla de chat de Gemma, aplica cuantizacion bfp8 y se distribuye como modelo de texto para chat. La ficha apunta a un publico muy concreto: desarrolladores que quieren evaluar inferencia de modelos medicos sobre aceleradores Blackhole sin pasar por CUDA.

El repositorio es muy reciente (creado el 2026-12-20 y actualizado el 2026-12-29), con 0 descargas y 0 likes en el momento de la consulta, y un changelog con correcciones de tool calls y streaming fechadas el 2026-12-30. La licencia de los pesos es la Health AI Developer Foundations Terms of Use de Google, con restricciones de uso de la seccion 3.2 y una politica de usos prohibidos; los scripts y el servidor del bundle son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun el tag `gemma4`); arquitectura interna detallada no disponible |
| Parametros totales | no disponible (la nomenclatura «E4B» sugiere 4B efectivos, sin confirmar en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (formato empaquetado `bfp8-packed/`, con quantizacion GPTQ segun el repositorio `tensix-bfp-gptq`) |
| Idiomas soportados | no disponible |
| Licencia | Pesos: Health AI Developer Foundations Terms of Use (equivalente a `other`); scripts y servidor: Apache-2.0 |
| Formato de pesos | no disponible (bundle propio para `tt-model`: `bfp8-packed/` referenciado en `Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix`) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/medgemma-2-E4B-it`, un modelo de la familia Gemma 4 especializado en dominio medico. La informacion proporcionada no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico verificable a partir de los tags y del README es que se trata de un modelo causal de generacion de texto (pipeline `text-generation`) con plantilla de chat propia de Gemma, que admite tool calls con tipos de argumento preservados y streaming.

La aportacion de Xylolabs no es de entrenamiento sino de compilacion y cuantizacion: los pesos se empaquetan en bfp8 para ejecutarse en un unico chip Blackhole mediante kernels Tensix (`tensix-kernels`, `tensix-runner`), e `install.sh` fija las versiones de TT-NN 0.83.0 y SFPI 7.96.0. El bundle se distribuye a traves de `tt-model-manager` con cache y catalogo de modelos (`tt-model-cache`, `tt-model-catalog`).

## Capacidades

- Generacion de texto y conversacion multi-turno en contexto de chat mediante plantilla Gemma.
- Tool calling / function calling: el changelog indica que los argumentos de las tool calls conservan sus tipos.
- Streaming de respuestas, con listas preservadas y ocultacion de cadenas de parada.
- Razonamiento matematico basico (el README usa «What is 17 * 24?» como comprobacion de salud).
- Orientacion a dominio sanitario por herencia del modelo base MedGemma 2.
- Capacidades multimodales, de vision o de audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento extenso («thinking mode»): no disponible en la informacion proporcionada.

## Casos de uso

- **Punto de partida para portar modelos medicos a aceleradores Blackhole:** el bundle permite levantar un servidor HTTP con `tt-model serve` y validar el checkpoint base sobre hardware Tenstorrent sin reescribir kernels.
- **Evaluacion de cuantizacion bfp8 frente al original:** permite comparar respuestas del checkpoint cuantizado en bfp8 con `google/medgemma-2-E4B-it` en precision completa para medir degradacion de calidad en tareas clinicas.
- **Prototipos de asistencia clinica en local:** adecuado para entornos con requisitos de confidencialidad donde interesa ejecutar un modelo medico en un equipo propio, lejos de APIs en la nube, siempre que se respeten las restricciones de la licencia HAI-DEF.
- **Integracion como backend de agentes con tool calling:** el soporte de function calling con tipos de argumento preservados sirve para conectar el modelo a herramientas estructuradas (calculadoras de dosis, consultas a bases de farmacologia) en flujos multi-paso.
- **Generador de borradores de texto clinico:** redaccion asistida de resumenes y notas a partir de apuntes del profesional, con revision humana obligatoria.
- **Banco de pruebas de infraestructura de inferencia:** el servidor permite medir latencia, throughput y comportamiento de streaming en Blackhole cuando se dispone de una sola unidad, como referencia de capacidad para planificar despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones clinicas para este bundle cuantizado.

## Requisitos de hardware

- **VRAM estimada:** no disponible. El destino es un chip Tenstorrent Blackhole, no una GPU NVIDIA; la huella efectiva depende del empaquetado bfp8, cuyo tamano exacto no figura en la informacion proporcionada.
- **GPU recomendadas:** el bundle esta pensado para un unico chip Blackhole (etiquetado `blackhole` y `p150`), en plataforma x86-64 Linux. No se documenta soporte para A100, H100 ni similares.
- **Consumer GPU:** no disponible; no hay indicacion de ejecucion en RTX 4090 u otras GPU de consumo.
- **Opciones de despliegue:** `tt-model pull ... --with-weights` y `tt-model serve ... --port 20000` mediante `tenstorrent/tt-model-manager`. Las dependencias son TT-NN 0.83.0 y SFPI 7.96.0, instaladas por `install.sh`, con `tensix-runner` y `tensix-kernels` en commits fijados. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/medgemma-2-E4B-it-tt-model` | no disponible (base E4B) | no disponible | HAI-DEF Terms of Use (pesos) / Apache-2.0 (scripts) | 1 chip Tenstorrent Blackhole | HF, 0 descargas |
| `google/medgemma-2-E4B-it` | no disponible (nominado E4B) | no disponible | HAI-DEF Terms of Use | GPU convencional | HF (base del bundle) |
| `Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix` | no disponible | no disponible | no disponible | Tenstorrent Tensix | HF (origen de los pesos `bfp8-packed/`) |

Los tres elementos son en realidad la misma familia de artefactos: checkpoint original, repositorio de compilacion Tensix y bundle listo para `tt-model`. No se han documentado en la informacion disponible modelos comparables de otro desarrollador con la misma tarea y licencia.

## Limitaciones y advertencias

- Uso exclusivamente sobre hardware Tenstorrent Blackhole en x86-64 Linux; no es portable a CUDA sin recurrir al checkpoint base.
- Al ser una cuantizacion bfp8, la calidad de las respuestas puede diferir respecto al modelo en precision completa; no se publican curvas de degradacion.
- La licencia HAI-DEF impone restricciones en la seccion 3.2 y una politica de usos prohibidos que aplican a cualquiera que use o redistribuya los pesos; no es una licencia permisiva para uso arbitrario.
- Modelo de dominio medico: no sustituye juicio clinico, es previsible riesgo de alucinacion en afirmaciones diagnosticas y requiere revision humana en cualquier producto.
- Sesgos conocidos, idiomas soportados y longitud de contexto no documentados en la informacion disponible.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes y changelog activo en las ultimas fechas: la API y el empaquetado pueden cambiar sin aviso, por lo que conviene fijar versiones de `install.sh` y de los repositorios de kernels.
- El modelo base puede generar codigo o contenido no solicitado; en un bundle cuantizado y con tool calling, revisar siempre los argumentos de las funciones antes de ejecutarlas.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-tt-model
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Repositorio de pesos Tensix (bfp8-packed): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix/tree/510c7a0edff31fdee87bba4c855b42022d90be28/bfp8-packed
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
