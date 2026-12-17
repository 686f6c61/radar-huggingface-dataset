# Vu74269/vietocr-animesub-finetune

## Resumen
VietSubOCR es un modelo de reconocimiento óptico de caracteres (OCR) para vietnamita, obtenido mediante ajuste fino de VietOCR con la configuración `vgg_transformer`. Lo desarrolla el usuario Vu74269 y está especializado en la lectura de subtítulos incrustados (hardsub) en episodios de anime, con fuentes habitualmente blancas o amarillas y estilos variados de contorno y sombra. La arquitectura combina un extractor de características VGG con un Transformer para el reconocimiento de secuencias.

El modelo se entrenó sobre un conjunto de datos propio de 16.947 muestras (90 % entrenamiento, 10 % validación) y reporta una precisión de secuencia completa del 73,6 % y una precisión por carácter del 89,9 %. El repositorio ocupa aproximadamente 0,2 GB y se distribuye bajo licencia Apache 2.0.

Es relevante como ejemplo de ajuste fino de bajo coste de un pipeline OCR existente a un dominio muy concreto (tipografía de fansub), aunque el propio autor marca esta versión como obsoleta y remite a una versión v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG (extractor de características) + Transformer (reconocimiento de secuencias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (framework PyTorch / VietOCR) |

## Arquitectura y entrenamiento
El modelo sigue la configuración `vgg_transformer` de VietOCR: una red convolucional VGG actúa como backbone de extracción de características visuales y un Transformer decodifica la secuencia de caracteres reconocidos. Es un esquema encoder-decoder típico de OCR de texto en escena, sin mecanismos de atención lineal ni decodificación especulativa documentados.

El ajuste fino se realizó con PyTorch y VietOCR sobre 16.947 imágenes extraídas de episodios de anime con subtítulos incrustados, divididas en 90 % de entrenamiento y 10 % de validación. No se documenta el número de tokens, la composición detallada del dataset ni si se aplicó RLHF o DPO (en OCR no es habitual). El autor advierte que el conjunto de datos es pequeño y contiene algunos errores de etiquetado.

## Capacidades
- Reconocimiento de texto vietnamita en imágenes, orientado a subtítulos incrustados en vídeo.
- Manejo de tipografías habituales de fansub, principalmente en blanco o amarillo, con distintos estilos de contorno y sombra.
- Salida de secuencia de caracteres mediante decodificación Transformer.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen a texto.
- Capacidad multilingüe limitada al vietnamita.

## Casos de uso
- Digitalización de archivos de anime con subtítulos incrustados: el modelo convierte los hardsub en texto plano para generar pistas SRT o archivos de subtítulos editables, aprovechando que fue entrenado específicamente con ese tipo de tipografía.
- Indexación y búsqueda de contenido en vídeo: extraer el texto de fotogramas muestreados permite construir un índice de diálogos y habilitar búsqueda por palabras clave en una biblioteca de episodios.
- Traducción automática de fansubs: el texto reconocido se pasa a un traductor vietnamita-castellano o vietnamita-inglés como paso previo a la generación de subtítulos traducidos.
- Control de calidad de subtítulos existentes: comparar el texto OCR con la pista de subtítulos oficial para detectar discrepancias o errores de sincronización.
- Extracción de metadatos y rótulos: reconocer cartelas, títulos de episodio o avisos en pantalla para catalogar automáticamente una colección.
- Investigación en OCR de dominio específico: servir como punto de partida para ajustes finos en otros idiomas o estilos tipográficos, dado su tamaño reducido (0,2 GB) y licencia permisiva.
- Prototipado en entornos con recursos limitados: al ser un modelo pequeño basado en VGG + Transformer, puede ejecutarse en CPU o en GPU de gama media para pruebas de concepto.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión de secuencia completa | 73,6 % |
| Precisión por carácter | 89,9 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repositorio (0,2 GB) y la arquitectura VGG + Transformer, es previsible que quepa en GPUs consumer de gama media, aunque no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada explícitamente; el tamaño reducido sugiere que sí es viable.
- Opciones de despliegue: PyTorch / VietOCR (framework original). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| VietSubOCR (este modelo) | VGG + Transformer | Vietnamita | Apache 2.0 | Hugging Face (versión obsoleta, remite a v2) |
| VietOCR `vgg_transformer` (base) | VGG + Transformer | Vietnamita | Apache 2.0 | GitHub / Hugging Face |
| VietOCR otras configuraciones (vgg_seq2seq, etc.) | VGG + Seq2Seq | Vietnamita | Apache 2.0 | GitHub / Hugging Face |
| Modelos OCR multilingües genéricos (p. ej. TrOCR) | Vision Transformer + Transformer | Multilingüe | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias
- El autor indica explícitamente que esta versión está obsoleta y que existe una versión más reciente (`Vu74269/vietocr-animesub-finetune-v2`).
- El rendimiento cae cuando las imágenes presentan fuentes, tamaños, colores, fondos o diseños muy distintos a los del conjunto de entrenamiento.
- El conjunto de datos de ajuste fino es pequeño (16.947 muestras) y contiene errores, lo que puede introducir sesgos y ruido en las predicciones.
- Riesgo de alucinación de caracteres en textos con bajo contraste, fondos complejos o tipografías atípicas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- Al ser un modelo de OCR y no un LLM, no ofrece razonamiento, tool calling ni contexto conversacional.

## Enlaces
- Hugging Face: https://huggingface.co/Vu74269/vietocr-animesub-finetune
- Versión v2: https://huggingface.co/Vu74269/vietocr-animesub-finetune-v2
- Repositorio VietOCR: https://github.com/pbcquoc/vietocr
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
