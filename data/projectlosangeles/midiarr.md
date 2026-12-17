# projectlosangeles/midiarr

## Resumen

MIDI Arranger (midiarr) es un modelo seq2seq autorregresivo desarrollado por Project Los Angeles que transforma una pista MIDI de piano solista en un arreglo multiinstrumental completo, con opción de añadir batería. El modelo aborda un problema poco cubierto por la IA generativa musical: la orquestación automática de material MIDI existente, manteniendo la estructura armónica y melódica del piano original mientras añade instrumentos adicionales.

Se distribuyen dos variantes: una base de 140M parámetros entrenada sobre aproximadamente 550.000 pares de piano/arreglo de alta calidad, y una versión "quality enhanced" de 203M parámetros entrenada sobre más de 4,43 millones de pares. El repositorio ocupa 4,1 GB e incluye los pesos en formato `.pth` (PyTorch), un cuaderno de inferencia y un espacio de demostración en Hugging Face. La licencia es Apache 2.0.

El modelo está etiquetado como "first of its kind" por el autor y se presenta como una herramienta especializada para flujos de trabajo de producción musical basados en MIDI, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq autorregresiva (AR) |
| Parametros totales | 140M (variante base) / 203M (variante enhanced) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma del repositorio; el modelo opera sobre datos MIDI) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

El modelo es una arquitectura seq2seq autorregresiva que toma como entrada una secuencia MIDI de piano solista y genera como salida una secuencia MIDI con múltiples pistas instrumentales. El autor no detalla en la model card el tipo exacto de bloques (transformer, atención lineal, etc.), la longitud máxima de secuencia ni el esquema de tokenización MIDI empleado.

El entrenamiento se realizó sobre el Discover MIDI Dataset, un conjunto de pares piano/arreglo de alta calidad. La variante base se entrenó durante 4.604 pasos con una pérdida final de 0,4044 sobre unos 550.000 pares; la variante enhanced se entrenó durante 11.338 pasos con una pérdida final de 0,3172 sobre más de 4,43 millones de pares. No se menciona en la información disponible el uso de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Orquestación automática de MIDI: convierte una pista de piano solista en un arreglo multiinstrumental.
- Añadido opcional de batería al arreglo generado.
- Generación de pistas MIDI para múltiples instrumentos a partir de una única entrada.
- Preservación de la estructura armónica y melódica del piano original (según la descripción del autor).
- Dos niveles de calidad/velocidad: modelo base (140M) y modelo enhanced (203M).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- **Producción musical asistida**: un compositor introduce una idea de piano en MIDI y obtiene en segundos un arreglo orquestal completo que puede editar en su DAW, acelerando la fase de maquetación.
- **Prototipado rápido de bandas sonoras**: para cine, videojuegos o publicidad, el modelo permite generar versiones orquestadas de temas de piano para presentar a clientes antes de contratar arreglistas.
- **Educación musical**: estudiantes de composición pueden comparar su piano original con el arreglo generado para estudiar decisiones de orquestación e instrumentación.
- **Generación de contenido para bibliotecas musicales**: productores que necesitan volumen de pistas instrumentales pueden partir de bancos de MIDI de piano y expandirlos a arreglos completos con batería opcional.
- **Preproducción en estudios**: los arreglos generados sirven como guía temporal para músicos de sesión, indicando qué instrumentos y registros cubrir.
- **Investigación en generación musical simbólica**: el modelo y el Discover MIDI Dataset permiten reproducir y extender experimentos de seq2seq sobre MIDI, así como entrenar variantes con datos propios.
- **Automatización de arreglos para karaoke o versiones instrumentales**: a partir de una pista de piano se pueden generar acompañamientos multiinstrumentales para versiones sin voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida de entrenamiento de cada variante (0,4044 para el modelo base tras 4.604 pasos; 0,3172 para el enhanced tras 11.338 pasos), sin métricas de evaluación estandarizadas ni comparaciones cuantitativas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Por el tamaño (140M–203M parámetros en precisión completa), el modelo es pequeño y previsiblemente cabe en GPU de consumo, pero el autor no publica cifras.
- **GPU recomendadas**: no disponible. No se especifican GPU de referencia (A100, H100, RTX 4090, etc.).
- **GPU de consumo**: no confirmado explícitamente; por tamaño de parámetros es plausible que funcione en GPU consumer, pero no hay datos oficiales.
- **Opciones de despliegue**: el autor proporciona un cuaderno de inferencia en PyTorch y un Space de demostración en Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `.pth` y la naturaleza MIDI del modelo no encajan con esos runners estándar de LLM).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor lo describe como "first of its kind" en orquestación MIDI automática, pero no se aportan alternativas ni comparaciones. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- **Idioma y dominio**: el modelo está orientado exclusivamente a datos MIDI y etiquetado en inglés; no es un modelo de texto general.
- **Dependencia del dataset**: el rendimiento está ligado a la distribución del Discover MIDI Dataset; estilos musicales poco representados (música no occidental, géneros electrónicos, etc.) pueden degradar la calidad del arreglo.
- **Riesgo de alucinación musical**: como modelo generativo, puede producir arreglos con instrumentación incoherente, disonancias o partes no deseadas que requieren revisión humana.
- **Contexto y longitud**: no se documenta la longitud máxima de secuencia MIDI soportada; piezas largas podrían requerir segmentación manual.
- **Formato de pesos**: los pesos están en `.pth`, lo que exige cargar el código del autor en PyTorch; no hay versiones GGUF ni compatibles con runners estándar.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (Discover MIDI Dataset) antes de explotar comercialmente los arreglos generados.
- **Madurez**: el repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un proyecto reciente sin validación comunitaria extensa.
- **Documentación incompleta**: faltan detalles de arquitectura, tokenización, contexto y evaluación, lo que dificulta reproducir el entrenamiento o auditar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/projectlosangeles/midiarr
- Pesos del modelo base (140M): https://huggingface.co/projectlosangeles/midiarr/blob/main/midiarr_trained_model_4604_steps_0.4044_loss.pth
- Pesos del modelo enhanced (203M): https://huggingface.co/projectlosangeles/midiarr/blob/main/midiarr_enhanced_trained_model_11338_steps_0.3172_loss.pth
- Cuaderno de inferencia: https://huggingface.co/projectlosangeles/midiarr/blob/main/inference_code/MIDI_Arranger_Inference_Notebook.ipynb
- Demo Space: https://huggingface.co/spaces/projectlosangeles/MIDI-Arranger
- Dataset de entrenamiento: https://huggingface.co/datasets/projectlosangeles/Discover-MIDI-Dataset
