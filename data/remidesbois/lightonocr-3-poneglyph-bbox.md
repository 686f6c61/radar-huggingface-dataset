# Remidesbois/LightOnOCR-3-Poneglyph-bbox

## Resumen

LightOnOCR-3-Poneglyph-bbox es un modelo de OCR especializado en paginas completas de manga en frances, desarrollado por Remidesbois como fine-tuning de lightonai/LightOnOCR-3-0.8B. Resuelve la transcripcion de texto en globos y zonas de texto de una pagina entera de manga, devolviendo cada transcripcion junto con su bounding box normalizada en el rango 0-1000, siguiendo el formato nativo de grounding de LightOn `![text](x1,y1,x2,y2)`.

El modelo parte de la arquitectura nativa Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con 852.985.920 parametros en BF16, y se ha ajustado especificamente para la tarea de OCR de pagina completa con localizacion espacial. Su relevancia radica en que cubre un nicho poco atendido: el OCR de manga frances con deteccion de zonas de texto validadas, con metricas muy bajas de error (1,066 % CER y 2,224 % WER en un conjunto de test congelado de 189 paginas y 1.646 zonas), y con una exportacion ONNX funcional en navegador via WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), 12 bloques de vision y 24 bloques de texto Qwen3.5 |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos nativos); FP16 para la exportacion WebGPU; no se documentan otras cuantizaciones |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (473 tensores, 1.706.030.528 bytes) y ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nativa Qwen3.5 para generacion condicional multimodal (`Qwen3_5ForConditionalGeneration`), con 12 bloques de vision y 24 bloques de texto. Los pesos se almacenan en BF16 y el checkpoint retenido es el paso 111 de la fase de consolidacion de CER, primera epoca.

El entrenamiento parte del mejor checkpoint de la primera fase de pagina completa. Se entrenaron 793.333.056 de los 852.985.920 parametros totales: decoder, merger y los ultimos cuatro bloques de vision. Se uso un optimizador AdamW nuevo con scheduler, con LR de 3e-6 para el decoder, 1.5e-6 para el merger y 7.5e-7 para la vision, hasta tres epocas, batch fisico 1 x acumulacion 8. La precision de entrenamiento fue FP32 en pesos y estados de Adam, con autocast BF16 y kernels Blackwell SM120. Las imagenes de entrada son paginas completas con el lado mayor a 2048 px como maximo, sin aumentacion en esta fase. La perdida se calcula solo sobre la respuesta, con peso 1 para texto y separadores, 0.2 para marcadores y coordenadas, y 2 para EOS; los digitos dentro de la transcripcion mantienen peso 1. La seleccion del checkpoint se hizo exclusivamente por el minimo CER por generacion sobre las 189 paginas de validacion, con proteccion del modelo inicial si la ganancia era insuficiente.

El conjunto de datos es un split congelado por pagina: 882 de entrenamiento, 189 de validacion y 189 de test, con 1.646 zonas anotadas en test. Las anotaciones cubren zonas de texto validadas, no descripciones de paneles.

## Capacidades

- OCR de paginas completas de manga en frances con transcripcion de texto.
- Localizacion espacial (grounding) de zonas de texto con bounding boxes normalizadas 0-1000 en formato `![text](x1,y1,x2,y2)`.
- Generacion de texto conversacional mediante pipeline image-text-to-text.
- Soporte de prompt especifico `grounding` con plantilla de chat nativa y `enable_thinking=False`.
- Procesamiento de imagenes de hasta 2048 px en el lado mayor.
- Exportacion ONNX con 12 bloques de vision y 24 bloques de texto Qwen3.5 para inferencia en navegador via WebGPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Digitalizacion de manga frances: el modelo lee una pagina completa y devuelve cada zona de texto con su transcripcion y coordenadas, lo que permite reconstruir el orden de lectura y generar ediciones digitales navegables con texto seleccionable.
- Traduccion automatica asistida por layout: al disponer de bounding boxes normalizadas, las transcripciones pueden emparejarse con su globo o zona original para alimentar un pipeline de traduccion que reubique el texto traducido en la misma posicion.
- Indexacion y busqueda de contenido en bibliotecas de manga: el OCR de pagina completa con CER del 1,066 % permite construir indices de texto buscables sobre escaneos, habilitando busqueda por dialogo o personaje.
- Accesibilidad: generacion de transcripciones de paginas de manga para lectores de pantalla, con la ventaja de que las coordenadas permiten narrar el contenido en orden espacial coherente.
- Inferencia en navegador sin servidor: la exportacion ONNX con WebGPU permite ejecutar el OCR en el cliente, con un CER de 1,096 % y tiempos medianos de 3,51 s por pagina en RTX 5090 32 GB, lo que facilita aplicaciones web de lectura o demostraciones sin backend.
- Control de calidad editorial: deteccion de zonas de texto y verificacion de transcripciones en flujos de prepublicacion, comparando el texto extraido con el original para localizar erratas o globos mal rotulados.
- Archivado y preservacion: extraccion estructurada de texto y coordenadas para conservar el contenido textual de obras antiguas o escaneadas junto con su ubicacion en pagina.

## Benchmarks y rendimiento

### PyTorch BF16 nativo

| Medida | Inicio · validacion | Retenido · validacion | Test final |
|---|---:|---:|---:|
| CER | 1,166 % | 1,040 % | 1,066 % |
| WER | 2,548 % | 2,291 % | 2,224 % |
| Texto exacto por globo | 89,51 % | 90,08 % | 90,22 % |
| Texto exacto de pagina, en orden | 38,62 % | 40,74 % | 40,21 % |
| bbox F1 / IoU >= 0,5 | 98,80 % | 98,93 % | 98,75 % |
| Paginas truncadas | 0 | 0 | 0 |

"Start" es el mejor checkpoint de la primera fase de pagina completa, no el modelo base sin ajustar. Las metricas del LightOnOCR-3-0.8B sin ajustar en este test no estan publicadas en el repositorio, por lo que la ganancia sobre el modelo base no se cuantifica.

### Navegador WebGPU frente a PyTorch BF16 (189 paginas de test)

| Medida · 189 paginas de test | PyTorch BF16 | Navegador WebGPU |
|---|---:|---:|
| CER | 1,066 % | 1,096 % |
| WER | 2,224 % | 2,195 % |
| Texto exacto por zona | 90,22 % | 89,67 % |
| Texto exacto de pagina, en orden | 40,21 % | 38,62 % |
| bbox F1 / IoU >= 0,5 | 98,75 % | 98,75 % |
| Paginas truncadas / bloques invalidos | 0 / 0 | 0 / 0 |

El total en navegador suma 587 errores de caracter frente a 571 en BF16 (+0,030 puntos de CER). Las salidas no son identicas bit a bit: los pesos FP16, la aritmetica mixta FP16/FP32 y el redimensionado en Canvas pueden alterar textos y coordenadas.

En RTX 5090 32 GB / Blackwell: mediana de 3,51 s por pagina, p95 de 4,27 s por pagina, con el modelo cargado y sin contar la descarga. Los tiempos dependen del tamano de imagen, la cantidad de texto y el hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros en BF16 los pesos ocupan aproximadamente 1,7 GB, a lo que hay que sumar activaciones y memoria del procesador de vision.
- GPU recomendadas: RTX 5090 32 GB / Blackwell es la unica GPU con tiempos documentados (mediana 3,51 s por pagina, p95 4,27 s por pagina).
- Cabe en GPU de consumo: si, por el tamano de pesos (aproximadamente 1,7 GB en BF16); no se documentan pruebas en GPU concretas de gama media o baja.
- Opciones de despliegue: Transformers con `Qwen3_5ForConditionalGeneration` y `attn_implementation="sdpa"`; exportacion ONNX para navegador via WebGPU. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,51 s por pagina de mediana y 4,27 s p95 en RTX 5090 32 GB, modelo cargado, descarga excluida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Remidesbois/LightOnOCR-3-Poneglyph-bbox | 852.985.920 | no disponible | OCR de pagina completa de manga frances con bbox | Apache 2.0 | Hugging Face, ONNX/WebGPU |
| Remidesbois/poneglyph-lightonocr3-bubble-fr | no disponible | no disponible | OCR de recorte de globo | no disponible | Hugging Face |
| Remidesbois/poneglyph-lightonocr2-1b-page-fr | no disponible | no disponible | OCR de pagina completa con LightOnOCR-2 | no disponible | Hugging Face |
| lightonai/LightOnOCR-3-0.8B | no disponible | no disponible | OCR base multimodal | no disponible | Hugging Face |

No se dispone de metricas comparativas publicadas de estos modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de test de 189 paginas y 1.646 zonas ya se evaluo e inspecciono durante el primer entrenamiento; los resultados miden progreso sobre el mismo test reutilizado, no una evaluacion independiente nueva.
- Las metricas del modelo base LightOnOCR-3-0.8B sin ajustar en este test no estan publicadas, por lo que no se cuantifica la mejora real sobre la base.
- El modelo esta entrenado y evaluado solo para frances; no se documenta soporte multilingue.
- Las anotaciones cubren zonas de texto validadas, no descripciones de paneles; el modelo no esta pensado para describir el contenido visual de la pagina.
- La salida en navegador WebGPU no es identica bit a bit a BF16 y puede variar textos y coordenadas.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni restricciones adicionales de licencia; la licencia es Apache 2.0, que permite uso comercial.
- No se documenta la longitud de contexto del modelo ni opciones de cuantizacion mas alla de BF16 y FP16.
- Los tiempos de inferencia solo estan medidos en RTX 5090 32 GB; no hay datos de latencia en otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/LightOnOCR-3-Poneglyph-bbox
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Modelo relacionado (OCR de globo): https://huggingface.co/Remidesbois/poneglyph-lightonocr3-bubble-fr
- Modelo relacionado (LightOnOCR-2 pagina completa): https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr
- Resumen publico de benchmark: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-page-fr/blob/main/benchmark_native.json
