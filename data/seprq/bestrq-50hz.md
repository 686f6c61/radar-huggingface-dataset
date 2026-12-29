# SepRQ/bestrq-50hz

## Resumen

BestRQ (50 Hz) es un modelo de representacion auto-supervisada de voz presentado como linea base de prediccion enmascarada (masked prediction) de un solo hablante dentro del lanzamiento del proyecto SepRQ. Lo desarrolla el equipo SepRQ (Séverin Baroudi, Hervé Bredin y Ricard Marxer), vinculado al articulo arXiv 2610.04690 sobre aprendizaje auto-supervisado de mezclas de voz mediante separacion de fuentes multi-escala sin mascaras. El modelo aprende a predecir objetivos fijos generados por un cuantizador aleatorio para tramas de voz enmascaradas.

Es relevante porque actua como referencia experimental frente a SepRQ (2 speakers), un modelo de 85,68 M de parametros y arquitectura Base que reporta resultados de separacion multi-hablante en SUPERB (DER 2,08; SI-SDRi 12,10; PESQ 2,67; STOI 94,4) partiendo del mismo conjunto LibriSpeech de 960 horas. BestRQ (50 Hz) proporciona representaciones de voz con una trama cada 20 ms (50 Hz) y un vector de 576 dimensiones, con 13 capas de estados ocultos, y esta orientado a extraccion de caracteristicas y ajuste fino, no a generacion de texto.

El checkpoint se publico a finales de diciembre de 2026 bajo licencia Apache 2.0, con pesos completos de 88.557.424 parametros (repo de 0,4 GB) y 81 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de codificador auto-supervisado (masked prediction), clase Base |
| Parametros totales | 88.557.424 (88,56 M segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones especificas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

Notas adicionales: el modelo consume audio mono a 16 kHz, produce una trama cada 20 ms (50 Hz) y devuelve vectores de 576 dimensiones; `output_hidden_states=True` ofrece 13 tensores de estados ocultos. Requiere `trust_remote_code=True` y las dependencias `torch`, `torchaudio`, `speechbrain>=1.0.3` y `transformers>=4.57,<5`.

## Arquitectura y entrenamiento

BestRQ (50 Hz) es un modelo de representacion de voz basado en prediccion enmascarada: se enmascaran tramas de la senal de entrada y el modelo aprende a predecir objetivos fijos producidos por un cuantizador aleatorio. La arquitectura es de tipo Transformer codificador, de clase Base, con 13 capas de estados ocultos y una salida de 576 dimensiones por trama a una resolucion temporal de 50 Hz (una trama cada 20 ms). No es un modelo MoE ni hibrido; se trata de un codificador denso.

El preentrenamiento se realizo con enunciados de un solo hablante del conjunto completo de entrenamiento de LibriSpeech, 960 horas. No se documenta en la informacion disponible el numero total de tokens ni si hubo etapas de RLHF o DPO (en un modelo auto-supervisado de representacion no son habituales). La innovacion principal del lanzamiento reside en el marco SepRQ (separacion de fuentes multi-escala sin mascaras) y en BestRQ como linea base ablativa de prediccion enmascarada con objetivos de cuantizador aleatorio; la model card no detalla mas innovaciones tecnicas especificas del codificador.

## Capacidades

- Extraccion de caracteristicas de voz auto-supervisadas: devuelve representaciones de 576 dimensiones a 50 Hz (una trama cada 20 ms) a partir de audio mono a 16 kHz.
- Estados ocultos intermedios: con `output_hidden_states=True` expone 13 tensores de estados ocultos por trama, utiles para sondas y tareas descendentes.
- Procesamiento por lotes: admite lotes de formas irregulares mediante `padding=True` y la mascara de atencion devuelta.
- Ajuste fino: el modelo se puede congelar (`requires_grad_(False)`) para extraccion o desbloquear (`requires_grad_(True)`) para fine-tuning.
- Integracion con transformers: se carga con `AutoFeatureExtractor` y `AutoModel` (con `trust_remote_code=True`).
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni agentes, por su naturaleza de codificador de caracteristicas de audio.
- Capacidades multilingues: no documentadas; el preentrenamiento se realizo sobre LibriSpeech (ingles).

## Casos de uso

- Separacion de hablantes como tarea descendente: usar las representaciones de 50 Hz como entrada a cabeceras de separacion supervisadas y evaluar con DER, SI-SDRi, PESQ y STOI, comparando contra SepRQ (2 speakers) y otras lineas base.
- Reconocimiento del hablante y verificacion: las representaciones por trama a 50 Hz sirven para entrenar clasificadores de locutor o sistemas de verificacion con embeddings agrupados sobre la secuencia de estados ocultos.
- Sondas de analisis linguistico y paralinguistico: los 13 estados ocultos permiten sondear informacion fonetica, prosodica y de hablante por capas, al estilo de studies tipo SUPERB.
- Deteccion de actividad de voz y segmentacion temporal: la resolucion de 20 ms por trama encaja con tareas de segmentacion a nivel de trama.
- Aprendizaje por transferencia con pocos datos: congelar el codificador y entrenar cabeceras ligeras para tareas de audio etiquetado con recursos limitados.
- Base de comparacion en investigacion: referencia ablativa para cuantificar la ganancia de SepRQ (2 speakers) frente a una linea base de prediccion enmascarada de un solo hablante.
- Preprocesado para tuberias de separacion o diarizacion: generar embeddings temporales densos que alimenten posteriores modelos de clustering o separacion.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados multi-hablante de SUPERB, pero la fila de BestRQ (50 Hz) aparece con todos los valores como «TODO»: no se han publicado resultados de benchmarks de este checkpoint en la informacion disponible. En la misma tabla si aparecen los resultados de modelos de referencia, que reproducimos como contexto:

| Modelo | Clase | Param (M) | Datos (h) | DER ↓ | SI-SDRi ↑ | PESQ ↑ | STOI ↑ |
|---|---|---|---|---|---|---|---|
| HuBERT Base | Base | 94,68 | LS-960 | 5,88 | 9,36 | 2,58 | 93,9 |
| WavLM Base | Base | 94,70 | LS-960 | 4,55 | 10,37 | 2,58 | 94,0 |
| WavLM Base+ | Base | 94,70 | Mix-94k | 3,50 | 10,85 | 2,63 | 94,3 |
| HuBERT Large | Large | 316,62 | LL-60k | 5,75 | 10,45 | 2,64 | 94,2 |
| WavLM Large | Large | 316,62 | Mix-94k | 3,24 | 11,19 | 2,70 | 94,5 |
| C-HuBERT Base | Base | 96,00 | LS-960 | 2,77 | 11,08 | 2,63 | 94,0 |
| C-HuBERT Large | Large | 318,00 | LL-60k | 2,65 | 11,24 | 2,65 | 94,3 |
| SepRQ (2 speakers) | Base | 85,68 | LS-960 | 2,08 | 12,10 | 2,67 | 94,4 |
| BestRQ (50 Hz) | Base | TODO | LS-960 | TODO | TODO | TODO | TODO |

## Requisitos de hardware

- VRAM estimada para inferencia: con 88,56 M de parametros en precision de 32 bits, los pesos ocupan aproximadamente 0,35 GB; en float16/bfloat16, alrededor de 0,18 GB. El consumo total depende de la longitud del audio procesado y de los estados ocultos que se guarden.
- GPU recomendadas: cualquier GPU con al menos 16 GB es sobrada para inferencia y fine-tuning en lotes pequenos; caben con holgura en RTX 3090, RTX 4090, A100 y H100, y en GPUs consumer mas modestas con precision mixta.
- Cabe en GPU consumer: si; con 0,18-0,35 GB de pesos, incluso tarjetas de 6-8 GB pueden ejecutarlo con margen para activaciones y lotes.
- Opciones de despliegue: transformers (flujo documentado por el autor, con `trust_remote_code=True`), `torch` y `speechbrain>=1.0.3`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son infraestructuras orientadas a modelos autoregresivos de texto y no aplican a un codificador de audio).
- Latencia y throughput: no disponible en la informacion proporcionada; la extraccion tiene una resolucion temporal fija de 50 tramas por segundo de audio (una trama cada 20 ms).

## Comparativa con modelos similares

Los modelos comparables son codificadores auto-supervisados de voz de tamano Base orientados a caracteristicas. La tabla recoge los datos disponibles en la informacion proporcionada (principalmente los resultados SUPERB listados en la model card del propio SepRQ):

| Modelo | Param (M) | Datos (h) | DER ↓ | SI-SDRi ↑ | PESQ ↑ | STOI ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| BestRQ (50 Hz) | 88,56 | LS-960 | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Hub de Hugging Face (SepRQ/bestrq-50hz) |
| SepRQ (2 speakers) | 85,68 | LS-960 | 2,08 | 12,10 | 2,67 | 94,4 | No disponible | Lanzamiento SepRQ |
| HuBERT Base | 94,68 | LS-960 | 5,88 | 9,36 | 2,58 | 93,9 | No disponible | Comunidad (repositorios habituales) |
| WavLM Base | 94,70 | LS-960 | 4,55 | 10,37 | 2,58 | 94,0 | No disponible | Comunidad (repositorios habituales) |
| C-HuBERT Base | 96,00 | LS-960 | 2,77 | 11,08 | 2,63 | 94,0 | No disponible | Comunidad (repositorios habituales) |

Observacion: SepRQ (2 speakers) reporta el mejor DER y SI-SDRi de la tabla con 85,68 M de parametros. BestRQ (50 Hz) es la linea base ablativa del mismo lanzamiento y sus resultados aun no se han publicado.

## Limitaciones y advertencias

- Resultados no publicados: la propia model card marca los valores de BestRQ (50 Hz) como «TODO»; no hay evidencia cuantitativa publicada de rendimiento en SUPERB.
- Preentrenado solo con LibriSpeech (ingles, lectura de un solo hablante, 960 horas): el comportamiento en otras lenguas, dominios y audio ruidoso no esta documentado.
- Linea base de un solo hablante: el diseno no aborda mezclas multi-hablante; para separacion, usar SepRQ (2 speakers) o cabeceras supervisadas.
- Dependencia de `trust_remote_code=True`: la carga ejecuta codigo personalizado del repositorio, lo que requiere revisar el codigo antes de usarlo en entornos de produccion.
- Restriccion de version de transformers (`>=4.57,<5`): puede requerir aislamiento de dependencias en entornos existentes.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las representaciones pueden amplificar sesgos presentes en el corpus (acentos, genero, calidad de grabacion).
- Licencia Apache 2.0: permite uso comercial, pero conviene citar el articulo y revisar las condiciones del codigo personalizado asociado al proyecto SepRQ.
- No es un modelo de generacion ni soporta tool calling ni agentes, por lo que no debe emplearse en tareas para las que no fue entrenado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SepRQ/bestrq-50hz
- Articulo SepRQ (arXiv 2610.04690): https://arxiv.org/abs/2610.04690
- Repositorio GitHub del proyecto SepRQ (citado en la model card): https://github.com/SevKod/SepRQ
- Logo del proyecto: https://raw.githubusercontent.com/SevKod/SepRQ/main/assets/seprq-logo-card.png
- Esquema de arquitectura de BestRQ: assets/bestrq-architecture.svg (ruta relativa dentro del repositorio, no se proporciona URL absoluta)
