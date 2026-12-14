# Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-mini-instruct realizada por Xylolabs, orientada especificamente a la ejecucion sobre aceleradores Tenstorrent Tensix (arquitectura NPU con soporte mediante el stack tt-metal y TT-NN). No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint cuantizado y empaquetado en el formato de tiles propio de Tensix, pensado para desplegar Phi-4-mini en hardware Tenstorrent con un coste de memoria reducido.

La innovacion principal reside en el esquema de cuantizacion block-floating-point: las capas MLP se almacenan en bfloat4_b (4 bits en bloque), las capas de atencion en bfloat8_b y el resto de componentes se mantienen en bf16. Segun la model card, la divergencia media medida en KL respecto al modelo BF16 es de 0,0503 sobre 16.312 posiciones de un conjunto de referencia en ingles y coreano.

El modelo base Phi-4-mini-instruct es un transformer denso de Microsoft, de la familia Phi-4, disenado para instrucciones y razonamiento en contextos moderados. Esta version cuantizada es relevante para equipos que ya operan hardware Tenstorrent (por ejemplo, TT-QuietBox 2 con Blackhole) y necesitan ejecutar un modelo de instrucciones compacto sin reentrenar ni reconvertir pesos manualmente. El repositorio ocupa 4,7 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct), cuantizado con block-floating-point y empaquetado en tiles Tensix |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; empaquetado en tiles Tensix (tensix_pack.json, quant4.json) |
| Idiomas soportados | en (segun metadatos); el conjunto de referencia de calibracion incluye ingles y coreano |
| Licencia | MIT (pesos); adaptador bajo Apache 2.0 |
| Formato de pesos | safetensors empaquetado en tiles Tensix; desempaquetable a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4-mini de Microsoft, orientado a instrucciones. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block-floating-point (BFP), donde los valores se agrupan en bloques con un exponente compartido, lo que permite representaciones de 4 y 8 bits con menor perdida que la cuantizacion escalar tradicional. La model card reporta un KL medio de 0,05027 frente al checkpoint BF16, calculado sobre 16.312 posiciones en 16 secuencias de referencia bilingues (ingles y coreano).

El empaquetado se realiza en el formato nativo de Tensix: los pesos se almacenan como bytes de tiles TT-NN (archivos tensix_pack.json y quant4.json) y se cargan mediante tensix-runner. El repositorio incluye unicamente la carpeta bfp4-packed (la carpeta desempaquetada bfp4 fue eliminada el 2026-12-12). Para su uso en Transformers, la herramienta tensix_bfp.packed del proyecto tensix-bfp-gptq permite desempaquetar a un checkpoint bf16, requiriendo Transformers 5.23.0.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del modelo base Phi-4-mini-instruct.
- Razonamiento de multiples pasos y respuesta a instrucciones conversacionales.
- Generacion de codigo y resolucion de problemas matematicos basicos (capacidades del modelo base).
- Soporte de conversaciones multi-turno (dependiente del contexto del modelo base, no documentado aqui).
- Ejecucion en hardware Tenstorrent Tensix mediante tensix-runner (version e4361257 o posterior).
- Capacidad de desempaquetado a bf16 para su uso en el ecosistema Transformers.
- Capacidades multilingues limitadas: los metadatos declaran solo ingles, aunque la calibracion uso referencias en coreano.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue de un modelo de instrucciones compacto sobre NPUs Tensix (por ejemplo, TT-QuietBox 2 con Blackhole) usando tensix-runner, aprovechando el empaquetado nativo de tiles.
- Prototipado en hardware Tenstorrent: validacion de pipelines de inferencia y del stack tt-metal/TT-NN con un modelo ya cuantizado y listo para cargar.
- Generacion de texto en ingles de baja latencia: el uso de bfloat4_b en las capas MLP reduce el ancho de banda de memoria, adecuado para tareas de generacion continua donde la precision absoluta no es critica.
- Asistentes conversacionales en ingles: el modelo hereda la capacidad de seguir instrucciones del Phi-4-mini base, util para chatbots de dominio general en entornos con hardware Tenstorrent.
- Evaluacion de tecnicas de cuantizacion BFP: investigadores pueden comparar el KL reportado (0,0503) frente a otras estrategias de cuantizacion sobre el mismo modelo base.
- Desempaquetado a bf16 para pipelines Transformers: equipos que quieran usar el checkpoint en GPU convencional pueden convertir los tiles a bf16 con tensix_bfp.packed y ejecutar con Transformers 5.23.0.
- Educacion y experimentacion: ejemplo reproducible de cuantizacion post-entrenamiento orientada a hardware especifico, con codigo abierto (tensix-bfp-gptq, Apache 2.0).

## Benchmarks y rendimiento

La model card proporciona una unica metrica de calidad de cuantizacion: la divergencia KL media respecto al checkpoint BF16.

| Metrica | Valor |
|---|---|
| KL medio a BF16 (BFP4) | 0,0502733368136 |
| Posiciones evaluadas | 16.312 |
| Secuencias de referencia | 16 (ingles y coreano) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco hay resultados de rendimiento en Blackhole (TT-QuietBox 2); la model card remite a BENCHMARKS.md para el detalle completo.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (arquitectura Blackhole, por ejemplo TT-QuietBox 2). No esta pensado para GPU convencional en su formato empaquetado.
- VRAM estimada: no aplica en el sentido de GPU; el repositorio ocupa 4,7 GB empaquetado. El requisito de memoria del acelerador dependera del modelo base y del runtime Tensix, no documentado aqui.
- GPU recomendadas: no aplica para el formato empaquetado; para el checkpoint desempaquetado a bf16, el modelo base Phi-4-mini-instruct requiere hardware equivalente a su tamano (no especificado en esta ficha).
- Cabe en GPU de consumo: solo tras desempaquetar a bf16 y dependeria del tamano del modelo base, no confirmado.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para el formato nativo; Transformers 5.23.0 tras desempaquetar con tensix_bfp.packed. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tensix-BFP4-MLP (este) | no disponible | no disponible | BFP4/BFP8 + bf16 | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-mini-instruct (base) | no disponible | no disponible | bf16 original | MIT | GPU/CPU generico |
| Otras cuantizaciones de Phi-4-mini (GGUF, AWQ, GPTQ) | no disponible | no disponible | 4-8 bits escalar | MIT (heredada) | GPU/CPU generico |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia clave de esta version es su orientacion exclusiva a Tensix y el esquema BFP en lugar de cuantizacion escalar.

## Limitaciones y advertencias

- Dependencia de hardware: el formato empaquetado solo se carga con tensix-runner en NPUs Tensix; no es directamente usable en GPU sin desempaquetar.
- Perdida de calidad por cuantizacion: el KL medio de 0,0503 frente a BF16 implica una degradacion medible, especialmente en las capas MLP a 4 bits.
- Idiomas: los metadatos declaran solo ingles; el soporte multilingue no esta garantizado y la calibracion con coreano no implica capacidad de generacion en ese idioma.
- Sin resultados en Blackhole: la model card indica que ningun resultado principal se ha medido aun en Blackhole (TT-QuietBox 2).
- Sin benchmarks estandar publicados: no hay datos de MMLU, HumanEval ni similares para esta variante cuantizada.
- Versionado estricto: requiere tensix-runner e4361257 o posterior y Transformers 5.23.0 para el desempaquetado.
- Sesgos y alucinacion: heredados del modelo base Phi-4-mini-instruct; no se documentan evaluaciones de sesgo especificas para esta cuantizacion.
- Licencia: pesos MIT y adaptador Apache 2.0, lo que permite uso comercial, pero conviene revisar el archivo NOTICE por los cambios documentados.
- Repositorio en evolucion: la estructura de carpetas ha cambiado varias veces (renombrados y eliminacion de bfp4/), lo que puede romper scripts de descarga antiguos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
