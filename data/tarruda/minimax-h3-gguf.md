# tarruda/minimax-h3-gguf

## Resumen

tarruda/minimax-h3-gguf es una conversión a formato GGUF del modelo MiniMax H3, orientada al runtime llamp.cpp. MiniMax H3 es un modelo multimodal de generación de vídeo con audio sincronizado, desarrollado por MiniMaxAI, que acepta como entrada texto, imágenes (primer y último fotograma o imágenes de referencia), vídeo y audio. Esta conversión incluye dos variantes de denoiser: FL2VA (first/last frame to video-audio) y Ref2VA (referencia a vídeo-audio), ambas basadas en el checkpoint denso MiniMaxAI/MiniMax-H3 y en los adaptadores opcionales de aceleración de lightx2v/Minimax-h3-Turbo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de generación de vídeo-audio de gran tamaño en un runtime optimizado para CPU/GPU heterogénea con cuantizaciones de 8 a 4 bits. El repositorio ocupa 214,0 GB e incluye archivos compartidos y archivos de bloques separados por tipo de cuantización. La licencia es la MiniMax H3 Community License Agreement, con restricciones territoriales explícitas, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con 50 bloques de transformer por denoiser, atencion head-interleaved; codificador de texto Qwen3-VL (layer 50), codificador de vision, codec de audio y codec de video |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (excluye UE, Reino Unido, Corea del Sur y Estados Unidos); el codificador Qwen3-VL tiene licencia Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se compone de dos denoisers independientes que conservan los 50 bloques de transformer y el diseno original de atencion con cabezas intercaladas (head-interleaved). La generación combina un codificador de texto Qwen3-VL, un codificador de visión, un codec de audio y un codec de vídeo. El repositorio separa un archivo compartido (`fl2va-shared.gguf` o `ref2va-shared.gguf`) de los archivos de bloques por cuantización (`fl2va-blocks-<quant>.gguf` o `ref2va-blocks-<quant>.gguf`), que deben descargarse de la misma revisión.

El archivo compartido almacena una aproximación de rango 16 del embedding de timestep y de sus proyecciones AdaLN. El servidor interpola entre 8.193 muestras, por lo que las salidas pueden diferir del checkpoint denso. Los adaptadores LightX2V son opcionales: el adaptador de 8 pasos se usa con FL2VA y el de 4 pasos con Ref2VA, manteniendo cada manifiesto JSON junto a su GGUF. Los LoRA personalizados que apunten al embedding de timestep original o a las proyecciones AdaLN requieren el checkpoint denso. No se proporcionan datos sobre el volumen de tokens, la composición del dataset ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video).
- Generacion de video-audio sincronizado (audio-video-generation).
- Generacion condicionada por primer y ultimo fotograma (variante FL2VA).
- Generacion condicionada por imagenes, video o audio de referencia (variante Ref2VA).
- Entrada multimodal de texto e imagen (pipeline image-text-to-video).
- Compatibilidad con adaptadores LoRA, incluidos los adaptadores LightX2V de 4 y 8 pasos para reduccion del numero de pasos de denoising.
- Ejecucion en el runtime llamp.cpp con cuantizaciones Q8_0, Q6_K, Q5_K y Q4_K.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues especificas.

## Casos de uso

- Generacion de clips a partir de un par de fotogramas (interpolacion temporal): usar FL2VA con `fl2va-shared.gguf` y `fl2va-blocks-<quant>.gguf` para producir un video intermedio entre dos imagenes clave; util en postproduccion y animacion.
- Animacion de imagenes fijas con audio sincronizado: emplear Ref2VA con imagenes de referencia y un audio de entrada para generar una escena con audio coherente, adecuado para prototipos de anuncios o contenido para redes sociales.
- Extension de video con estilo de referencia: usar Ref2VA con un video de referencia para mantener una estetica y un movimiento consistentes en clips generados, util en pipelines de contenido seriado.
- Ajuste fino con LoRA especifico de dominio: dado que el repositorio soporta adaptadores LoRA, se pueden entrenar LoRA para estilos concretos (por ejemplo, animacion 2D o productos) y combinarlos con los bloques cuantizados; si el LoRA toca el timestep embedding o AdaLN, sera necesario el checkpoint denso.
- Ejecucion local en entornos sin GPU de gran memoria: las cuantizaciones Q4_K y Q5_K reducen el espacio en disco y la memoria frente al checkpoint denso, permitiendo pruebas en estaciones de trabajo con GPU de consumo.
- Generacion rapida con adaptadores LightX2V: usar el adaptador de 8 pasos con FL2VA o el de 4 pasos con Ref2VA para reducir pasos de denoising en pipelines donde la latencia es critica.
- Investigacion en generacion multimodal: el runtime llamp.cpp y los archivos GGUF permiten analizar cuantizacion y calidad de salida frente al checkpoint denso, comparando efectos de interpolacion de 8.193 muestras en el embedding de timestep.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa porque el recuento de parametros no esta verificado. El repositorio ocupa 214,0 GB, lo que da un orden de magnitud del espacio total en disco; la memoria en inferencia depende de la cuantizacion elegida (Q8_0 > Q6_K > Q5_K > Q4_K) y del codificador Qwen3-VL seleccionado.
- GPU recomendadas: no disponible. Por el tamano del repositorio, se anticipan entornos con GPU de datacenter (A100, H100) para ejecucion completa; no hay datos oficiales sobre VRAM minima o recomendada.
- Compatibilidad con GPU de consumo: no disponible; las variantes Q4_K y Q5_K son las candidatas, pero el modelo no documenta requisitos concretos para RTX 4090 ni similares.
- Opciones de despliegue: runtime llamp.cpp (formatos GGUF descritos en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Los adaptadores LightX2V de 4 y 8 pasos reducen el numero de pasos de denoising, pero no se publican cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tarruda/minimax-h3-gguf | GGUF cuantizado de MiniMax H3 | No disponible | No disponible | MiniMax H3 Community License (con exclusiones territoriales) | Hugging Face, runtime llamp.cpp |
| MiniMaxAI/MiniMax-H3 | Denso (base) | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |
| lightx2v/Minimax-h3-Turbo | Adaptadores LightX2V (4 y 8 pasos) | No aplica | No aplica | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Restricciones territoriales: la MiniMax H3 Community License excluye la Union Europea, el Reino Unido, la Republica de Corea y los Estados Unidos; es obligatorio revisar las secciones III y V y la Acceptable Use Policy del Exibito A antes de acceder, usar o redistribuir los pesos.
- Aproximacion del embedding de timestep: el archivo compartido usa una aproximacion de rango 16 y el servidor interpola entre 8.193 muestras, por lo que las salidas pueden diferir del checkpoint denso.
- Los LoRA personalizados que apunten al embedding de timestep original o a las proyecciones AdaLN requieren el checkpoint denso, no funcionan con la conversion cuantizada.
- Deben descargarse el archivo compartido y el archivo de bloques de la misma revision; mezclar revisiones puede producir fallos o resultados inconsistentes.
- Los adaptadores LightX2V son opcionales y deben emparejarse correctamente: el de 8 pasos con FL2VA y el de 4 pasos con Ref2VA, manteniendo el manifiesto JSON junto al GGUF.
- El codificador Qwen3-VL se selecciona de forma independiente y tiene su propia licencia Apache 2.0.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni evaluaciones de calidad.
- No se publican requisitos de hardware ni benchmarks, lo que dificulta planificar despliegues en produccion.
- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/tarruda/minimax-h3-gguf
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Adaptadores Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
