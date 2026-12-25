# zoria-lm/Zoria-OCR-Mini

## Resumen

Zoria OCR Mini es un modelo de vision-lenguaje especializado en OCR y reconocimiento de texto manuscrito (HTR) en ucraniano, desarrollado por zoria-lm como fine-tuning completo de Qwen/Qwen3.5-9B. Recibe una foto o un escaneo de una página y devuelve, en una única pasada, las regiones detectadas con su tipo (`handwritten`, `printed`, `formula`, `table`, `annotation`, `image`, `graph`), sus coordenadas normalizadas (0..999) y el texto transcrito de cada región.

Forma parte del conjunto Zoria OCR Trio y es la variante más ligera del mismo, con 9.409.813.744 parámetros en BF16 y un repositorio de 18,8 GB. Su principal innovación es un enfoque de decodificación restringida a nivel de carácter: cada carácter es un token y el vocabulario de salida se limita a los caracteres presentes en los datos de entrenamiento, lo que evita que el modelo "adivine" palabras conocidas. Con consenso MBR y relectura por bandas horizontales alcanza 0,943 de composite en el test de RUKOPYS, por encima de Karb-4B (0,944) en archivo y escuela, y cerca del Trio completo (0,951).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen/Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en BF16 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B |
| Dataset de entrenamiento | UkrainianCatholicUniversity/rukopys |
| Tamano del repositorio | 18,8 GB |

## Arquitectura y entrenamiento

Zoria OCR Mini es un fine-tuning completo (no LoRA) de Qwen/Qwen3.5-9B, un transformer multimodal con capacidad de entrada de imagen y texto. El modelo se entrena sobre el split `train` del dataset RUKOPYS, excluyendo el split `dev` y las páginas sintéticas de cuadernos; el ajuste se realiza durante 4 épocas, con la última únicamente sobre `train` a resolución completa, y los pesos finales son la media de tres checkpoints.

La particularidad técnica es la tokenización a nivel de carácter: cada carácter constituye un token independiente y la decodificación se restringe al conjunto de caracteres observados en el entrenamiento (el vocabulario se documenta en `zoria_vocab.json`). Esto convierte la tarea en una transcripción literal en lugar de una generación probabilística de palabras, lo que reduce errores de sustitución léxica en manuscritos. En inferencia, la calidad se maximiza combinando MBR (Minimum Bayes Risk) sobre 6 lecturas de la página, dos escalas (1,0 y 0,85) y una relectura adicional en dos y tres bandas horizontales, cuyos textos se votan en `combine.py`.

## Capacidades

- OCR de página completa en una sola pasada: devuelve una línea por región con el formato `x1 y1 x2 y2 <tipo> texto`; las coordenadas van de 0 a 999 y `↵` indica salto de línea dentro de una región.
- Reconocimiento de escritura manuscrita (HTR) y de texto impreso en ucraniano.
- Detección y clasificación de regiones en 7 tipos: `handwritten`, `printed`, `formula`, `table`, `annotation`, `image` y `graph`.
- Análisis de layout implícito: la propia detección de regiones y la asignación de coordenadas permiten reconstruir la estructura de la página.
- Conversacional (`conversational` en los tags): soporta diálogo en el pipeline image-text-to-text.
- Decodificación restringida al vocabulario de caracteres del entrenamiento.
- Integración con endpoints compatibles (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Digitalización de archivos históricos: el modelo lee escaneos de páginas de archivo según el test RUKOPYS, donde obtiene el mejor composite por fuente (0,954); su salida estructurada por regiones y coordenadas permite reconstruir el orden de lectura en fondos documentales.
- Procesamiento de dictados escolares: con 0,964 en la categoría `диктанти` del test, resulta adecuado para corregir y digitalizar trabajo manuscrito escolar en lote.
- Extracción de datos para sistemas RUKOPYS: la función `parse()` de `zoria_mini/train_v2.py` convierte la salida a JSON de regiones, de modo que puede integrarse directamente como etapa de parsing documental en pipelines existentes.
- Segmentación y enrutado de documentos: la clasificación de regiones (`handwritten`, `printed`, `formula`, `table`, `image`, `graph`) permite alimentar etapas posteriores distintas según el tipo de contenido.
- Digitalización de notas y apuntes universitarios: obtiene 0,913 en la categoría universitaria, útil para pipelines de apuntes de estudiante, si bien es donde presenta menor ventaja.
- Lectura de documentos con tablas y fórmulas: al etiquetar regiones `table` y `formula`, puede servir como paso previo a un parser tabular o a un modelo de razonamiento matemático.
- Evaluación y benchmark de modelos OCR en ucraniano: el repo publica scripts (`eval_v2.py`, `reread.py`, `combine.py`) para reproducir el protocolo con `rukopys-eval`, útil como baseline de referencia.

## Benchmarks y rendimiento

Resultados del test oficial de RUKOPYS (scorer `rukopys-eval`, 382 páginas, presupuesto de imagen 4,19 MP). Para Mini se reporta la configuración MBR + bandas (6 relecturas + 2 y 3 bandas horizontales):

| Modelo | Composite ↑ | DetF1 ↑ | ClassAcc ↑ | RegionCER ↓ | PageCER ↓ |
|---|---|---|---|---|---|
| Zoria OCR Mini (MBR + bandas) | 0,943 | 0,943 | 0,985 | 0,053 | 0,064 |
| Zoria OCR Mini (solo MBR) | 0,941 | 0,943 | 0,985 | 0,055 | 0,066 |
| Karb-4B (native, greedy) | 0,944 | 0,949 | 0,987 | 0,048 | 0,067 |
| Zoria OCR Trio | 0,951 | 0,942 | 0,989 | 0,041 | 0,056 |

Desglose por fuente (MBR + bandas):

| Modelo | Archivo | Dictados | Escuela | Universidad |
|---|---|---|---|---|
| Zoria OCR Mini | 0,954 | 0,964 | 0,927 | 0,913 |
| Karb-4B | 0,949 | 0,965 | 0,924 | 0,924 |

Mini supera a Karb-4B en archivo y escuela, y va por detrás en apuntes universitarios. La versión greedy sin `--samples`, `--scales` ni bandas es aproximadamente 11 veces más rápida pero algo peor.

## Requisitos de hardware

- VRAM para inferencia: el propio autor indica que se requieren ≥ 40 GB de GPU con los pesos en BF16 (9,4 B parámetros, tamaño de repo 18,8 GB).
- Con cuantización de 4 bits el peso rondaría los 5-6 GB, pero no se documentan checkpoints cuantizados ni valores de VRAM medidos en la información proporcionada; la viabilidad de cuantizar este modelo no está verificada.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16.
- GPU de referencia: A100 40/80 GB, H100 o GPUs de >= 40 GB de memoria.
- Despliegue: el autor instruye `vllm==0.33.0` y los scripts `zoria_mini/eval_v2.py`, `reread.py` y `combine.py`; no se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles cifras absolutas; el coste de la configuración de alta calidad es 6 lecturas MBR más 2 relecturas por bandas (un orden de magnitud superior al modo greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Composite RUKOPYS | Licencia | Notas |
|---|---|---|---|---|---|
| Zoria OCR Mini | 9,41 B | no disponible | 0,943 | Apache 2.0 | Fine-tuning de Qwen3.5-9B; modelo individual |
| Zoria OCR Trio | no disponible | no disponible | 0,951 | no disponible | Sistema de tres modelos, mismo desarrollador |
| Karb-4B | ~4 B (según nombre) | no disponible | 0,944 (greedy) | no disponible | Baseline nativo greedy sobre RUKOPYS |

Frente a Karb-4B, Mini es más grande pero rinde de forma comparable y destaca en archivo y escuela con la configuración de voto MBR. El Trio completo supera a Mini (+0,008 composite) a costa de combinar tres modelos.

## Limitaciones y advertencias

- Idioma: solo ucraniano (`language: uk`); no hay soporte documentado de otros idiomas, incluido el castellano.
- Especialización estrecha: está optimizado para OCR/HTR de páginas; otras tareas del modelo base Qwen3.5-9B no se garantizan tras el fine-tuning completo.
- Configuración de lógica propia: el resultado del test se obtiene combinando 6 lecturas MBR y relectura por bandas; con decodificación greedy la calidad baja y sin el pipeline `combine.py` no se reproduce la tabla publicada.
- Sesgo de vocabulario: la decodificación restringida a caracteres de entrenamiento evita invenciones léxicas, pero implica que cualquier carácter fuera de `zoria_vocab.json` es indecodificable.
- Datos de evaluación limitados: los resultados proceden de test de RUKOPYS (382 páginas, 4,19 MP); el propio autor señala que la configuración se eligió sobre 48 páginas de dev y que el test se consultó dos veces. No hay evidencia de generalización fuera del dominio RUKOPYS.
- Licencia Apache 2.0: permite uso comercial, redistribución y modificación, con obligación de incluir la licencia y la cláusula de cambio; el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe revisarse.
- Integración limitada: no hay documentación de cuantizaciones, latencia ni soporte en servidores alternativos a vLLM.
- Riesgo de alucinación: no se documenta explícitamente; los errores medidos son de carácter (CER 0,053) y de detección (DetF1 0,943), lo que acota el riesgo en el dominio evaluado pero no lo elimina.
- Modelo recién publicado (creado el 24-12-2026, 0 descargas y 0 likes): sin validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoria-lm/Zoria-OCR-Mini
- Zoria OCR Trio: https://huggingface.co/zoria-lm/Zoria-OCR-Trio
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Scorer oficial RUKOPYS: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Dataset de entrenamiento: UkrainianCatholicUniversity/rukopys
- Scripts de inferencia y evaluación en el repo del Trio: https://huggingface.co/zoria-lm/Zoria-OCR-Trio/blob/main/zoria_mini/train_v2.py
