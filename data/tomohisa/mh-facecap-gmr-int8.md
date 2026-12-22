# tomohisa/mh-facecap-gmr-int8

## Resumen

MH FaceCap · GMR Head v4.0 INT8 es una conversión específica para navegador del modelo Google GMR Head v4.0, un modelo de reconstrucción facial 3D que estima parámetros de identidad y postura de cabeza a partir de una imagen RGB y una matriz de intrínsecos de cámara. Lo publica el desarrollador tomohisa como parte del proyecto MH FaceCap, una aplicación web de captura facial, y no constituye una release oficial de Google.

El modelo original se distribuye bajo licencia Apache 2.0 y esta conversión mantiene la firma de inferencia con conciencia de cámara (`inference_with_camera_to_image`) y la salida de identidad, eliminando rutas de ejecución no utilizadas y cuantizando los pesos densos grandes a INT8 por canal con cuantización dinámica de activaciones. El resultado es un fichero LiteRT (TFLite) de 476.652.544 bytes (aproximadamente 0,44 GB) pensado para ejecutarse en el navegador mediante LiteRT.

Es relevante porque permite ejecutar reconstrucción facial 3D directamente en cliente, sin enviar fotos a un servidor, con un tamaño de artefacto manejable y latencia adecuada para aplicaciones interactivas de avatares. El modelo está orientado exclusivamente al ajuste aproximado de avatares, no a identificación biométrica ni a mediciones precisas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de regresión de parámetros faciales 3D (base: google/gmr-v4); arquitectura interna no detallada en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | INT8 por canal con cuantización dinámica de activaciones |
| Idiomas soportados | no aplica (entrada de imagen, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (fichero ensamblado de 476.652.544 bytes, SHA-256 `bfbe713fb9c8a859e82372feb3758e3e32b21ef77699bdb7bdde1973d7f30639`), distribuido en partes gzip con manifiesto `int8.json` |

## Arquitectura y entrenamiento

El modelo es una conversión de Google GMR Head v4.0 (revisión `d035e2875e132e7b82924862c5e05974b041364c`). La model card no detalla la arquitectura interna del modelo original ni los datos de entrenamiento, número de tokens o proceso de ajuste. Se sabe que el modelo original es un modelo de reconstrucción facial 3D que produce coeficientes de identidad y una firma de cámara, y que esta conversión elimina rutas de ejecución no utilizadas y cuantiza los pesos densos grandes a INT8 por canal con cuantización dinámica de activaciones.

La firma de inferencia expuesta es `inference_with_camera_to_image`, que acepta dos entradas: `color_image` (RGB uint8, tensor de forma 1 × 252 × 252 × 3) y `camera_to_image` (float32, matriz 3 × 3 de intrínsecos de cámara). La salida incluye `identity.coefficients`, de los cuales MH FaceCap utiliza las primeras 170 entradas para la cabeza. No se dispone de información sobre el proceso de entrenamiento, dataset, ni si hubo técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de visión de este tipo).

## Capacidades

- Reconstrucción facial 3D aproximada a partir de una imagen RGB de 252 × 252 píxeles y una matriz de intrínsecos de cámara 3 × 3.
- Estimación de coeficientes de identidad (las primeras 170 entradas de `identity.coefficients` se usan para la cabeza en MH FaceCap).
- Firma de inferencia con conciencia de cámara, lo que permite adaptar la reconstrucción a distintas condiciones de captura.
- Ejecución en navegador mediante LiteRT/TFLite, sin dependencia de servidor.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo de visión especializado.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Ajuste de avatares en aplicaciones web: el modelo recibe una foto del usuario y una matriz de intrínsecos de cámara y devuelve coeficientes de identidad que se usan para configurar un avatar 3D aproximado, todo ejecutado en el navegador con LiteRT.
- Filtros y efectos de realidad aumentada en cliente: al ejecutarse localmente, permite aplicar efectos faciales personalizados sin subir imágenes a un servidor, reduciendo latencia y mejorando la privacidad.
- Pruebas de concepto de captura facial en dispositivos móviles: el tamaño de 0,44 GB y el formato TFLite lo hacen viable en navegadores móviles con LiteRT, aunque la latencia depende del dispositivo.
- Generación de avatares para videojuegos o experiencias interactivas: los coeficientes de identidad pueden alimentar un pipeline de rigging facial aproximado para personajes.
- Evaluación de pipelines de reconstrucción facial en entornos con restricciones de red: al no requerir conexión a un backend, es adecuado para demos offline o entornos con conectividad limitada.
- Integración en herramientas de creación de contenido donde se necesite una estimación rápida de identidad facial a partir de una sola imagen, aceptando que la precisión es aproximada y depende de iluminación, pose, recorte e intrínsecos de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ensamblado ocupa 476.652.544 bytes (aproximadamente 0,44 GB), por lo que el uso de memoria es del orden de cientos de megabytes, aunque no se detalla el pico de memoria en ejecución.
- GPU recomendadas: no disponible. Al ser un modelo LiteRT/TFLite orientado a navegador, puede ejecutarse en CPU o en aceleración por GPU/WebGPU/NPU según el runtime LiteRT del dispositivo.
- Cabe en GPU de consumo: sí, por tamaño del artefacto (0,44 GB), aunque no se especifican modelos concretos de GPU.
- Opciones de despliegue: LiteRT (TFLite) en navegador; el fichero se distribuye en partes gzip que deben ensamblarse según `int8.json`, validando SHA-256 antes de descomprimir y comprobando tamaño y checksum del fichero ensamblado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo base es google/gmr-v4 (Google GMR Head v4.0), del que esta conversión deriva; no se dispone de datos de rendimiento de alternativas comparables en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tomohisa/mh-facecap-gmr-int8 | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| google/gmr-v4 (base) | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de reconstrucción facial 3D | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversión específica de aplicación, no una release oficial de Google; el autor lo indica explícitamente.
- Uso previsto exclusivamente para ajuste aproximado de avatares; no está destinado a identificación biométrica ni a mediciones precisas.
- Las estimaciones varían según iluminación, pose, recorte e intrínsecos de cámara.
- La cuantización INT8 por canal con activaciones dinámicas introduce pérdida de precisión frente al modelo original en float; no se documenta la magnitud de esa pérdida.
- La entrada de imagen está fijada a 252 × 252 × 3 RGB uint8; no se documenta preprocesamiento adicional en esta model card (se remite a la model card upstream de GMR Head v4.0).
- El fichero se distribuye en partes gzip que requieren ensamblado y validación manual de SHA-256 y tamaño; un ensamblado incorrecto produce un modelo inválido.
- No se incluyen fotos de usuario, sesiones ni coeficientes de identidad individuales en el repositorio.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; el modelo base también es Apache 2.0.
- No se dispone de información sobre sesgos del modelo, idiomas (no aplica) ni comportamiento en producción más allá de lo indicado.

## Enlaces

- Hugging Face: https://huggingface.co/tomohisa/mh-facecap-gmr-int8
- Modelo base: https://huggingface.co/google/gmr-v4
- Aplicación MH FaceCap: https://tomosud.github.io/mh-facecap/
- Model card upstream de GMR Head v4.0: https://github.com/google/gnm/blob/main/gnm/prediction/models/cards/gmr_head_v4_0.md
