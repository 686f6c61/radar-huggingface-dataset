# Remidesbois/poneglyph-lightonocr3-page-fr

## Resumen

Poneglyph · LightOnOCR-3 0.8B es un modelo de OCR especializado en paginas completas de manga en frances, desarrollado por el usuario Remidesbois como ajuste fino del modelo base lightonai/LightOnOCR-3-0.8B. El modelo recibe una imagen de pagina completa y devuelve cada zona de texto validada junto con su transcripcion y una caja delimitadora normalizada en el rango 0-1000, siguiendo el formato nativo de grounding de LightOn (`![texto](x1,y1,x2,y2)`). Resuelve el problema de extraer texto y localizarlo espacialmente en paginas de manga, una tarea donde los OCR genericos suelen fallar por la mezcla de globos de dialogo, onomatopeyas y texto fuera de panel.

Tecnicamente es un modelo multimodal image-text-to-text con arquitectura nativa Qwen3.5 (`Qwen3_5ForConditionalGeneration`), 852.985.920 parametros en total y pesos en BF16. El ajuste fino entrena 793.333.056 parametros (decoder, merger y los cuatro ultimos bloques de vision) sobre un split congelado de 882 paginas de entrenamiento, 189 de validacion y 189 de test, con 1.646 zonas anotadas en el conjunto de test.

Su relevancia practica esta en el rendimiento reportado: 1,066 % CER, 2,224 % WER y 98,75 % de F1 en cajas delimitadoras con IoU >= 0,5 sobre el test congelado, ademas de un port a WebGPU en navegador con 1,096 % CER. La licencia Apache 2.0 y la exportacion ONNX facilitan su integracion en pipelines de escaneo y traduccion de manga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 nativa (`Qwen3_5ForConditionalGeneration`), vision-language con 12 bloques de vision y 24 bloques de texto |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; exportacion ONNX con pesos FP16 para WebGPU) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 473 tensores, 1.706.030.528 bytes), ONNX |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura nativa Qwen3.5, un transformer multimodal con un codificador de vision de 12 bloques y un decoder de texto de 24 bloques, unidos por un modulo merger. Los pesos se publican en BF16 tras conversion desde FP32; el autor verifica que los 473 tensores coinciden exactamente con el checkpoint seleccionado y que el modelo recarga y funciona en un proceso limpio. La exportacion ONNX conserva la misma estructura de 12 bloques de vision y 24 de texto.

El ajuste fino parte del mejor checkpoint de la primera fase de pagina completa y retiene el paso 111 de la fase de consolidacion de CER (primera epoca). Se entrenan 793.333.056 de 852.985.920 parametros con un AdamW nuevo y un scheduler especifico: learning rate de 3e-6 en el decoder, 1,5e-6 en el merger y 7,5e-7 en vision, con un maximo de tres epocas, batch fisico 1 y acumulacion 8. La precision de entrenamiento es FP32 para pesos y estados del optimizador con autocast BF16 y kernels Blackwell SM120. Las imagenes se usan a pagina completa con el lado mayor limitado a 2048 px y sin aumentacion en esta fase. La funcion de perdida se aplica solo a la respuesta, con peso 1 para texto y separadores, 0,2 para marcadores y coordenadas, y 2 para EOS; los digitos dentro de la transcripcion mantienen peso 1. La seleccion del checkpoint se hace exclusivamente por el CER minimo por generacion sobre las 189 paginas de validacion.

## Capacidades

- OCR de paginas completas de manga en frances: transcribe todas las zonas de texto validadas de una pagina.
- Grounding espacial: devuelve cajas delimitadoras normalizadas en el rango 0-1000 en el formato nativo `![texto](x1,y1,x2,y2)`.
- Salida estructurada por zonas: cada zona incluye su transcripcion y sus coordenadas, lo que permite reconstruir el orden de lectura.
- Prompt dedicado de grounding: la inferencia usa el prompt de usuario `grounding` con la plantilla de chat nativa y `enable_thinking=False`.
- Manejo de paginas completas sin truncamiento: 0 paginas truncadas en el conjunto de test de 189 paginas.
- Capacidad multilingue limitada al frances: el modelo esta ajustado y evaluado exclusivamente en este idioma.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Digitalizacion de tomos de manga en frances: el modelo procesa cada pagina completa y devuelve texto y coordenadas, lo que permite generar ediciones digitales con texto seleccionable y buscar dentro de la obra sin recortar globos manualmente.
- Traduccion asistida de manga: al obtener transcripcion y cajas delimitadoras por zona, un pipeline posterior puede sustituir cada globo por su traduccion respetando la posicion original, con la precision de cajas reportada (98,75 % F1 a IoU >= 0,5).
- Creacion de corpus anotados para investigacion en NLP: el modelo puede preanotar paginas con texto y coordenadas que despues se revisan manualmente, reduciendo el coste de construir datasets de manga en frances.
- Lectura accesible de comics: la salida estructurada por zonas permite generar versiones con texto ampliado, narracion por voz o descripciones ordenadas por orden de lectura para lectores con discapacidad visual.
- Indexacion y busqueda en archivos de manga: transcribir paginas completas y almacenar el texto junto con las coordenadas permite busquedas por personaje, dialogo u onomatopeya dentro de una coleccion.
- Despliegue en navegador sin backend: la exportacion ONNX/WebGPU permite ejecutar el OCR en el cliente con 1,096 % CER y 98,75 % F1 en cajas, util para aplicaciones web de lectura que no quieren enviar imagenes a un servidor.
- Control de calidad de escaneos: comparar las zonas detectadas con las esperadas ayuda a identificar paginas mal escaneadas, recortadas o con texto ilegible antes de archivarlas.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test congelado de 189 paginas y 1.646 zonas, en PyTorch BF16:

| Medida | Inicio · validacion | Retenido · validacion | Test final |
|---|---:|---:|---:|
| CER | 1,166 % | 1,040 % | 1,066 % |
| WER | 2,548 % | 2,291 % | 2,224 % |
| Texto exacto por globo | 89,51 % | 90,08 % | 90,22 % |
| Texto exacto de pagina, en orden | 38,62 % | 40,74 % | 40,21 % |
| F1 de cajas / IoU >= 0,5 | 98,80 % | 98,93 % | 98,75 % |
| Paginas truncadas | 0 | 0 | 0 |

Comparativa entre PyTorch BF16 y el port a navegador WebGPU sobre las mismas 189 paginas de test:

| Medida · 189 paginas | PyTorch BF16 | Navegador WebGPU |
|---|---:|---:|
| CER | 1,066 % | 1,096 % |
| WER | 2,224 % | 2,195 % |
| Texto exacto por zona | 90,22 % | 89,67 % |
| Texto exacto de pagina, en orden | 40,21 % | 38,62 % |
| F1 de cajas / IoU >= 0,5 | 98,75 % | 98,75 % |
| Paginas truncadas / bloques invalidos | 0 / 0 | 0 / 0 |

El autor advierte que el test ya se habia evaluado e inspeccionado durante la primera fase de entrenamiento, por lo que estos numeros miden progreso sobre un test reutilizado, no sobre un conjunto independiente nuevo. No se publican las metricas del modelo base sin ajustar sobre este test, por lo que la ganancia respecto a `LightOnOCR-3-0.8B` no esta cuantificada en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros en BF16 (aproximadamente 1,7 GB de pesos) mas el codificador de vision y las activaciones, se espera un consumo moderado, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: el autor reporta mediciones en una RTX 5090 de 32 GB (Blackwell); no se documentan otras GPU.
- Cabe en GPU de consumo: si, segun el tamano de pesos; el autor solo confirma la RTX 5090, no detalla otras tarjetas.
- Opciones de despliegue: PyTorch con `transformers` (`Qwen3_5ForConditionalGeneration` con `attn_implementation="sdpa"`), exportacion ONNX y ejecucion en navegador via WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en RTX 5090 de 32 GB con el modelo cargado y sin contar la descarga, mediana de 3,51 s por pagina y p95 de 4,27 s por pagina. Los tiempos dependen del tamano de imagen, la cantidad de texto y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph LightOnOCR-3 0.8B page-fr | 852.985.920 | no disponible | 1,066 % CER, 98,75 % F1 cajas (test congelado) | Apache 2.0 | Hugging Face |
| Remidesbois/poneglyph-lightonocr3-bubble-fr | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Remidesbois/poneglyph-lightonocr2-1b-page-fr | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| lightonai/LightOnOCR-3-0.8B | no disponible | no disponible | no disponible sobre este test | no disponible | Hugging Face |

Los modelos comparables citados por el autor son variantes del mismo linaje Poneglyph (bubble-crop y LightOnOCR-2) y el modelo base LightOnOCR-3-0.8B. No se han publicado en la informacion disponible resultados de benchmarks de esos modelos sobre el mismo conjunto de test, por lo que la comparacion cuantitativa directa no esta disponible.

## Limitaciones y advertencias

- El modelo esta ajustado y evaluado exclusivamente para frances; no se garantiza su comportamiento en otros idiomas.
- El conjunto de test ya se habia evaluado e inspeccionado durante el entrenamiento, por lo que las metricas miden progreso sobre un test reutilizado y no sobre un conjunto independiente.
- No se publica la comparacion con el modelo base sin ajustar, de modo que la mejora atribuible al ajuste fino no esta cuantificada.
- El texto exacto de pagina en orden es solo del 40,21 %, lo que indica que la reconstruccion del orden de lectura de la pagina completa es el punto mas debil del modelo.
- La evaluacion usa coincidencia espacial uno a uno con IoU >= 0,1 y penaliza zonas omitidas o anadidas; los resultados dependen de ese protocolo.
- El port a WebGPU no es bit-identico al de PyTorch: pesos FP16, aritmetica mixta y redimensionado en Canvas pueden alterar textos y coordenadas (587 errores de caracter frente a 571 en BF16).
- Las anotaciones cubren zonas de texto validadas, no descripciones de paneles; el modelo no debe esperarse que describa la escena ni los personajes.
- Riesgo de alucinacion en zonas de texto ambiguas, onomatopeyas o texto muy estilizado: no se documentan analisis especificos de sesgo.
- No se documentan limitaciones de contexto ni restricciones adicionales de licencia mas alla de Apache 2.0, que permite uso comercial con atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-page-fr
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Variante bubble-crop OCR: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-bubble-fr
- Variante LightOnOCR-2 pagina completa: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr
- Resumen publico del benchmark: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-page-fr/blob/main/benchmark_native.json
