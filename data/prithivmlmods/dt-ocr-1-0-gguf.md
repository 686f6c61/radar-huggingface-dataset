# prithivMLmods/DT-OCR-1.0-GGUF

## Resumen
DT-OCR-1.0-GGUF es la conversion a formato GGUF del modelo DT-OCR-1.0, desarrollado por Ant Digital Technologies (inclusionAI) y cuantizado por prithivMLmods. Se trata de un modelo vision-lenguaje ligero de 0,8B parametros en BF16, afinado a partir de Qwen3.5, especializado en reconocimiento de texto impreso, transcripcion de formulas LaTeX y analisis de tablas complejas convertidas a marcado OTSL (convertible a HTML).

El modelo resuelve el problema del parseo de documentos estructurados con un coste computacional muy bajo: procesa imagenes recortadas de texto, tablas o formulas directamente mediante `transformers` o `vLLM`, y se integra con PP-DocLayoutV4 en el CLI, SDK de Python y API HTTP del proyecto `ant-research/DT-OCR` para parsear PDF e imagenes completas a Markdown y JSON estructurado con coordenadas de bloque y orden de lectura.

Es relevante porque consigue 97,83 de puntuacion global en OmniDocBench v1.6 y 94,07 en Real5-OmniDocBench con un modelo de menos de mil millones de parametros, a 4,09 paginas por segundo en una A800 (160 de concurrencia) o 6,77 paginas/s con PaddleX HPS, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en Qwen3.5; 24 capas de lenguaje y 12 capas de vision |
| Parametros totales | 0,8B (segun la model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q4_K_XL |
| Idiomas soportados | Ingles y chino (bilingue, segun descripcion del modelo base); la metadata de la ficha indica unicamente `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo derivado); el modelo base en `transformers` |

## Arquitectura y entrenamiento
DT-OCR-1.0 es un modelo vision-lenguaje compacto de 0,8B parametros en BF16, con 24 capas de lenguaje y 12 capas de vision, afinado a partir de Qwen3.5. Procesa imagenes recortadas de texto, tablas o formulas y genera texto, LaTeX o marcado OTSL. Se ejecuta con `transformers==5.9.0` (con `enable_thinking=False`) o con `vLLM==0.17.0`, y en el ecosistema completo se combina con PP-DocLayoutV4 para el analisis de paginas completas.

Los archivos GGUF han sido generados con calibracion imatrix (matriz de importancia), lo que explica la disponibilidad de cuantizaciones IQ2, IQ3 e IQ4 ademas de las K-quants estandar. No se ha detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO. Tampoco se especifica la longitud de contexto. La model card original menciona "etiquetas think" mediante el parametro `enable_thinking`, que se recomienda desactivar para la inferencia de OCR.

## Capacidades
- Reconocimiento de texto impreso en imagenes recortadas (ingles y chino).
- Transcripcion de formulas matematicas a LaTeX.
- Reconocimiento y parseo de tablas complejas a marcado OTSL, convertible a HTML.
- Procesamiento de imagenes de tipo `text`, `table` o `formula` directamente.
- Integracion con PP-DocLayoutV4 para parseo de paginas completas a Markdown y JSON estructurado.
- Salida con coordenadas de bloque y orden de lectura en el pipeline completo.
- Soporte de inferencia conversacional (`conversational`) y compatible con endpoints.
- Ejecucion via `transformers`, `vLLM`, `llama.cpp` (`llama-cli`), `llama-cpp` y text-generation-inference.

## Casos de uso
- Digitalizacion de facturas y documentos financieros: el modelo extrae tablas y texto de imagenes recortadas y las convierte a OTSL/HTML y JSON, aprovechando sus 97,11 de TEDS en tablas.
- Procesamiento de articulos cientificos: transcripcion de formulas a LaTeX con 98,90 de CDM en OmniDocBench, integrable en pipelines de extraccion de conocimiento.
- Pipeline de escaneo masivo en servidor: con 4,09 paginas/s en A800 y hasta 6,77 paginas/s con PaddleX HPS, es adecuado para lotes documentales de gran volumen.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3 e IQ4 (entre 405 MB y 521 MB) permiten ejecutar OCR en equipos de consumo o perimetrales.
- Extraccion de tablas de informes tecnicos: uso del marcado OTSL y su conversion a HTML para su posterior carga en bases de datos o hojas de calculo.
- Asistencia a la accesibilidad documental: parseo de PDF e imagenes a Markdown con orden de lectura y coordenadas para generar versiones accesibles.
- Automatizacion de formularios y recibos en apps moviles o de escritorio mediante `llama.cpp` con pesos cuantizados de bajo peso.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| OmniDocBench v1.6 (1.651 paginas) | Overall | 97,83 |
| OmniDocBench v1.6 | Text Edit | 0,0251 |
| OmniDocBench v1.6 | Formula CDM | 98,90 |
| OmniDocBench v1.6 | Table TEDS | 97,11 |
| OmniDocBench v1.6 | Table TEDS-S | 98,75 |
| Real5-OmniDocBench | Overall | 94,07 |
| Real5-OmniDocBench | Text | 96,18 |
| Real5-OmniDocBench | Formula CDM | 91,20 |
| Real5-OmniDocBench | Table TEDS | 94,81 |
| Real5-OmniDocBench | Table TEDS-S | 97,14 |
| Media de los dos benchmarks | Overall | 95,95 |
| Rendimiento | Paginas/s en A800 (concurrencia 160) | 4,09 |
| Rendimiento | Paginas/s con PaddleX HPS | 6,77 (media 95,94) |

No se han publicado en la informacion disponible resultados comparativos con modelos similares en estos benchmarks.

## Requisitos de hardware
- VRAM estimada: alrededor de 1,5-2 GB para BF16/F16 (archivos de 1,52 GB) y entre ~364 MB y ~629 MB para las distintas cuantizaciones, mas la memoria necesaria para procesar la imagen y el contexto.
- GPU recomendadas: A800 (rendimiento medido de 4,09 paginas/s con concurrencia 160); cualquier GPU con al menos ~2 GB de VRAM para BF16 o inferior para cuantizaciones.
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas de VRAM, e incluso en equipos con RAM modesta usando IQ2/IQ3.
- Opciones de despliegue: `transformers==5.9.0` (con `enable_thinking=False`), `vLLM==0.17.0`, `llama.cpp` (`llama-cli`), text-generation-inference, endpoints compatibles.
- Latencia y throughput: 4,09 paginas/s en A800 con concurrencia 160; 6,77 paginas/s con PaddleX HPS. No se dispone de datos para GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DT-OCR-1.0 (base) | 0,8B | no disponible | 97,83 OmniDocBench v1.6 / 94,07 Real5 | Apache 2.0 | Hugging Face (`inclusionAI/DT-OCR-1.0`) |
| DT-OCR-1.0-GGUF | 0,8B | no disponible | no disponible para las cuantizaciones GGUF | Apache 2.0 | Hugging Face (`prithivMLmods/DT-OCR-1.0-GGUF`) |
| Alternativas de OCR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de OCR o vision-lenguaje de la misma categoria.

## Limitaciones y advertencias
- Orientado principalmente a ingles y chino; el rendimiento en espanol u otros idiomas no esta documentado y la metadata de la ficha declara solo `en`.
- Las cuantizaciones IQ2 e IQ3 introducen perdida de calidad notable segun la propia descripcion de los archivos, y las IQ2 no son recomendables para produccion.
- Riesgo de confusion o alucinacion en documentos con baja calidad de escaneo, tablas muy complejas o formulas manuscritas; aunque no se han cuantificado tasas de error en la informacion disponible.
- La ficha GGUF no proporciona benchmarks de las cuantizaciones; los numeros publicados corresponden al modelo base BF16.
- Longitud de contexto desconocida; para documentos largos es necesario el pipeline con recortes o PP-DocLayoutV4.
- Requiere desactivar `enable_thinking` (`enable_thinking=False`) para uso directo de OCR; las etiquetas think pueden degradar la salida si se activan.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo derivado mantiene las obligaciones de atribucion.
- La version GGUF no es oficial del autor del modelo base: es una conversion de terceros (`prithivMLmods`) y la calidad de la cuantizacion debe validarse en el caso de uso concreto.
- Requiere versiones especificas de dependencias (`transformers==5.9.0`, `vLLM==0.17.0`) para el modelo base; la version GGUF puede ejecutarse con `llama.cpp`, aunque el soporte completo de vision-lenguaje puede no ser equivalente.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/prithivMLmods/DT-OCR-1.0-GGUF
- Modelo base: https://huggingface.co/inclusionAI/DT-OCR-1.0
- Repositorio del proyecto (CLI, SDK, API): https://github.com/ant-research/DT-OCR
- Archivos GGUF (ejemplo BF16): https://huggingface.co/prithivMLmods/DT-OCR-1.0-GGUF/blob/main/DT-OCR-1.0.BF16.gguf
- Archivo GGUF Q4_K_M: https://huggingface.co/prithivMLmods/DT-OCR-1.0-GGUF/blob/main/DT-OCR-1.0.Q4_K_M.gguf
