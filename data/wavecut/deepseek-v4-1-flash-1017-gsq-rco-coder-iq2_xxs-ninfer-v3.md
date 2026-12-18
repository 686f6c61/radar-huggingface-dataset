# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder, publicado por el usuario WaveCut. Se trata de una conversión para NInfer (en concreto para la bifurcación NInfer-all) de un build podado de DeepSeek-V4.1-Flash-1017 en el que ISTA-DASLab eliminó 192 de los 384 expertos enrutados de cada uno de los 40 bloques, seleccionados con el método RCO para preservar código, uso agéntico de herramientas, contexto largo y visión.

El modelo es un transformer MoE con seis expertos activos por token, cuantizado con precisión mixta (predominantemente IQ1_M e IQ2_XXS en los expertos enrutados, Q5_K y Q8_0 en atención y expertos compartidos, FP32 en routers y matrices de hiperconexión). Su relevancia radica en que permite ejecutar un modelo de la familia DeepSeek V4.1 en una única GPU de 24 GB (RTX 4090) manteniendo los expertos en memoria de host fijada o en streaming desde disco, con soporte de decodificación especulativa DSpark, visión y llamadas a herramientas.

El pipeline declarado es image-text-to-text, está etiquetado con licencia MIT y el repositorio ocupa 77,1 GB. No se dispone de información sobre el número de parámetros totales ni sobre los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención latente, hiperconexiones y componente Engram; poda de expertos (192 de 384 por bloque, 40 bloques) |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos activos por token (valor absoluto de parámetros activos no disponible) |
| Longitud de contexto | no disponible (se menciona soporte de contexto largo en la calibración de la poda) |
| Tipos de cuantizacion | Precisión mixta: IQ1_M (44 de 80 bancos), IQ2_XXS (25), IQ2_XS (11) en expertos enrutados; Q5_K en expertos compartidos, proyecciones de salida y token table; Q8_0 en proyecciones de consulta y down-projection latente; FP32 en routers, compresores, indexadores, matrices de hiperconexión y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (artefacto NInfer v3; requiere NInfer-all, no NInfer estándar) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 40 bloques y 384 expertos enrutados por bloque en el modelo original. Este build aplica una poda de expertos que elimina 192 de los 384 expertos por bloque (un 50 %), seleccionados mediante el método RCO con calibración orientada a código, uso agéntico de herramientas, contexto largo y visión. Se mantienen 6 expertos activos por token, igual que en la versión sin podar. Incluye atención latente con proyecciones de consulta y down-projection cuantizadas, matrices de hiperconexión, un componente Engram (tabla de proyecciones descargable por separado) y un borrador DSpark para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La cuantización conserva los bloques ggml byte a byte del GGUF original y el motor NInfer multiplica los bloques en su sitio. Los routers y matrices de hiperconexión se ensanchan de BF16/F16 a FP32 para preservar exactitud. La tabla Engram se lee desde disco (formato IQ4_NL), por lo que ocupa almacenamiento y no memoria de GPU.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento (etiquetas think) según la model card.
- Generación y comprensión de código, con énfasis en tareas de programación (build "Coder").
- Visión: procesamiento de imágenes mediante el flag `--vision` (pipeline image-text-to-text).
- Llamadas a herramientas: las llamadas DSML se devuelven como llamadas de herramienta en formato OpenAI.
- Uso agéntico y razonamiento multi-paso, preservado por la calibración RCO de la poda.
- Salida estructurada (structured output).
- Decodificación especulativa con borradores DSpark (`--spec dspark`) y drafting por búsqueda en contexto.
- Reutilización de prefijos de prompt y hasta ocho peticiones concurrentes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y revisar código en una RTX 4090 de 24 GB gracias a la cuantización mixta y al streaming de expertos, integrándose en editores o pipelines de CI/CD mediante llamadas a herramientas.
- Agentes autónomos de desarrollo: el soporte de llamadas a herramientas en formato OpenAI y el razonamiento multi-paso permiten encadenar acciones sobre repositorios, ejecutar tests y corregir errores de forma iterativa.
- Análisis de capturas y diagramas técnicos: con `--vision` puede interpretar imágenes junto a texto, por ejemplo para extraer información de diagramas de arquitectura o revisar interfaces.
- Servicio de inferencia multiusuario: hasta ocho peticiones concurrentes con reutilización de prefijos de prompt lo hacen adecuado para servir a un equipo pequeño en una única GPU.
- Generación con salida estructurada: útil para extraer datos de documentos o generar JSON validado en pipelines de datos.
- Despliegue en entornos con presupuesto de VRAM limitado: los expertos enrutados pueden residir en memoria de host fijada (61,5 GiB) o transmitirse desde disco, con hilos de CPU calculando parte de los expertos mientras la GPU copia el resto.
- Prototipado de decodificación especulativa: los borradores DSpark y el drafting por búsqueda en contexto permiten experimentar con aceleración de inferencia en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el artefacto está diseñado para ejecutarse en una única GPU de 24 GB (RTX 4090) con los expertos enrutados en memoria de host fijada (61,5 GiB) o en streaming desde el archivo GGUF de 77,1 GB.
- GPU recomendadas: RTX 4090 (24 GB) es el objetivo declarado; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 con el esquema de expertos en host o streaming.
- Opciones de despliegue: exclusivamente NInfer-all (bifurcación de iamwavecut/ninfer, rama master), disponible en GitHub releases o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo.
- Latencia y throughput: no disponibles. Se menciona que con expertos en host los hilos de CPU calculan una parte de los expertos faltantes de cada llamada de decodificación mientras la GPU copia el resto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3 | no disponible (MoE podado, 6 expertos activos/token) | no disponible | no disponible | MIT | GGUF NInfer v3, solo NInfer-all |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF base del que deriva este artefacto |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all | no disponible | no disponible | no disponible | no disponible | Conversión NInfer-all del modelo sin podar |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | Recomendado por ISTA-DASLab para uso general (sin poda) |

## Limitaciones y advertencias

- La poda de la mitad de los expertos reduce capacidades fuera de los dominios calibrados (código, uso agéntico, contexto largo, visión); ISTA-DASLab recomienda las versiones sin podar para uso general.
- El archivo solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan y la familia de modelos y los formatos `gguf_*` solo existen en esa bifurcación.
- La tabla Engram es una descarga separada (WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all) y solo se lee en formato IQ4_NL.
- La cuantización IQ1_M/IQ2_XXS es muy agresiva y puede degradar la calidad frente al GGUF original; no se han publicado benchmarks que cuantifiquen la pérdida.
- Riesgo de alucinación y sesgos: no disponible información específica; aplican los riesgos habituales de los modelos de lenguaje.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia MIT declarada en el repositorio, aunque no se detallan restricciones adicionales del modelo base.
- El autor solicita patrocinio para sufragar los alquileres de GPU de NInfer-all, lo que indica que el mantenimiento del motor depende de financiación externa.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Versión sin podar recomendada: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Conversión IQ1_M de NInfer-all: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Contacto del autor: https://selit.ski/#contact
- Papers referenciados en tags: arxiv:2604.18556, arxiv:2605.00649
