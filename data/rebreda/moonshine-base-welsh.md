# rebreda/moonshine-base-welsh

## Resumen

Moonshine Base Welsh es un modelo de reconocimiento automático del habla (ASR) especializado en galés, desarrollado por el usuario rebreda a partir de Moonshine Base de Moonshine AI. Se trata de un ajuste fino mediante LoRA sobre el modelo original, seguido de un proceso de poda de cabezas de atención y reducción del vocabulario del tokenizador, orientado a obtener un reconocedor de galés extremadamente compacto que pueda ejecutarse en CPU.

El modelo resuelve el problema de la transcripción de voz en galés con un coste computacional muy bajo: con 53,2 millones de parámetros (versión `main`) es aproximadamente 29 veces más pequeño que los modelos Whisper de galés de la Universidad de Bangor. Está pensado para escenarios donde el despliegue en hardware modesto es prioritario frente a la precisión máxima.

La relevancia actual radica en su combinación de licencia MIT, tamaño reducido (106 MB de descarga) y soporte nativo en `transformers`, lo que lo hace adecuado para aplicaciones de transcripción en dispositivos con recursos limitados. El repositorio incluye tres variantes (ramas) con distintos equilibrios entre tamaño y precisión para galés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Moonshine) |
| Parametros totales | 53,2 M (`main`); 61,5 M (`full-vocab` y `v1`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio de 16 kHz mono, enunciados cortos) |
| Tipos de cuantizacion | Pesos almacenados en fp16, cargados en fp32 por defecto; no se documentan otras cuantizaciones |
| Idiomas soportados | Galés (cy); inglés como palabras sueltas dentro de habla galesa; inglés plano solo en `full-vocab` |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Frecuencia de muestreo de entrada | 16 kHz mono |
| Salida | Texto con mayúsculas y puntuación |

## Arquitectura y entrenamiento

El modelo parte de Moonshine Base, una arquitectura transformer encoder-decoder diseñada específicamente para ASR y descrita en el paper arXiv:2410.15608. Sobre esta base se aplicó un ajuste fino con adaptadores LoRA, cuyo resultado final es la media de diez checkpoints de la ejecución de continuación (pasos 4.000 a 8.500), en lugar de un único checkpoint.

El proceso de optimización posterior, sin entrenamiento adicional, incluye dos innovaciones destacables. Primero, se desactivaron cinco cabezas de auto-atención del decodificador (cabezas 0, 1 y 3 de la capa 4; cabeza 1 de la capa 2; cabeza 1 de la capa 7, contando desde 0), cuyos pesos de salida se fijan a cero (0,18% de los pesos). Estas cabezas provocaban bucles de repetición al copiar palabras previas y competir con el token de fin de texto; su eliminación redujo el WER en Siarad de 87,0 a 76,4. Las cabezas se identificaron usando únicamente datos de desarrollo y validación de Banc, nunca datos de test. Segundo, en la rama `main` se redujo la tabla de tokens de 32.768 a 12.735 entradas: se conservaron los tokens usados al menos 3 veces en las transcripciones de entrenamiento, los 256 tokens de byte (para poder deletrear cualquier palabra) y las piezas necesarias para reconstruirlos, eliminando 8,3 millones de parámetros.

Los datos de entrenamiento provienen de los conjuntos Lleisiau Arfor (cymen-arfor/lleisiau-arfor), FLEURS, Banc Trawsgrifiadau Bangor y Corpws CLLLC-WLGA. No se documenta en la información disponible el número total de tokens de audio ni la composición exacta del dataset.

## Capacidades

- Transcripción de voz a texto en galés con mayúsculas y puntuación.
- Reconocimiento de palabras inglesas pronunciadas dentro de habla galesa.
- Transcripción de inglés plano en la rama `full-vocab` (WER de 16,4 en FLEURS English).
- Ejecución en CPU gracias a su tamaño reducido.
- Entrada de audio de 16 kHz mono, orientada a enunciados cortos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de audio en dispositivos con recursos limitados: el modelo puede ejecutarse en CPU y con 106 MB de descarga, lo que permite integrarlo en aplicaciones de escritorio o móviles para dictado en galés sin depender de la nube.
- Subtitulado automático de contenido en galés: adecuado para vídeos o pódcasts en galés donde se prioriza el coste bajo frente a la precisión máxima, con la posibilidad de usar `full-vocab` si hay segmentos en inglés.
- Asistentes de voz para lenguas minoritarias: sirve como componente ASR en pipelines de comandos de voz en galés, aprovechando su licencia MIT para uso comercial.
- Archivado y búsqueda de grabaciones: transcripción por lotes de entrevistas o material audiovisual en galés para generar índices de texto buscables, ejecutando el modelo en servidores sin GPU.
- Prototipado rápido de aplicaciones de voz: al integrarse con `transformers` y requerir solo audio de 16 kHz mono, permite validar ideas de producto en galés con un coste de infraestructura mínimo.
- Investigación en ASR de bajos recursos: su proceso de poda de cabezas y reducción de vocabulario documentado lo convierte en un caso de estudio reproducible para experimentos de compresión de modelos ASR.
- Transcripción de conversaciones galesas con reservas: el WER de 76,8 en Siarad indica que no es adecuado para conversación espontánea sin revisión humana, pero puede usarse para generar borradores que un humano corrija.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| Common Voice Scripted Speech 27.0 Welsh (test, 5.390 clips) | WER | 25,8 |
| FLEURS Welsh (cy_gb test, 1.020 clips) | WER | 37,6 |
| Lleisiau Arfor (test, 1.500 clips, todas) | WER | 20,1 |
| Lleisiau Arfor (solo frases no vistas) | WER | 33,8 |
| Siarad (conversacion galesa, held out, 1.500 clips) | WER | 76,8 |
| Banc Trawsgrifiadau Bangor (test, 1.500 clips) | WER | 32,7 |
| FLEURS English (en_us test, 500 clips) | WER | 21,0 |

Comparativa entre ramas del repositorio:

| Rama | Parametros | Descarga | WER medio gales | WER ingles |
|---|---:|---:|---:|---:|
| `main` (recomendada) | 53,2 M | 106 MB | 40,1 | 21,0 |
| `full-vocab` | 61,5 M | 123 MB | 39,9 | 16,4 |
| `v1` | 61,5 M | 246 MB | 43,5 | 16,6 |

El WER medio gales se calcula sobre Common Voice, FLEURS Welsh, Lleisiau Arfor y Siarad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia.
- Cabe en GPU consumer: sí, en todas las GPU con más de 1 GB de memoria.
- Opciones de despliegue: `transformers` (probado con la versión 5.20), con `AutoProcessor` y `MoonshineForConditionalGeneration`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de uso: limitar `max_length` a aproximadamente 25 tokens por segundo de audio (máximo 194) para evitar generaciones excesivas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER gales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-base-welsh (`main`) | 53,2 M | No disponible | 40,1 (medio) | MIT | Hugging Face |
| moonshine-base-welsh (`full-vocab`) | 61,5 M | No disponible | 39,9 (medio) | MIT | Hugging Face |
| Modelos Whisper de gales de la Universidad de Bangor | Aproximadamente 29 veces mayor | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo menciona los modelos Whisper de galés de Bangor University como referencia de tamaño (el modelo es unas 29 veces más pequeño), sin datos de WER ni licencia para esos modelos.

## Limitaciones y advertencias

- El WER en conversación espontánea es alto (76,8 en Siarad), por lo que no es fiable para transcripción de diálogos naturales sin revisión.
- El WER medio en galés es de 40,1 en la rama `main`, lo que limita su uso en aplicaciones donde la precisión sea crítica.
- La rama `main` es peor en inglés plano (WER 21,0 frente a 16,4 de `full-vocab`); para inglés debe usarse `full-vocab`.
- Los resultados de benchmarks son declarados por el autor y no están verificados.
- El modelo está entrenado para enunciados cortos; no se documenta su comportamiento con audio largo.
- Riesgo de bucles de repetición: aunque se mitigó desactivando cinco cabezas, el autor documenta que el problema existía y podría persistir en otros casos.
- No se documentan sesgos específicos ni riesgos de alucinación más allá de los errores propios del ASR.
- Licencia MIT: permite uso comercial, pero se hereda de Moonshine y no se detallan restricciones adicionales.
- Requiere audio de 16 kHz mono; otra frecuencia o canales múltiples no están soportados según la documentación.
- El modelo se probó con `transformers` 5.20; versiones anteriores podrían no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rebreda/moonshine-base-welsh
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-base
- Página del proyecto (entrenamiento): https://quickthoughts.ca/projects/welsh-asr/
- Paper de Moonshine: https://arxiv.org/abs/2410.15608
- Dataset Lleisiau Arfor: https://huggingface.co/datasets/cymen-arfor/lleisiau-arfor
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Banc Trawsgrifiadau Bangor: https://huggingface.co/datasets/techiaith/banc-trawsgrifiadau-bangor
- Dataset Corpws CLLLC-WLGA: https://huggingface.co/datasets/techiaith/corpws-clllc-wlga
