# siv4kumaru/kolam-core

## Resumen

Kolam Core es un modelo de vision de 12,5 millones de parametros desarrollado por siv4kumaru que lee kolams (patrones tradicionales de puntos y lineas) a partir de fotografias o dibujos. El modelo combina un codificador ResNet-34 que procesa la imagen con un decodificador Transformer que predice un digito por cada hueco de la cuadricula, generando una codificacion que puede convertirse en un hipergrafo tipado y ordenado.

El modelo se distribuye en formato ONNX Runtime en dos ficheros (`encoder.onnx` y `decoder.onnx`) mas un `model.json` de configuracion, lo que permite inferencia local en navegador o en servidor sin dependencias de frameworks de deep learning completos. Esta orientado a un caso de uso muy especifico: la digitalizacion estructurada de kolams, con una puntuacion de coincidencia exacta del 64% en 100 kolams nuevos de hasta 12 x 12 puntos.

Su relevancia actual es limitada fuera de ese nicho: es un modelo pequeno, con cero descargas y sin licencia declarada, pensado para un reto o proyecto concreto (Kolam Core Challenge) y no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (codificador) + Transformer decoder (decodificador) |
| Parametros totales | 12,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia limitada por configuracion en `model.json`) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea de vision, sin componente textual natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) + `model.json` |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder para prediccion estructurada. El codificador es una ResNet-34 que acepta imagenes RGB float32 de forma `[1, 3, 384, 384]` normalizadas en `[0, 1]` y produce caracteristicas `mem` junto con una puntuacion `kolam` que indica la probabilidad de que la imagen contenga un kolam. El decodificador es un Transformer autorregresivo que recibe `mem`, un prefijo de tokens `ids` con sus posiciones de fila y columna (`row`, `col`) y una posicion `pos`, y devuelve logits de forma `[1, 11]` para el siguiente token.

El espacio de salida esta restringido a 11 clases: digitos `0`-`8` (IDs 0-8), separador de fila `|` (ID 9), `<end>` (ID 10) y BOS (ID 11). Un decodificador restringido garantiza que las filas alternen entre `cols` y `cols + 1` digitos, lo que impone la estructura de la cuadricula de puntos. El preprocesado de referencia orienta la imagen, preserva la relacion de aspecto y la rellena hasta un cuadrado con el color medio del borde.

El entrenamiento se realizo con un pipeline que renderiza kolams sinteticos validos a partir de etiquetas exactas de huecos, con variaciones de material, iluminacion y perspectiva. Tambien se usaron imagenes reales de kolams y ejemplos que no son kolams para entrenar la puntuacion `kolam`. No se documenta el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Lectura de kolams desde fotos o dibujos, prediciendo un digito por hueco de la cuadricula.
- Puntuacion `kolam` para discriminar imagenes que contienen un kolam de las que no.
- Generacion de una codificacion estructurada convertible a hipergrafo tipado y ordenado.
- Decodificacion restringida que respeta la alternancia de filas (`cols` / `cols + 1` digitos).
- Inferencia en dispositivo via ONNX Runtime (demo en navegador).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalizacion de kolams en aplicaciones educativas: el modelo convierte una foto de un kolam dibujado en el suelo en una codificacion estructurada que puede almacenarse y compararse contra soluciones canonicas.
- Archivado y catalogacion de patrimonio cultural: permite indexar kolams tradicionales a partir de fotografias, generando representaciones de hipergrafo consultables.
- Verificacion automatica de soluciones en retos o competiciones: la codificacion predicha se compara con la etiqueta exacta para puntuar al participante.
- Demo interactiva en navegador: al ejecutarse con ONNX Runtime, puede integrarse en una pagina web que lea kolams del dispositivo del usuario sin enviar imagenes a un servidor.
- Generacion de datos de entrenamiento para modelos mayores: la codificacion estructurada sirve como etiqueta para pipelines sinteticos de renderizado de kolams.
- Control de calidad en pipelines de vision: la puntuacion `kolam` permite filtrar imagenes irrelevantes antes de aplicar el codificador y el decodificador.
- Analisis de estilos de dibujo: al codificar kolams de distintas regiones o autores, se pueden estudiar patrones estructurales de forma cuantitativa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coincidencia exacta de codificacion | 64% en 100 kolams nuevos de hasta 12 x 12 puntos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB, dado que el modelo tiene 12,5 M de parametros y se ejecuta en ONNX Runtime.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer y en CPU de portatil; el demo oficial corre en navegador.
- Opciones de despliegue: ONNX Runtime (Python, JavaScript/Web, C++), con los ficheros `encoder.onnx`, `decoder.onnx` y `model.json`.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 12,5 M de parametros y una imagen de 384 x 384, la inferencia por imagen es del orden de milisegundos en CPU moderna, aunque no se documenta una cifra oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolam Core | 12,5 M | imagen 384 x 384 | Lectura de kolams (image-to-text estructurado) | no disponible | Hugging Face, ONNX |
| Modelos OCR genericos (p. ej. TrOCR) | decenas a cientos de M | imagen variable | Reconocimiento de texto | variable | Hugging Face |
| Modelos de vision-lenguaje pequenos (p. ej. SmolVLM) | cientos de M a miles de M | imagen + texto | Descripcion de imagen | variable | Hugging Face |

No disponible una comparativa directa con modelos equivalentes, ya que Kolam Core resuelve una tarea muy especifica (lectura de kolams a hipergrafo) para la que no se han identificado alternativas publicas comparables.

## Limitaciones y advertencias

- La coincidencia exacta es del 64% en kolams de hasta 12 x 12 puntos; el 36% restante produce codificaciones incorrectas.
- Las predicciones en cuadriculas mayores o estilos de dibujo no familiares deben tratarse como no verificadas y comprobarse contra la imagen de entrada.
- No se declara licencia, por lo que el uso comercial queda sin garantias legales hasta que el autor la especifique.
- No se documentan sesgos conocidos, pero el entrenamiento sintetico con variaciones de material, iluminacion y perspectiva puede no cubrir todos los estilos reales.
- Riesgo de alucinacion estructural: el decodificador restringido siempre emite una codificacion valida en forma, aunque la imagen no contenga un kolam o la lectura sea erronea; la puntuacion `kolam` mitiga pero no elimina este riesgo.
- Sin soporte multilingue ni de texto natural; el espacio de salida esta limitado a digitos 0-8, separador `|` y `<end>`.
- El modelo tiene cero descargas y likes, sin comunidad ni mantenimiento documentado; su uso en produccion conlleva riesgo de abandono.
- El tamano del repo figura como 0.0 GB, lo que puede indicar que los ficheros de pesos no estan subidos o que el reporte de tamano no es fiable.

## Enlaces

- Hugging Face: https://huggingface.co/siv4kumaru/kolam-core
- Reto Kolam Core: https://techonebytwo.com/siv4kumaru/kolam_labs/challenge.html
- Demo en navegador: https://techonebytwo.com/siv4kumaru/kolam_labs/index.html
- Especificacion del hipergrafo: https://github.com/sivOclock/Kolam_Core/blob/059d96eea3299653fbc44ef226d48bedc54404ce/docs/hypergraph_kolams.md#L677
- Preprocesado (reader.ts): https://github.com/sivOclock/Kolam_Core/blob/059d96eea3299653fbc44ef226d48bedc54404ce/kolam_studio/src/reader.ts
- Bucle de decodificacion (reader.worker.ts): https://github.com/sivOclock/Kolam_Core/blob/059d96eea3299653fbc44ef226d48bedc54404ce/kolam_studio/src/reader.worker.ts
