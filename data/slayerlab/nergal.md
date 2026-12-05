# SlayerLab/NERGAL

## Resumen

NERGAL 2.0.9 (Named Entity Recognition with Grounded Additive Labels) es un sistema híbrido de limpieza de datos personales (PII) para texto en polaco desarrollado por SlayerLab. No es un modelo conversacional ni un pipeline estándar de token-classification: combina un motor de reglas en Python que detecta identificadores verificables mediante formato y checksums con una cabeza NER basada en XLM-RoBERTa-large que añade detecciones contextuales de teléfonos y otras PII que las expresiones regulares no capturan. El resultado de ambas vías se unifica sobre el texto original y se sustituye por marcadores como `[PHONE]` o `[PII]`.

El componente neuronal es un clasificador de tokens fine-tuneado desde FacebookAI/xlm-roberta-large (558,8 millones de parámetros), entrenado con etiquetado BIO para las clases `phone` y `pii` y un umbral de decisión de 0,95. El checkpoint liberado corresponde a la época 5 de 7. Opcionalmente, con `names=True`, se activa un segundo modelo (FastPDN NER — Polish PII, licencia CC-BY-4.0) que enmascara nombres de personas como `[PERSON]`.

Su relevancia práctica reside en el cumplimiento normativo (RGPD, obligaciones de redacción documental en el sector público y legal polaco) y en el rendimiento: alrededor de 80.000 caracteres por segundo en una RTX 4090 con `scrub_many`, `dtype="float16"` y 3 procesos, con un coste adicional del 11 % al activar la detección de nombres. La licencia es mixta: MIT para código, reglas y pesos, y CC-BY-4.0 para el subdirectorio `names/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con cabeza de clasificación de tokens BIO, combinado con motor de reglas Python |
| Parametros totales | 558.848.005 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 (nombres); float16 soportado en inferencia (`dtype="float16"`); otras cuantizaciones no disponibles |
| Idiomas soportados | polaco (pl) |
| Licencia | MIT para código, reglas y pesos; CC-BY-4.0 para `names/` (FastPDN NER) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El núcleo neuronal es un XLM-RoBERTa-large adaptado a token-classification con etiquetas BIO para dos clases: `phone` y `pii`. El checkpoint publicado corresponde a la época 5 de un entrenamiento de 7 épocas, con umbral de decisión fijado en 0,95. El modelo no opera de forma aislada: sus predicciones se unen (unión de conjuntos) con las detecciones del motor de reglas `scrub_pii.py` sobre el texto original. Las reglas aplican comprobaciones de formato, etiquetas contextuales y checksums para identificadores no etiquetados; el modelo aporta detecciones contextuales que las reglas no cubren.

La política de teléfonos (v3) es compartida por ambas vías: se genera un único span por número de 7 o más dígitos, contando códigos de país, de área y letras de teclado, y los números más cortos no se enmascaran por sí solos. El modelo de nombres es independiente (FastPDN NER — Polish PII), se ejecuta en float32 y se distribuye en `names/`; su repositorio original ya no es público, por lo que se conserva la model card en `names/UPSTREAM_README.md`. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Detección y enmascaramiento de números de teléfono, fax y SMS de 7 o más dígitos, incluidos números extranjeros y vanity numbers, con reemplazo por `[PHONE]`.
- Detección de direcciones de correo electrónico, incluidas direcciones rotas o incompletas recuperables, con reemplazo por `[PII]`.
- Detección de identificadores personales polacos: PESEL, pasaporte y documentos de identidad.
- Detección de identificadores de organización: NIP/VAT, REGON, KRS, GEMI, LEI y equivalentes extranjeros, además de números DUNS, BDO y RPWDL etiquetados.
- Detección de identificadores financieros: cuentas bancarias polacas e IBAN extranjeros.
- Detección de números de registro de la propiedad (księga wieczysta, KW), incluso leídos en palabras.
- Detección de contactos electrónicos y acceso: direcciones e-Doręczenia y ePUAP, PIN numéricos etiquetados (incluidos valores `pin=` en URLs) y cuentas GG.
- Detección opcional de nombres de personas, cargos públicos y figuras históricas con `names=True`, con reemplazo por `[PERSON]`.
- Procesamiento por lotes de alta velocidad mediante `scrub_many`.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: no es un modelo generativo.

## Casos de uso

- Redacción de expedientes administrativos: integración en pipelines de publicación de documentos del sector público polaco para eliminar teléfonos, PESEL, NIP y cuentas bancarias antes de la exposición pública, aprovechando la cobertura combinada de reglas y modelo sobre formatos etiquetados y no etiquetados.
- Cumplimiento del RGPD en atención al cliente: limpieza de transcripciones de chats y correos antes de almacenarlos o enviarlos a sistemas de analítica, con sustitución determinista por `[PHONE]` y `[PII]` que preserva la estructura del texto.
- Anonimización de corpus para investigación: preparación de datasets de texto polaco para entrenamiento o publicación, usando `scrub_many` con float16 y varios procesos para procesar grandes volúmenes a aproximadamente 80.000 caracteres por segundo en una RTX 4090.
- Preprocesado de logs y tickets de soporte: eliminación de identificadores de contacto y financieros en registros de sistemas antes de su retención o envío a herramientas de observabilidad.
- Redacción de documentación legal y notarial: enmascaramiento de números de księga wieczysta, KRS y datos de identificación de las partes, incluidos formatos leídos en palabras.
- Limpieza previa a la publicación de resoluciones de contratación: detección de NIP, REGON y datos de contacto de licitadores, teniendo en cuenta la advertencia sobre falsos positivos en secuencias numéricas tras `nr`.
- Anonimización con nombres de personas: activación de `names=True` en flujos donde se requiere eliminar nombres de particulares y cargos públicos, asumiendo el coste adicional del 11 % de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un benchmark de "label-pool" con 344 teléfonos gold y 160 identificadores gold con dígito, del cual se indica que 46 teléfonos y 27 identificadores no reciben ningún carácter enmascarado, pero no se proporcionan métricas agregadas como precisión, recall o F1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 558,8 millones de parámetros, en float16 el peso ronda 1,1 GB y en float32 unos 2,2 GB, a lo que se suma el modelo de nombres en float32.
- GPU recomendadas: RTX 4090 (rendimiento medido por el autor: aproximadamente 80.000 caracteres por segundo con `scrub_many`, float16 y 3 procesos). GPU de gama alta como A100 o H100 no están documentadas para este modelo.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; el autor reporta mediciones en RTX 4090.
- Opciones de despliegue: librería `transformers` con safetensors; el autor indica que no es un pipeline directo de `token-classification`, sino que se usa a través de los scripts `scrub_pii.py` / `scrub_many` del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 80.000 caracteres por segundo en RTX 4090 con la configuración indicada; la detección de nombres añade un 11 % de coste.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio repositorio referencia FastPDN NER — Polish PII como modelo complementario de detección de nombres, pero no se ofrecen datos de rendimiento comparativos entre ambos.

## Limitaciones y advertencias

- No es un anonimizador de propósito general: con `names=False` no elimina nombres de personas, y en ningún modo elimina direcciones postales, fechas de nacimiento, edades, identificadores de redes sociales, URLs ordinarias, matrículas de vehículos ni referencias documentales.
- Los teléfonos e identificadores sin etiqueta pueden escapar: las reglas solo aceptan un teléfono desnudo en las formas nacionales agrupadas `601 234 567` y `22 123 45 67`; un `601234567` plano requiere etiqueta o detección del modelo.
- Los VIN y correos ofuscados (por ejemplo `name (at) domain.pl`) son objetivos de anotación aprobados, pero no hay soporte fiable establecido en la versión 2.0.9.
- Un correo con una palabra en minúscula pegada al dominio (`jan@firma.plkontakt`) se enmascara junto con esa palabra, y el texto pegado antes de una dirección puede enmascararse con ella.
- Un teléfono escrito como partes cortas unidas por dos barras (`12 / 345 / 678`) queda como texto.
- Un span del modelo se extiende sobre toda la secuencia de dígitos en la que termina, pero no cruza un espacio, por lo que un número espaciado puede conservar un grupo no marcado (`28 1020 5558`).
- En el benchmark de label-pool, 46 de 344 teléfonos gold y 27 de 160 identificadores gold con dígito no reciben ningún carácter enmascarado.
- Algunas secuencias de 10 a 13 dígitos tras `nr` en resoluciones de contratación se enmascaran como identificadores sin gold que confirme si son identificadores o referencias de expediente.
- Con entradas que ya contienen marcadores `[PII]`, `[PHONE]` o `[Telefon]`, una etiqueta NIP o REGON puede alcanzar más allá de un marcador hasta un valor con checksum válido, y un valor cortado por un marcador se enmascara parcialmente.
- La licencia es mixta: el uso comercial debe verificar las condiciones de MIT para el núcleo y de CC-BY-4.0 para `names/`, incluida la atribución requerida.
- Riesgo de alucinación no aplicable por no ser generativo, pero sí existen falsos positivos que pueden enmascarar contenido fuera de alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/NERGAL
- Sección de licencia del repositorio: https://huggingface.co/SlayerLab/NERGAL/blob/main/README.md#license
- Modelo base XLM-RoBERTa-large: https://huggingface.co/FacebookAI/xlm-roberta-large
- FastPDN NER — Polish PII (modelo de nombres): https://huggingface.co/ArkadiuszPawlak/fastpdn-ner-polish-pii
- Aviso de licencia del subdirectorio de nombres: https://huggingface.co/SlayerLab/NERGAL/blob/main/names/NOTICE.md
