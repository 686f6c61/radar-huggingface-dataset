# OzanMhrc/turkish-address-parser

## Resumen

Turkish Address Parser es un modelo de etiquetado de tokens (token classification) especializado en descomponer direcciones postales turcas en texto libre en sus campos constituyentes: provincia (il), distrito (ilçe), barrio (mahalle), calle (cadde/sokak), urbanización o edificio (site/bina), número de portal, planta, puerta y código postal. Lo desarrolla Ozan Möhürcü como proyecto independiente y se distribuye con licencia MIT. El modelo resuelve un problema recurrente en logística, geocodificación y sistemas de gestión de direcciones en Turquía: la enorme variabilidad de formatos, abreviaturas y órdenes en que se escriben las direcciones.

Técnicamente es un fine-tuning de `dbmdz/electra-small-turkish-cased-discriminator`, un transformer ELECTRA de aproximadamente 13,7 millones de parámetros, adaptado a etiquetado BIO y exportado a ONNX para inferencia en CPU y navegador. Incorpora una capa de validación contra el listado administrativo oficial de Turquía (81 provincias, 959 distritos y unas 30.500 unidades de barrio), lo que permite canonicalizar grafías, inferir campos ausentes y detectar inconsistencias.

Su relevancia práctica radica en que se ejecuta en pocos milisegundos por dirección en CPU y puede correr íntegramente en el navegador, de modo que los datos de dirección no salen del dispositivo, algo especialmente relevante para el cumplimiento de KVKK (protección de datos turca) y del RGPD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ELECTRA (discriminador), fine-tuning para etiquetado BIO |
| Parámetros totales | 13.677.075 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (export ONNX para CPU; no se documentan cuantizaciones) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT (modelo y código); datos del gazetteer CC0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte del discriminador ELECTRA-small en turco de `dbmdz`, un transformer encoder de 13,7 millones de parámetros, y se fine-tunea como clasificador de tokens con esquema BIO para las nueve etiquetas de campo de dirección (IL, ILCE, MAHALLE, SOKAK, SITE, BINA_NO, KAT, DAIRE, POSTA_KODU). La inferencia se realiza mediante un export ONNX que solo requiere `onnxruntime` y `tokenizers`, lo que permite ejecución en CPU y en navegador.

El entrenamiento se llevó a cabo durante 2 épocas sobre 40.000 direcciones sintéticas generadas a partir de un gazetteer, con nombres de calle realistas, urbanizaciones y bloques, múltiples variantes de abreviatura (Mah./Mh./Mahallesi, Cad./Cd., Sok./Sk., Blv., No:/No, K:/Kat, D:/Daire), órdenes y separadores variables, códigos postales coherentes con el código de matrícula provincial, campos ausentes y distintos estilos de capitalización, además de un 3 % de erratas de carácter. Las etiquetas son exactas por construcción. Los hiperparámetros fueron: learning rate 0,0002, batch 32, longitud máxima 64, optimizador AdamW con warm-up y decaimiento lineal, entrenamiento solo en CPU; mejor F1 de validación de 99,84 en el paso 2500. Los nombres de lugar en ASCII se repararon con el modelo auxiliar `OzanMhrc/turkish-diacritics-restorer`, que recuperó correctamente el 69,9 % de las grafías en un conjunto de comprobación.

Una innovación destacable es la capa de validación posterior: contrasta provincia, distrito y barrio contra el listado administrativo oficial, canonicaliza grafías, infiere la provincia a partir del distrito o del código postal y señala inconsistencias (distrito que no pertenece a la provincia, prefijo de código postal que no coincide con la matrícula provincial).

## Capacidades

- Extracción de entidades de dirección en turco con nueve campos: il, ilçe, mahalle, cadde/sokak, site/bina, bina no, kat, daire y posta kodu.
- Normalización y canonicalización de grafías de lugares (por ejemplo, kadikoy → Kadıköy).
- Inferencia de campos ausentes a partir del distrito o del código postal.
- Detección de inconsistencias administrativas y geográficas mediante el gazetteer oficial.
- Salida con confianza por campo, spans de texto exactos, notas de validación y etiquetas por token.
- Robustez ante abreviaturas, variaciones de orden, separadores, mayúsculas y caracteres ASCII sin diacríticos.
- Ejecución en CPU y en navegador vía ONNX (sin envío de datos al servidor).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo puramente de etiquetado de tokens.

## Casos de uso

- Normalización de direcciones en logística: el modelo descompone direcciones en texto libre de etiquetas de envío en campos estructurados y valida la coherencia provincia-distrito, lo que reduce errores de reparto y permite enrutar paquetes con datos limpios.
- Geocodificación previa: convierte direcciones desestructuradas en campos canónicos antes de pasarlas a un geocodificador, mejorando la tasa de acierto al eliminar abreviaturas y grafías inconsistentes.
- Onboarding de clientes en e-commerce: valida y estructura la dirección introducida por el usuario en el formulario, señalando inconsistencias (por ejemplo, distrito que no corresponde a la provincia) antes de confirmar el pedido.
- Cumplimiento de protección de datos: al ejecutarse en el navegador vía ONNX, permite procesar direcciones sin que salgan del dispositivo del usuario, lo que encaja con requisitos de KVKK y RGPD.
- Limpieza de bases de datos de direcciones: procesamiento por lotes de registros históricos para separar campos, corregir grafías y detectar entradas inválidas en CRM o ERP.
- Sistemas de atención al cliente: extracción automática de la dirección mencionada en una conversación o correo para abrir una incidencia o un envío, con latencia de milisegundos en CPU.
- Aplicaciones móviles o de campo: inferencia local en dispositivos sin conexión para repartidores o técnicos que registran direcciones en zonas con conectividad limitada.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto de prueba | n | F1 del modelo | Exact match del modelo | F1 del baseline regex | Exact match del baseline | ms/dirección (ONNX, CPU) |
|---|---|---|---|---|---|---|
| Sintético, provincias vistas en entrenamiento | 3.000 | 99,8 | 99,1 | 87,2 | 37,9 | 6,6 |
| Sintético, 8 provincias no vistas en entrenamiento | 3.000 | 99,5 | 96,5 | 87,1 | 37,9 | 6,7 |
| Direcciones escritas a mano realistas | 59 | 98,8 | 93,2 | 92,1 | 64,4 | 5,6 |

F1 por campo (%):

| Campo | Provincias no vistas | Escritas a mano |
|---|---|---|
| IL | 98,3 | 100,0 |
| ILCE | 98,7 | 95,8 |
| MAHALLE | 99,5 | 99,2 |
| SOKAK | 99,6 | 100,0 |
| SITE | 100,0 | 100,0 |
| BINA_NO | 100,0 | 98,2 |
| KAT | 100,0 | 100,0 |
| DAIRE | 100,0 | 100,0 |
| POSTA_KODU | 100,0 | 100,0 |

El conjunto de provincias no vistas excluye por completo Trabzon, Eskişehir, Muğla, Van, Edirne, Kayseri, Rize y Mardin. El conjunto escrito a mano (59 direcciones) es pequeño y debe interpretarse como indicativo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU. Con 13,7 millones de parámetros, el peso en FP32 ronda los 55 MB y el repositorio completo ocupa 0,1 GB.
- GPU: no es necesaria; puede ejecutarse en cualquier CPU moderna. No se documentan requisitos de GPU.
- GPU de consumo: irrelevante para el caso de uso; cabe en cualquier dispositivo, incluido navegador.
- Despliegue: ONNX Runtime (CPU y navegador), Hugging Face Spaces (demo en navegador), integración vía `transformers`; también compatible con endpoints de Hugging Face según las etiquetas del repositorio.
- Latencia y throughput: entre 5,6 y 6,7 milisegundos por dirección en CPU con ONNX, según los conjuntos de prueba declarados por el autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de parsing de direcciones turcas en la documentación proporcionada. Como referencia interna, el propio autor compara con un baseline de reglas regex (F1 de 87,1-92,1 y exact match de 37,9-64,4, frente a 98,8-99,8 y 93,2-99,1 del modelo). No se dispone de datos de otros modelos NER turcos comparables en la información disponible.

## Limitaciones y advertencias

- Errores en el conjunto escrito a mano (4 de 59 direcciones): nombres de localidad que no son campo (Ulus, Alsancak entre calle y distrito) se etiquetan como distrito; "No:10/A" pierde la letra; el orden "país primero" (Türkiye, İstanbul, Beşiktaş, …) desplaza las etiquetas de distrito y barrio.
- Entrenado sobre datos sintéticos: formatos reales poco habituales (indicaciones libres como "caminin karşısı", apartados de correo, direcciones rurales sin calle) no están cubiertos.
- La validación de barrios depende del gazetteer; barrios renombrados o fusionados recientemente pueden marcarse como no encontrados.
- Los distritos llamados "Merkez" existen en muchas provincias; sin provincia ni código postal, el parser informa de la ambigüedad en lugar de adivinar.
- Riesgo de alucinación bajo en la tarea de etiquetado, pero posible asignación errónea de etiquetas en formatos atípicos; la capa de validación mitiga parte de estos casos mediante notas.
- El conjunto de evaluación escrito a mano es muy pequeño (59 direcciones), por lo que las métricas sobre datos reales deben tomarse como indicativas.
- Licencia MIT para modelo y código, y CC0 para los datos del gazetteer, lo que permite uso comercial sin restricciones adicionales documentadas.
- Solo soporta turco; no debe aplicarse a direcciones en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzanMhrc/turkish-address-parser
- Demo (Space): https://huggingface.co/spaces/OzanMhrc/turkish-address-parser
- Modelo base: https://huggingface.co/dbmdz/electra-small-turkish-cased-discriminator
- Modelo auxiliar de restauración de diacríticos: https://huggingface.co/OzanMhrc/turkish-diacritics-restorer
- Dataset del gazetteer: https://huggingface.co/datasets/ceyyyh/turkiye_mahalleleri
