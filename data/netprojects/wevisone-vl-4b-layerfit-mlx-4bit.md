# netprojects/WeVisOne-VL-4B-LayerFit-MLX-4bit

## Resumen

WeVisOne-VL-4B-LayerFit-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal Tencent WeVisOne-VL-4B, publicada por el usuario netprojects. El modelo original, desarrollado por Tencent, es un transformer vision-language de 4.830.581.248 parametros orientado a tareas de percepcion visual: reconocimiento optico de caracteres (OCR), grounding visual con cajas delimitadoras y puntos, y generacion de texto estructurado a partir de imagenes. Esta version concreta esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria MLX y MLX-VLM.

La aportacion principal de esta build no es el modelo base, sino el proceso de cuantizacion denominado LayerFit, que asigna presupuestos de bits de forma no uniforme por capa en lugar de aplicar 4 bits homogeneos. Segun la model card, con un presupuesto de bits equivalente, la coincidencia en el siguiente token es del 89,2 % frente al 87,0 % de una cuantizacion uniforme de 4 bits, con una divergencia KL un 21 % menor. El repositorio ocupa 3,31 GB e incluye la torre de vision en BF16.

Es relevante ahora porque permite desplegar un modelo de percepcion visual de 4B parametros en equipos consumer con Apple Silicon, manteniendo la plantilla de chat original y capacidades de deteccion estructurada (cajas y puntos), aunque sin soporte de mascaras de segmentacion ni alpha matting. La licencia declarada es Apache 2.0, con atribuciones adicionales de Tencent y terceros recogidas en el fichero LICENSE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (tag `qwen3_vl` en Hugging Face) |
| Parametros totales | 4.830.581.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con esquema LayerFit (presupuesto no uniforme por capa); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribuciones de Tencent y terceros en LICENSE) |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repositorio | 3,31 GB |
| Modelo base | tencent/WeVisOne-VL-4B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo vision-language con 4.830.581.248 parametros, etiquetado en Hugging Face con la arquitectura `qwen3_vl`, lo que sugiere una torre de vision acoplada a un decodificador de la familia Qwen3. La model card de esta build no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de Tencent y no se reproducen aqui.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion LayerFit: en lugar de aplicar 4 bits de forma uniforme a todas las capas, se distribuye el presupuesto de bits de manera desigual segun la sensibilidad de cada capa. La model card reporta que, a presupuesto equivalente, se obtiene un 89,2 % de acuerdo en el siguiente token frente al 87,0 % de la cuantizacion uniforme de 4 bits, y una divergencia KL un 21 % inferior. La torre de vision se mantiene en BF16, lo que explica en parte el tamano del repositorio. Se conserva la plantilla de chat original del modelo base.

## Capacidades

- Generacion de texto estructurado a partir de imagenes, incluyendo respuestas en formato de cajas delimitadoras y puntos.
- OCR: deteccion y transcripcion de palabras y texto en imagenes.
- Grounding visual: localizacion de objetos y regiones mediante coordenadas.
- Conversion image-to-text conversacional con plantilla de chat compatible con MLX-VLM.
- Inferencia en hardware Apple Silicon mediante la libreria MLX.
- No implementa mascaras de segmentacion ni alpha matting; el decodificador de pixeles separado de Tencent no esta incluido.
- Soporte de tool calling, agentes, modo thinking, audio o vision adicional: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede extraer texto de imagenes y devolverlo en formato estructurado, adecuado para pipelines de archivo y busqueda sobre documentos historicos.
- Anotacion automatica de datasets de vision: genera cajas delimitadoras y puntos sobre imagenes para preetiquetar corpus de entrenamiento antes de la revision humana.
- Accesibilidad: descripcion de contenido visual y lectura de texto en pantallas o fotografias para aplicaciones de asistencia en dispositivos Apple.
- Verificacion de inventario o stock: deteccion y conteo de objetos en fotografias (la model card menciona el conteo correcto de 16 piezas de ajedrez) para aplicaciones de control de existencias.
- Procesamiento local en Mac: al ocupar 3,31 GB y ejecutarse con MLX, permite prototipos de percepcion visual en portatiles Apple sin GPU dedicada ni conexion a la nube.
- Extraccion de campos en formularios y recibos: combinacion de OCR y salida estructurada para alimentar sistemas de contabilidad o gestion documental.
- Busqueda visual en catalogos: localizacion de elementos concretos dentro de imagenes de producto mediante grounding por coordenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas internas de la cuantizacion:

| Metrica | LayerFit 4-bit | Cuantizacion uniforme 4-bit |
|---|---|---|
| Acuerdo en siguiente token | 89,2 % | 87,0 % |
| Divergencia KL | 21 % menor | referencia |

Ademas, se indica que el modelo conto correctamente las 16 piezas de ajedrez y rechazo ambos objetivos ausentes en el conjunto de imagenes reales, pero omitio un ampersand en una prueba de OCR.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: aproximadamente 3,3 GB de pesos mas overhead de inferencia; en Apple Silicon se comparte con la memoria del sistema.
- Hardware objetivo: equipos Apple Silicon (series M1, M2, M3, M4) mediante MLX; no esta pensado para CUDA.
- Cabe en GPU consumer Apple con al menos 8 GB de memoria unificada; se recomienda 16 GB o mas para contexto y lotes mayores.
- Despliegue: `mlx_vlm.generate` de la libreria MLX-VLM; no se mencionan soportes para vLLM, llama.cpp, Ollama o TGI en esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| WeVisOne-VL-4B-LayerFit-MLX-4bit | 4,83 B | no disponible | Apache 2.0 | MLX 4-bit (Apple Silicon) |
| tencent/WeVisOne-VL-4B (base) | 4,83 B | no disponible | Apache 2.0 | safetensors BF16 |
| Cuantizacion uniforme 4-bit del mismo base | 4,83 B | no disponible | Apache 2.0 | MLX 4-bit |

No se dispone de datos de rendimiento comparativo frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No implementa mascaras de segmentacion ni alpha matting; el decodificador de pixeles de Tencent no esta incluido.
- La cuantizacion a 4 bits introduce degradacion respecto al modelo BF16; la propia model card documenta un fallo de OCR (ampersand omitido) en las pruebas realizadas.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni compatibilidad con CUDA.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 se acompania de atribuciones adicionales de Tencent y terceros en el fichero LICENSE; conviene revisarlo antes de uso comercial.
- El repositorio tiene muy pocas descargas (29) y cero likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeVisOne-VL-4B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-4B
- Revision concreta del modelo base referenciada: https://huggingface.co/tencent/WeVisOne-VL-4B/tree/6b44a45873b4bbc7dca383922504430dc60eca23
- Libreria MLX-VLM: no disponible en la informacion proporcionada (se menciona el comando `mlx_vlm.generate`)
