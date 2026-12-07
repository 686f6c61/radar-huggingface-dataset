# smiley-labs/CodVa-1-Small-IT

## Resumen

CodVa-1-Small-IT es un modelo de lenguaje de tipo decoder-only con arquitectura propia, desarrollado por smiley-labs, un equipo de estudiantes de secundaria que disenan y entrenan sus modelos desde cero en lugar de partir de pesos preexistentes. Se trata de la variante ajustada por instrucciones (instruction-tuned) del modelo base CodVa-1-Small, especializada en generacion de codigo, razonamiento matematico y seguimiento de instrucciones generales.

El modelo emplea una arquitectura transformer decoder-only con atencion de consultas agrupadas (GQA), embeddings posicionales rotatorios (RoPE) con theta extendido de 5.000.000 y capas feed-forward con mezcla de expertos dispersa (MoE) cada dos capas, con 16 expertos enrutados y 2 compartidos. La dimension oculta es de 1536, con 28 capas y 24 cabezas de consulta frente a 6 de clave-valor. El contexto maximo es de 4096 tokens y el vocabulario de 32.000 entradas.

Su relevancia radica en ser un ejercicio de arquitectura personalizada a pequena escala orientado a codigo y matematicas, con un ajuste fino supervisado sobre un dataset curado. Es un modelo pequeno, pensado para experimentacion, despliegue ligero e investigacion sobre comportamiento de LLM a baja escala, no para produccion sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 16 expertos enrutados + 2 compartidos, top-2) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | codva-community-license (other) |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de diseno propio con normalizacion RMSNorm en todas las capas, QK Norm por cabeza sobre consultas y claves, y un sesgo estructural con 4 tipos de relacion. La atencion usa GQA con 24 cabezas de consulta y 6 de clave-valor, lo que reduce el footprint de la cache KV. Las capas feed-forward combinan SwiGLU denso con mezcla de expertos dispersa: 16 expertos enrutados mas 2 compartidos, seleccionando los 2 expertos enrutados principales por token, con dimension oculta de 1024 y aplicada cada 2 capas. La dimension oculta del modelo es 1536, con 28 capas, vocabulario de 32.000 tokens y precision BFloat16.

El preentrenamiento del modelo base se realizo desde cero sobre un corpus de codigo y texto matematico. La variante IT se obtuvo mediante ajuste fino supervisado (SFT) sobre el dataset Xa-AI/codva-it-data-v5.1, con longitud de secuencia de 4096 tokens, optimizador AdamW (8-bit donde este disponible), tasa de aprendizaje 2e-5, decaimiento coseno con warmup, weight decay de 0.01, recorte de gradiente de 1.0 y precision BFloat16. No se documentan tecnicas de RLHF o DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en ingles.
- Generacion y completado de codigo: funciones, clases, scripts y programas en varios lenguajes.
- Explicacion de codigo y depuracion: comprension de codigo existente, identificacion de errores y propuesta de correcciones.
- Razonamiento matematico paso a paso, razonamiento simbolico y calculo numerico.
- Respuestas conversacionales de tipo chat.
- Capacidad de resumir texto y responder preguntas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de codigo en desarrollo asistido: el modelo puede escribir funciones y scripts en distintos lenguajes a partir de descripciones en lenguaje natural, adecuado para prototipado rapido en entornos de desarrollo.
- Explicacion y depuracion de fragmentos de codigo: dado un bloque de codigo, el modelo puede describir su funcionamiento, senalar posibles errores y proponer correcciones, util en revisiones de codigo asistidas.
- Tutoria de matematicas y resolucion de problemas: util para descomponer problemas en pasos y explicar el razonamiento, apropiado para entornos educativos y de aprendizaje.
- Asistente conversacional ligero de proposito general: con 4096 tokens de contexto puede mantener conversaciones multi-turno acotadas para responder preguntas y resumir textos.
- Base para experimentacion e investigacion: al ser un modelo pequeno con arquitectura propia, sirve para estudiar el comportamiento de LLM a baja escala y para ajustes posteriores.
- Generacion de documentacion tecnica y comentarios de codigo: puede redactar explicaciones y comentarios a partir de fragmentos de codigo, integrable en flujos de documentacion.
- Prototipado de pipelines de generacion de codigo: util como componente de prueba en herramientas de autocompletado o generacion de tests en entornos controlados, verificando siempre las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 28 capas, dimension oculta 1536 y contexto de 4096, el modelo es de escala pequena y previsiblemente desplegable en GPU de consumo, pero no se publican cifras de parametros totales ni de VRAM.
- GPU recomendadas: no disponible. Por escala, cabe esperar viabilidad en GPU consumer (gama RTX 30/40) y en aceleradores de datacenter (A100, H100) para mayor throughput, sin datos oficiales.
- Cabe en GPU consumer: probablemente si, dada la escala reducida, aunque no se confirma con cifras.
- Opciones de despliegue: transformers con custom_code (requiere cargar codigo personalizado). Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de parametros totales que permitan una comparativa cuantitativa fiable con alternativas de la misma categoria. La comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CodVa-1-Small-IT | no disponible (MoE 16+2 expertos) | 4096 | codva-community-license | Arquitectura propia, solo ingles, ajuste SFT |
| Alternativas de escala similar | no disponible | no disponible | no disponible | Sin datos para comparar |

## Limitaciones y advertencias

- Precision factual: el modelo puede producir informacion incorrecta con seguridad; conviene verificar las salidas en usos criticos.
- Contexto limitado a 4096 tokens; el rendimiento puede degradarse cerca del limite.
- Fiabilidad matematica: pese a la optimizacion de la arquitectura para matematicas, puede cometer errores aritmeticos y de razonamiento en problemas multi-paso complejos.
- Seguridad: no ha pasado por red-teaming extensivo ni por un ajuste de seguridad; no debe desplegarse en produccion sin medidas de seguridad adicionales.
- Escala: al ser un modelo pequeno, sera superado por modelos mayores en tareas complejas; adecuado para despliegue ligero, experimentacion e investigacion.
- Idioma: soporte limitado al ingles.
- Licencia: codva-community-license de tipo "other"; para uso comercial es necesario contactar con el equipo de smiley-labs y revisar el archivo LICENSE.txt.
- Requiere cargar codigo personalizado (custom_code) en transformers, lo que implica dependencias adicionales en el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smiley-labs/CodVa-1-Small-IT
- Modelo base: https://huggingface.co/smiley-labs/CodVa-1-Small
- Dataset de ajuste: https://huggingface.co/datasets/Xa-AI/codva-it-data-v5.1
- Licencia: https://huggingface.co/smiley-labs/CodVa-1-Small-IT/blob/main/LICENSE.txt
