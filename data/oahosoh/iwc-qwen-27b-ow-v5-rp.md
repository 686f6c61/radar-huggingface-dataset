# oahosoh/IWC-Qwen-27B-OW-V5-RP

## Resumen

IWC-Qwen-27B-OW-V5-RP es un repositorio de investigación publicado por el autor independiente oahosoh (firmado como Y.Y.N. Li) bajo el marco conceptual "IWC Open Weights V5 — Research Preview". No es un modelo entrenado desde cero, sino un conjunto de resultados experimentales de edición de pesos y parcheo de activaciones sobre un modelo Qwen de 27.000 millones de parámetros (referido en la documentación como "Qwen 27B"), orientado a estudiar si determinados comportamientos de consulta de tablas (*table lookup*) pueden reasignarse modificando pesos o activaciones en lugar de modificar el prompt.

El trabajo aborda una pregunta concreta de interpretabilidad mecanística: si es posible que una ejecución del modelo aporte la "dirección" (el índice de una tabla) y otra el "contenido" (el valor almacenado), y si esa dirección puede conmutarse mediante ediciones de pesos manteniendo el prompt fijo. Los experimentos R39, R48 y R50 documentan resultados sobre plantillas muy restringidas y con tasas de acierto parciales, incluyendo una retractación explícita de la implicación de que la edición de pesos sea necesaria para el comportamiento observado.

Es relevante ahora por su carácter de *research preview* reproducible: el repositorio incluye ficheros JSON de auditoría, un laboratorio interactivo en Hugging Face Spaces y un verificador en CPU, además de una autocrítica que retira conclusiones previas. Su utilidad práctica como modelo desplegable es muy limitada; su valor reside en la metodología y en los artefactos de reproducibilidad. El tamaño del repositorio es de 0,0 GB, por lo que no contiene pesos descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (denominado "Qwen 27B" en la documentación); modificada experimentalmente mediante edición de pesos y parcheo de activaciones en los bloques 7, 47 y 55 |
| Parametros totales | Aproximadamente 27.000 millones (según la denominación "27B" del repositorio; no se detalla la cifra exacta) |
| Parametros activos | No aplica (no se describe una arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el tamaño del repositorio es 0,0 GB; no se publican pesos) |

## Arquitectura y entrenamiento

El repositorio no documenta un entrenamiento propio. La base es un modelo Qwen de 27B (familia transformer con atención estándar, según la nomenclatura del autor), sobre el que se aplican intervenciones experimentales:

- **Edición de pesos en espacio de pesos (*weight-space programming*)**: se modifican las matrices de proyección descendente (*down-projection*) del bloque 7 para reasignar direcciones de tabla. El experimento R48 analiza el término singular dominante T de la diferencia `B − A` entre dos juegos de pesos congelados (V4, bloque 7), que concentra el 98,9918 % de la norma de Frobenius al cuadrado.
- **Parcheo de activaciones de dos fuentes (*two-source activation patching*)**: una ejecución aporta la activación de la dirección (a partir de un dígito explícito o de representaciones internas) y otra aporta las activaciones de contenido, en los bloques 7 y 47.
- **Sondeos en bloques específicos**: el bloque 55 se usa para medir cambios de predicción; el bloque 47 contiene el punto final editado.

Los resultados de entrenamiento, número de tokens, composición del dataset y uso de RLHF/DPO no están disponibles. Las métricas publicadas son de evaluación conductual sobre plantillas sintéticas: R50 registra 2.304 llamadas formales repartidas en 32 familias que comparten plantillas; R48 ejecutó 2.336 pasadas hacia adelante; R39 reproduce 1.280 llamadas con 1.272 dígitos predichos y 384 hashes de logits de vocabulario completo coincidentes con la ejecución histórica.

## Capacidades

- Consulta de tablas (*table lookup*) sobre plantillas sintéticas: con pesos de recepción sin editar, 28/32 familias de desarrollo superaron tanto la consulta parcheada como la directa en las direcciones 1 y 4; a lo largo de cuatro direcciones, la consulta parcheada y la directa obtuvieron 246/256 cada una, con 251 salidas coincidentes.
- Reutilización de representaciones nativas bajo intervención: el modelo base aporta la activación de dirección a partir de un dígito explícito y las activaciones de contenido de una ejecución separada.
- Conmutación de dirección mediante ediciones de pesos manteniendo el prompt fijo, con localización del efecto en el token de dirección de las plantillas empleadas (A + T aplicado solo en ese token reprodujo la dirección B en 64/64 casos).
- Cambio de contenido mediante edición de filas de tabla: en el ejemplo de la tarjeta, sustituir cuatro valores de tabla llevó la respuesta de 8 a 2 y combinar conmutación de dirección y de contenido dio 7; alterar una fila cambió la respuesta combinada a 4.
- Soporte de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la documentación indica explícitamente que los resultados no evidencian una mejora del razonamiento sobre la consulta directa.
- Capacidades multilingües: etiquetado en inglés y chino; no hay evaluación de capacidades generales de generación.
- Capacidades especiales: no se describe modo de pensamiento (*thinking*), visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanística: reproducir los experimentos R39, R48 y R50 para estudiar si los circuitos de consulta de tablas son sustituibles por ediciones de pesos o si bastan parches de activación en el bloque 7. El repositorio incluye los JSON de auditoría y un verificador en CPU para contrastar resultados.
- Auditoría de conclusiones previas: el propio repositorio retira parcialmente la afirmación de que la edición de pesos sea necesaria para el comportamiento, por lo que sirve como caso de estudio de autorrefutación y control de hipótesis en investigación abierta.
- Análisis de robustez por plantilla: los experimentos conmutan el marcador de pregunta por un asterisco o un guion bajo, mueven la línea de dirección al inicio o insertan una pregunta señuelo previa; cada una de esas variantes dio 0/16 con ambas direcciones correctas, lo que permite medir la fragilidad de la definición de la tarea.
- Educación y divulgación técnica: el *interactive lab* en Hugging Face Spaces permite explorar el efecto de parcheos de activación sobre predicciones concretas sin acceso a GPU.
- Diseño de controles experimentales: el experimento de dirección aleatoria (22/128 en el receptor sin editar, 0/32 familias) frente al rango uno (52/128, 8/32) constituye un ejemplo práctico de control negativo con prueba de Holm (p = 0,03125).
- Revisión de publicaciones: los ficheros de resultados separados del verificador permiten a terceros comprobar afirmaciones de reproducibilidad, incluida la coincidencia de hashes de logits en 384 casos.

## Benchmarks y rendimiento

Los datos publicados son métricas experimentales propias, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Fuente de direccion | Receptor sin editar, items | Receptor sin editar, familias | Receptor editado, familias |
|---|---:|---:|---:|
| Texto explícito | 122/128 | 29/32 | 24/32 |
| Vector θ completo | 53/128 | 9/32 | 8/32 |
| Rango uno | 52/128 | 8/32 | 8/32 |
| Vector fijo | 57/128 | 9/32 | 8/32 |
| Direccion aleatoria | 22/128 | 0/32 | 0/32 |

Cada familia requiere ambas direcciones en ambas tablas de contenido. La comparación rango uno frente a dirección aleatoria dio 8 victorias y 0 derrotas (Holm p = 0,03125); frente a guiado fijo, 0 victorias y 1 derrota (Holm p = 1), por lo que el beneficio adicional de la dependencia de la entrada no quedó establecido. Ambas condiciones discreparon en 16/128 predicciones con receptor sin editar, de modo que tampoco se demuestra equivalencia.

| Intervención sobre los mismos 64 prompts (R48) | Dato coincidente predicho | Interpretación |
|---|---:|---|
| A + T | B en 64/64 | 63/64 correctos; reproduce también el error de B |
| B − T | A en 64/64 | Eliminar el término dominante revierte la conmutación |
| A + T solo en el token de dirección | B en 64/64 | Efecto localizado en ese token en estas plantillas |
| A + T en todas las posiciones excepto el token | A en 64/64 | Las demás posiciones por sí solas no conmutan el dígito |
| Tres adiciones rango uno aleatorias de igual norma a A | A en 64/64 cada una | Perturbación medida de 0,067–0,074 frente a 3,44–3,80 para T |

| Condición en CPU con parcheo de activaciones (R39) | Conjunto | Conjunto tras cambiar una fila |
|---|---:|---:|
| Ediciones congeladas y signo de interrogación | 6/6 | 5/6 |
| Qwen sin editar con dirección de texto explícita | 6/6 | 6/6 |

## Requisitos de hardware

- VRAM estimada: no disponible; no se publican pesos ni configuraciones de cuantización. Como referencia de la familia Qwen de 27B, la inferencia en BF16 exigiría del orden de 54–60 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la documentación; los experimentos descritos se validan en CPU (verificador histórico en CPU) y mediante pasadas hacia adelante con ganchos (*forward hooks*) evaluados en FP32 y convertidos a BF16.
- Cabe en GPU de consumo: no disponible; el repositorio no publica artefactos ejecutables del modelo.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El único despliegue descrito es el laboratorio interactivo en Hugging Face Spaces.
- Latencia y throughput: no disponible. Los costes computacionales reportados son recuentos de pasadas hacia adelante: 2.304 llamadas formales en R50, 2.336 pasadas en R48 y 1.280 llamadas en la réplica de R39.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IWC-Qwen-27B-OW-V5-RP | ~27B (base Qwen) | No disponible | Métricas experimentales de consulta de tablas (p. ej. 28/32 familias en R50, 246/256 por dirección) | No disponible | Repositorio de 0,0 GB; sin pesos publicados |
| Qwen 27B sin editar (control del propio estudio) | ~27B | No disponible | 122/128 items y 29/32 familias con dirección de texto explícito | No disponible en esta ficha | Usado como receptor en los experimentos |
| Modelos Qwen de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado comparativas frente a modelos externos. El único contraste interno es con el modelo base sin editar, que en el experimento R39 obtuvo 6/6 con dirección de texto explícita, igual que la condición con ediciones congeladas.

## Limitaciones y advertencias

- Retractación explícita del autor: se retira la implicación de que la edición de pesos cree o sea necesaria para el comportamiento de consulta; en seis casos, el Qwen sin editar con dirección de texto explícita y parches en el bloque 7 también leyó el valor solicitado. El hallazgo se restringe a conmutar la dirección seleccionada manteniendo el prompt fijo.
- Los prompts comparten solo dos prefijos de dirección; las pruebas de robustez con variantes de plantilla fracasaron (0/16 en los cuatro cambios de plantilla ensayados para el punto final completo).
- El beneficio adicional de la dependencia de la entrada no está establecido: rango uno frente a guiado fijo dio 0 victorias y 1 derrota (Holm p = 1), y ambas condiciones discreparon en 16/128 predicciones.
- Un vector de guiado fijo sigue siendo una alternativa plausible a la explicación propuesta.
- El efecto se localizó en el token de dirección únicamente dentro de las plantillas empleadas; no hay evidencia de generalización fuera de ellas.
- La auditoría en CPU de R39 no repitió la inferencia completa en CPU ni verificó de forma independiente la marca temporal de pre-registro; se trata de un contraejemplo pequeño a la necesidad, sin estimación de superioridad general.
- Los datos de R50 y R48 están separados del verificador histórico en CPU, que excluye R50.
- No se publican pesos, licencia ni condiciones de uso comercial; el tamaño del repositorio (0,0 GB) implica que no es un modelo desplegable en producción.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas: solo se etiquetan inglés y chino, sin evaluación de capacidades multilingües.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V5-RP
- Laboratorio interactivo (Space): https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v5-rp
- Resultados de auditoría (R2G_FIX1_results.json): https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V5-RP/blob/main/R2G_FIX1_results.json
- Resumen R50 y pruebas pareadas (R50_summary.json): https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V5-RP/blob/70f2c6ec5bfba4d777d5aa60d3c03a9f1f720c2b/R50_summary.json
- Model card anterior: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V5-RP/blob/8d0362c23f1c14500a2ca1c979a5c5f306421485/README.md
