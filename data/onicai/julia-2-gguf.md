# onicai/Julia-2-GGUF

## Resumen

Julia-2-GGUF es la conversión a formato GGUF de Julia-2, un modelo de decisión de 752 millones de parámetros (aproximadamente 1B según el autor) desarrollado por Supersonic Labs y convertido por onicai para su uso con llama.cpp. No es un modelo generativo al uso: su función es responder preguntas de tipo sí/no, elección entre opciones y puntuaciones ordenadas, devolviendo una probabilidad para cada opción a partir de un "estado" que puede incluir texto e imágenes.

El modelo está etiquetado como `qwen3_5` y `decision-model`, con una arquitectura derivada de la familia Qwen 3.5 adaptada para clasificación y decisión multimodal (image-text-to-text). Su relevancia práctica radica en que permite automatizar decisiones condicionadas por políticas, pedidos, cuentas o fotografías —triaje de soporte, elegibilidad de reembolsos, clasificación documental, detección de daños— sin necesidad de generar texto ni de ejecutar razonamiento aritmético, que debe calcularse antes y pasarse en el estado.

La conversión incluye cuantizaciones f16, Q8_0 y Q4_K_M, además de variantes específicas para Internet Computer (`canister`). La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiquetada `qwen3_5`), tipo de decisión `openjev` en llama.cpp |
| Parametros totales | 752.654.399 (metadatos del Hub; el autor lo describe como "1B") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso emplea `-c 8192` |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M (y variantes `canister` en f16 y Q8_0) |
| Idiomas soportados | en, pt, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj` f16 de 205 MB para visión) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento más allá de las etiquetas `qwen3_5` y `decision-model` y del pipeline `image-text-to-text`. Se trata de un modelo multimodal que combina una torre de texto con una torre de imagen (la torre de audio existe en el modelo original pero no está incluida en esta conversión GGUF). En llama.cpp el modelo se almacena con el tipo de decisión `openjev` y el prompt propio de Julia 2; la capa de respuesta se guarda en la matriz de salida, omitiendo su bias porque llama.cpp no tiene dónde colocarlo (según el autor, esto no movió ninguna probabilidad más de 0,0005 en 63 preguntas).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión se realizó con `convert_julia_2.py` sobre llama.cpp en la revisión b13298, ya que llama.cpp no convierte este modelo por sí solo. La cuantización Q4_K_M se generó con `llama-quantize --output-tensor-type q8_0` a partir del f16.

## Capacidades

- Decisión multimodal sobre texto e imágenes: responde preguntas de tipo sí/no (`noul`), elección entre opciones (`choice`) y puntuaciones ordenadas, devolviendo una probabilidad por opción.
- Clasificación de imágenes y texto (etiquetas `image-classification` e `image-text-to-text`).
- Hasta 52 opciones por pregunta con `llama-server` (el modelo original admite 255; las variantes `canister` admiten hasta 255 opciones, solo texto).
- Soporte multilingüe (inglés, portugués y otros).
- Entrada de estado como texto o como objeto JSON; las listas JSON se tratan como texto en llama.cpp, lo que altera ligeramente las probabilidades.
- No genera texto ni realiza cálculos aritméticos: las sumas y fechas deben calcularse previamente e incluirse en el estado.
- No soporta voz ni llamadas en directo (la torre de audio no está incluida).

## Casos de uso

- Triaje de soporte al cliente: el modelo recibe el mensaje del cliente como estado y responde con la probabilidad de que se trate de un problema de facturación, técnico u otro, permitiendo enrutar tickets automáticamente sin generar texto.
- Elegibilidad de reembolsos bajo política escrita: se pasa la política y los datos del pedido en el estado y se formula una pregunta sí/no sobre si procede el reembolso, obteniendo una probabilidad calibrada para decidir umbrales.
- Clasificación documental: determinar el tipo de documento (factura, contrato, identificación) a partir de su texto o imagen, con elección entre categorías definidas por criterios.
- Detección de daños en fotografías: con `mmproj`, el modelo evalúa imágenes y responde si un producto presenta daños, útil en flujos de devoluciones o seguros.
- Verificación de cumplimiento de políticas: evaluar si una solicitud cumple condiciones descritas en un documento, devolviendo una puntuación ordenada entre opciones.
- Despliegue en Internet Computer: las variantes `canister` permiten ejecutar decisiones de texto dentro de un canister de ICP mediante `llama_cpp_canister` (desde v0.26.0), con hasta 255 opciones por pregunta.
- Moderación o etiquetado por lotes: clasificar grandes volúmenes de texto o imagen con bajo coste computacional gracias a su tamaño reducido y cuantizaciones de 739 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta fidelidad de las cuantizaciones frente al modelo original:

| Archivo | Tamano | Mismo resultado (texto, 299 preguntas) | Mayor diferencia |
|---|---|---|---|
| `Julia-2-f16.gguf` | 2025 MB | 298 de 299 | 0,010 |
| `Julia-2-Q8_0.gguf` | 1082 MB | 298 de 299 | 0,034 |
| `Julia-2-Q4_K_M.gguf` | 739 MB | 295 de 299 | 0,20 |
| `Julia-2-canister-f16.gguf` | 1517 MB | 299 de 300 | 0,010 |
| `Julia-2-canister-Q8_0.gguf` | 812 MB | 299 de 300 | 0,034 |

En las 16 preguntas con imagen, todos los archivos de texto dieron la misma respuesta que el original usando `mmproj-Julia-2-f16.gguf`. El autor recomienda Q8_0 como mejor compromiso; Q4_K_M cambia más decisiones ajustadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB con Q4_K_M, 1,1 GB con Q8_0 y 2 GB con f16, más unos 205 MB del `mmproj` si se usan imágenes.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- El autor reporta ejecución con `llama-server` en CPU; no se publican latencias ni throughput.
- Opciones de despliegue: `llama-server` de llama.cpp con API `/v1/systemone`, y `llama_cpp_canister` para las variantes `canister` en Internet Computer.
- Comando de ejemplo: `llama-server -m Julia-2-Q8_0.gguf --mmproj mmproj-Julia-2-f16.gguf -c 8192 -b 2048 -ub 2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julia-2-GGUF | 752 M | No disponible (ejemplo con 8192) | Modelo de decisión multimodal | Apache 2.0 | GGUF en Hugging Face |
| SupersonicLabs/Julia-2 | No disponible | No disponible | Modelo de decisión multimodal original | Apache 2.0 | Hugging Face (runtime propio) |
| Julia-2-Flash | No disponible | No disponible | Modelo de decisión (mencionado como alternativa más pequeña en Q4_K_M) | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No genera texto ni calcula: cualquier suma, fecha o cómputo debe resolverse antes e incluirse en el estado.
- Límite de 52 opciones por pregunta con `llama-server` frente a 255 en el modelo original; las variantes `canister` admiten hasta 255 pero solo texto y no cargan en `llama-server`.
- Sin soporte de audio ni llamadas en directo: la torre de audio no está en estos archivos.
- Las listas JSON en el estado se interpretan como texto en llama.cpp, lo que altera ligeramente las probabilidades respecto al runtime original.
- La cuantización Q4_K_M modifica más decisiones ajustadas (diferencia máxima de 0,20); se recomienda Q8_0 para producción.
- La omisión del bias de la capa de salida introduce desviaciones de hasta 0,0005 en probabilidades.
- Es una conversión no oficial de Supersonic Labs; para benchmarks y límites debe consultarse la model card original.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; al ser un clasificador probabilístico, las decisiones cercanas al umbral deben tratarse con cautela.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/onicai/Julia-2-GGUF
- Modelo original: https://huggingface.co/SupersonicLabs/Julia-2
- Repositorio llama_cpp_canister: https://github.com/onicai/llama_cpp_canister
- Script de conversión: https://github.com/onicai/llama_cpp_canister/blob/main/scripts/convert_julia_2.py
