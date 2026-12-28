# touati-kamel/whisper-algerian-darja-small

## Resumen

Whisper Algerian Darja Small es un modelo de reconocimiento automático del habla (ASR) especializado en árabe argelino (darja, الدارجة الجزائرية), desarrollado por el usuario de Hugging Face touati-kamel. Se obtiene mediante adaptación con QLoRA del modelo base openai/whisper-small (267 millones de parámetros), añadiendo adaptadores LoRA entrenables de 25,95 millones de parámetros (9,70 % del total) sobre capas de atención y feed-forward.

El modelo aborda un problema concreto: la baja cobertura de los dialectos árabes magrebíes en los sistemas ASR genéricos, que suelen estar entrenados mayoritariamente en árabe estándar moderno. Para ello se entrenó con un currículum secuencial en tres fases sobre datos del corpus OddAdmix, cubriendo pódcasts conversacionales, narraciones expresivas e historias culturales argelinas.

Es relevante porque demuestra que la adaptación parametrizada eficiente (QLoRA 4-bit) permite obtener transcripciones utilizables en darja con un modelo ligero de 267 millones de parámetros, desplegable en hardware modesto, y porque publica una matriz de evaluación comparativa frente a su variante Medium (833 millones) con métricas WER por dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con adaptadores LoRA y cuantización 4-bit NF4 |
| Parametros totales | 267.687.168 (pesos del modelo base) |
| Parametros activos | 25.952.256 (adaptadores LoRA entrenables, 9,70 % del total) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NormalFloat4 (NF4) durante el entrenamiento QLoRA; artefactos safetensors en el repositorio |
| Idiomas soportados | ar (árabe argelino, darja) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato PEFT/LoRA; el repositorio ocupa 17,0 GB) |

Datos adicionales de arquitectura: 12 capas de encoder y 12 de decoder, 12 cabezas de atención. Módulos objetivo de LoRA: q_proj, k_proj, v_proj, out_proj, fc1 y fc2. Hiperparámetros LoRA: r=64, alpha=128, dropout=0,05. Tamaño de batch efectivo: 32 (8 por dispositivo × 4 de acumulación de gradiente). Pasos de optimización acumulados: 15.829.

## Arquitectura y entrenamiento

Se parte de openai/whisper-small, un transformer encoder-decoder de 267 millones de parámetros diseñado para transcripción y traducción de voz. Sobre él se aplica QLoRA: el modelo base se cuantiza a 4 bits (NF4) y se entrenan adaptadores de bajo rango (r=64, alpha=128) en las proyecciones de atención y en las capas feed-forward (fc1 y fc2), lo que concentra el ajuste en 25,95 millones de parámetros entrenables.

El entrenamiento sigue un currículum secuencial de tres fases sobre el corpus OddAdmix: fase 1, pódcast conversacional Kahwa (4.942 pasos); fase 2, historias expresivas de Loubna (10.324 pasos); fase 3, narraciones culturales de Rawi (562 pasos). Los conjuntos de datos declarados incluyen oddadmix/arabic-audio-collection-algerian-kahwa-postcast, oddadmix/arabic-audio-collection-algerian-loubna-stories, oddadmix/arabic-audio-collection-algerian-rawi, UBC-NLP/Casablanca y oddadmix/yodas-v3-ar-labeled-split. No se indica en la información disponible el número total de horas de audio ni si se aplicó RLHF o DPO (no aplica habitualmente a un modelo ASR). La evaluación utiliza WER y CER con normalización estandarizada de texto árabe.

## Capacidades

- Reconocimiento automático del habla en árabe argelino (darja) sobre audio conversacional, narrativo y expresivo.
- Transcripción speech-to-text con salida en texto árabe normalizado.
- Evaluación en tres dominios diferenciados: pódcast conversacional, narración expresiva e historias culturales.
- Integración con el ecosistema transformers y PEFT mediante adaptadores LoRA cargables sobre openai/whisper-small.
- Aplicación interactiva en Streamlit incluida en el repositorio para grabar o subir audio y comparar las transcripciones de las variantes Small y Medium lado a lado.
- Soporte de tool calling / function calling: no disponible (no es una capacidad propia de un modelo ASR).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al árabe; el modelo declara únicamente el código de idioma "ar" con especialización en darja argelina.
- Capacidad especial: adaptadores LoRA entrenables con rango 64 entrenados mediante currículum secuencial en tres fases.

## Casos de uso

- Transcripción de pódcasts en darja: el modelo fue entrenado específicamente sobre el dominio Kahwa, por lo que puede convertir episodios conversacionales en texto para archivo, búsqueda o subtitulado.
- Subtitulado de contenido audiovisual argelino: el modelo puede generar subtítulos automáticos para vídeos de historias y narraciones culturales, dominios presentes en el entrenamiento (Loubna y Rawi).
- Digitalización de archivo oral: transcripción de entrevistas, relatos y grabaciones culturales en árabe argelino para su indexación en repositorios documentales.
- Atención al cliente en dialecto local: transcripción de llamadas o mensajes de voz de usuarios argelinos para su procesamiento posterior en un pipeline de análisis de sentimiento o enrutado.
- Investigación lingüística sobre dialectología magrebí: generación de corpus anotados y estudios comparativos de variedades de darja mediante transcripciones automatizadas.
- Evaluación de sistemas ASR multilingües: el modelo sirve como línea base especializada frente a Whisper genérico para medir la brecha de rendimiento en dialectos árabes magrebíes.
- Aplicación de demostración con Streamlit: el repositorio incluye app.py para grabar audio o subir archivos y comparar las salidas de las variantes Small y Medium, útil para validación cualitativa antes de integrar el modelo en producción.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (WER %, menor es mejor):

| Dominio / split | Dataset | Whisper Small (267M) WER | Whisper Medium (833M) WER | Reducción relativa de error |
|---|---|---|---|---|
| Loubna Expressive Stories | oddadmix/arabic-audio-collection-algerian-loubna-stories | 14,87 % | 0,34 % | -97,7 % |
| Kahwa Conversational Podcast | oddadmix/arabic-audio-collection-algerian-kahwa-postcast | 34,85 % | 0,68 % | -98,0 % |
| Rawi Cultural Storytelling | oddadmix/arabic-audio-collection-algerian-rawi | 27,54 % | 0,95 % | -96,5 % |
| Pérdida de evaluación final | — | 0,2548 | 0,00612 | -97,6 % |

Los datos provienen del entrenamiento y evaluación realizados sobre los mismos dominios del corpus OddAdmix; no se han publicado en la información disponible resultados sobre conjuntos externos independientes (por ejemplo, Casablanca o YODAS, que aparecen como datasets citados) ni métricas CER desglosadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base whisper-small en fp16 ocupa aproximadamente 0,55 GB de pesos (267 millones de parámetros × 2 bytes); con adaptadores LoRA añadidos, la huella ronda los 0,65 GB. En 4-bit NF4 baja a unos 0,15-0,2 GB de pesos. No se proporciona una medición oficial en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM en fp16, como GTX 1660 Super, RTX 3060, RTX 4090, A100 u H100; para lotes grandes o audio de alta concurrencia conviene A100/H100.
- Cabe en GPU consumer: sí, en modelos de gama media y alta (RTX 3060 o superior) y previsiblemente en GPUs de 2 GB o más; el modelo también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: transformers con PEFT (carga del modelo base openai/whisper-small y de los adaptadores LoRA), y la aplicación Streamlit incluida en el repositorio. No se mencionan en la información disponible soporte nativo de vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (WER promedio de los 3 dominios, según datos disponibles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-algerian-darja-small | 267M (25,95M LoRA) | no disponible | 25,75 % (7 de 3 dominios: 14,87 / 34,85 / 27,54) | MIT | Hugging Face |
| whisper-algerian-darja-medium | 833M (69,21M LoRA) | no disponible | 0,66 % (0,34 / 0,68 / 0,95) | MIT | Hugging Face |
| openai/whisper-small | 244M | no disponible en la información proporcionada | no disponible para darja | Apache-2.0 | Hugging Face / API OpenAI |
| openai/whisper-medium | 769M | no disponible en la información proporcionada | no disponible para darja | Apache-2.0 | Hugging Face / API OpenAI |

Nota: la media de WER indicada para whisper-algerian-darja-small es el promedio aritmético de los tres valores publicados en la model card y se ofrece a título ilustrativo; no figura como tal en la documentación original. No se dispone de cifras de Whisper genérico sobre los dominios de darja en la información consultada.

## Limitaciones y advertencias

- Rendimiento muy inferior al de la variante Medium: con 267 millones de parámetros, el WER en el dominio Kahwa alcanza el 34,85 % y en Rawi el 27,54 %, cifras que limitan el uso en producción sin revisión humana en esos dominios.
- Riesgo de alucinación propio de los sistemas Whisper en segmentos de silencio o audio de baja calidad; no se documentan mecanismos de mitigación en la información disponible.
- Posible sesgo de dominio: el entrenamiento se realizó sobre un currículum secuencial muy centrado en tres colecciones del corpus OddAdmix (Kahwa, Loubna y Rawi) con apenas 562 pasos en la fase final, por lo que la generalización a otros acentos o registros argelinos (regionales, formales, técnicos) no está demostrada.
- Cobertura de idioma limitada al árabe (código "ar"), con especialización en darja; el rendimiento en árabe estándar moderno o en otras variedades dialectales no se ha documentado.
- Las métricas tan bajas de la variante Medium (WER inferior al 1 %) proceden de los mismos dominios empleados en el entrenamiento; no se ha publicado evaluación en conjuntos externos independientes, lo que recomienda cautela antes de tomar estas cifras como referencia de producción.
- Licencia MIT: permisiva para uso comercial y modificación, con atribución del aviso de copyright; el modelo base openai/whisper-small se distribuye bajo licencia Apache-2.0, por lo que deben respetarse también sus condiciones.
- El repositorio ocupa 17,0 GB pese a que los adaptadores LoRA son pequeños (25,95 millones de parámetros), lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints de entrenamiento o datos) que conviene revisar antes de descargar en entornos con ancho de banda limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/touati-kamel/whisper-algerian-darja-small
- Variante Medium: https://huggingface.co/touati-kamel/whisper-algerian-darja-medium
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Repositorio PEFT: https://github.com/huggingface/peft
- Diagrama de arquitectura Whisper en transformers: https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/imgs/whisper_architecture.png
- Registro de entrenamiento en Weights & Biases: https://wandb.ai/k_touati-estin/whisper-algerian-darja
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset Kahwa Podcast: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-kahwa-postcast
- Dataset Loubna Stories: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-loubna-stories
- Dataset Rawi: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-rawi
- Dataset Casablanca: https://huggingface.co/datasets/UBC-NLP/Casablanca
- Dataset YODAS v3 árabe etiquetado: https://huggingface.co/datasets/oddadmix/yodas-v3-ar-labeled-split
