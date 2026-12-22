# sam-llm-dev/Llama-3.2-1B-SAM-GGUF

## Resumen

Llama-3.2-1B-SAM (Small Assistant Model) es un ajuste fino completo (FFT) de `meta-llama/Llama-3.2-1B-Instruct` desarrollado por el usuario sam-llm-dev. El objetivo declarado es ofrecer explicaciones educativas densas en hechos, rapidas y con un consumo de VRAM muy reducido, de modo que pueda ejecutarse en hardware de consumo modesto, dispositivos de borde y entornos móviles. Se distribuye en formato GGUF, lo que facilita su despliegue con llama.cpp y derivados.

El modelo parte de la arquitectura Llama 3.2 de 1B parametros de Meta, con una ventana de contexto de 128.000 tokens segun la especificacion del modelo base, y ha sido entrenado sobre el dataset propio `sam-llm-dev/SAM-Family-Dataset`. La model card documenta varias iteraciones (v1.1 con dataset deduplicado, v1.2 con 4.500 lineas y v1.3 con dataset mas diverso y FFT completo).

Su relevancia actual radica en ser un ejemplo de ajuste fino educativo de bajo coste: el autor publica resultados de evaluacion propios (no estandarizados) y reconoce explicitamente que el modelo no debe usarse para matematicas. La ficha se basa unicamente en la informacion disponible en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.2 1B Instruct) |
| Parametros totales | 1B (modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens segun especificacion del modelo base (no confirmado en la model card del ajuste) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | GGUF (tambien compatible con transformers segun tags) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B Instruct, con atencion por grupos (GQA) y RoPE, tal como corresponde a la familia Llama 3.2. No se introducen modificaciones arquitectonicas propias; el trabajo del autor consiste en un ajuste fino supervisado completo (FFT, Full Fine Tuning) sobre el modelo instruct base.

El entrenamiento se realizo sobre el dataset `sam-llm-dev/SAM-Family-Dataset`, con un historial de versiones documentado: la v1.1 empleo un conjunto deduplicado para aumentar la variedad; la v1.2 amplio el dataset a 4.500 lineas; y la v1.3 utilizo un dataset mas diverso junto con FFT completo. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El autor menciona en la hoja de ruta (v2.0) el desarrollo de un pipeline RAG combinado con una herramienta de calculo/ejecucion de codigo en Python para verificar hechos.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a explicaciones educativas concisas y densas en hechos.
- Razonamiento basico y descomposicion de conceptos para estudiantes y docentes.
- Capacidad matematica limitada: el propio autor advierte que el modelo no debe usarse para matematicas.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card (heredado potencialmente del modelo instruct base, no confirmado).
- Soporte de agentes y razonamiento multi-paso: no documentado; la hoja de ruta v2.0 contempla integracion con RAG y ejecucion de codigo.
- Capacidades multilingues: solo ingles declarado.
- Modo de pensamiento (thinking): no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Tutoria educativa en dispositivos de bajo consumo: el modelo puede ejecutarse en portatiles modestos o dispositivos de borde con cuantizacion Q4_K_M (~1,0-1,3 GB de VRAM/RAM) para ofrecer explicaciones breves de conceptos a estudiantes, aprovechando su ajuste especifico hacia contenido educativo.
- Asistente de apoyo en el aula o en plataformas de e-learning: integrado como backend conversacional en aplicaciones web o moviles que requieran respuestas rapidas en ingles sobre temas curriculares, con la ventaja de un footprint minimo.
- Prototipado rapido de chatbots conversacionales: gracias a su tamano de 1B y su disponibilidad en GGUF, sirve para validar flujos conversacionales en entornos de desarrollo antes de escalar a modelos mayores.
- Generacion de resumenes y explicaciones de conceptos tecnicos: el ajuste hacia explicaciones densas en hechos lo hace adecuado para producir resumenes concisos de material didactico en ingles.
- Despliegue en entornos con restricciones de memoria: en escenarios de inferencia local con llama.cpp u Ollama, el modelo cabe en GPUs de consumo (por ejemplo, GTX 1650, RTX 3050) o incluso en CPU con RAM limitada.
- Base para experimentos de ajuste fino educativo: al ser un derivado abierto bajo licencia Llama 3.2, investigadores y desarrolladores pueden usarlo como punto de partida para sus propios ajustes en el dominio educativo.
- Evaluacion comparativa de cuantizaciones: el autor publica resultados por cuantizacion (FP16, Q8_0, Q4_K_M), lo que permite estudiar el impacto de la cuantizacion en tareas de razonamiento en modelos de 1B.

## Benchmarks y rendimiento

La model card incluye una evaluacion propia sobre 20 preguntas (sin especificar el conjunto exacto ni la metrica detallada), comparando variantes de cuantizacion con y sin interprete de codigo Python:

| Variante | Sin Python (estandar) | Con Python (interprete de codigo) |
|---|---|---|
| Llama-3.2-1B-SAM-v1.0-F16.gguf | 35,0 % (7/20) | 40,0 % (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q8_0.gguf | 25,0 % (5/20) | 40,0 % (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q4_K_M.gguf | 20,0 % (4/20) | 20,0 % (4/20) |

El autor reconoce que estos resultados no son optimos y advierte que el modelo no debe usarse para matematicas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun la model card):
  - FP16: ~2,5-3,0 GB.
  - Q8_0: ~1,5-2,0 GB.
  - Q4_K_M: ~1,0-1,3 GB.
- GPU recomendadas: no se especifican modelos concretos; por el tamano, cualquier GPU de consumo con al menos 2-3 GB de VRAM puede ejecutar las cuantizaciones mas ligeras.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 3060 o superiores, y tambien en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; tambien transformers segun los tags del repositorio. No se documenta soporte explicito de vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-SAM (este modelo) | 1B | 128.000 (segun base) | Evaluacion propia: 20-40 % en 20 preguntas | Llama 3.2 Community License | GGUF en Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128.000 | Benchmarks oficiales de Meta (no incluidos aqui) | Llama 3.2 Community License | Pesos originales en Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 | Benchmarks oficiales de Meta (no incluidos aqui) | Llama 3.2 Community License | Pesos originales en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Benchmarks publicados por Alibaba (no incluidos aqui) | Apache 2.0 | Pesos en Hugging Face |

La comparativa se limita a modelos de la misma categoria (1B-3B, orientados a instrucciones). No se dispone de datos de benchmarks estandar del modelo SAM que permitan una comparacion numerica directa con las alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de 1B ajustado con un dataset pequeno (4.500 lineas en v1.2), la probabilidad de generar informacion incorrecta es alta, especialmente en matematicas y datos factuales.
- Capacidad matematica muy limitada: el autor advierte explicitamente que no debe usarse para matematicas; los resultados propios (20-40 %) son bajos.
- Sesgos conocidos: no documentados en la model card; al heredar del modelo base Llama 3.2, es previsible que comparta sus sesgos, pero no se detallan.
- Limitaciones de idioma: solo ingles declarado; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Limitaciones de contexto: aunque el modelo base soporta 128.000 tokens, no se ha verificado que el ajuste fino preserve ese rendimiento en contextos largos.
- Restricciones de licencia: Llama 3.2 Community License Agreement y politica de uso aceptable de Meta; es necesario revisar las condiciones para uso comercial y las obligaciones de atribucion.
- Caveats para produccion: el modelo es experimental y educativo; el autor lo desaconseja para tareas criticas o de precision. La evaluacion publicada es propia y no estandarizada, con solo 20 preguntas.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Contacto del autor: samllmdev@gmail.com
