# Tiendat88/Qwen3-ASR-Enhanced-0.6B-mlx-6bit

## Resumen

Qwen3-ASR-Enhanced-0.6B-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo de reconocimiento automatico del habla (ASR) hynt/Qwen3-ASR-Enhanced-0.6B, derivado de la familia Qwen3-ASR. La conversion la ha realizado el usuario de la comunidad Tiendat88 y no esta afiliada al autor original del modelo base. Su proposito es ejecutar transcripcion de voz en Mac con chips de Apple silicon mediante la libreria mlx-audio, reduciendo el peso en disco a 857 MB.

El modelo esta orientado principalmente al vietnamita, aunque la model card declara soporte para 16 idiomas adicionales (entre ellos ingles, chino, japones, coreano, espanol, frances, aleman, portugues, italiano, ruso, arabe, hindi, tailandes, indonesio y turco). La cuantizacion afecta unicamente al decodificador de texto: el codificador de audio se mantiene en 16 bits, una decision relevante porque preserva la calidad de la extraccion de caracteristicas acusticas.

Con cero descargas y cero likes en el momento de la consulta, se trata de un artefacto reciente (publicado el 31 de diciembre de 2026) destinado a desarrolladores que necesitan ASR local en hardware Apple con un presupuesto de memoria de aproximadamente 2,3 GB de pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR (codificador de audio + decodificador de texto) de la familia Qwen3-ASR, cuantizado en MLX a 6 bits |
| Parametros totales | 0.6B segun la denominacion del modelo base; recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el codificador de audio permanece en 16 bits |
| Idiomas soportados | vi, en, zh, ja, ko, th, id, hi, ar, ru, es, fr, de, pt, it, tr, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano en disco | 857 MB (repo: 0.9 GB) |
| Libreria | mlx-audio |
| Plataforma | Apple silicon (MLX) |
| Modelo base | hynt/Qwen3-ASR-Enhanced-0.6B |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento; remite a hynt/Qwen3-ASR-Enhanced-0.6B para esos detalles. Lo que si se documenta es la estrategia de cuantizacion: se comprime el decodificador de texto a 6 bits con MLX mientras el codificador de audio se mantiene en 16 bits, lo que explica que el tamano final (857 MB) sea mayor que el que resultaria de cuantizar todo el modelo.

No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se mencionan innovaciones como decodificacion especulativa o atencion lineal. La conversion es comunitaria y no incluye un proceso de ajuste adicional documentado: es una cuantizacion directa del checkpoint base.

## Capacidades

- Reconocimiento automatico del habla (ASR) en vietnamita como idioma principal evaluado.
- Soporte declarado de 16 idiomas: vietnamita, ingles, chino, japones, coreano, tailandes, indonesio, hindi, arabe, ruso, espanol, frances, aleman, portugues, italiano y turco.
- Parametro de seleccion de idioma en la generacion (`language="Vietnamese"`).
- Control de repeticiones mediante `repetition_penalty` (valor recomendado 1.05).
- Ejecucion local en Apple silicon mediante mlx-audio.
- No se documentan capacidades de tool calling, agentes, vision, audio de salida ni modo de razonamiento.
- No se documentan capacidades multilingues mas alla de la lista de idiomas declarada; la evaluacion solo cubre vietnamita.

## Casos de uso

- Transcripcion de reuniones en vietnamita en un Mac: el modelo permite procesar audio localmente con un pico de memoria de 2,3 GB, sin enviar datos a servicios en la nube.
- Subtitulado de contenido en vietnamita: con 857 MB de pesos cabe en portatiles Apple silicon y permite generar subtitulos sin depender de conectividad.
- Prototipado de aplicaciones de voz en local: el ejemplo de uso de mlx-audio (`model.generate("audio.wav", language="Vietnamese")`) facilita integrar ASR en scripts de Python con pocas lineas.
- Investigacion en ASR de bajo recurso: el modelo es un punto de partida reproducible para experimentar con cuantizacion de 6 bits en decodificadores de texto.
- Evaluacion comparativa de cuantizacion: las tablas de WER de la model card (FLEURS vi, Common Voice 17 vi) sirven como referencia para estudiar el impacto de la compresion.
- Despliegue en entornos con memoria limitada: el pico de 2,3 GB frente a los 3,0 GB de la version 16-bit lo hace adecuado para equipos con 8 GB de RAM unificada.
- Transcripcion en idiomas distintos del vietnamita: aunque no evaluado, la declaracion de 16 idiomas sugiere usos exploratorios en ingles, espanol o frances, con la cautela de que no hay mediciones publicadas.

## Benchmarks y rendimiento

Resultados de WER (%) en vietnamita, 300 clips aleatorios por conjunto. Menor es mejor. Metodo: decodificacion greedy, `repetition_penalty=1.05`, `language="Vietnamese"`, minusculas, sin puntuacion, con unificacion de colocacion de tonos. Las diferencias de formato numerico cuentan como errores.

| Version | Tamano | FLEURS vi | Common Voice 17 vi | Memoria maxima |
|---|---|---|---|---|
| 16-bit (MLX sin cuantizar) | 1.56 GB | 9.42 | 10.07 | 3.0 GB |
| 8-bit | 1.01 GB | 9.49 | 9.80 | 2.4 GB |
| 6-bit (este modelo) | 857 MB | 9.42 | 9.30 | 2.3 GB |

Diferencias de WER frente a 16-bit con intervalo de confianza del 95% (bootstrap emparejado):

| Version | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8-bit | -0.15 a +0.29 | -0.68 a +0.09 |
| 6-bit | -0.40 a +0.39 | -1.53 a -0.05 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque se trata de un modelo ASR, no de un modelo de lenguaje general.

## Requisitos de hardware

- Memoria maxima en inferencia: 2,3 GB (frente a 3,0 GB de la version 16-bit y 2,4 GB de la de 8 bits), segun la medicion del autor de la conversion.
- Plataforma: exclusivamente Apple silicon (MLX); no hay soporte documentado para CUDA ni CPU x86.
- GPU recomendadas: cualquier chip Apple con al menos 8 GB de memoria unificada; no se especifican modelos concretos.
- Cabe en portatiles Mac consumer con 8 GB de RAM unificada.
- Despliegue: mlx-audio (`pip install mlx-audio`), con carga mediante `mlx_audio.stt.load`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | WER FLEURS vi | WER CV17 vi | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| Este modelo (6-bit MLX) | 0.6B | 857 MB | no disponible | 9.42 | 9.30 | Apache 2.0 | Apple silicon |
| Qwen3-ASR-Enhanced-0.6B-mlx-8bit | 0.6B | 1.01 GB | no disponible | 9.49 | 9.80 | Apache 2.0 | Apple silicon |
| Qwen3-ASR-Enhanced-0.6B 16-bit MLX | 0.6B | 1.56 GB | no disponible | 9.42 | 10.07 | Apache 2.0 | Apple silicon |
| hynt/Qwen3-ASR-Enhanced-0.6B | 0.6B | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

Las tres variantes MLX proceden de la misma conversion comunitaria y comparten metodologia de evaluacion; las diferencias de WER en Common Voice 17 vi entre 6-bit y 16-bit son estadisticamente significativas a favor de 6-bit segun el intervalo de confianza proporcionado.

## Limitaciones y advertencias

- Evaluacion limitada: solo se ha medido con vietnamita; no hay datos sobre los otros 15 idiomas declarados.
- No evaluado con audio largo, con ruido ni con idiomas distintos del vietnamita, segun la propia model card.
- Las diferencias de formato numerico (cifras frente a palabras) cuentan como errores en la evaluacion, lo que puede inflar el WER en contextos con muchos numeros.
- Riesgo de alucinacion no cuantificado; no hay analisis de inserciones o sustituciones por separado.
- Conversion comunitaria: no hay garantia de soporte, mantenimiento ni verificacion independiente de los pesos; la model card indica explicitamente que no esta afiliada al autor original.
- Dependencia de plataforma: solo MLX en Apple silicon; no sirve para servidores Linux con NVIDIA.
- No hay datos sobre sesgos, cobertura dialectal del vietnamita ni comportamiento en audio con musica o multiples hablantes.
- Licencia Apache 2.0 heredada del modelo original; uso comercial permitido sin restricciones adicionales conocidas, aunque conviene revisar la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/Qwen3-ASR-Enhanced-0.6B-mlx-6bit
- Modelo base: https://huggingface.co/hynt/Qwen3-ASR-Enhanced-0.6B
- Variante de 8 bits: https://huggingface.co/Tiendat88/Qwen3-ASR-Enhanced-0.6B-mlx-8bit
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
