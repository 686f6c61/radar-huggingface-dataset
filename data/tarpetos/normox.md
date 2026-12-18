# tarpetos/normox

## Resumen

Normox es un modelo pequeno de normalizacion de texto para ucraniano, desarrollado por el usuario tarpetos y publicado en Hugging Face. Su funcion es convertir numeros, unidades, fechas, numerales romanos y abreviaturas en palabras antes de la sintesis de voz (text-to-speech), por ejemplo transformando "У 2014 році він проїхав 5 км" en "У дві тисячі чотирнадцятому році він проїхав п'ять кілометрів".

El modelo no genera texto libre: un programa localiza las posiciones de los elementos no verbales, unas tablas proporcionan todas las formas posibles de leerlos y Normox selecciona la que encaja con la frase. Este diseno acota el riesgo de alucinacion numerica, ya que el modelo puede elegir una forma morfologica incorrecta pero nunca inventar un numero. Con 2,5 millones de parametros y un peso de 2,5 MB, es un componente auxiliar muy ligero para pipelines de TTS en ucraniano.

Es relevante porque la normalizacion de texto es un paso critico y a menudo descuidado en TTS: sin ella, los sintetizadores leen cifras, fechas o abreviaturas de forma incorrecta. Normox aborda este problema con un enfoque hibrido determinista (programa y tablas) mas seleccion supervisada, entrenado desde cero sobre texto ucraniano de FineWeb-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de red, numero de capas, dimensiones). Lo que si se especifica es su papel en el sistema: Normox actua como selector entre candidatos. Un programa de normalizacion detecta los tramos que contienen numeros, unidades, fechas, numerales romanos o abreviaturas; unas tablas derivadas de Unicode CLDR generan todas las lecturas posibles; y el modelo elige la variante adecuada al contexto de la frase.

El entrenamiento se realizo desde cero sobre texto ucraniano del dataset FineWeb-2 (licencia ODC-By 1.0). La metodologia consiste en tomar textos donde el autor escribio palabras y sustituir esas palabras por digitos en la entrada, usando las palabras originales como respuesta correcta. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. Los detalles de diseno y resultados se documentan en las notas de diseno del repositorio mimvox-normalizer.

## Capacidades

- Normalizacion de numeros cardinales y ordinales en ucraniano, con concordancia de caso y genero.
- Conversion de unidades y simbolos (por ejemplo, "5 км" a "п'ять кілометрів").
- Lectura de fechas y anos ("2014" a "дві тисячі чотирнадцятому").
- Expansion de numerales romanos y abreviaturas.
- Seleccion contextual entre multiples formas morfologicas candidatas.
- Integracion en pipelines de sintesis de voz (pipeline text-to-speech en Hugging Face).
- No soporta generacion de texto libre, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Preprocesado para TTS en ucraniano: el modelo se ejecuta antes del sintetizador para expandir cifras, fechas y abreviaturas a palabras, evitando lecturas erroneas de numeros en la voz sintetica.
- Audiolibros y narracion automatica: al convertir texto escrito en habla, garantiza que anos, cantidades y unidades se pronuncien con la forma morfologica correcta segun el contexto de la frase.
- Asistentes de voz y sistemas de lectura de noticias: normaliza cifras y fechas presentes en titulares y cuerpos de texto antes de la sintesis, con un coste computacional minimo (2,5 MB de pesos).
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla que convierten texto a voz, mejora la pronunciacion de datos numericos y abreviaturas en documentos ucranianos.
- Locucion automatica de contenidos financieros o estadisticos: permite leer informes con porcentajes, importes y fechas de forma natural sin intervencion manual.
- Pipelines de generacion de contenido en ucraniano: como paso de postprocesado en cadenas de texto-a-voz para videos, podcasts o anuncios, donde la normalizacion determinista con seleccion supervisada reduce errores sin introducir numeros inventados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 2,5 MB en safetensors, por lo que el modelo cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es mas que suficiente si se desea acelerar.
- Cabe en GPU consumer: si, en cualquier modelo, e incluso en dispositivos sin GPU.
- Opciones de despliegue: el flujo oficial usa el repositorio mimvox-normalizer con `uv` (`uv sync --extra cpu`) y el comando `normalizer say`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Normox es un componente especializado de normalizacion de texto para TTS en ucraniano, una categoria poco cubierta por modelos generales; no se dispone de datos de alternativas directas.

## Limitaciones y advertencias

- Comete errores, principalmente en el caso o el genero de un numero cuando la frase admite mas de una lectura posible.
- Solo soporta ucraniano; no hay capacidades multilingues.
- No genera texto libre: depende del programa y las tablas de mimvox-normalizer para funcionar.
- Es necesario emparejar la version del modelo con la version del programa (los nombres de version coinciden con las releases del repositorio).
- La licencia MIT permite uso comercial, pero las tablas linguisticas proceden de Unicode CLDR y conservan la Unicode License V3 (ver `THIRD_PARTY_NOTICES.md`).
- No se dispone de informacion sobre arquitectura, contexto ni cuantizaciones, lo que limita la evaluacion tecnica detallada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarpetos/normox
- Repositorio del programa: https://github.com/tarpetos/mimvox-normalizer
- Notas de diseno: https://github.com/tarpetos/mimvox-normalizer/blob/master/docs/design.md
- Releases del programa: https://github.com/tarpetos/mimvox-normalizer/releases
- Incidencias (reporte de formas incorrectas): https://github.com/tarpetos/mimvox-normalizer/issues
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
