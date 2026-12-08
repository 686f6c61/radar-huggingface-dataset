# yangyang686/subtalk-video-models

## Resumen

Subtalk Video Models es una colección de pesos GGUF afinados y optimizados a partir de Qwen/Qwen3.5-4B (licencia Apache-2.0), publicada por el usuario yangyang686. El modelo está diseñado específicamente para traducción de subtítulos al vietnamita dentro del ecosistema Subtalk: la aplicación de escritorio para macOS (basada en llama.cpp) y la extensión Subtalk Video para Chrome que ejecuta inferencia en WebGPU. No es un modelo de propósito general, sino un artefacto de despliegue orientado a un producto concreto.

La relevancia técnica del repositorio está en su proceso de optimización: cuantización Q4_K_S con una matriz de importancia (imatrix) multilingüe de 80 fragmentos, poda del vocabulario de 248.320 a 83.904 tokens para la variante WebGPU y un layout de 426 tensores sin fusionar. Con 3.784.846.336 parámetros reales (según safetensors), el modelo cabe en 2,21-2,56 GB en disco, lo que permite ejecutarlo en navegador y en Apple Silicon sin GPU dedicada.

El autor reporta una verificación headless en Chrome WebGPU con 12 de 12 líneas EN/ZH/JA/KO→VI correctas, cero filtraciones de caracteres CJK y una mediana de 561 ms por línea en un M4 Pro. Estos datos provienen exclusivamente de la model card y no han sido replicados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B); pesos GGUF con layout de 426 tensores sin fusionar |
| Parametros totales | 3.784.846.336 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (verificado en vietscribe-mt con contexto 32.768 en Apple Silicon Metal) |
| Tipos de cuantizacion | Q4_K_S (con imatrix multilingue de 80 fragmentos); variante legacy Q4_K_M |
| Idiomas soportados | Entrada EN, ZH, JA, KO; salida VI (vietnamita). No se detalla cobertura adicional |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors como formato del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only de aproximadamente 3,78 mil millones de parámetros. El autor no documenta la arquitectura interna del modelo base ni los detalles de su preentrenamiento; lo que sí describe es el proceso de ajuste fino orientado a naturalidad del vietnamita, traducción y razonamiento, del que resulta la versión RebaseV4. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La innovación técnica documentada está en la cadena de optimización para despliegue: cuantización Q4_K_S con imatrix calculada sobre 80 fragmentos multilingües, poda de vocabulario mediante `tools/prune-gguf-vocab.py` con perfil core (máximo 30.000 tokens ASCII y 20.000 CJK), y un layout de 426 tensores sin fusionar que facilita la carga en el backend WebGPU de llama.cpp. Se ofrecen dos variantes: una con vocabulario podado (83.904 tokens) para el navegador y otra con vocabulario completo (248.320 tokens) para la aplicación de macOS.

## Capacidades

- Traducción de subtítulos al vietnamita desde inglés, chino, japonés y coreano, con énfasis en naturalidad del texto de salida.
- Generación de texto conversacional en el formato de chat de llama.cpp (`--chat`).
- Razonamiento y traducción combinados, según la descripción del ajuste RebaseV4.
- Ejecución en navegador mediante WebGPU (backend `mt-webgpu`) y en macOS mediante llama.cpp con Metal.
- Soporte de contexto largo de hasta 32.768 tokens, adecuado para bloques extensos de subtítulos.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Traducción de subtítulos en streaming desde una extensión de Chrome: el modelo se ejecuta en WebGPU con la variante de vocabulario podado y procesa líneas EN/ZH/JA/KO→VI con una mediana de 561 ms por línea en M4 Pro, lo que permite subtitulado casi en tiempo real sin enviar datos a un servidor.
- Postproducción de vídeo en macOS: la variante Compat426 con vocabulario completo se integra en vietscribe-mt sobre llama.cpp y Metal, traduciendo pistas de subtítulos completas con contexto de 32.768 tokens para mantener coherencia terminológica entre escenas.
- Localización de contenido audiovisual para el mercado vietnamita: el ajuste específico en naturalidad del vietnamita reduce la necesidad de revisión humana posterior frente a un modelo genérico.
- Herramientas de accesibilidad: generación de subtítulos traducidos en tiempo real para usuarios vietnamitas que consumen contenido en inglés, chino, japonés o coreano.
- Procesamiento por lotes de archivos SRT: al ser GGUF y ejecutable con llama.cpp, se puede scriptar la traducción de catálogos completos de subtítulos en una máquina Apple Silicon sin GPU dedicada.
- Prototipado de pipelines de traducción multilingüe en local: el tamaño de 2,2-2,6 GB y la licencia Apache-2.0 permiten integrarlo en entornos de desarrollo y pruebas sin coste de API ni restricciones de uso comercial.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo (navegador o macOS), el contenido de los vídeos no sale del equipo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible. Los únicos datos de rendimiento son internos del autor:

| Metrica | Valor reportado |
|---|---|
| Lineas correctas EN/ZH/JA/KO→VI en Chrome WebGPU headless | 12/12 |
| Filtraciones de caracteres CJK | 0 |
| Mediana de latencia por linea (M4 Pro, WebGPU) | 561 ms (frente a 764 ms de la version anterior) |
| Contexto verificado en macOS Metal | 32.768 tokens |

## Requisitos de hardware

- VRAM estimada: el archivo pesa 2,21 GB (variante WebGPU podada) y 2,56 GB (variante Compat426); la inferencia requiere aproximadamente esa cantidad de memoria más overhead del runtime.
- GPU recomendadas: Apple Silicon (M-series) con Metal para la app de macOS; cualquier GPU integrada o dedicada con soporte WebGPU en Chrome para la extensión.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM; también en equipos sin GPU dedicada mediante WebGPU o CPU.
- Opciones de despliegue: llama.cpp (v0.5.0 documentado), backend `mt-webgpu` para Chrome WebGPU, vietscribe-mt en macOS; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 561 ms por línea de subtítulo en M4 Pro con WebGPU; no se publican cifras de throughput agregado ni de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Subtalk Video Models (este) | 3,78 B | 32.768 | Apache-2.0 | GGUF en HF | Ajustado para traduccion VI; sin benchmarks publicos |
| Qwen3.5-4B (base) | ~4 B | no disponible en la informacion | Apache-2.0 | HF | Modelo generalista; sin ajuste especifico para subtitulos |
| unsloth/Qwen3.5-4B-GGUF | ~4 B | no disponible | Apache-2.0 | GGUF en HF | Cuantizaciones genericas; origen de la variante legacy Q4_K_M |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en traducción con alternativas como NLLB o modelos especializados de traducción; esa comparación queda como no disponible.

## Limitaciones y advertencias

- El modelo está ajustado para una tarea y dirección concretas (EN/ZH/JA/KO→VI); su rendimiento fuera de ese par de idiomas no está documentado.
- No hay benchmarks independientes ni evaluación con métricas estándar de traducción (BLEU, COMET, chrF); los datos de calidad provienen solo del autor.
- La variante WebGPU tiene el vocabulario podado a 83.904 tokens, lo que puede degradar la cobertura de texto fuera de los rangos ASCII y CJK contemplados en la poda.
- Riesgo de alucinación y de omisión de líneas en contenido con jerga, nombres propios o diálogos solapados; no se documenta ningún mecanismo de mitigación.
- Sesgos: no se documenta ninguna evaluación de sesgos lingüísticos, culturales o de género en la model card.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propias condiciones; conviene verificar la licencia del modelo base antes de redistribuir.
- El repositorio tiene 0 likes y 427 descargas, y fue creado y actualizado en diciembre de 2026; es un artefacto de un solo autor sin revisión comunitaria, por lo que la fiabilidad en producción debe validarse por cuenta propia.
- Los pesos están ligados a las herramientas del ecosistema Subtalk (layout de 426 tensores sin fusionar); su uso con otros runtimes de llama.cpp puede requerir verificación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yangyang686/subtalk-video-models
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Subtalk Video: https://github.com/yangyang1508/subtalk-video
- Cuantizaciones de referencia del modelo base: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
