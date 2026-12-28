# Player1IL/instanslator-packs

## Resumen

Instanslator language packs es un repositorio de artefactos para la aplicación Instanslator, publicado por el usuario Player1IL. No contiene un modelo entrenado desde cero, sino un conjunto de modelos de traducción automática neuronal derivados de la familia Opus-MT de Helsinki-NLP y datos de OCR de Tesseract, empaquetados por pares de idiomas para su descarga bajo demanda desde la aplicación.

El repositorio ocupa 8,3 GB e incluye 30 packs de traducción con direcciones hacia y desde el inglés (árabe, alemán, griego, español, francés, hindi, italiano, neerlandés, polaco, portugués, ruso, turco, ucraniano, chino, hebreo, japonés), convertidos a formato ONNX mediante Hugging Face Optimum, con cuantización dinámica a int8 y decodificadores fusionados. No hubo reentrenamiento: los pesos proceden de los modelos originales de Opus-MT.

Su relevancia práctica reside en que ofrece traducción neuronal offline y verificable por checksums dentro de una aplicación de escritorio, con una huella de memoria reducida gracias a la cuantización int8. La licencia de los modelos de traducción es CC BY 4.0 y la de los datos de OCR es Apache 2.0, por lo que el uso comercial es posible con atribución en el caso de los modelos de traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Opus-MT de Helsinki-NLP), convertido a ONNX con decodificadores fusionados |
| Parametros totales | No disponible de forma agregada; cada pack corresponde a un modelo Opus-MT distinto (los pares `tc-big` son de mayor tamano que los estandar) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dynamic quantization |
| Idiomas soportados | Pares hacia y desde ingles: ar, de, el, es, fr, hi, it, nl, pl, pt, ru, tr, uk, zh, he, ja (el tag `language` del Hub figura como no disponible) |
| Licencia | cc-by-4.0 para los modelos de traduccion; Apache 2.0 para los datos de OCR de Tesseract |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Cada pack de traducción es un modelo Opus-MT original de Helsinki-NLP (por ejemplo `opus-mt-tc-big-ar-en`, `opus-mt-en-de` o `opus-mt-tc-big-en-es`) convertido a ONNX con Hugging Face Optimum, cuantizado dinámicamente a int8 y con los decodificadores fusionados para reducir latencia de inferencia. Los modelos de la variante `tc-big` pertenecen a la familia de traducción multilingüe de OPUS-MT y suelen tener más parámetros que los modelos de par único estándar.

No se realizó reentrenamiento ni ajuste fino: los pesos y el conocimiento lingüístico son los de los modelos publicados por Helsinki-NLP. Los packs de OCR son copias sin modificar de `tesseract-ocr/tessdata_best`, y la aplicación verifica cada archivo contra los checksums que reporta el Hub.

## Capacidades

- Traducción automática neuronal offline por pares de idiomas hacia y desde el inglés.
- Pares disponibles con variantes `tc-big`: árabe, griego, español, francés, italiano, portugués, turco, ruso/ucraniano (modelo compartido `zle`) y lenguas eslavas occidentales (polaco vía `zlw`).
- Pares estándar: alemán, neerlandés, hindi, chino, japonés y otros.
- Ejecución local en formato ONNX con cuantización int8, apta para entornos sin conexión.
- Reconocimiento óptico de caracteres mediante los datos de idioma de Tesseract incluidos en el pack de OCR.
- Verificación de integridad de los artefactos mediante checksums del Hub.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales fuera del OCR.

## Casos de uso

- Traducción de documentos offline en escritorio: la aplicación puede descargar solo el par necesario y traducir texto localmente sin enviar datos a servicios en la nube, lo que resulta adecuado para material sensible.
- Atención al cliente multilingüe: integración de los pares hacia y desde el inglés en una aplicación de escritorio para previsualizar mensajes traducidos antes de responder.
- Localización de contenidos en pipelines de publicación: los modelos ONNX int8 se pueden invocar desde scripts para traducir cadenas de interfaz o documentación con una huella de memoria reducida.
- Procesamiento de documentos escaneados: combinación de los datos de OCR de Tesseract con los modelos de traducción para digitalizar y traducir facturas o formularios escaneados.
- Herramientas educativas: diccionarios y ejercicios de traducción que funcionan sin conectividad, con la ventaja de que todos los recursos se verifican por checksum al descargarse.
- Aplicaciones de viaje o trabajo de campo: traducción puntual en dispositivos sin red mediante los pares más comunes (es, fr, de, it, pt, ar, zh, ja).
- Investigación sobre cuantización de modelos de traducción: comparación de la calidad de Opus-MT en fp32 frente a la versión int8 dinámica publicada en este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; al estar en ONNX int8, la huella por pack es muy inferior a la de los modelos originales en fp32, y el repositorio completo (8,3 GB) no necesita cargarse entero.
- GPU recomendadas: no se especifican; la ejecución en CPU es viable con ONNX Runtime dado el tamaño reducido de los modelos de traducción.
- Compatibilidad con GPU de consumo: presumiblemente cualquier GPU moderna puede ejecutar cada pack por separado, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); las variantes GGUF de los modelos Opus-MT originales se podrían obtener por conversión propia, pero no se distribuyen aquí.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Instanslator language packs (este repo) | Por pack, segun el modelo Opus-MT original | No disponible | CC BY 4.0 (traduccion) / Apache 2.0 (OCR) | ONNX int8 | Paquetes listos para app offline, verificados por checksum |
| Helsinki-NLP Opus-MT (original) | Segun variante (`big` o estandar) | No disponible | CC BY 4.0 | PyTorch / safetensors | Modelos fuente sin cuantizar; requieren conversión a ONNX |
| NLLB-200 (Meta) | Hasta 54,5 B (distil 600 M) | No disponible | CC BY-NC 4.0 | PyTorch | Cobertura de 200 idiomas, pero licencia no comercial |
| M2M-100 (Meta) | 418 M / 1,2 B / 10 B | No disponible | MIT | PyTorch | Traducción multilingüe directa sin pasar por inglés |

## Limitaciones y advertencias

- Los modelos traducen principalmente a través del inglés: los pares no ingleses entre sí requieren dos pasos (por ejemplo es → en → de), lo que puede acumular errores.
- La cuantización dinámica a int8 puede introducir una pérdida de calidad frente a los pesos originales en fp32, no cuantificada en la información disponible.
- La longitud de contexto y los límites de longitud por segmento no están documentados en el repositorio.
- El autor no es Helsinki-NLP: se trata de un empaquetado de terceros; conviene verificar los checksums y la procedencia antes de usarlo en producción.
- Las licencias son distintas por componente: CC BY 4.0 exige atribución para los modelos de traducción, mientras que los datos de OCR son Apache 2.0.
- El repositorio no incluye documentación de API, ejemplos de inferencia ni pruebas de calidad; el usuario debe construir su propio pipeline con ONNX Runtime.
- El modelo carece de capacidad de razonamiento, tool calling o control de estilo; es exclusivamente un traductor por pares y un proveedor de datos de OCR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Player1IL/instanslator-packs
- Opus-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/Opus-MT
- Modelos Opus-MT en Hugging Face: https://huggingface.co/Helsinki-NLP
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Tesseract `tessdata_best`: https://github.com/tesseract-ocr/tessdata_best
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Hugging Face Optimum: https://huggingface.co/docs/optimum
