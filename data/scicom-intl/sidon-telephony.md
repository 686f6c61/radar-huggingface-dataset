# Scicom-intl/Sidon-Telephony

## Resumen

Sidon-Telephony es un modelo de restauracion de voz orientado a llamadas telefonicas, desarrollado por Scicom-intl sobre el modelo base sarulab-speech/sidon-v0.1 (a su vez basado en facebook/w2v-bert-2.0). Su tarea es convertir audio telefonico de banda estrecha y ruidoso (8 kHz) en voz limpia de 48 kHz, combinando mejora de voz, restauracion y extension de ancho de banda en un unico paso de audio-a-audio.

La version por defecto, v11.4, tiene 441 millones de parametros (1,76 GB en float32) y se compone de 16 capas de w2v-BERT 2.0 (388M) seguidas del decodificador DAC heredado de sidon-v0.1 (52M). Existe tambien una variante menor, v6, con 246M de parametros (8 capas). El modelo esta afinado especificamente sobre canales telefonicos y ruido de fondo, lo que lo hace relevante para pipelines de transcripcion (ASR) sobre grabaciones de call center, donde la calidad del audio degrada directamente la tasa de error de palabra.

El proyecto se publica bajo licencia Apache 2.0 y se declara explicitamente como trabajo en curso con preprint pendiente, por lo que pesos, codigo y metricas pueden cambiar. A pesar de esa advertencia, la model card ya documenta una bateria amplia de mediciones de WER con Whisper large-v3 y CTC sobre canales telefonicos sinteticos y llamadas reales de CallHome en varios idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder w2v-BERT 2.0 (transformer) + decodificador DAC de sidon-v0.1 |
| Parametros totales | 441M (v11.4, version por defecto); 246M en v6 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float32, 1,76 GB) |
| Idiomas soportados | No disponibles de forma oficial; la model card muestra evaluaciones en malayo, ingles, mandarin, aleman, espanol y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de w2v-BERT 2.0 de 16 capas (388M de parametros) con el decodificador DAC de 52M procedente de sidon-v0.1, sumando 441M en total. Las versiones v6 a v1 reducen el encoder a 8 capas (194M) manteniendo el mismo decodificador. La variante de 441M ocupa 1,76 GB en precision float32.

El modelo parte de sarulab-speech/sidon-v0.1 y se afina sobre canales telefonicos y ruido de fondo. La model card indica que las versiones v7 en adelante incorporan entrenamiento con llamadas grabadas y con Whisper large-v3, mientras que v7 se presenta como la version sin entrenamiento sobre llamadas grabadas ni sobre Whisper large-v3. Las versiones v11.1 a v11.4 comparten los pesos de v11 y anaden filtros para eliminar un zumbido de baja frecuencia en pausas y respiraciones: el porcentaje de zumbido en pausas de CallHome baja del 27% en v11 al 7% en v11.1 y v11.2, y la correlacion repetitiva de la forma de onda en respiraciones a 20/60 ms pasa de 0,35/0,56 en v11.1 a 0,01/0,01 en v11.2. En v11.4 solo 1 de 60 fragmentos (36 extractos de llamadas y 24 frases de LibriSpeech) presenta zumbido, frente a 15 de 60 en v11.2. No se detalla el numero de horas de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Restauracion de voz de extremo a extremo: entrada de audio telefónico de 8 kHz (banda estrecha) y salida de voz a 48 kHz.
- Extension de ancho de banda: reconstruye contenido frecuencial ausente en la senal telefonica.
- Mejora de voz robusta al ruido: entrenado con canales telefonicos y ruido de fondo.
- Reduccion de zumbidos de baja frecuencia en pausas y respiraciones en las versiones v11.1 a v11.4.
- Funciona como modulo de audio-a-audio dentro de pipelines de reconocimiento de voz: reduce la WER de Whisper large-v3 y de reconocedores CTC.
- Soporte multilingue observado en evaluaciones (malayo, ingles, mandarin, aleman, espanol y japones), sin lista oficial de idiomas.
- Variante reducida (v6, 246M) para entornos con menos recursos.
- No dispone de generacion de texto, tool calling, vision ni capacidades de agente.

## Casos de uso

- Transcripcion de call center: preprocesar grabaciones telefonicas de 8 kHz con Sidon-Telephony antes de pasarlas a un ASR como Whisper large-v3 reduce la WER de forma sustancial en llamadas reales (por ejemplo, en la llamada malaya 1 pasa del 31,5% al 5,4% y en la japonesa del 39,3% al 13,9%). Es adecuado porque el modelo está afinado especificamente sobre canales telefonicos y ruido de fondo.
- Enriquecimiento de audio para agentes de voz: convertir la senal de entrada de telefonia a 48 kHz mejora la naturalidad percibida y la calidad de la voz en sistemas de atencion automatica. Los valores SOTA-MOS en CallHome ingles y mandarin (3,60 y 3,52 en v11) respaldan la mejora perceptual.
- Postprocesado de grabaciones legales o medicas con fines de transcripcion: la restauracion reduce el esfuerzo de revision humana porque la salida es inteligible para ASR y para operadores. La version v7 (sin entrenamiento sobre llamadas grabadas ni Whisper) ofrece una alternativa si se requiere mayor trazabilidad sobre ell dataset.
- Generacion de archivo de audio en calidad superior a partir de llamadas historicas: se aplica el modelo a grabaciones archivadas en 8 kHz para obtener copias a 48 kHz utilizables en analisis de voz, estudios acusticos o reentrenamiento de modelos de voz.
- Integracion en pipelines de datos para entrenar modelos de ASR: al pasar las grabaciones telefonicas por Sidon-Telephony se obtiene un corpus mas limpio y de mayor ancho de banda, lo que ayuda a reducir el desajuste entre dominios en el entrenamiento de reconocedores.
- Evaluacion comparativa de reconocedores de voz: el modelo se puede usar como paso de preprocesado estandar para medir ASR sobre datos telefonicos en condiciones homologadas (canales sinteticos, CallHome), como se hace en las tablas de la model card.
- Diagnostico de calidad en pipelines de telefonia: comparar el WER de un ASR sobre audio original y sobre audio restaurado permite detectar degradaciones del canal (codec, ruido) de forma cuantitativa.

## Benchmarks y rendimiento

La model card reporta para las versiones v11.4 (por defecto) una WER media de 3,58 con Whisper large-v3 y de 3,37 con CTC sobre cinco canales telefonicos sinteticos. En la tabla completa de versiones:

| Modelo | Revision | WER Whisper (↓) | WER CTC (↓) | Notas |
|---|---|---:|---:|---|
| v11.4 (por defecto) | `main` | 3,58 | 3,37 | Uso general |
| v11.2 | `v11.2` | 3,58 | 3,35 | Deja zumbido en algunas respiraciones |
| v11.1 | `v11.1` | 3,59 | 3,35 | Sin filtro de respiraciones |
| v11 | `v11` | 3,60 | 3,34 | Sin ambos filtros |
| v10 | `v10` | 3,69 | 3,39 | Version anterior |
| v9 | `v9` | 3,59 | 3,35 | Menos voz silenciada en CallHome |
| v8 | `v8` | 3,66 | 3,52 | Version anterior |
| v7 | `v7` | 3,73 | 3,58 | Sin entrenamiento sobre llamadas grabadas ni Whisper large-v3 |
| v6 | `v6` | 4,35 | 4,38 | Modelo pequeno (246M) |
| v5 | `v5` | 4,34 | 4,23 | Version anterior |
| v4 | `v4` | 4,62 | 4,44 | Version anterior |
| v3 | `v3` | 5,65 | 5,14 | Version anterior |
| v2 | `v2` | 5,76 | 5,19 | Version anterior |
| v1 | `v1` | 6,09 | 5,39 | Version anterior |

Ejemplos por idioma (WER de Whisper large-v3, audio telefonico original → sidon-v0.1 → este modelo):

| Ejemplo | Telefono | sidon-v0.1 | Sidon-Telephony (v11) |
|---|---:|---:|---:|
| Malayo, llamada 1 | 31,5% | 20,8% | 5,4% |
| Malayo, llamada 2 | 18,1% | 21,9% | 13,1% |
| Malayo, llamada 3 | 8,4% | 14,2% | 7,7% |
| Malayo, llamada 4 | 37,4% | 41,6% | 26,3% |
| Ingles | 15,9% | 14,1% | 13,2% |
| Mandarin | 14,0% | 15,7% | 17,0% |
| Aleman | 28,3% | 48,3% | 42,0% |
| Espanol | 12,9% | 12,9% | 12,9% |
| Japones | 39,3% | 25,4% | 13,9% |

La model card advierte de que los clips son cortos y una sola palabra desplaza la tasa entre 2 y 4 puntos. En mandarin, aleman y espanol, el modelo no supera al audio telefonico original en esos clips concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos oficiales ocupan 1,76 GB en float32 para v11.4; v6 (246M) ocupa aproximadamente 1 GB en float32. En inferencia con tensores en float32 la VRAM requerida sera ligeramente superior por los activaciones del encoder y decodificador; en float16 o bfloat16 el peso del modelo se reduce a la mitad si se convierte manualmente, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: con ~2 GB de pesos en float32 cabe en GPUs de consumo como RTX 4090, RTX 3090, RTX 4060 Ti o incluso GPUs de portatil con 8 GB. Para procesamiento por lotes en produccion, A100, H100 o L40S permiten mayor throughput. No hay requisitos minimos oficiales documentados.
- Cabe en GPU de consumo: si, con una GPU de al menos 4 GB de VRAM (no confirmado oficialmente). La variante v6 de 246M es la opcion mas ligera.
- Opciones de despliegue: PyTorch 2.8.0 con torchaudio 2.8.0, transformers 5.14.1, descript-audio-codec 1.0.0, soundfile, scipy y safetensors, segun las instrucciones de la model card; carga via huggingface_hub. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, dado que el modelo no es de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada → salida | Licencia | Rendimiento documentado |
|---|---|---:|---|---|
| Sidon-Telephony v11.4 (este modelo) | 441M | 8 kHz telefonico → 48 kHz | Apache 2.0 | WER Whisper 3,58 / CTC 3,37 en 5 canales sinteticos; SOTA-MOS CallHome 3,38/3,31 |
| sidon-v0.1 (modelo base) | No disponible | Voz general → 48 kHz | No disponible en la informacion | WER por ejemplo 20,8% en llamada malaya 1 (vs 5,4% de este modelo) |
| facebook/w2v-bert-2.0 | No disponible | Voz → representaciones | No disponible en la informacion | Modelo base del encoder, no es un restaurador de voz |
| v6 (variante pequena de este modelo) | 246M | 8 kHz telefonico → 48 kHz | Apache 2.0 | WER Whisper 4,35 / CTC 4,38 |

No se dispone de una comparativa con otros restauradores de voz publicos (por ejemplo, modelos de banda ancha para telefonia de otros autores) en la informacion proporcionada; esa comparativa queda como no disponible.

## Limitaciones y advertencias

- Trabajo en curso: la model card declara explicitamente que es un work in progress con preprint pendiente, y que pesos, codigo y numeros pueden cambiar.
- Deterioro en algunos idiomas: en los clips de evaluacion de mandarin (14,0% original → 17,0% del modelo), aleman (28,3% → 42,0%) y espanol (12,9% → 12,9%), el modelo no mejora al audio telefonico original.
- Riesgo de silenciar voz: la model card reporta un 3,8% de voz silenciada en CallHome ingles y un 3,0% en mandarin para v11.4, lo que puede eliminar contenido real.
- Riesgo de artefactos: la version v11.4 reduce el zumbido a 1 de 60 fragmentos, pero no lo elimina por completo; las versiones v11.1 y v11.2 muestran zumbido en un mayor porcentaje de casos.
- Sesgos y cobertura idiomatica: no hay lista oficial de idiomas soportados y las evaluaciones se limitan a unos pocos idiomas; el comportamiento en otras lenguas o acentos no esta medido.
- Dependencia de Whisper large-v3 en el entrenamiento de versiones recientes: la model card indica que v7 es la version sin entrenamiento sobre llamadas grabadas ni Whisper large-v3, lo que puede generar un sesgo hacia las salidas de ese reconocedor.
- Evaluacion con muestras pequenas: los clips son cortos y una palabra mueve la WER 2-4 puntos, por lo que las diferencias entre versiones cercanas no son estadisticamente robustas.
- No hay resultados de cuantizacion oficial ni benchmarks en GPU, por lo que el rendimiento y la precision tras cuantizar deben validarse antes de usar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el estado de trabajo en curso recomienda fijar una revision concreta (`v11.4`, `v6`, etc.) para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/Sidon-Telephony
- Modelo base sidon-v0.1: https://huggingface.co/sarulab-speech/sidon-v0.1
- Modelo base facebook/w2v-bert-2.0: https://huggingface.co/facebook/w2v-bert-2.0
- Ejemplos en video (alojados en el repositorio del modelo): https://huggingface.co/Scicom-intl/Sidon-Telephony/resolve/main/assets/videos/ (archivos malaysian1.mp4, malaysian2.mp4, malaysian3.mp4, malaysian4.mp4, english.mp4, mandarin.mp4, german.mp4, spanish.mp4, japanese.mp4)
- Imagen comparativa de errores de Whisper: https://huggingface.co/Scicom-intl/Sidon-Telephony/resolve/main/assets/systems.png
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
