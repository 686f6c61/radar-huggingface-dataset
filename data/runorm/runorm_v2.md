# RUNorm/RUNorm_v2

## Resumen

RUNorm v2 es un conjunto de pesos para la librería `runorm` (versión 2), un paquete de normalización de texto en ruso pensado para preparar la entrada de sistemas de síntesis de voz (TTS). Su función es convertir a palabras los números, fechas, importes monetarios, unidades, abreviaturas y texto en alfabeto latino presentes en una frase, aplicando las flexiones de caso, género y número correctas en ruso. Lo desarrolla el proyecto RUNorm y se distribuye bajo licencia MIT.

El repositorio agrupa todos los modelos del pipeline en subdirectorios: un clasificador de slots (34,4 M de parámetros), un "lector" que decide cómo expandir abreviaturas y cómo leer cada token (40,9 M), un transliterador cirílico basado en un char-RoFormer propio (8,6 M) y grafos ONNX para CPU. El clasificador y el lector parten de `deepvk/RuModernBERT-small` y se ajustan por separado para cada tarea. El paquete descarga los pesos automáticamente en la primera llamada.

Su relevancia práctica está en la mejora medible frente a la versión anterior y a alternativas basadas en reglas: sobre un conjunto sintético de 12 800 frases de 52 dominios cotidianos, RUNorm v2 acierta el 84,3 % de las líneas completas frente al 73,6 % del modo sin modelos (`ml=False`) y al 14,5 % de RUNorm v1. El coste es de velocidad: unas 40 líneas por segundo en CPU frente a 1 438 líneas por segundo sin modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de tres modelos: clasificador de slots y lector basados en `deepvk/RuModernBERT-small` (encoder transformer), más un transliterador char-RoFormer propio sin preentrenamiento |
| Parámetros totales | 83,9 M en total: clasificador 34,4 M, lector 40,9 M, transliterador 8,6 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; se distribuyen pesos originales y grafos ONNX para CPU |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT (código, datos y pesos) |
| Formato de pesos | Pesos del framework `runorm` en subdirectorios (`case_clf_prod/`, `reader_prod/`, `tag_translit/`) y grafos ONNX en `onnx/` |

## Arquitectura y entrenamiento

El pipeline combina un detector y diccionarios incluidos en el paquete con tres modelos neuronales que resuelven las decisiones dependientes del contexto. El clasificador de slots (`case_clf_prod/`, 34,4 M de parámetros, 136 MB) determina el tipo de entidad y su caso, género y número. El lector (`reader_prod/`, 40,9 M, 161 MB) elige la expansión de una abreviatura y la forma de lectura. El transliterador (`tag_translit/`, 8,6 M, 33 MB) asigna una etiqueta de lectura a cada letra latina; es un char-RoFormer entrenado desde cero, sin preentrenamiento. Clasificador y lector se obtuvieron ajustando `deepvk/RuModernBERT-small` de forma independiente para cada tarea, de modo que sus backbones no son compartidos. Se incluyen además grafos ONNX (297 MB) para ejecución en CPU.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó sobre un conjunto sintético de 12 800 frases procedentes de 52 dominios cotidianos con etiquetado manual, y sobre 501 frases de texto real (Wikipedia, Google TN y un corpus legacy) con 1 090 entidades anotadas. El pipeline puede funcionar sin pesos neuronales (`RUNorm(ml=False)`), apoyándose solo en reglas y diccionarios, y recurre a los modelos cuando la decisión depende del contexto.

## Capacidades

- Normalización de texto en ruso para TTS: expansión de números, fechas, importes, unidades y abreviaturas a palabras con la flexión correcta.
- Resolución de caso en construcciones ambiguas dependientes del contexto.
- Desambiguación del significado de abreviaturas polisémicas.
- Lectura de texto en alfabeto latino fuera de diccionario mediante transliteración a cirílico.
- Detección de entidades que requieren expansión (números, latinismo, abreviaturas con punto) mediante detector y diccionarios del propio paquete.
- Modo sin modelos neuronales (`ml=False`) para despliegues de altísimo rendimiento basados en reglas y diccionarios.
- Compatibilidad de API con RUNorm v1 (`load(model_size=..., device=..., workdir=...)`).
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni modo de razonamiento extendido; su alcance es exclusivamente la normalización de texto.

## Casos de uso

- Preprocesado de texto para TTS en ruso: insertar RUNorm v2 en la tubería antes del sintetizador para que importes, fechas y abreviaturas se pronuncien correctamente; el 84,3 % de líneas completas en el conjunto sintético y el 86,0 % en texto real lo sitúan por encima del modo basado solo en reglas.
- Lectura de notificaciones y avisos financieros: convertir "15 450 ₽" o "14.03" en "пятнадцать тысяч четыреста пятьдесят рублей" y "четырнадцатого марта", con el caso correcto según la preposición precedente.
- Sistemas de atención al cliente por voz: normalizar respuestas generadas que contengan números de pedido, importes o fechas antes de enviarlas al motor de voz, evitando que el sintetizador reciba dígitos o latinismos.
- Accesibilidad y lectura de documentos: preparar texto de facturas, contratos o correos para su lectura en voz alta con un sintetizador en ruso, incluyendo la expansión de abreviaturas con punto.
- Despliegue en CPU de bajo coste: los grafos ONNX permiten ejecutar la inferencia en CPU a unas 40 líneas por segundo, suficiente para lotes offline o servicios con moderada concurrencia; el modo `ml=False` alcanza 1 438 líneas por segundo cuando el contexto no es crítico.
- Integración en pipelines de datos: normalizar grandes corpus en ruso antes de entrenar o evaluar modelos de voz, usando el modo basado en reglas para el grueso y los modelos neuronales en las líneas donde el detector marque ambigüedad.
- Investigación en normalización de texto: el repositorio separa clasificador, lector y transliterador, lo que permite sustituir o reevaluar componentes de forma aislada sobre los conjuntos de evaluación descritos.

## Benchmarks y rendimiento

Evaluación sobre 12 800 líneas sintéticas de 52 dominios cotidianos (etiquetado manual, línea válida solo si es correcta por completo) y sobre 501 líneas de texto real con 1 090 entidades:

| Medida | Valor |
|---|---:|
| Dominios, líneas completas | 10 790 / 12 800 (84,3 %) |
| Dominios, sin políticas discutibles | 11 370 / 12 800 (88,8 %) |
| Texto real, entidades correctas | 953 / 1 090 (87,4 %) |
| Texto real, líneas sin errores | 431 / 501 (86,0 %) |
| Texto real, corrupción del texto original | 1 / 501 (0,2 %) |

Comparativa sobre las mismas 12 800 líneas:

| Sistema | Líneas completas | Líneas con "materia prima" en la salida | Velocidad |
|---|---:|---:|---:|
| RUNorm v2 | 10 790 (84,3 %) | 18,4 % | ~40 líneas/s (CPU) |
| RUNorm v2, `ml=False` | 9 419 (73,6 %) | 18,4 % | 1 438 líneas/s |
| NormNorm 0.2.0 | 8 254 (64,5 %) | 22,8 % | 43 000 líneas/s |
| RUNorm v1 | 1 855 (14,5 %) | 53,6 % | 2 líneas/s (RTX 4090) |

La métrica "materia prima" (dígito, latinismo o abreviatura con punto que permanece en la salida) es un indicador groso de fallo, comparable entre sistemas pero no interpretable como tasa absoluta de error. El autor advierte de que el conjunto de referencia codifica las políticas de este proyecto y que parte de las discrepancias con otros sistemas son decisiones distintas, no errores.

## Requisitos de hardware

- VRAM estimada para inferencia: los modelos suman 83,9 M de parámetros; en precisión completa ocupan del orden de 0,33 GB de pesos y el repositorio completo pesa 0,6 GB, por lo que caben holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifica ninguna en la documentación; el pipeline está pensado para CPU (grafos ONNX) y la comparativa menciona ejecución de RUNorm v1 en RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de pesos cualquier tarjeta con más de 1 GB de VRAM es suficiente; el cuello de botella es de latencia, no de memoria.
- Opciones de despliegue: paquete Python `runorm` desde PyPI, con descarga automática de pesos en la primera llamada; grafos ONNX para CPU; modo `ml=False` sin modelos neuronales.
- Latencia y throughput: ~40 líneas/s en CPU con modelos y 1 438 líneas/s en modo `ml=False`; no se publican cifras de latencia por línea ni de throughput en GPU.

## Comparativa con modelos similares

| Sistema | Enfoque | Líneas completas (12 800) | Materia prima en salida | Velocidad | Licencia |
|---|---|---:|---:|---:|---|
| RUNorm v2 | Reglas + 3 modelos neuronales | 10 790 (84,3 %) | 18,4 % | ~40 líneas/s (CPU) | MIT |
| RUNorm v2, `ml=False` | Solo reglas y diccionarios | 9 419 (73,6 %) | 18,4 % | 1 438 líneas/s | MIT |
| NormNorm 0.2.0 | Solo reglas, sin dependencias | 8 254 (64,5 %) | 22,8 % | 43 000 líneas/s | No disponible |
| RUNorm v1 | Versión anterior | 1 855 (14,5 %) | 53,6 % | 2 líneas/s (RTX 4090) | MIT |

## Limitaciones y advertencias

- Solo cubre ruso; no hay soporte multilingüe más allá de la transliteración de latinismos.
- La evaluación se realizó sobre un conjunto de referencia que codifica las políticas del propio proyecto; las comparativas con terceros deben leerse con esa cautela.
- El indicador de "materia prima en la salida" es groso y no debe interpretarse como tasa absoluta de fallo.
- Es desarrollo temprano: la API no está congelada y las cifras cambian entre versiones.
- El modo con modelos es unas 36 veces más lento que el modo basado en reglas (~40 frente a 1 438 líneas/s en CPU), lo que puede ser limitante en servicios de alta concurrencia.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de dominio; el modelo no genera texto libre, por lo que el riesgo de alucinación se limita a expansiones incorrectas de entidades.
- Licencia MIT sin restricciones conocidas para uso comercial, pero conviene verificar las licencias de los componentes base (`deepvk/RuModernBERT-small`) antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RUNorm/RUNorm_v2
- Paquete `runorm` en PyPI: https://pypi.org/project/runorm/
- NormNorm (alternativa comparada): https://github.com/usunrise88/NormNorm
- Modelo base del clasificador y el lector: https://huggingface.co/deepvk/RuModernBERT-small
