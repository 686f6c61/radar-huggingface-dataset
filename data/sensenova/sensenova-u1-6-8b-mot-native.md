# sensenova/SenseNova-U1.6-8B-MoT-Native

## Resumen

SenseNova-U1.6-8B-MoT-Native es una distribución de pesos del checkpoint base SenseNova-U1.6-8B-MoT, desarrollado por SenseNova (OpenSenseNova), empaquetado específicamente para el runtime Python oficial SenseNova-U1. El repositorio no introduce un modelo nuevo: consolida el checkpoint original en un único fichero BF16 y añade dos variantes cuantizadas a 8 bits (FP8 E4M3FN W8A8 e INT8 ConvRot W8A8) listas para su uso con el runtime, que realiza la cuantización dinámica de activaciones en tiempo de inferencia.

El modelo pertenece a la familia U1.6, centrada en generación y edición de imágenes con corrección automática nativa mediante generación intercalada de texto e imagen. Según la model card, U1.6 mejora la estética (un 10 % en evaluaciones subjetivas de usuario frente a U1.5), la precisión tipográfica en infografías densas (un 7 % de mejora relativa media en UltraTextBench gracias a la autocorrección) y la expresividad creativa en retratos, pósteres e ilustraciones.

La relevancia de esta release es práctica: ofrece artefactos de 8 bits (18,87 GB frente a 35,07 GB en BF16) con informes de conversión y sumas SHA256, lo que reduce los requisitos de VRAM y facilita el despliegue en GPUs de gama alta para inferencia de difusión de imágenes. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo de difusion para generacion de imagenes, con ramas de texto y de generacion de imagen; detalles en la model card del checkpoint base) |
| Parametros totales | 8B (segun el nombre del modelo) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 consolidado; FP8 E4M3FN W8A8; INT8 ConvRot W8A8 (588 capas lineales de atencion/MLP cuantizadas) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, FP8, INT8) y GGUF en repositorio separado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del checkpoint base. Lo que sí se documenta es el esquema de cuantizacion de esta release: las variantes FP8 e INT8 cuantizan 588 capas lineales de atencion y MLP, cubriendo tanto la rama de texto como la de generacion de imagen. El runtime oficial cuantiza dinamicamente las activaciones y ejecuta multiplicacion de matrices en FP8 o INT8; la variante INT8 ConvRot aplica ademas una rotacion en BF16. El resto de operaciones y capas no cuantizadas mantienen computo en coma flotante. El fichero BF16 es una consolidacion de los shards originales, no una cuantizacion.

Respecto al entrenamiento, la model card indica que U1.6 parte de U1.5 y se orienta a estetica, expresion creativa y autocorreccion nativa mediante generacion intercalada de texto e imagen. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La innovacion destacable es el mecanismo de autocorreccion: el modelo genera una infografia, la revisa contra el prompt y corrige errores de texto preservando tipografia y diseno.

## Capacidades

- Generacion de imagenes texto-a-imagen (text-to-image) con prompts descriptivos largos y control de resolucion (1024×1024 validado; 2048×2048 como resolucion cuadrada de entrenamiento).
- Edicion de imagen (image-to-image) y generacion condicionada por imagen y texto (image-text-to-image), segun los tags del repositorio.
- Generacion intercalada de texto e imagen, que habilita la autocorreccion nativa de infografias y material tipografico.
- Autocorreccion de errores de texto en infografias densas, con mejora relativa media del 7 % en UltraTextBench frente a generacion de una sola pasada.
- Enfasis estetico en retratos, posteres e ilustraciones, con mejor composicion y estilo contemporaneo (10 % de mejora subjetiva frente a U1.5).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino.
- Modo think (etiquetas think) mencionado en el contexto de validacion, pero no validado para este artefacto.

## Casos de uso

- Generacion de infografias con texto denso: el modelo puede producir una infografia, revisarla contra el prompt y corregir errores tipograficos, lo que resulta adecuado para materiales de marketing o divulgacion donde la precision del texto es critica.
- Edicion de imagenes en flujos creativos: mediante image-to-image, un disenador puede partir de un boceto o foto y aplicar transformaciones guiadas por prompt, aprovechando la mejora estetica de U1.6 en composicion.
- Creacion de pósteres y material editorial: el enfasis en retratos, pósteres e ilustraciones y el estilo contemporaneo lo hacen util para agencias que necesitan variantes visuales rapidas.
- Generacion de ilustraciones para documentacion tecnica: diagramas como el ciclo del agua o secciones de apartamentos fueron parte de las pruebas de humo, lo que sugiere utilidad para esquemas explicativos.
- Prototipado visual en pipelines de producto: con las variantes FP8/INT8 (18,87 GB) se puede desplegar en una H100 con menor huella de memoria que el BF16 (35,07 GB), integrando la generacion en servicios internos.
- Generacion de imagenes para contenido en ingles y chino: campanas o interfaces bilingues que requieran texto renderizado en ambos idiomas, apoyandose en la autocorreccion tipografica.
- Experimentacion con cuantizacion en 8 bits: investigadores pueden comparar FP8 E4M3FN e INT8 ConvRot frente a BF16 usando los informes de conversion y checksums incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de humo de generacion (siete imagenes T2I a 1024×1024, 50 pasos, FlashAttention, en H100) que no constituyen un benchmark de calidad ni de velocidad. Se mencionan mejoras relativas cualitativas: 10 % en calidad estetica subjetiva frente a U1.5 y 7 % de mejora relativa media en UltraTextBench con autocorreccion.

| Metrica | Resultado | Contexto |
|---|---|---|
| Calidad estetica subjetiva | +10 % frente a U1.5 | Evaluacion de usuarios |
| Precision de texto en infografias densas | +7 % relativo medio | UltraTextBench, con autocorreccion |
| Pruebas de humo T2I | 7 imagenes, 1024×1024, 50 pasos | H100, sin benchmark de velocidad |

## Requisitos de hardware

- VRAM estimada: el fichero BF16 ocupa 35,07 GB y el FP8/INT8 18,87 GB; a ello hay que sumar activaciones y overhead del runtime. Las variantes de 8 bits requieren `--vram_mode full`.
- GPU recomendadas: la validacion se realizo en H100. Las variantes de 8 bits deberian caber en GPUs con 24-48 GB, aunque no se documentan pruebas en consumer; el BF16 requiere previsiblemente 48 GB o mas.
- Cabe en consumer GPU: no confirmado en la informacion proporcionada; las variantes de 8 bits podrian ajustarse en GPUs de 24 GB, pero no hay validacion publicada.
- Opciones de despliegue: runtime oficial SenseNova-U1 (Python, con `uv sync --locked`), CUDA y drivers segun la guia de instalacion; variantes GGUF en el repositorio SenseNova-U1.6-8B-MoT-GGUF para otros backends.
- Latencia y throughput: no disponibles; las pruebas usaron 50 pasos con FlashAttention sin mediciones repetidas de tiempo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La validacion de este artefacto se limita a siete pruebas de humo T2I; edicion, generacion autoregresiva de texto, generacion intercalada, autocorreccion y otros runtimes no fueron validados para esta release.
- Algunas restricciones complejas del prompt siguen sin cumplirse de forma perfecta, segun la propia model card.
- El modo think y la mejora de prompt no se emplearon en las pruebas de validacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un modelo generativo de imagenes, puede producir contenido inexacto o estereotipado.
- Cobertura linguistica limitada a ingles y chino; el castellano no esta declarado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del checkpoint base y las dependencias del runtime.
- Las variantes FP8/INT8 exigen `--vram_mode full` y dependen de soporte CUDA concreto; la cuantizacion dinamica de activaciones puede introducir diferencias de calidad frente a BF16 no cuantificadas en la documentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-Native
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Variantes GGUF: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-GGUF
- Runtime oficial: https://github.com/OpenSenseNova/SenseNova-U1
- Guia de instalacion: https://github.com/OpenSenseNova/SenseNova-U1/blob/main/docs/installation.md
