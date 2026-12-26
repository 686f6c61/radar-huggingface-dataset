# Trinity-Inference/tacita-eu24-langpacks

## Resumen

Tacita EU-24 Language Packs es un repositorio de datos léxicos desarrollado por Trinity-Inference, no un modelo de lenguaje. Contiene paquetes compactos de diccionarios, tablas de frecuencia de palabras, reglas de capitalización y validación ortográfica para 24 idiomas europeos, pensados para su uso en el dispositivo («on-device») por la aplicación Tacita.

Cada carpeta de idioma incluye tablas binarias indexadas en un fichero `manifest.json` que registra longitudes exactas en bytes y sumas de verificación SHA-256. El repositorio ocupa unos 0,1 GB en total y no dispone de pesos de modelo ni de pipeline asociado.

Su relevancia para desarrolladores radica en que permite incorporar corrección ortográfica y validación léxica multilingüe con muy poco peso, sin depender de inferencia neuronal, lo que lo hace adecuado para aplicaciones de escritorio, móviles o entornos sin conexión que necesiten procesar texto en varios idiomas europeos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (datos léxicos binarios: tablas de frecuencia, capitalización y validación ortográfica) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (no es un modelo neural) |
| Idiomas soportados | 24 idiomas europeos: en, de, es, fr, it, pt, pl, bg, cs, da, et, fi, hr, hu, lt, lv, mt, nl, ro, ru, sk, sl, sv, uk |
| Licencia | Otra (`mixed-open-data`, según `manifest.json` por idioma) |
| Formato de pesos | No disponible (tablas binarias con índices y comprobaciones en `manifest.json`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Se compone de paquetes léxicos por idioma con tablas binarias de frecuencia de palabras, capitalización y validación ortográfica. El índice `manifest.json` describe cada fichero con su longitud exacta en bytes y su hash SHA-256, lo que permite integrar los datos en aplicaciones cliente con verificación de integridad.

La procedencia de los datos varía según el bloque de idiomas. Los seis paquetes principales («Big-6») y el polaco derivan de diccionarios y listas de palabras abiertas con licencias CC BY 3.0, CC BY 4.0, MPL 1.1, BSD 2-Clause y compatibles con MIT. Los 17 idiomas restantes derivan de FineWeb-2 (HuggingFaceFW) bajo licencia ODC-By 1.0. No se documenta proceso de entrenamiento, ajuste con RLHF/DPO ni innovación algorítmica alguna, dado que no hay un modelo neural implicado.

## Capacidades

- Validación ortográfica de palabras en 24 idiomas europeos.
- Tablas de frecuencia de palabras para ordenación, priorización o detección de términos frecuentes.
- Reglas y tablas de capitalización por idioma.
- Indexación y verificación de integridad de los datos mediante `manifest.json` (longitudes en bytes y SHA-256).
- Uso en el dispositivo («on-device») con almacenamiento reducido.
- Licencias individualizadas por idioma registradas en el manifiesto para trazabilidad de atribución.

## Casos de uso

- Corrección ortográfica integrada en editores de texto o aplicaciones de escritorio: cargar el paquete del idioma activo y consultar las tablas binarias para marcar palabras desconocidas.
- Verificación de integridad en distribución: comprobar los SHA-256 y las longitudes del `manifest.json` antes de cargar los paquetes en producción para evitar datos corruptos.
- Aplicaciones móviles o sin conexión con soporte multilingüe: el tamaño reducido (~0,1 GB para 24 idiomas) permite empaquetar solo los idiomas necesarios sin recurrir a infraestructura de red.
- Ranking de términos en buscadores locales o autocompletado: usar las tablas de frecuencia para ordenar sugerencias por probabilidad léxica.
- Normalización de mayúsculas/minúsculas en pipelines de indexación o ETL: aplicar las tablas de capitalización por idioma para homogeneizar campos de texto.
- Cumplimiento de atribución de datos: leer las licencias individuales del `manifest.json` para generar avisos de atribución en productos derivados.
- Pruebas de calidad lingüística en pipelines de NLP: usar la validación ortográfica como filtro previo sobre corpus generados o extraídos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere GPU: el paquete es un conjunto de tablas binarias consultadas en CPU.
- Almacenamiento: el repositorio completo ocupa aproximadamente 0,1 GB; puede cargarse parcialmente por idioma.
- Memoria: el consumo depende del idioma y del tamaño de las tablas; no disponible una cifra exacta.
- Opciones de despliegue: cualquier sistema que lea ficheros binarios e interprete el `manifest.json` (aplicaciones de escritorio, móviles, servicios backend). No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al tratarse de consultas locales sobre tablas estáticas, la latencia depende del lenguaje de implementación y del almacenamiento.

## Comparativa con modelos similares

No disponible: el repositorio es un paquete de datos léxicos, no un modelo comparable dentro de una categoría de modelos de lenguaje.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza inferencia; solo aporta tablas léxicas.
- La cobertura y actualidad del vocabulario dependen de las fuentes originales (diccionarios abiertos y FineWeb-2) y no se documentan cifras.
- La licencia es mixta (`mixed-open-data`): cada idioma conserva su licencia upstream en `manifest.json`; es necesario revisarlas caso por caso antes de uso comercial, especialmente las CC BY (que exigen atribución).
- Los paquetes derivados de FineWeb-2 están bajo ODC-By 1.0, con obligación de atribución.
- No se dispone de datos sobre dominios cubiertos, jerga, neologismos o variantes dialectales.
- No hay benchmarks ni métricas de precisión ortográfica publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Trinity-Inference/tacita-eu24-langpacks
- Dataset de origen para 17 idiomas: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
