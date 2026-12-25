# terens-tare/granite-docling-v2-500m-bf16

## Resumen

`terens-tare/granite-docling-v2-500m-bf16` es un repositorio de pesos publicado en Hugging Face por el usuario `terens-tare` que, por su nombre, corresponde a una versión en precisión bf16 de un modelo de 500 millones de parámetros de la familia Granite Docling v2, orientada al procesado de documentos (conversión de documentos a formatos estructurados tipo Markdown/HTML, extracción de tablas, fórmulas y layout). No se trata de un modelo entrenado desde cero por este autor: el repositorio se limita a redistribuir pesos en bf16 bajo licencia Apache 2.0.

La model card es mínima: únicamente declara la licencia `apache-2.0` y no aporta información sobre arquitectura, datos de entrenamiento, tokenizador, longitudes de contexto ni proceso de cuantización. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline asignado y sin idiomas declarados, lo que indica una publicación muy reciente (creada y actualizada el 25 de diciembre de 2026) y sin validación por parte de la comunidad.

Su relevancia práctica es limitada pero concreta: un modelo de 500 M en bf16 ocupa del orden de 1 GB de pesos, por lo que puede ejecutarse en GPU de consumo y en CPU con herramientas de inferencia habituales, siendo útil para pipelines de digitalización documental en local. Al proceder de un repositorio de terceros sin documentación propia, debe tratarse como un espejo no verificado de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica familia Granite Docling v2, detalles no documentados en el repositorio) |
| Parametros totales | 500 M (según el identificador del repositorio) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (según el identificador del repositorio); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no confirmado en el repositorio; el sufijo `bf16` sugiere safetensors en precisión bfloat16 |

## Arquitectura y entrenamiento

No hay información publicada en el repositorio sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. El único dato técnico inferible del identificador es el tamaño (500 M de parámetros) y la precisión de los pesos (bf16).

Por el nombre del modelo, cabe situarlo en la línea Docling de IBM, orientada a la conversión de documentos en modelos de visión-lenguaje compactos, pero el repositorio de `terens-tare` no incluye tokenizador, configuración, chat template ni referencias al repositorio upstream, por lo que todos esos extremos quedan sin documentar.

## Capacidades

- Procesado y conversión de documentos a formato estructurado (Markdown/HTML), inferido del nombre del modelo; no hay confirmación en la model card.
- Extracción de tablas y layout documental: no confirmado en la información disponible.
- Reconocimiento de fórmulas y elementos gráficos: no confirmado.
- Generación de texto libre, razonamiento o código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multietapa: no disponible.
- Soporte multilingüe: no disponible (el campo de idiomas no está declarado).
- Modo de pensamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Digitalización de archivo documental en local: con 500 M de parámetros y pesos bf16 (aproximadamente 1 GB), el modelo puede desplegarse en una estación de trabajo sin conexión para convertir PDFs escaneados o documentos ofimáticos a Markdown en un pipeline por lotes.
- Extracción de contenido de facturas y albaranes: encadenado a un OCR previo o directamente sobre imagen de página, permitiría estructurar campos y tablas en un flujo de contabilidad automatizada, siempre que se valide la salida en datos propios.
- Construcción de corpus para RAG: conversión de manuales técnicos y normativa a texto estructurado con jerarquía de títulos antes de la indexación vectorial, aprovechando que el modelo cabe en una GPU de consumo.
- Prototipado en portátil con GPU integrada o discreta de gama media: permite evaluar la calidad de extracción documental antes de escalar a un modelo mayor en servidor.
- Procesado en entornos con requisitos de soberanía del dato: al ser pesos Apache 2.0 ejecutables localmente, encaja en escenarios donde no se permite enviar documentos a APIs externas.
- Evaluación comparativa de la familia Docling: el repositorio sirve como fuente de pesos bf16 para reproducir experimentos frente al modelo original en fp32 o en cuantizaciones de menor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB solo para pesos en bf16; con caché KV y overhead de runtime, del orden de 2-4 GB para entradas de página completa (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con soporte bf16 (Ampere o posterior), como RTX 3060/4060/4090, A100, H100 o L4; también viable en CPU con conversión a fp32.
- Cabe en GPU de consumo: sí, con margen amplio en tarjetas de 8 GB o más; en tarjetas de 4-6 GB puede requerir cuantización adicional a int8/int4 no documentada en el repositorio.
- Opciones de despliegue: no documentadas por el autor; por formato y tamaño son razonables Transformers (PyTorch), vLLM o TGI si el modelo es un VLM compatible, y llama.cpp/Ollama solo si se dispone de una conversión GGUF que este repositorio no aporta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| terens-tare/granite-docling-v2-500m-bf16 | 500 M (según identificador) | no disponible | Apache 2.0 | Hugging Face, 0 descargas, sin documentación | Espejo bf16 de terceros |
| Modelo original Granite Docling v2 (upstream de IBM) | no disponible en la información | no disponible | no verificado aquí | Repositorio oficial de IBM en Hugging Face | Fuente presumible de los pesos |
| Docling (herramienta de conversión documental de IBM) | no aplica (framework) | no aplica | MIT (según el proyecto, no verificado aquí) | GitHub / PyPI | Alternativa de software que integra los modelos Docling |

No se dispone de datos verificados de benchmarks ni de especificaciones del modelo upstream en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La model card no contiene información técnica: sin arquitectura, tokenizador, contexto ni instrucciones de uso, la integración en producción exige inspeccionar los ficheros del repositorio o recurrir al modelo original de IBM.
- Repositorio de terceros: `terens-tare` no es el autor original de Granite Docling; no hay verificación de que los pesos coincidan bit a bit con los oficiales ni de que la licencia Apache 2.0 se aplique correctamente a la redistribución.
- Riesgo de alucinación en la transcripción de documentos: los modelos de conversión documental pueden omitir celdas de tabla, inventar texto en zonas de baja calidad o alterar fórmulas; requiere validación automática y muestreo humano.
- Idiomas no declarados: no se puede asumir buen rendimiento en castellano ni en documentos con mezcla de idiomas sin evaluación previa.
- Sin datos de sesgo ni de robustez frente a documentos degradados, manuscritos o layouts inusuales.
- Licencia Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia, pero la ausencia de NOTICE o de ficheros de atribución en el repositorio debe subsanarse antes de redistribuir.
- 0 descargas y 0 likes: no hay evidencia comunitaria de funcionamiento correcto de los ficheros publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/terens-tare/granite-docling-v2-500m-bf16
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
