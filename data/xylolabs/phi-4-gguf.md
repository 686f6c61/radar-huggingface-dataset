# Xylolabs/phi-4-GGUF

## Resumen

phi-4-GGUF es la versión cuantizada en formato GGUF del modelo phi-4 de Microsoft, publicada por Xylolabs. Se trata de una conversión de los pesos originales de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) a cuantizaciones de 4 y 5 bits optimizadas para inferencia con llama.cpp sobre CUDA, Metal o CPU. El objetivo es hacer viable el despliegue local de phi-4 en hardware de consumo y estaciones de trabajo sin GPU de datacenter.

El modelo base phi-4 es un transformer decoder-only denso orientado a razonamiento, matemáticas y generación de texto, con un contexto nativo amplio que la model card de esta conversión limita a 16K tokens en las configuraciones recomendadas. La aportación de Xylolabs no es arquitectónica sino de empaquetado: ofrece cuatro niveles de cuantización (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS-imat) con métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, además de una importance matrix propia.

Es relevante ahora porque permite ejecutar un modelo de casi 15B parámetros con calidad cercana a la referencia en GPU de 24 GB (RTX 4090/3090) o incluso en equipos con memoria unificada, manteniendo licencia MIT tanto en el original como en la conversión. La ficha se centra en lo que documenta la model card; los datos de entrenamiento y benchmarks del modelo base no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de microsoft/phi-4) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16K tokens en las configuraciones recomendadas por el autor |
| Tipos de cuantizacion | Q5_K_M (10.500 GB), Q4_K_M (9.059 GB), IQ4_XS (8.253 GB), IQ4_XS-imat (8.187 GB); incluye fichero imatrix (10,70 MB) |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a microsoft/phi-4: un transformer decoder-only denso de unos 14,7 mil millones de parámetros. Esta publicación no entrena ni modifica el modelo, solo convierte los pesos a GGUF y los cuantiza. Por tanto, la composición del dataset, el número de tokens de entrenamiento y las fases de alineación (RLHF/DPO) del original no se detallan en la información disponible de esta ficha.

La innovación técnica de esta conversión reside en el proceso de cuantización y su evaluación. El autor publica una importance matrix (`phi-4.imatrix`) empleada para calibrar los niveles cuantizados y reporta métricas de fidelidad frente a BF16: divergencia KL sobre WikiText-2 y sobre un conjunto held-out, junto con el acuerdo top-1 de las predicciones. En la actualización del 7 de diciembre de 2026 se rehízo IQ4_XS y Q4_K_M con calibración imatrix y mejoras en las proyecciones para garantizar monotonicidad estricta entre tamaño y precisión. La ejecución requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con soporte de plantillas Jinja (`--jinja`).

## Capacidades

- Generación de texto conversacional y de un solo turno, orientada a razonamiento y matemáticas por el modelo base phi-4.
- Razonamiento multi-paso y resolución de problemas, capacidad heredada del phi-4 original.
- Generación y comprensión de código, según las capacidades del modelo base (no verificadas en esta conversión).
- Soporte multilingüe limitado: la model card declara inglés (en) y coreano (ko).
- Inferencia local en CPU, CUDA y Metal mediante llama.cpp (`llama-cli` y `llama-server`).
- Compatibilidad con `llama-server`, lo que permite exponer una API compatible con endpoints HTTP.
- No se documentan en la información disponible capacidades de visión, audio, tool calling nativo ni modo de razonamiento explícito con etiquetas think para esta conversión.

## Casos de uso

- Asistente local de razonamiento y matemáticas: desplegar el fichero Q5_K_M en una RTX 4090 (24 GB) con 16K de contexto permite resolver problemas paso a paso sin enviar datos a la nube, aprovechando las capacidades del phi-4 original.
- Generación de código en estaciones de trabajo: con Q4_K_M (9,06 GB) cabe en GPU de 24 GB y deja margen para el contexto; útil para autocompletado y explicación de fragmentos en entornos con requisitos de privacidad.
- Chatbot de atención al cliente autoalojado: `llama-server` expone el modelo como servicio HTTP compatible con endpoints, y el contexto de 16K admite conversaciones multi-turno de longitud moderada.
- Procesamiento por lotes en CPU: el fichero IQ4_XS (8,25 GB) puede ejecutarse en servidores sin GPU para tareas de resumen, clasificación o extracción sobre textos en inglés.
- Prototipado e investigación: la licencia MIT y la disponibilidad de cuatro niveles de cuantización permiten comparar el impacto de la precisión en la calidad de salida usando las métricas KL y top-1 publicadas.
- Despliegue en hardware Apple Silicon: la model card contempla Mac Studio con memoria unificada de 128 a 512 GB, lo que permite servir el modelo con Metal y contexto de 16K sin GPU dedicada.
- Entornos educativos y demos offline: el tamaño reducido de IQ4_XS-imat (8,19 GB) facilita distribuir el modelo en portátiles con GPU de gama alta para talleres y pruebas sin conexión.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de la cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q5_K_M | 10.500 GB | 0.005030 | 96.270% | 0.003265 | 97.118% |
| Q4_K_M | 9.059 GB | 0.015454 | 94.230% | 0.010314 | 95.324% |
| IQ4_XS | 8.253 GB | 0.017707 | 93.613% | 0.012055 | 94.549% |
| IQ4_XS-imat | 8.187 GB | 0.017889 | 93.598% | 0.012414 | 94.471% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q5_K_M requiere unos 10,5 GB solo para pesos; Q4_K_M unos 9,1 GB; IQ4_XS unos 8,3 GB; IQ4_XS-imat unos 8,2 GB. Hay que sumar la memoria de la caché KV para el contexto elegido.
- GPU recomendadas por el autor: RTX 4090 y RTX 3090 (24 GB) con Q5_K_M y 16K de contexto; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con 24 GB usando Q5_K_M o Q4_K_M; también en equipos con memoria unificada como Mac Studio (128-512 GB) y DGX Spark (128 GB).
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con `-ngl 99` para descargar todas las capas en GPU. No se documentan otras herramientas (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| phi-4-GGUF (Xylolabs) | 14,66B | 16K recomendado | GGUF, MIT | Hugging Face, 6.929 descargas |
| microsoft/phi-4 (original) | 14,66B | no disponible en esta ficha | safetensors, MIT | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF de phi-4 | 14,66B | depende del empaquetado | GGUF, MIT | no disponible en la información |

El autor menciona "rivals" en su BENCHMARKS.md, pero no se detallan en la información proporcionada. Para alternativas de otros tamaños o familias no hay datos disponibles.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: incluso Q5_K_M baja al 96,27% de acuerdo top-1 en WikiText-2 frente a BF16, y Q4_K_M al 94,23%. Para tareas sensibles a la fidelidad conviene usar Q5_K_M o el modelo original.
- Idiomas declarados solo inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta conversión.
- Sesgos: no se detallan en la información disponible; deben evaluarse sobre el modelo original de Microsoft.
- Contexto limitado a 16K en las configuraciones recomendadas, inferior al de otros modelos actuales.
- La licencia MIT permite uso comercial, pero debe conservarse el aviso de copyright y citarse el release original de Microsoft.
- Dependencia de una versión concreta de llama.cpp; versiones anteriores pueden no cargar los ficheros correctamente.
- No se documentan capacidades de tool calling, visión ni modo de razonamiento explícito, por lo que no deben asumirse en producción sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/phi-4-GGUF/blob/main/BENCHMARKS.md
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
