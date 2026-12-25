# XiajieGuo/vyutpatti-tangut-4b-sft-v1.4

## Resumen

Vyutpatti-Tangut-4B SFT v1.4 es un modelo de lenguaje especializado en filología de la lengua tangut (escritura xixia), distribuido por XiajieGuo bajo licencia Apache 2.0. Se construye sobre Qwen3-4B y ha sido sometido a un ajuste fino supervisado (SFT) orientado a la traducción de tangut a chino moderno claro y fluido, respetando la sintaxis original del tangut y conservando terminología especializada como vocabulario budista o nombres propios históricos.

La aportación principal de esta versión es la eliminación de dos problemas típicos de los modelos anteriores: la prosa pseudo-clásica o arcaizante y las glosas mecánicas palabra por palabra. Para ello, el autor añadió un vocabulario de 6.176 tokens atómicos Unicode de tangut, reduciendo la tokenización de 3,975 a 1,000 tokens por carácter. El modelo soporta tangut (txg), chino (zh) e inglés (en), y se distribuye en formato safetensors con 4.441.898.496 parámetros.

Con solo 5.193 ejemplos de entrenamiento y 206 de validación, el modelo no compite en benchmarks generalistas, pero sí ofrece una herramienta muy específica para investigadores en lingüística histórica que necesiten asistencia en glosas Leipzig, análisis fonológico, parsing de dependencias o restauración de manuscritos con lagunas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con vocabulario extendido de tokens atómicos tangut |
| Parametros totales | 4.441.898.496 |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (pesos en BF16 en el repositorio) |
| Idiomas soportados | Tangut (txg), chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B y hereda su arquitectura transformer densa. Sobre esa base se añadieron 6.176 tokens atómicos correspondientes a caracteres tangut codificados en Unicode, lo que reduce la ratio de tokenización de 3,975 a 1,000 tokens por carácter. El ajuste se realizó mediante LoRA con rango 32 y alpha 64 durante 2 épocas, en una NVIDIA A100-SXM4-80GB en precisión BF16, partiendo del checkpoint intermedio `vyutpatti-tangut-4b-sft-v1.2`.

El conjunto de entrenamiento consta de 5.193 ejemplos y 206 de validación, distribuidos en cuatro bloques: 2.835 glosas Leipzig de cuatro líneas del *Leilin* (vols. 2 a 10, OCR de planchas xilográficas de la edición de Shi Jinbo, Huang Zhenhua y Nie Hongyin, 1993), 610 glosas de sutras budistas y del *Suijin* (incluyendo `UD_Tangut-MiCA` y *Mahāsahasrapramardanī*), 545 pares directos tangut-chino moderno y 1.203 ejemplos multtarea de replay (fonología GX2024.11 y *Wenhai*, análisis de compuestos, parsing UD en CoNLL-U, cloze de manuscrito con `□` y colación multilingüe). Las pérdidas finales fueron 0,3176 de entrenamiento y 0,3259 de evaluación, con una duración de 26,9 minutos.

## Capacidades

- Traducción directa de tangut a chino moderno respetando la sintaxis tangut.
- Glosado Leipzig de cuatro líneas con formato `gloss` en bloque de código.
- Análisis fonológico sobre los corpus GX2024.11 y *Wenhai*.
- Análisis de compuestos y parsing de dependencias universales en formato CoNLL-U.
- Restauración de pasajes con lagunas (`□`) en manuscritos.
- Colación multilingüe entre testimonios.
- Conservación de terminología budista y nombres propios históricos establecidos.
- Capacidad multilingüe limitada a tangut, chino moderno e inglés.
- No se documenta soporte de tool calling, modo de razonamiento ni visión.

## Casos de uso

- Edición filológica de textos tangut: el modelo genera glosas Leipzig de cuatro líneas sobre pasajes del *Leilin* o de sutras, manteniendo alineación 1 a 1 entre `\gla` y `\glc` (93,33 % de exactitud medida), lo que acelera el trabajo editorial sobre planchas xilográficas.
- Traducción asistida al chino moderno: investigadores que trabajan con pasajes tangut pueden obtener versiones en chino contemporáneo sin prosa pseudo-clásica, reduciendo la posproducción manual de cada línea.
- Análisis fonológico comparado: el modelo responde a consultas sobre recontrucciones GX2024.11 y *Wenhai* con un 72 % de acierto en la submuestra evaluada, útil como primer borrador antes de verificación con repertorios publicados.
- Restauración de manuscritos dañados: dado un pasaje con caracteres ilegibles marcados como `□`, el modelo propone candidatos de relleno (18,67 % en cloze de la submuestra, por lo que se recomienda como sugerencia, no como decisión final).
- Parsing de dependencias para corpus anotados: el modelo produce CoNLL-U (23,24 % de acierto en UD) como paso inicial de anotación que después se revisa manualmente.
- Docencia en lingüística histórica: sirve para generar ejercicios de glosado Leipzig y traducción a partir de pasajes tangut seleccionados, con la ventaja de mantener consistencia de terminología budista.
- Colación de testimonios: en proyectos con múltiples versiones de un mismo texto tangut, el modelo puede alinear variantes y señalar divergencias léxicas o sintácticas.

## Benchmarks y rendimiento

Verificación en 30 líneas retenidas del *Leilin*:

| Metrica | v1.2 | v1.3 | v1.4 |
|---|---:|---:|---:|
| Tasa de glosa mecánica (`逐字釋讀`) | 84,1 % | 0,0 % | 0,0 % (0/30) |
| Tasa de estilo pseudo-clásico o arcaizante | — | 53,7 % (train) | 0,0 % (0/30) |
| Formato de glosa válido en 4 líneas | 99,1 % | 100,0 % | 100,0 % (30/30) |
| Alineación exacta 1 a 1 `\gla`-`\glc` | 90,7 % | 93,33 % | 93,33 % (28/30) |

Subconjunto equilibrado de `Tangut-Bench` (150 ítems, 30 por tarea):

| Tarea | v1.3 | v1.4 |
|---|---:|---:|
| Fonología GX2024.11 y *Wenhai* | 72,00 % | 72,00 % |
| Traducción paralela (Txg a Zh/En) | 50,84 % | 54,54 % (+3,70) |
| Glosado Leipzig sin léxico | 42,70 % | 43,34 % (+0,64) |
| Parsing UD (CoNLL-U) | 23,84 % | 23,24 % |
| Restauración cloze de manuscrito (`□`) | 20,83 % | 18,67 % |
| Media macro de las 5 tareas | 42,04 % | 42,36 % (+0,32) |

## Requisitos de hardware

- En BF16, los 4.441.898.496 parámetros ocupan aproximadamente 8,9 GB de VRAM, más overhead de activaciones y contexto.
- Recomendado para GPU de 16 GB o superior en BF16 (RTX 4090, A100, H100).
- En cuantizaciones de 4 u 8 bits (no provistas oficialmente por el autor) podría caber en GPU de consumo de 8-12 GB, pero no se documentan pesos cuantizados.
- Opciones de despliegue esperables por formato safetensors: transformers, vLLM y TGI. No se publican recetas para llama.cpp ni Ollama.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de filología tangut con parámetros, contexto y evaluación publicados.

## Limitaciones y advertencias

- Los benchmarks son muy limitados en tamaño (150 ítems en `Tangut-Bench` y 30 líneas de verificación), por lo que las cifras tienen baja potencia estadística.
- El acierto en tareas duras es bajo: parsing UD 23,24 % y cloze 18,67 %; no debe usarse sin revisión humana en producción filológica.
- El modelo está entrenado sobre un conjunto reducido (5.193 ejemplos); puede presentar sesgo hacia el vocabulario del *Leilin* y del *Suijin*.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las restricciones del modelo base Qwen3-4B y las condiciones de uso de los corpus fuente (por ejemplo, la edición de 1993 del *Leilin*).
- Alucinación probable en terminología tangut poco representada en el entrenamiento; conviene verificar toda traducción con repertorios impresos.
- No se documenta longitud de contexto ni el estado de la tokenización extendida ante entradas mixtas (tangut + chino + inglés) de gran longitud.
- No hay pesos cuantizados publicados, lo que limita el despliegue en hardware modesto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v1.4
- Modelo base: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v1.2
- Plataforma online y edición del *Leilin*: https://leonieguo.github.io/vyutpatti/
- Pipeline de entrenamiento: https://github.com/LeonieGUO/vyutpatti-tangut
- Workbench de filología digital: https://github.com/LeonieGUO/vyutpatti
