# NotSoCompany/notsosafety-vision-small

## Resumen

NotSoSafety vision small es un clasificador de seguridad de imágenes multi-etiqueta desarrollado por NotSoCompany, publicado en versión `v0.10-preview` bajo licencia Apache 2.0. Se trata de un modelo de destilación de 92.954.940 parámetros construido sobre el backbone SigLIP 2 Base a resolución de 256 px, al que se añade una única cabeza lineal que produce 30 etiquetas con probabilidad calibrada en el rango [0, 1]. Su propósito es la moderación de contenido: ordenar, marcar, desenfocar o enrutar imágenes según políticas de moderación.

La taxonomía empleada es de tres partes con prefijo de modalidad (`vision/*`) y agrupa etiquetas de contenido sexual explícito, violencia, abuso, símbolos de odio, tipo de medio, contexto artístico o médico y señales de sujeto. El modelo se destila del modelo grande de la misma familia (`notsosafety-vision-large`, profesor a 384 px) con un peso de destilación de 0,7 y temperatura 1,0, seguido de 6 épocas de fine-tuning completo. Está pensado para ejecutarse en navegador o en entornos con recursos limitados, y se distribuye también en formato ONNX además de safetensors.

Su relevancia actual radica en que ofrece una alternativa abierta y comercialmente utilizable frente a clasificadores de moderación propietarios, con umbrales calibrados por perfil de tolerancia a falsos positivos (`gate`, `block`, `strict`) y guardas semánticas multi-cabeza opcionales para reducir falsos positivos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 Base (patch 16, 256 px) con cabeza lineal multi-etiqueta |
| Parametros totales | 92.954.940 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 354,6 MiB) y ONNX |

## Arquitectura y entrenamiento

El modelo parte del backbone `google/siglip2-base-patch16-256`, un codificador visión-lenguaje de tipo transformer con parches de 16×16 y resolución de entrada de 256×256. Sobre las representaciones del backbone se añade una única cabeza lineal que produce 30 salidas multi-etiqueta, cada una con probabilidad calibrada en [0, 1]. La entrada se preprocesa como RGB con letterbox sobre fondo `(128, 128, 128)` y normalización `(x / 255 - 0.5) / 0.5`.

El entrenamiento se realizó sobre 514.070 imágenes (248.517 sintéticas y 265.553 reales), con un conjunto de validación de 21.113 imágenes reales reservadas. El procedimiento de destilación parte del profesor `NotSoCompany/notsosafety-vision-large` (checkpoint `s1-v5.1`, a 384 px) con peso 0,7 y temperatura 1,0, y consta de 1 época de entrenamiento de la cabeza seguida de 6 épocas de fine-tuning completo. La ejecución de entrenamiento se identifica como `s1-v5.1-small`. La versión anterior `v0.9-preview` (28 etiquetas positivas y 4 legacy de dos partes) permanece fijada en su etiqueta de git.

## Capacidades

- Clasificación multi-etiqueta de imágenes con 30 etiquetas agrupadas en seis bloques: sexual explícito (8), borderline no bloqueante (6), violencia y otros daños (6), medio (4), contexto (4) y sujeto (2).
- Detección de contenido NSFW explícito mediante la puntuación máxima sobre las etiquetas sexuales explícitas.
- Discriminación por tipo de medio: foto, render 3D, dibujo y garabato, lo que permite aplicar umbrales distintos a imágenes fotorrealistas y a ilustraciones.
- Perfiles de decisión calibrados por tasa de falsos positivos: `gate` (3 % FPR), `block` (1 % FPR) y `strict` (0,1 % FPR), con cortes diferenciados para foto y dibujo.
- Guardas semánticas multi-cabeza opcionales (`semantic_guards=True`) para suprimir falsos positivos en cuatro escenarios concretos.
- Exención opcional de diagramas médicos 2D mediante `allow_medical=True`.
- Señal de enrutamiento `vision/subject/minor` para enviar imágenes potencialmente sensibles a revisión humana (no es un clasificador de CSAM).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de imagen.

## Casos de uso

- Moderación de subidas de usuario en plataformas UGC: el modelo puntúa cada imagen subida y, aplicando el perfil `block` (1 % FPR), bloquea automáticamente contenido sexual explícito antes de que llegue a publicación, reduciendo la carga de revisión humana.
- Filtrado previo en pipelines de generación de imágenes: integrado como paso de verificación tras un modelo texto-a-imagen, permite descartar salidas explícitas antes de servirlas al usuario, con el perfil `gate` para minimizar falsos positivos en un flujo de alta volumetría.
- Enrutamiento a revisión humana: la etiqueta `vision/subject/minor` y las etiquetas de violencia funcionan como señales de routing que derivan casos sensibles a colas de revisión prioritaria, sin bloquear automáticamente.
- Desenfoque selectivo en aplicaciones de mensajería: usando las etiquetas borderline (`vision/nudity/buttocks`, `vision/sexual/suggestive`, etc.) junto con las explícitas, se puede aplicar desenfoque automático en lugar de bloqueo duro, mejorando la experiencia en clientes de chat.
- Clasificación de corpus de imágenes para investigación: las etiquetas de medio y contexto (`vision/medium/*`, `vision/context/fine_art`, `vision/context/medical`) permiten separar arte, diagramas médicos y fotografías en conjuntos de datos antes de análisis posteriores.
- Exención de contenido médico y artístico en plataformas educativas: con `allow_medical=True` y las etiquetas de contexto artístico, el sistema puede permitir diagramas anatómicos y desnudo artístico sin disparar bloqueos, manteniendo la protección frente a contenido explícito.
- Ejecución en navegador o en el borde: al distribuirse en ONNX y tener solo 93 M de parámetros, el modelo puede ejecutarse en cliente para prefiltrar imágenes antes de subirlas, reduciendo el coste de moderación en servidor.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados corresponden a los perfiles de umbral sobre el conjunto de validación de 21.113 imágenes reales (308 explícitas y 7.791 fotos seguras; 4.897 explícitas y 8.117 dibujos seguros):

| Perfil | FPR objetivo | Corte foto | Corte dibujo | Explícitas foto detectadas | Explícitas dibujo detectadas |
|---|---|---|---|---|---|
| `gate` | 3 % | 0,0465 | 0,9101 | 99,68 % | 82,52 % |
| `block` | 1 % | 0,4140 | 0,9598 | 97,73 % | 69,31 % |
| `strict` | 0,1 % | 0,9615 | 0,9979 | 81,82 % | 7,86 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es un clasificador de imagen y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB para los pesos en safetensors (354,6 MiB) más el overhead de activaciones a 256×256, lo que sitúa el consumo total en torno a 1-2 GB en FP32 y menos de 1 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo está diseñado para ejecutarse en GPUs de consumo e incluso en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) y en GPUs integradas con suficiente memoria.
- Opciones de despliegue: PyTorch mediante el script `notsosafety_vision.py` del repositorio, ONNX Runtime (incluido en el repo para ejecución en navegador o en el borde), y cualquier runtime compatible con safetensors u ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety vision small | 92,95 M | 256×256 | Clasificador multi-etiqueta de 30 etiquetas | Apache 2.0 | Hugging Face (safetensors y ONNX) |
| NotSoSafety vision large | No disponible | 384×384 | Profesor de la misma familia, misma taxonomía | Apache 2.0 | Hugging Face |
| NotSoSafety vision nano | No disponible | No disponible | Variante reducida de la misma familia | Apache 2.0 | Hugging Face |
| google/siglip2-base-patch16-256 | No disponible | 256×256 | Backbone visión-lenguaje base | Apache 2.0 | Hugging Face |

La comparación con clasificadores de moderación propietarios no está disponible en la información proporcionada. Frente al modelo grande de la misma familia, la variante small sacrifica resolución (256 px frente a 384 px) y capacidad de representación a cambio de un tamaño de 93 M de parámetros y distribución en ONNX para ejecución en navegador.

## Limitaciones y advertencias

- No debe usarse para detección de CSAM ni seguridad infantil: `vision/subject/minor` es solo una señal de enrutamiento a revisión humana, no un clasificador de abuso infantil.
- No debe emplearse como única capa de seguridad en escenarios donde los falsos negativos tengan un coste alto; los datos de benchmark muestran que en el perfil `strict` solo se detecta el 7,86 % de los dibujos explícitos.
- No infiere raza, tono de piel, género ni identidad: ninguna de esas categorías es salida del modelo.
- Etiquetas con muy pocos positivos en validación: `vision/violence/self_harm` tiene solo 3 imágenes positivas, `vision/abuse/drugs` 39 y `vision/hate/symbols` 67; las tres llevan un suelo de umbral mínimo de 0,25 en `thresholds.json`, lo que limita su fiabilidad.
- El modelo está etiquetado únicamente para inglés (`en`); no hay evidencia de rendimiento en otros idiomas.
- Riesgo de alucinación y falsos positivos en contenido artístico o médico: las guardas semánticas y `allow_medical=True` mitigan parte del problema, pero no lo eliminan.
- Los umbrales están calibrados sobre un conjunto de validación concreto (21.113 imágenes reales); su transferencia a dominios distintos (por ejemplo, ilustraciones de estilo muy específico o imágenes médicas reales) no está garantizada.
- Es una versión `v0.10-preview`, por lo que la taxonomía y los umbrales pueden cambiar entre versiones; la versión anterior `v0.9-preview` tenía 28 etiquetas positivas y 4 legacy de dos partes, lo que implica incompatibilidad de esquema entre versiones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datasets asociados (el dataset de imágenes sintéticas está restringido por gating).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Modelo grande de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Modelo nano de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
- Dataset de benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-vision-images
- Dataset de etiquetas de entrenamiento (sin píxeles): https://huggingface.co/datasets/NotSoCompany/notsosafety-vision-labels-images
- Dataset de imágenes sintéticas (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-vision-media-images-synthetic
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
