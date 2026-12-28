# strangelab/Waraqa-Arabic-Book-OCR-Compact-ONNX

## Resumen
Waraqa Arabic Book OCR Compact ONNX es una variante compacta en formato ONNX del modelo base ieasybooks-org/waraqa, orientada a la conversion de libros arabes escaneados en PDF a texto, Markdown o EPUB directamente en CPU. La publica el usuario strangelab bajo licencia Apache 2.0 y su pipeline de Hugging Face es image-to-text. El objetivo es reducir el peso de los modelos de layout de pagina: pasa de 224,12 MB a 138,66 MB con el lector por defecto, y de 214,29 MB a 128,83 MB si se elige el lector opcional INT8.

La propuesta practica es el despliegue en entornos sin GPU. El modelo se ejecuta con onnxruntime a traves del paquete waraqa 0.1.2, que permite elegir este repositorio con la variable de entorno WARAQA_HUB_REPO sin modificar la aplicacion. Los datos declarados por el autor muestran 380 de 383 paginas con texto identico al upstream, lo que hace de esta version una alternativa util cuando el tamano de descarga o el footprint en disco importan.

El detalle tecnico clave es que el lector de lineas se mantiene y solo cambia el modelo de layout de pagina. Esa sustitucion reduce el peso a costa de pequenas diferencias en la geometria de recortes: 25 de 27 imagenes exportadas son identicas y la mayor diferencia de frontera es de 1 pixel, suficiente para alterar el orden de cifras en tablas. Los benchmarks de la model card son medidas de acuerdo con el upstream, no de calidad absoluta de OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline imagen-a-texto con lector de lineas y modelo de layout de pagina) |
| Parametros totales | No disponible (repo de 0,2 GB; pesos del modo libro: 138,66 MB en v1 por defecto y 128,83 MB con lector INT8) |
| Parametros activos | No es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 opcional para el lector de lineas (`--version v1-int8`); se empaquetan seis archivos ONNX seleccionados |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria `onnx`, ejecutable con onnxruntime en CPU) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion/empaquetado en ONNX del repositorio ieasybooks-org/waraqa (`base_model_relation: quantized`). Funciona como un sistema OCR de dos componentes: un lector de lineas de texto que se conserva respecto al upstream y un modelo de layout de pagina sustituido por una version mas pequena. El resultado son seis archivos ONNX seleccionados, cinco de ellos compartidos entre el modo por defecto y el modo INT8. No se detallan la arquitectura interna del lector, el numero de capas ni la composicion del conjunto de entrenamiento original.

La innovacion practica es el control de tamano y la compatibilidad sin cambios de codigo. Mediante `WARAQA_HUB_REPO=strangelab/Waraqa-Arabic-Book-OCR-Compact-ONNX` la aplicacion waraqa 0.1.2 descarga estos pesos en lugar de los oficiales. El autor indica que no midio ventajas de velocidad ni de memoria: en dos ejecuciones por version sobre cuatro paginas, el upstream promedio 4,92 s y esta version 4,97 s, excluyendo el tiempo de instalacion.

## Capacidades
- OCR de libros arabes escaneados a texto, Markdown y EPUB, ejecutado en CPU con onnxruntime.
- Analisis de layout de pagina: deteccion y exportacion de regiones/crops a partir de imagenes de pagina.
- Conversor de PDF completo mediante el paquete `waraqa` (instalable con `pip install waraqa==0.1.2`).
- Soporte de dos modos de lector: por defecto y opcional INT8 (`--version v1-int8`).
- Salidas en `book.md`, `book.txt` y registros JSON Lines por pagina.
- Procesamiento selectivo de paginas (`--pages 4-7`, `--page`).
- Capacidades multilingues limitadas a arabe e ingles.
- No dispone de tool calling, razonamiento multi-paso, agentes, vision general ni audio: es un modelo especializado de OCR documental.

## Casos de uso
- Digitalizacion masiva de fondos arabes en entornos sin GPU: se invoca `waraqa book.pdf -o result` y se obtienen Markdown, texto y EPUB; el peso reducido (138,66 MB frente a 224,12 MB) facilita la distribucion en contenedores y CI.
- Bibliotecas digitales y archivos patrimoniales: permiten convertir lotes de PDF escaneados en texto buscable e indexable con un modelo ligero ejecutable en CPU compartida.
- Preservacion de textos clasicos (el tag `turath` apunta a esa tradicion bibliografica): el modelo esta orientado a libros arabes, no a formularios o facturas.
- Pipelines de publicacion academica: generacion de Markdown o EPUB para repositorios de lectura, con la aplicacion oficial sin cambios y solo una variable de entorno para fijar este repositorio.
- Verificacion de despliegue reproducible: el autor publica un ejemplo comparando la salida con `cmp original/book.md compact/book.md`, util como prueba de regresion en un pipeline que controla versiones de pesos.
- Procesamiento en servidores modestos o portatiles: con `--version v1-int8` el lector reduce el peso a 128,83 MB; el autor advierte que elegir INT8 puede cambiar las palabras.

## Benchmarks y rendimiento
La model card publica medidas de acuerdo con el upstream (waraqa 0.1.2), no puntuaciones de calidad de OCR. Se presentan tal cual, marcadas como no verificadas en el model-index.

| Metrica (conjunto) | Valor |
|---|---|
| Pesos upstream, modo libro por defecto | 224.123.345 bytes |
| Pesos compactos, modo libro por defecto | 138.663.290 bytes |
| Pesos compactos con lector INT8 | 128.831.190 bytes |
| Pesos upstream con lector INT8 | 214.291.245 bytes |
| Paginas con texto identico al upstream (lector por defecto) | 63 de 63 |
| Caracteres de pagina sin cambios en 63 paginas | 62.636 |
| Ediciones de caracteres frente al upstream en 63 paginas | 0 |
| Paginas con texto identico usando lector INT8 | 23 de 23 |
| Imagenes exportadas identicas con lector por defecto | 25 de 27 |
| Mayor diferencia de frontera de crop en 27 imagenes | 1 pixel |
| Tiempo medio por cuatro paginas, upstream (dos ejecuciones en CPU) | 4,92 s |
| Tiempo medio por cuatro paginas, compacto (dos ejecuciones en CPU) | 4,97 s |
| Paginas con texto identico (320 paginas Misraj adicionales, posiciones 81-400) | 317 de 320 |
| Registros JSON Lines identicos (320 paginas) | 316 de 320 |
| Paginas con orden de digitos distinto (320 paginas) | 1 |
| Imagenes exportadas identicas (184 imagenes) | 171 |
| Ediciones de caracteres frente a Markdown normalizado, upstream | 110.139 |
| Ediciones de caracteres frente a Markdown normalizado, compacto | 110.168 |
| Caracteres de referencia normalizados | 467.389 |

Alcance de las pruebas: cupon de 23 paginas y 40 paginas de Misraj-DocOCR (datos del autor, `verified: false` en todas las metricas).

## Requisitos de hardware
- Inferencia en CPU con onnxruntime; no requiere GPU.
- Repositorio de 0,2 GB; pesos del modo libro por defecto de 138,66 MB y 128,83 MB con lector INT8.
- No se especifica memoria RAM minima en la informacion disponible; el autor declara que no midio ventajas de memoria.
- GPUs recomendadas: no disponible; el modelo esta pensado para CPU.
- No se publica VRAM ni requisitos de tarjeta grafica.
- Despliegue: CLI `waraqa` (PyPI, version 0.1.2), onnxruntime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: 4,92 s (upstream) y 4,97 s (compacto) por cuatro paginas en un Mac, dos ejecuciones; no se reporta throughput en paginas por segundo.
- Caveat de disco: una instalacion existente puede almacenar dos copias en cache de los pesos compartidos entre repositorios.

## Comparativa con modelos similares

| Modelo | Framework | Peso (modo libro) | Texto identico al upstream | Licencia | Uso |
|---|---|---|---|---|---|
| Upstream ieasybooks-org/waraqa (por defecto) | No disponible | 224,12 MB | Referencia | Segun repo upstream | Paquete oficial, opcion por defecto |
| Upstream ieasybooks-org/waraqa (INT8) | No disponible | 214,29 MB | Referencia | Segun repo upstream | Lector INT8 |
| Este modelo, por defecto | ONNX/onnxruntime | 138,66 MB | 380 de 383 paginas | Apache 2.0 | CPU, seleccion via `WARAQA_HUB_REPO` |
| Este modelo, INT8 | ONNX/onnxruntime | 128,83 MB | 23 de 23 paginas (cupon de prueba) | Apache 2.0 | CPU, `--version v1-int8` |

Alternativas de OCR de arabe de otros proveedores (por ejemplo, Tesseract, EasyOCR o Kraken) no aparecen evaluadas en la informacion disponible; no hay datos comparativos con ellas. Para recorte de lineas ya segmentadas, el autor remite al lector original de ieasybooks-org/waraqa, que no necesita el modelo de layout.

## Limitaciones y advertencias
- Las cifras de "identico al upstream" miden fidelidad al modelo original, no la precision del OCR frente a la pagina real; no hay metricas CER/WER frente a transcripcion humana.
- Un cambio de 1 pixel en la frontera de un crop puede alterar el orden de las cifras entre celdas de tabla; el autor recomienda usar el layout original para reproducir tablas y comprobar los numeros importantes contra el escaneo.
- El lector opcional INT8 puede cambiar las palabras; el autor avisa explicitamente de que elegir INT8 puede modificar el resultado.
- La variante compacta se evaluo solo con el cupon de 23 paginas y 40 paginas de Misraj en el modo por defecto; el cupon INT8 solo cubre las 23 paginas del cuadernillo (menos de 40 MB de muestra en ese caso), por lo que el alcance es reducido.
- Solo se han validado arabe e ingles; el idioma arabe se trabaja en esta variante porque el modelo esta especializado en libros arabes.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion en OCR: no se reporta tasa; los propios datos muestran 110.168 ediciones de caracteres frente al Markdown normalizado, aun sin estimar la direccion del error.
- Restricciones de licencia: Apache 2.0 declarada en el repositorio; estos ONNX son una cuantizacion del base `ieasybooks-org/waraqa`, sin informacion adicional de la licencia del original.
- El tiempo de instalacion no se incluye en las medidas; una instalacion previa puede duplicar pesos en cache.
- No se declara soporte de GPU ni de frameworks distintos de onnxruntime.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/strangelab/Waraqa-Arabic-Book-OCR-Compact-ONNX
- Modelo base: https://huggingface.co/ieasybooks-org/waraqa
- Paquete PyPI: https://pypi.org/project/waraqa/0.1.2/
- Conjunto de datos de prueba: https://huggingface.co/datasets/Misraj/Misraj-DocOCR/tree/46fa01beac2c8d912434e8c9144a1aa7ec9d6132
- Issue con el PDF de ejemplo: https://github.com/ieasybooks/waraqa/issues/10
