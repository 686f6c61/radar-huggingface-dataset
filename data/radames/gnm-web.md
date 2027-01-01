# radames/gnm-web

## Resumen

`radames/gnm-web` es una conversión del regresor de puntos de referencia faciales GNM Landmark Regressor, GLR-Small (`glr_head_small_v4_0`), publicado originalmente por Google dentro de `google/glr-v4`. El modelo predice 729 puntos 2D sobre rostro, cabeza y cuello, cada uno acompañado de una varianza, a partir de un recorte RGB de 448 × 448 píxeles. No es un modelo de lenguaje: es un componente de visión por computador orientado a seguimiento facial en navegador.

La aportación de este repositorio es de empaquetado y portabilidad web, no de entrenamiento: los pesos son los de Google sin reentrenar y se ofrecen en dos formatos, un binario de pesos en punto flotante de 16 bits para el motor WebGPU de la librería `gnm-web` y un `model.tflite` con ocho operaciones de remuestreo sustituidas por una capa totalmente conectada equivalente para que LiteRT.js 2.6.0 lo calcule correctamente sobre WebGPU. El repositorio ocupa 0,1 GB y se publica bajo licencia Apache 2.0.

Su relevancia actual es práctica: permite ejecutar una regresión densa de landmarks faciales en el navegador del cliente, sin servidor y sin dependencias nativas, con una precisión verificada frente al modelo original en CPU (0,12 a 0,24 px de error medio con aritmética de 16 bits y 0,02 a 0,08 px con 32 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de regresion de landmarks faciales (GNM Landmark Regressor, GLR-Small); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 448 x 448 RGB) |
| Tipos de cuantizacion | FP16 (pesos) con cabezas de coordenadas en FP32; TFLite/LiteRT |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `glr_wgsl_fp16.bin` (motor WebGPU de gnm-web), `glr_wgsl_plan.json`, `model.tflite` (LiteRT.js 2.6.0), `metadata.json` (indices de vertices y aristas) |

## Arquitectura y entrenamiento

El modelo es el GLR-Small de Google (`glr_head_small_v4_0`), un regresor de malla facial que produce 729 coordenadas 2D con su varianza a partir de un recorte de 448 × 448. La model card no detalla la arquitectura interna (capas, bloques, mecanismos de atencion), por lo que ese dato figura como no disponible. Tampoco se documentanDataset de entrenamiento, número de tokens o imágenes, ni si hubo fases de ajuste fino.

La innovación técnica de este repositorio es de ingeniería de conversión. Por un lado, los pesos se reexportan como binario de flotantes de 16 bits para el motor WebGPU de `gnm-web`, manteniendo las cabezas de coordenadas en 32 bits. Por otro, en `model.tflite` se reemplazan ocho operaciones de remuestreo por una única capa totalmente conectada matemáticamente equivalente, porque LiteRT.js 2.6.0 no las calcula correctamente en WebGPU. La fidelidad de la conversión está cuantificada: frente al modelo de Google en CPU, el error medio es de 0,12 a 0,24 px con 16 bits y de 0,02 a 0,08 px con 32 bits en imágenes de prueba bien encuadradas, y `model.tflite` coincide con el original en CPU con una desviación del 0,007%.

## Capacidades

- Detección y regresión densa de 729 puntos 2D en rostro, cabeza y cuello a partir de un recorte RGB de 448 × 448.
- Estimación de varianza por punto, lo que permite ponderar la confianza de cada landmark.
- Devolución de `null` cuando no hay cara en la imagen, mediante `tracker.detect(image)`.
- Seguimiento sobre flujo de vídeo/webcam con `tracker.track(video)` y `requestVideoFrameCallback`.
- Ejecución íntegra en el navegador del cliente mediante WebGPU y LiteRT.js 2.6.0.
- Integración mediante la librería TypeScript/JavaScript `gnm-web`, con carga de pesos desde este repositorio o desde una URL propia (`modelUrl`).
- Metadatos de malla: índices de vértices y aristas en `metadata.json`.
- No incluye generación de texto, razonamiento, código, tool calling ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Efectos de realidad aumentada en navegador: usar los 729 puntos con varianza para anclar filtros, gafas o maquillaje virtual a la geometría facial, con ejecución local en WebGPU y sin enviar vídeo al servidor.
- Seguimiento de cabeza para control de personajes: la cobertura de rostro, cabeza y cuello permite animar avatares 3D o controlar la cámara de un juego web a partir de la webcam.
- Comprobación de encuadre en aplicaciones de fotografía: medir si la cara ocupa el área esperada y si está centrada antes de capturar o subir una imagen, mediante la detección con retorno `null` y los puntos devueltos.
- Pruebas de calidad de imagen en pipelines de subida: validar que el rostro es visible y suficientemente grande en un recorte de 448 × 448 antes de aceptarlo en un flujo de datos.
- Verificación de entorno en dispositivos de clientes: el repositorio incluye `selftest.html` para comprobar que el dispositivo del usuario soporta WebGPU y que el modelo da resultados correctos.
- Prototipado sin paso de compilación: la página `examples/index.html` muestra la integración directa en una página HTML, útil para validar la viabilidad de una función antes de integrar `gnm-web` como paquete npm.
- Estabilización de frames en vídeo: la varianza por punto puede usarse para filtrar o suavizar landmarks inestables en fotogramas con oclusión parcial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo aportado es el error de la conversión frente al modelo original de Google en CPU, medido en píxeles del recorte de 448 × 448 sobre imágenes de prueba bien encuadradas:

| Metrica | Valor |
|---|---|
| Error medio frente a original, 16 bits | 0,12 a 0,24 px |
| Error medio frente a original, 32 bits | 0,02 a 0,08 px |
| Diferencia de `model.tflite` frente a original en CPU | 0,007 % |

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,1 GB; el binario de pesos para WebGPU pesa 16,7 MB y el `model.tflite` 33,7 MB. No se publican requisitos de memoria adicionales.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse sobre WebGPU en el dispositivo del cliente.
- GPU de consumo: al ser un modelo de 16,7 MB en FP16, es razonable esperar que quepa en cualquier GPU de consumo con soporte de WebGPU, aunque no hay datos oficiales de compatibilidad por modelo.
- Opciones de despliegue: motor WebGPU de `gnm-web`, LiteRT.js 2.6.0 y, para el modelo original, el formato TFLite de Google.
- Latencia y throughput: no disponibles. El repositorio proporciona `selftest.html` para medir el rendimiento en el dispositivo concreto del usuario.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `radames/gnm-web` | no disponible | imagen 448 x 448 RGB | Apache 2.0 | Hugging Face, npm `gnm-web` |
| `google/glr-v4` (modelo original) | no disponible | imagen 448 x 448 RGB | Apache 2.0 | Hugging Face |
| Alternativas de media-pipe o FaceMesh | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio no es una publicación de Google: los pesos son de Google (`google/glr-v4`, `v4_0/tflite/glr_head_small`) y se redistribuyen bajo Apache 2.0, pero la conversión y el empaquetado son de `radames`.
- La model card aplica los usos previstos del modelo de Google, que excluyen de forma explícita el reconocimiento facial, la identificación biométrica, la vigilancia y el diagnóstico médico. No debe usarse para ninguna de esas finalidades.
- La precisión de la conversión se ha medido sobre imágenes de prueba bien encuadradas; no hay datos sobre robustez en oclusiones, iluminación adversa, perfiles extremos o rostros parcialmente fuera de plano.
- `model.tflite` ha sido modificado respecto al original (ocho operaciones de remuestreo sustituidas por una capa totalmente conectada equivalente) para funcionar con LiteRT.js 2.6.0 en WebGPU; esa modificación está verificada frente al original en CPU, pero no se documentan pruebas en otros motores ni en versiones distintas de LiteRT.js.
- Dependencia de WebGPU: el despliegue está planteado para navegadores con WebGPU disponible; no se documentan mecanismos alternativos de respaldo en el repositorio.
- No hay datos sobre sesgos poblacionales en la detección de landmarks, ni sobre rendimiento diferencial por tono de piel, edad o género.
- Licencia Apache 2.0: permite uso comercial, pero la exclusión de usos biométricos de la model card de Google debe respetarse como restricción de uso previsto, no como cláusula de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad sobre el empaquetado ni soporte comunitario documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/radames/gnm-web
- Modelo base: https://huggingface.co/google/glr-v4
- Demo (Space): https://huggingface.co/spaces/radames/gnm-web
- Autotest en dispositivo: https://radames-gnm-web.static.hf.space/selftest.html
- Repositorio fuente: https://github.com/radames/gnm-web
- Paquete npm: https://www.npmjs.com/package/gnm-web
- Ejemplo sin paso de compilación: https://github.com/radames/gnm-web/blob/main/examples/index.html
