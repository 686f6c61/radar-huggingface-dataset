# sforero77/sam3-cali-edificaciones

## Resumen

Adaptador LoRA sobre `facebook/sam3` que especializa la cabeza de segmentación semántica del modelo para detectar edificaciones en la ortofoto de Santiago de Cali, usando el prompt de texto "building". Lo ha publicado `sforero77` en nombre de GeoAI LATAM y el estudio completo con su código están en el repositorio `geoai-latam/SAM3GEO`. El adaptador se entrenó sobre la ortofoto de 10 cm del IGAC reescalada a 20 cm, con las huellas de edificios de Overture Maps como etiquetas.

El modelo no espesa pesos completos: es un adaptador PEFT de rango 16 que se carga encima de SAM 3 y modifica prácticamente solo la proyección semántica y capas de atención. En las seis teselas de 200 m reservadas para evaluación, la cabeza semántica de SAM 3 sin ajustar obtiene un IoU de píxel del 0,52 y con el LoRA sube al 0,55, frente al 0,42 del flujo habitual de unión de instancias sin ajuste.

Su relevancia es metodológica y acotada: demuestra que un ajuste de 16,9 minutos en una GPU de 5,1 GB (RTX 4060 Laptop) basta para adaptar un modelo de segmentación por prompts a una ortofoto concreta. El alcance es limitado, pues no se ha probado fuera del sur de Cali ni con otras orttofotos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alfa 32) sobre `facebook/sam3`, con cabezal semántico y codificador DETR |
| Parametros totales | No disponible (el adaptador es de rango 16; el tamaño del repo es de 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (segmentación de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (`language: es`); el prompt es textual y aquí se usa "building" |
| Licencia | SAM License de Meta (`license: other`), heredada de SAM 3 y aplicable a los derivados |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `facebook/sam3` y ajusta únicamente la cabeza de segmentación semántica. Las capas modificadas son las proyecciones q/k/v/o de las últimas 8 capas del codificador de imagen y del codificador DETR, además de la proyección semántica completa. El LoRA usa rango 16 y alfa 32.

El conjunto de entrenamiento son 142 ventanas de 200 m tomadas cada 50 m sobre un mismo sector de Cali, con giros y espejos como aumentación. Las ventanas se separan más de 100 m de las teselas de evaluación para evitar solapamiento. El entrenamiento duró 6 épocas con AdamW, tasa de aprendizaje 0,0002 y pérdida BCE + Dice, y consumió 16,9 minutos en una RTX 4060 Laptop GPU con 5,1 GB de VRAM.

## Capacidades

- Segmentación semántica por prompt de texto: devuelve un mapa de probabilidad de 288 × 288 que se reescala a la tesela original.
- Detección de edificaciones en ortofotos aéreas de 20 cm de resolución.
- Condicionamiento mediante prompt textual ("building" en el ejemplo de la model card).
- Integración con PEFT y Transformers (`Sam3Model`, `Sam3Processor`, `PeftModel`).
- No ajusta instancias, solo la cabeza semántica.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales más allá de la entrada de imagen y texto del modelo base.

## Casos de uso

- Inventario de edificaciones urbanas a partir de ortofotos municipales: el modelo devuelve un mapa probabilístico de edificaciones que puede umbralizarse para obtener la huella aproximada, útil en municipios sin datos catastrales actualizados.
- Actualización de cartografía base: al comparar el mapa semántico con las huellas de referencia (por ejemplo, Overture) se localizan altas y bajas y se priorizan revisiones de campo.
- Control de cambios en zonas de expansión urbana: al aplicar el adaptador sobre ortofotos de dos fechas se detecta el crecimiento del suelo construido por diferencia de máscaras.
- Estimación de superficie construida para estudios de densidad: la salida semántica permite calcular el área edificada por celda, algo más robusto que contar instancias cuando estas se solapan.
- Alimentación de modelos de riesgo o de planificación: la máscara de edificaciones sirve como capa de entrada en modelos de inundación, calor urbano o accesibilidad.
- Punto de partida para ajustes regionales: el procedimiento (LoRA sobre SAM 3 con etiquetas de Overture) es reproducible en otras ciudades con presupuesto de GPU muy bajo; el propio autor lo documenta en `geoai-latam/SAM3GEO`.
- Segmentación asistida en flujos de teledetección: con el prompt "building" el modelo puede ejecutarse sobre teselas en un pipeline por lotes para preetiquetar y reducir la anotación manual.

## Benchmarks y rendimiento

IoU de píxel medido contra las huellas de Overture en seis teselas de 200 m no usadas en entrenamiento:

| Configuracion | IoU promedio |
|---|---:|
| SAM 3 sin ajuste, unión de instancias («building») | 0,42 |
| SAM 3 sin ajuste, cabeza semántica | 0,52 |
| SAM 3 + este LoRA, cabeza semántica | 0,55 |

El adaptador mejora las seis teselas evaluadas; la mejora mínima es de 0,01. La mayor parte de la ganancia frente al uso habitual procede de leer la cabeza semántica (0,42 → 0,52), y el LoRA añade unos 3 puntos (0,52 → 0,55).

## Requisitos de hardware

- Inferencia: el adaptador añade muy poco sobre SAM 3; no se publica la VRAM de SAM 3 en la información disponible.
- Entrenamiento: 16,9 minutos en una RTX 4060 Laptop GPU con 5,1 GB de VRAM.
- Cabe en GPU de consumo; la RTX 4060 Laptop es la única referencia documentada.
- Despliegue: Transformers con PEFT; el ejemplo de la model card usa `Sam3Model.from_pretrained("facebook/sam3")`, `PeftModel.from_pretrained(..., "sforero77/sam3-cali-edificaciones")` y `Sam3Processor`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 3 + este LoRA (`sforero77/sam3-cali-edificaciones`) | Adaptador LoRA rango 16 sobre SAM 3 | Segmentación de imagen | IoU 0,55 en 6 teselas de Cali | SAM License de Meta | PEFT, Hugging Face |
| SAM 3 sin ajuste (`facebook/sam3`) | No disponible en la información | Segmentación de imagen | IoU 0,52 (cabeza semántica) y 0,42 (instancias) | SAM License de Meta | Hugging Face |
| SAM 3 + cabeza semántica sin LoRA | No disponible | Segmentación de imagen | IoU 0,52 en las mismas teselas | SAM License de Meta | Hugging Face |

No se dispone de comparaciones con otros modelos de segmentación de edificaciones en la información proporcionada.

## Limitaciones y advertencias

- Entrenado en un único sector del sur de Cali; las teselas de evaluación son vecinas de las de entrenamiento, por lo que la ganancia puede no transferirse a otras ciudades u ortofotos.
- La etiqueta de referencia es Overture Maps, que no incluye todos los edificios: el modelo aprende también los huecos de esa fuente.
- Solo ajusta la cabeza semántica (dónde hay edificación), no la segmentación por instancias.
- Licencia SAM License de Meta, que se hereda a derivados; conviene revisar sus condiciones antes de un uso comercial.
- No se proporcionan datos de sesgo ni de tasas de alucinación; las salidas son mapas de probabilidad que requieren umbral y revisión.
- La distribución de pesos del adaptador es de 0,0 GB y no se documenta el tamaño exacto de los ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sforero77/sam3-cali-edificaciones
- Modelo base SAM 3: https://huggingface.co/facebook/sam3
- Licencia de SAM 3: https://huggingface.co/facebook/sam3/blob/main/LICENSE
- Repositorio del estudio: https://github.com/geoai-latam/SAM3GEO
- GeoAI LATAM: https://geoailatam.terrnova.com
- Overture Maps (fuente de etiquetas): no disponible
- Ortofoto IGAC de Cali: no disponible
