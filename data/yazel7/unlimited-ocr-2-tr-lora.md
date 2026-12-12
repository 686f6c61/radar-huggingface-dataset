# Yazel7/unlimited-ocr-2-tr-lora

## Resumen

Unlimited-OCR-2 TR LoRA es un adaptador LoRA publicado por Yazel7 sobre el modelo base baidu/Unlimited-OCR-2, un modelo de imagen a texto orientado a OCR. El adaptador especializa el modelo base en el reconocimiento de escritura manual y apuntes de clase en turco, un dominio que el modelo original no cubre de forma específica. El repositorio es pequeño (0,1 GB) porque solo contiene los pesos del adaptador, no el modelo completo.

El problema que resuelve es concreto: transcribir páginas de cuaderno manuscritas en turco, incluyendo texto plano y fórmulas, a texto digital limpio. El autor reporta una precisión media del 83,8 % en caracteres sobre un conjunto de 277 páginas de test separadas del entrenamiento, frente al 82,2 % de una versión anterior del adaptador, ambas medidas con protección contra bucles activada.

Es relevante para quien necesite digitalizar documentación manuscrita en turco con un modelo abierto y desplegable en GPU de consumo. No obstante, se trata de un adaptador de nicho, con pocas descargas y sin licencia declarada, por lo que su uso en producción exige validación propia y revisión de las condiciones del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre capas de atención y MLP; modelo base de imagen a texto |
| Parámetros totales | no disponible (el adaptador ocupa 0,1 GB; los del modelo base no se detallan) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el ejemplo de uso emplea bfloat16 o float16) |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato PEFT) |
| Modelo base | baidu/Unlimited-OCR-2 |
| Librería | peft |
| Tarea (pipeline) | image-text-to-text |
| Entrenamiento | 2 épocas, 3786 páginas, r=16, alpha=32, crop_mode=True |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las capas de atención y MLP del modelo base baidu/Unlimited-OCR-2, que es un modelo de imagen a texto. No se modifican los pesos originales: el adaptador se carga con PeftModel.from_pretrained sobre el modelo base y se puede desactivar en tiempo de inferencia mediante disable_adapter(), algo que el propio código de ejemplo aprovecha como mecanismo de respaldo.

El entrenamiento se realizó durante 2 épocas sobre 3786 páginas de apuntes manuscritos en turco, divididas en fragmentos de 640 píxeles con crop_mode=True. Las etiquetas de entrenamiento se generaron con un modelo de IA (Claude Haiku) y se corrigieron comparándolas con las imágenes mediante otro modelo (Claude Opus), por lo que el conjunto de etiquetas puede contener errores residuales. No se documenta el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovación principal no está en la arquitectura, sino en el pipeline de inferencia: el autor incluye heurísticas de detección y corte de bucles (series numéricas repetidas, repetición de ventanas de texto mediante compresión zlib y repetición de frases largas) y un fallback al modelo base sin adaptador cuando la salida se considera degenerada.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de páginas, con salida en texto plano.
- Transcripción de escritura manual en turco, especialmente apuntes de clase.
- Manejo parcial de fórmulas y contenido matemático, aunque con mayor tasa de error que el texto plano.
- Limpieza de etiquetas estructurales del modelo base (bloques, saltos de página y marcas especiales) mediante expresiones regulares incluidas en el ejemplo.
- Inferencia con crop_mode=True para procesar la página por fragmentos.
- Modo de respaldo: desactivación del adaptador para leer la misma página con el modelo original y elegir la salida más larga y limpia.
- No se documenta soporte de tool calling, agentes, visión general más allá del OCR ni capacidades multilingües adicionales al turco.

## Casos de uso

- Digitalización de apuntes universitarios manuscritos en turco: el adaptador está entrenado específicamente sobre páginas de apuntes, por lo que es el escenario de mayor precisión esperada; se usaría con crop_mode=True y el pipeline de corte de bucles del autor.
- Creación de corpus de texto a partir de cuadernos escaneados: útil para proyectos de investigación que necesiten convertir material manuscrito turco en texto indexable y buscable.
- Archivado de documentación personal o académica: el fallback al modelo base permite recuperar texto incluso en páginas donde el adaptador entra en bucle, reduciendo la pérdida de contenido.
- Extracción de contenido para sistemas de búsqueda o RAG sobre documentos manuscritos: el texto limpio resultante puede alimentar índices vectoriales, siempre con revisión humana por la tasa de error del 16 % aproximado.
- Transcripción asistida de fórmulas y notas técnicas: aunque la precisión baja en páginas con muchas fórmulas, el modelo puede servir como primer paso de transcripción que un revisor humano corrige después.
- Prototipado en Colab o en GPU de consumo: el ejemplo del autor está pensado para ejecutarse en Colab con una sola GPU, lo que facilita pruebas y validación antes de escalar.

## Benchmarks y rendimiento

| Lectura | Precisión media (similitud de caracteres, difflib) |
|---|---|
| Versión anterior del adaptador + protección contra bucles | 82,2 % |
| Esta versión + protección contra bucles | 83,8 % |

Evaluación sobre 277 páginas de test separadas de los documentos de entrenamiento, con etiquetas corregidas manualmente y normalizando diferencias entre LaTeX y texto plano. La precisión es mayor en páginas de texto plano con fotografía limpia y menor en páginas con muchas fórmulas o tablas y en fotografías mal encuadradas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador en sí ocupa 0,1 GB y el consumo vendrá determinado por el modelo base baidu/Unlimited-OCR-2, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: el ejemplo de uso está pensado para Colab con GPU; se emplea bfloat16 si la GPU lo soporta y float16 en caso contrario.
- GPU de consumo: no se confirma qué modelos concretos son suficientes; al ser un adaptador sobre un modelo de imagen a texto, la viabilidad en GPU de consumo depende del modelo base.
- Opciones de despliegue: transformers (versión 4.57.1 en el ejemplo), peft, accelerate, einops, addict, easydict, Pillow y safetensors; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yazel7/unlimited-ocr-2-tr-lora | LoRA sobre Unlimited-OCR-2 | Turco | 83,8 % (similitud de caracteres, test propio) | no disponible | Hugging Face, 33 descargas |
| baidu/Unlimited-OCR-2 (modelo base) | Modelo de imagen a texto | no disponible | no disponible | no disponible | Hugging Face |
| Versión anterior del adaptador (sin identificar) | LoRA sobre Unlimited-OCR-2 | Turco | 82,2 % (mismo test) | no disponible | no disponible |

No se dispone de datos de otros modelos OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede entrar en bucles en páginas densas, contando números o repitiendo la misma línea; el código del autor incluye heurísticas para cortar estas salidas, pero no eliminan el problema.
- Precisión aproximada del 83,8 % en caracteres sobre el test propio: alrededor de un 16 % de error, insuficiente para producción sin revisión humana.
- Mayor tasa de error en páginas con muchas fórmulas o tablas y en fotografías mal encuadradas o con poca luz.
- Las etiquetas de entrenamiento se generaron con IA y se corrigieron con otro modelo, por lo que pueden contener errores que se propaguen al adaptador.
- Solo se declara soporte de turco; no hay evidencia de comportamiento en otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido, ni las condiciones del modelo base baidu/Unlimited-OCR-2, que deben revisarse por separado.
- Repositorio con muy pocas descargas (33) y sin validación externa conocida; tratarlo como experimental.
- El adaptador requiere cargar el modelo base completo, con trust_remote_code=True, lo que implica ejecutar código remoto del repositorio de baidu.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Yazel7/unlimited-ocr-2-tr-lora
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
