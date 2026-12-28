# ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4

## Resumen

Volta-8X-AmPLIfy es una cuantización mixta de precisión del modelo DeepSeek-V4.1-Flash-1214, desarrollada por Nick Mermiges (PLI Labs / ProprietaryLegal) para ejecutar el modelo completo en ocho tarjetas Tesla V100-SXM2 de 32 GB. El modelo base es un transformer MoE (mixture of experts) de DeepSeek: sus 15.360 expertos enrutados se distribuyen en dos formatos distintos, unos conservan los valores originales en MXFP4 de DeepSeek y otros están cuantizados en EXL3 a 2,4 bits por peso de media.

La relevancia reside en que hace viable un modelo de este tamaño (211,4 GB de pesos en el repositorio, más tablas de consulta Engram de 110,6 GB en disco) en hardware Volta (SM70), que no tiene soporte nativo de MXFP4 y que normalmente queda excluido de los pipelines de cuantización modernos. El autor manifiesta que el modelo elige el mismo siguiente token que el modelo completo en el 95,2 % de las posiciones sobre seis tipos de texto público (el modelo completo coincide consigo mismo en el 98,5 %).

Es un checkpoint especializado y no general: solo carga con el motor propio del autor y requiere una configuración exacta de dos etapas de pipeline y cuatro tarjetas por etapa (PP2xTP4). Es modelo solo de texto: el torre de visión no está incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados y tablas de consulta Engram |
| Parametros totales | No disponible (el repo pesa 211,4 GB; los expertos enrutados en MXFP4 originales ocuparían 279 GiB) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 524.288 tokens (chats de hasta 524.288 tokens, cuatro simultáneos) |
| Tipos de cuantizacion | Mixta: MXFP4 original (4,25 bits/peso) en 7.449 expertos + EXL3 a 2,4 bits/peso de media en 7.911 expertos |
| Idiomas soportados | Anglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) y binario Engram (GGUF etiquetado) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Ejecución | Motor propio del autor sobre 8x V100-SXM2 32 GB, Ubuntu 24.04, NVLink x4 x2 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek-V4.1-Flash-1214. La cuantización divide sus 15.360 expertos enrutados en dos grupos: 7.449 conservan los valores originales MXFP4 (4,25 bits por peso) y se descargan desde el repositorio de doce tarjetas del autor; los 7.911 restantes se cuantizaron en EXL3 a 2,4 bits/peso de media, de los cuales 7.204 son codificaciones propias del autor hechas con exllamav3 1.7.4 sobre los valores originales y 707 provienen del paquete EXL3 de Avifenesh.

La codificación EXL3 se generó ejecutando el modelo sobre 213 documentos públicos (mayoritariamente legales, como sentencias judiciales) y recogiendo por capa 419.019 filas de entradas a los expertos. El modelo consume además tablas de consulta Engram de 110,6 GB que se leen desde una unidad NVMe rápida durante la inferencia, de modo que el almacenamiento debe mantener suficiente ancho de banda.

## Capacidades

- Generación de texto en inglés: prosa, razonamiento, código y texto legal, con decodificación greedy.
- Razonamiento de múltiples pasos (etiquetas think según los tags del repositorio).
- Contexto largo: hasta 524.288 tokens por chat, con cuatro chats concurrentes.
- Decodificación especulativa (tag `speculative-decoding`).
- Solo texto: la torre de visión no está incluida.
- Sin soporte documentado de tool calling ni función de agente en la model card.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Atención legal de contexto largo: el modelo puede procesar expedientes completos de hasta 524.288 tokens (sentencias, contratos, escritos) en una sola ventana sin trocear, adecuado para el dominio legal en el que se calibraron los expertos.
- Revisión de contratos y extracción de cláusulas: la cuantización se codificó sobre 213 documentos legales públicos, lo que mantiene la fidelidad en ese dominio.
- Análisis de código con contexto amplio: con hasta 524.288 tokens y 245 tokens/s en chats de 128.000, puede revisar repositorios completos dentro de una sola conversación.
- Asistente de I+D con desplegado local: reducción de coste frente a modelos en la nube al ejecutarse sobre hardware Volta antiguo ya amortizado.
- Procesado por lotes de cuatro conversaciones simultáneas: 340 tokens/s agregados permiten servir cuatro flujos paralelos en un solo nodo.
- Investigación de cuantizaciones de precisión mixta: como referencia para estudiar la degradación de modelos MoE al mezclar MXFP4 y EXL3 a 2,4 bits.
- Generación didáctica de larga duración: el primer token en 0,33 s para un seguimiento de 900 tokens en un chat de 128.000, útil en sesiones largas con poca latencia percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de rendimiento físico publicados por el autor, medidos por HTTP sobre 8x V100-SXM2 el 26 de diciembre de 2026, son:

| Metrica | Valor |
|---|---|
| Escritura (1 chat tras 1.024 tokens) | 239 tokens/s |
| Escritura en chat de 128.000 tokens | 245 tokens/s |
| Lectura de prompt nuevo de 128.000 tokens | 11,2 s (11.457 tokens/s) |
| Primer token de un seguimiento de 900 tokens en chat de 128.000 | 0,33 s |
| Primer token de un seguimiento de 4.200 tokens en chat de 128.000 | 0,73 s |
| Cuatro chats de 128.000 a la vez | 340 tokens/s agregados |
| Concordancia con el modelo completo (siguiente token) | 95,2 % (autoconcordancia del completo: 98,5 %) |

## Requisitos de hardware

- VRAM estimada: ocho Tesla V100-SXM2 de 32 GB (256 GB totales), más 110,6 GB de tablas Engram en NVMe rápido. No cabe en menos de ocho tarjetas.
- GPU recomendadas: exclusivamente V100-SXM2 32 GB en configuración de dos placas NVLink de cuatro tarjetas cada una (PP2xTP4).
- GPU de consumo: no es compatible con ninguna consumer GPU; el checkpoint está troceado para dos etapas de pipeline de cuatro tarjetas y no carga en ExLlamaV3, Transformers, llama.cpp, Ollama, LM Studio ni vLLM estándar.
- Despliegue: motor propio incluido en el repositorio de GitHub del autor, instalado con `scripts/install.sh` sobre Ubuntu 24.04. Los scripts descargan además 140 GB de expertos MXFP4 originales del repositorio de doce tarjetas.
- Latencia y throughput: los valores de la tabla anterior (239-245 tokens/s en escritura, 11,2 s para 128.000 tokens de lectura, 0,33-0,73 s al primer token en seguimiento).
- Consumo: 230 W en las primeras cuatro tarjetas y 185 W en las otras cuatro, sin límite de reloj de núcleo, reloj de memoria a 1.053 MHz.

## Comparativa con modelos similares

| Modelo | Formato/cuantizacion | Tarjetas que requiere | Contexto | Licencia | Disponible en |
|---|---|---|---|---|---|
| Volta-8X-AmPLIfy (este) | MXFP4 + EXL3 mixta | 8x V100-SXM2 | 524.288 | MIT | Este repositorio + repo de 12 tarjetas |
| DeepSeek-V4.1-Flash-1214 (original) | MXFP4 | No especificado | No disponible | No disponible | Hugging Face (deepseek-ai) |
| Avifenesh EXL3 2,8 bpw | EXL3 uniforme a 2,8 bits | No disponible | No disponible | No disponible | Hugging Face (Avifenesh) |
| Volta-12X build (NVFP4) | MXFP4/NVFP4 | 12x V100-SXM2 (PP3xTP4) | No disponible | No disponible | Hugging Face (ProprietaryLegal) |

## Limitaciones y advertencias

- No es un checkpoint general: el layout de pesos es específico del motor del autor y no funciona con ExLlamaV3, llama.cpp, Ollama, LM Studio ni vLLM estándar.
- Solo texto: la torre de visión no está incluida; tareas de imagen no son soportadas.
- Solo inglés: la model card declara `language: en`; el soporte multilingüe no está documentado.
- Riesgo de alucinación: la cuantización EXL3 a 2,4 bits/peso degrada la fidelidad y el modelo pierde un 4,8 % de coincidencias de siguiente token respecto al modelo completo (95,2 % frente al 98,5 % de autoconcordancia). En tareas sensibles (legal, médico) es necesario validación humana.
- Sesgos: derivados del modelo base y de los 213 documentos legales de calibración; la model card no detalla mitigaciones.
- Licencia MIT: permite uso comercial sin restricción, pero la licencia del modelo base y de los expertos descargados (Pod the repo de 12 tarjetas) debe verificarse independientemente.
- Dependencia de almacenamiento: las tablas Engram (110,6 GB) se leen desde NVMe durante la propia inferencia; un disco lento degrada el rendimiento.
- Requiere una configuración de hardware concreta: ocho V100-SXM2 de 32 GB, dos placas NVLink, Ubuntu 24.04; no hay variantes para otras arquitecturas.
- La model card no detalla límites de seguridad, filtros ni evaluación de riesgos; no adecuado para despliegue en producción sin revisión propia.

## Enlaces

- [Hugging Face: Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4](https://huggingface.co/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4)
- [Repositorio GitHub (motor, kernels y scripts)](https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4)
- [Web del autor: PLI Labs](https://proprietarylegal.ai/labs.html)
- [Web del autor: proprietarylegal.ai](https://proprietarylegal.ai)
- [Modelo base: DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Paquete EXL3 de Avifenesh](https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw)
- [Repositorio de doce tarjetas (expertos MXFP4 originales)](https://huggingface.co/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4)
- [exllamav3 (herramienta de cuantizacion)](https://github.com/turboderp-org/exllamav3)
