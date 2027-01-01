# resoa/garment-view-router-nano

## Resumen

`resoa/garment-view-router-nano` es un clasificador de imágenes muy ligero (53.296 parámetros, 213,5 KB en ONNX) desarrollado por resoa que actúa como router automático de fotos de prendas de vestir. Recibe una imagen RGB de 128×128 píxeles y la asigna a una de cuatro rutas de la pipeline TechyPack: vista completa de la prenda, recorte ajustado de la prenda, primer plano de detalle o imagen no utilizable (borrosa, oscura u ocluida). Su función es evitar que los primeros planos de detalles contaminen las proporciones de los puntos de referencia del CAD y rechazar fotografías que no sirven como entrada.

Es relevante por su relación rendimiento/coste: con solo 53.296 parámetros y ejecución en CPU en 0,32 ms por imagen, alcanza un 90,08 % de precisión global y un macro-F1 de 0,9006 sobre un conjunto de validación disjunto de imágenes de Fashionpedia, frente al 42,33 % de precisión y 0,4171 de macro-F1 de una línea base escalar de cuatro características. No es un modelo de generación ni de razonamiento: es un componente de enrutamiento determinista y barato, pensado para integrarse como etapa previa (Stage A) en pipelines de control de calidad de prendas.

La información pública del repositorio es muy escasa: el tamaño del repositorio figura como 0,0 GB, el pipeline no está definido en Hugging Face y no se declaran idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imágenes ligero; el autor no detalla la arquitectura de red) |
| Parámetros totales | 53.296 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija de 128×128 RGB) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (213,5 KB) |

## Arquitectura y entrenamiento

El autor no publica detalles de la arquitectura interna más allá de que se trata de un clasificador de imágenes con 53.296 parámetros que consume entradas RGB de 128×128 píxeles y produce una de cuatro clases de ruta. La ejecución declarada es de 0,32 ms en CPU y la paridad numérica entre la implementación en PyTorch y la exportación a ONNX es de 1,19e-06, lo que indica que el modelo se entrenó en PyTorch y se exportó a ONNX para inferencia.

En cuanto a los datos, la model card indica que se entrenó con el encuadre de Fashionpedia, primeros planos reales de partes de prendas y fallos sintéticos de desenfoque y exposición. El conjunto de evaluación es `val2020` de Fashionpedia con 1.200 fotos y separación estricta de imágenes (image-disjoint). No se especifican el número total de tokens o muestras de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO.

## Capacidades

- Clasificación de imágenes en cuatro rutas: `full_garment_view`, `tight_garment_crop`, `detail_trim_closeup` y `unusable_occluded_blur`.
- Enrutamiento automático de fotografías subidas a la pipeline TechyPack (etapa A, previa al procesado CAD).
- Detección de imágenes no utilizables por desenfoque, oscuridad u oclusión.
- Evitación de contaminación de proporciones en landmarks de CAD causada por primeros planos de detalle.
- Inferencia en CPU con latencia de 0,32 ms por imagen.
- Exportación ONNX para despliegue portable.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo al no ser un modelo de lenguaje.
- No distingue las vistas frontal y trasera de una camiseta lisa de color uniforme; esa desambiguación se atribuye en la model card a `techypack-spec-vl-3b`.

## Casos de uso

- Control de calidad en recepción de fotografías de producto: el modelo filtra automáticamente las imágenes recibidas y rechaza las borrosas, oscuras u ocluidas antes de que entren en el pipeline de especificaciones técnicas, evitando reprocesos posteriores.
- Enrutamiento previo a la reconstrucción CAD: separa las vistas completas de prenda de los primeros planos de detalle para que estos últimos no se usen en la estimación de proporciones de landmarks.
- Clasificación de lotes masivos en CPU: con 0,32 ms por imagen y 213,5 KB de modelo, permite procesar catálogos completos en servidores sin GPU, por ejemplo en un paso previo de un ETL de imágenes de e-commerce.
- Validación de uploads en aplicaciones de usuario: integrado en el backend de una app de inventario textil, descarta fotos inservibles en el momento de la subida y guía al usuario a repetir la captura.
- Selección de recortes para fichas técnicas (tech pack): el encuadre `tight_garment_crop` permite dirigir la imagen a la pipeline de extracción de medidas y costuras, mientras que `full_garment_view` se reserva para la vista general.
- Preprocesado en pipelines de visión mayores: como componente de bajo coste, decide a qué rama de un sistema de visión por computador (segmentación de prenda, extracción de detalles, rechazo) debe ir cada imagen.
- Automatización de curaduría de datasets de moda: clasifica y limpia colecciones de imágenes de prendas antes de entrenar modelos mayores, eliminando muestras defectuosas de forma automática.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `val2020` de Fashionpedia (1.200 fotos, disjuntas por imagen):

| Métrica | Modelo | Línea base escalar de 4 características |
|---|---:|---:|
| Precisión global | 90,08 % | 42,33 % |
| Macro-F1 (4 clases) | 0,9006 | 0,4171 |

| Clase de ruta | F1 en validación |
|---|---:|
| `full_garment_view` | 0,8896 |
| `tight_garment_crop` | 0,8393 |
| `detail_trim_closeup` | 0,8852 |
| `unusable_occluded_blur` | 0,9884 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo pesa 213,5 KB en ONNX y está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; el autor reporta 0,32 ms por imagen en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) sería sobredimensionada para este modelo.
- Cabe en cualquier hardware consumer, incluidos microcontroladores o CPUs de servidor sin aceleración.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 0,32 ms por imagen en CPU según el autor; el throughput no se publica, pero a esa latencia el límite práctico sería el coste de decodificación de la imagen.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `resoa/garment-view-router-nano` | 53.296 | no aplica (imagen 128×128) | 90,08 % precisión, macro-F1 0,9006 en Fashionpedia val2020 | MIT | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta sesgos de dataset ni demográficos.
- Riesgo de error: no distingue vistas frontales de traseras en prendas lisas y de color uniforme; esa tarea se delega en `techypack-spec-vl-3b`.
- Limitación de dominio: entrenado con el encuadre de Fashionpedia, primeros planos reales de partes de prendas y fallos sintéticos de desenfoque y exposición; el rendimiento fuera de ese dominio (otras taxonomías de moda, imágenes de otro tipo) no está garantizado.
- Limitación de entrada: la imagen debe redimensionarse a 128×128 RGB; detalles finos por debajo de esa resolución no se capturan.
- Restricciones de licencia: licencia MIT, permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveat para producción: el modelo solo realiza enrutamiento en cuatro clases; no valida calidad de prenda ni medidas, y no debe usarse como sustituto de un QA visual completo.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB; conviene verificar la integridad de los artefactos ONNX antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/resoa/garment-view-router-nano
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
