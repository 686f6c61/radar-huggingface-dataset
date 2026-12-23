# tonythethompson/sam-audio-small-tv-onnx

## Resumen

SAM-Audio Small TV ONNX es una exportación a formato ONNX en precisión FP32 del modelo SAM-Audio Small TV de Meta, un modelo de audio-a-audio orientado a separación y edición de audio condicionada por texto y/o vídeo. El paquete incluye el códec de audio, el codificador de texto T5 con su tokenizador, el codificador visual PE-Core y un paso de velocidad DiT (Diffusion Transformer), lo que permite ejecutar el pipeline completo fuera del ecosistema PyTorch original.

La relevancia de esta ficha radica en que facilita el despliegue en entornos de producción basados en ONNX Runtime, con paridad verificada a nivel de grafo en CPU y una prueba de humo sobre un clip local corto. El modelo acepta condicionamiento solo de texto, solo de vídeo enmascarado o combinado, y el llamante debe encargarse del seguimiento, el enmascarado y la alineación de los fotogramas de vídeo a la rejilla de latentes de audio de 25 Hz.

El repositorio ocupa 4,1 GB y se distribuye bajo licencia SAM, con la licencia T5 asociada al codificador de texto. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: códec de audio, codificador de texto T5, codificador visual PE-Core y Diffusion Transformer (DiT) con paso de velocidad |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (exportación ONNX); no se documentan otras precisiones |
| Idiomas soportados | no disponible |
| Licencia | SAM License (con licencia T5 asociada) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusión basada en flow matching. El pipeline integra cuatro componentes diferenciados: un códec de audio que convierte entre forma de onda y latentes, un codificador de texto T5 con tokenizador, un codificador visual PE-Core que procesa fotogramas RGB en formato NCHW redimensionados a 336 × 336 y escalados a [-1, 1], y un DiT que recibe como entradas explícitas la máscara de atención de texto y las características de vídeo alineadas.

La generación se realiza integrando el flujo con 16 pasos de punto medio y pasando los latentes resultantes junto con el mensaje de marca de agua al decodificador del códec. Para separación solo por texto se deben suministrar características de vídeo nulas. El exportador indica que se verificó paridad a nivel de grafo en CPU y una prueba de humo local, aunque el seguimiento de objetivos y la integración de escritorio quedan fuera de los archivos del modelo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Separación y edición de audio condicionada por texto.
- Condicionamiento por vídeo enmascarado, con características visuales alineadas a la rejilla de latentes de audio de 25 Hz.
- Condicionamiento combinado de texto y vídeo.
- Generación de audio mediante integración de flujo con 16 pasos de punto medio.
- Inserción de marca de agua en el audio generado a través del mensaje pasado al decodificador.
- Ejecución en ONNX Runtime con paridad verificada en CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Separación de fuentes en postproducción audiovisual: el modelo permite aislar o editar componentes de audio guiándose por una descripción textual, integrándose en pipelines de edición donde el operador ya dispone de las pistas de vídeo alineadas.
- Eliminación de ruido o voces no deseadas en grabaciones: mediante condicionamiento solo de texto, se pueden generar características de vídeo nulas y separar el audio objetivo sin necesidad de pistas visuales.
- Doblaje y sustitución de voz: el condicionamiento combinado de texto y vídeo permite modificar segmentos concretos de una locución manteniendo la sincronía con la rejilla de 25 Hz.
- Despliegue en entornos sin PyTorch: al estar exportado a ONNX, el modelo puede ejecutarse en servidores con ONNX Runtime, lo que simplifica la integración en infraestructuras ya estandarizadas en este formato.
- Procesamiento por lotes en CPU: la paridad de grafo verificada en CPU permite ejecutar el pipeline en máquinas sin GPU para tareas de separación no críticas en latencia.
- Investigación en modelos de audio condicionados por vídeo: el paquete expone explícitamente las entradas del DiT (máscara de atención de texto y características de vídeo alineadas), lo que facilita experimentar con estrategias de enmascarado y alineación propias.
- Generación de audio con trazabilidad: la inclusión del mensaje de marca de agua en el decodificador permite producir audio identificable en aplicaciones donde se requiere atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que la exportación superó una comprobación de paridad a nivel de grafo en CPU y una prueba de humo sobre un clip local corto, sin métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 4,1 GB en FP32, lo que da una cota inferior orientativa del espacio en disco y memoria necesario para cargar todos los componentes.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; la documentación solo confirma paridad en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del paquete). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son adecuadas para un pipeline de audio-a-audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (separación de audio condicionada por texto o vídeo) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El llamante es responsable del seguimiento de objetivos, el enmascarado y la alineación de los fotogramas de vídeo a la rejilla de latentes de audio de 25 Hz; el modelo no resuelve estas tareas por sí mismo.
- El seguimiento de objetivos y la integración de escritorio quedan explícitamente fuera de los archivos del modelo.
- La exportación solo se ha validado con paridad de grafo en CPU y una prueba de humo sobre un clip local corto; no hay evidencia publicada de rendimiento en producción ni en GPU.
- La licencia SAM puede imponer restricciones de uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en producción. El codificador T5 tiene su propia licencia asociada.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- El repositorio no registra descargas ni likes, lo que indica ausencia de validación comunitaria.
- La fecha de creación del repositorio (2026-12-23) es posterior a la fecha actual habitual de consulta; conviene verificar la integridad y procedencia del paquete antes de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tonythethompson/sam-audio-small-tv-onnx
- Modelo base: https://huggingface.co/facebook/sam-audio-small-tv
