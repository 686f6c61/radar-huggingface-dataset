# vamskrish/shamverse-cineflow-external-research

## Resumen

ShamVerse CineFlow external-base es un repositorio de investigación, no un modelo publicable, que documenta un adaptador LoRA de rango 8 entrenado sobre el modelo de difusión de vídeo Wan-AI/Wan2.1-T2V-1.3B en formato nativo. Lo mantiene Vamshi Krishna Adam, investigador independiente, y la versión actual corresponde al 25 de diciembre de 2026. El objetivo declarado es verificar experimentalmente la cadena completa peso-a-salida: un único paso de optimización sobre un conjunto reducido de clips volcánicos, recarga estructural del checkpoint y comparación de generación de vídeo emparejada en GPU.

El repositorio contiene informes técnicos, recibos de verificación en JSON y scripts de inferencia, pero no publica pesos del modelo. La arquitectura subyacente es un transformer de difusión vídeo-texto condicionado por prompt y ruido semilla, con un codificador de texto externo y un decodificador/codec posterior; el adaptador añade 10.936.320 parámetros en factores LoRA. El contexto y los idiomas no están documentados porque el modelo base se usa tal cual, sin ajuste lingüístico.

Su relevancia es metodológica, no de rendimiento: muestra cómo validar que un adaptador cambia efectivamente las salidas del modelo base (300/300 huellas de peso modificadas, 74,48% de posiciones RGB distintas en 320×192 y MAE de 12,33/255; MAE de 0,00829 en 832×480) y documenta resultados negativos, como la distorsión visual persistente en resoluciones no soportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión vídeo-texto (base Wan2.1-T2V-1.3B) con adaptador LoRA de rango 8 |
| Parametros totales | 1.300 millones en el modelo base; adaptador LoRA de 10.936.320 parámetros en factores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (experimentos en FP16 y FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint nativo de Wan2.1 (43,85 MB para el adaptador LoRA); no se publican pesos |

## Arquitectura y entrenamiento

El pipeline recibe un prompt de texto y ruido con semilla, que pasan por un codificador de texto externo y por el transformer de difusión vídeo de Wan2.1 1.3B en formato nativo. Sobre ese base se aplica un adaptador LoRA de rango 8 entrenado con el entrenador Musubi fijado. Un codec/decodificador externo reconstruye la secuencia de fotogramas. El diagrama histórico del repositorio documenta la inferencia previa sin adaptador; los experimentos R0, R1, R2 y R3 verifican por separado el delta de pesos del adaptador y la comparación de vídeo generado emparejada.

El entrenamiento R0 consistió en un único paso de optimizador sobre ocho clips de ajuste procedentes de dos familias de fuentes de erupciones del USGS y del Observatorio Vulcanológico de Hawái, reservando cuatro clips de dos familias distintas. Los datos son de dominio público según las páginas oficiales de origen; no hay audio, ni puntuación en held-out, ni corpus comercial amplio. Se registraron 600 tensores de gradiente finitos, 300/300 actualizaciones de matriz no nulas y 300/300 objetivos mapeados tras recarga estructural. No consta RLHF ni DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de vídeo silencioso condicionada por prompt de texto y semilla, a 17 fotogramas y 16 fps.
- Resoluciones documentadas: 320×192 (con distorsión visual) y 832×480 (salida coherente en un único ejemplo).
- Adaptación mediante LoRA de rango 8 sobre un modelo base de difusión de vídeo.
- Verificación estructural de checkpoints: dígitos de resumen, recarga estructural y conteo de actualizaciones de pesos.
- Inferencia en GPU con ejecuciones reproducibles (repetición exacta del latente base y del MP4).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni soporte multilingüe documentado.
- No hay modo thinking ni etiquetas think en la documentación.

## Casos de uso

- Auditoría de metodología de adaptadores LoRA: el repositorio ofrece recibos JSON y scripts de inferencia reproducibles para comprobar que un adaptador produce deltas reales en los pesos y en las salidas, útil en revisión de investigación aplicada.
- Reproducción de experimentos de difusión vídeo en GPU de gama media: los scripts R1, R2 y R3 están diseñados para ejecutarse en una única Tesla T4 con 5,97 GiB de pico, lo que permite replicar el flujo con recursos limitados.
- Estudios de sensibilidad a resolución y pasos de muestreo: la comparación R2 entre 320×192 y 832×480 (frontera reducida de 28,11% a 5,71% con FP32 y 20 pasos) sirve como protocolo base para analizar el impacto de los parámetros de muestreo.
- Evaluación de decodificación en fp16 frente a fp32: el recibo R2 documenta una MAE de 0,000281 sobre el latente generado, útil para justificar elecciones de precisión en pipelines de difusión.
- Docencia y formación en ingeniería de modelos generativos: el repositorio ejemplifica cómo documentar resultados negativos, límites de verificación y compuertas de publicación antes de liberar pesos.
- Base de referencia para futuros adaptadores de vídeo: el código y los recibos de R0-R3 pueden servir como arnés de pruebas antes de entrenar adaptadores con conjuntos de datos licenciados y puntuación en held-out.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los datos cuantitativos del repositorio son métricas de verificación experimental, no puntuaciones de calidad:

| Experimento | Métrica | Valor |
|---|---|---|
| R0 | Tensores de gradiente finitos | 600 |
| R0 | Actualizaciones de matriz no nulas | 300/300 |
| R0 | Parámetros LoRA | 10.936.320 |
| R1 (320×192, T4) | Posiciones RGB distintas base vs adaptador | 74,48% |
| R1 (320×192, T4) | MAE RGB | 12,33/255 |
| R1 (320×192, T4) | Denoising / decoder | 6,885 s / 3,116 s |
| R2 (T4) | PSNR de reconstrucción VAE sintética | 43,45 dB |
| R2 (T4) | MAE decodificador FP16 vs FP32 | 0,000281 |
| R2 (480p, 20 pasos, FP32) | Fracción de frontera | 28,11% → 5,71% |
| R2 (480p, 17 fotogramas) | Denoising / decoding FP32 | 435,09 s / 45,46 s |
| R3 (832×480, T4) | MAE decodificado | 0,00829 |
| R3 (832×480, T4) | Posiciones decodificadas distintas | 95,02% |
| R3 (832×480, T4) | Denoising base / adaptador | 501,91 s / 498,91 s |
| R3 (832×480, T4) | Pico de memoria / tiempo total | 5,97 GiB / 1710,5 s |

## Requisitos de hardware

- VRAM estimada: pico de 5,97 GiB documentado en Tesla T4 para la inferencia emparejada a 832×480 en R3, excluyendo carga de modelo, codificación de texto y preparación.
- GPU recomendadas: los experimentos se ejecutaron en Tesla T4; no hay datos publicados sobre A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no verificada; el pico de 5,97 GiB sugiere que cabría en tarjetas con al menos 8 GB, pero no se ha probado.
- Opciones de despliegue: el repositorio usa scripts propios de inferencia emparejada (cineflow_r3_paired_480p.py) y el entrenador Musubi; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 501,91 s de denoising y 498,91 s para el adaptador a 832×480 con 17 fotogramas; 1710,5 s de ejecución total en R3. El ejemplo a 480p en FP32 tarda 435,09 s de denoising y 45,46 s de decodificación. No hay cifras de producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| ShamVerse CineFlow external-base | 1,3B base + LoRA de rango 8 | no disponible | Sin benchmarks de calidad; métricas de verificación R0-R3 | no disponible | No publicados |
| Wan2.1-T2V-1.3B (Wan-AI) | 1,3B | no disponible | Modelo base de referencia en el repositorio | no disponible en esta ficha | Disponible en Hugging Face (Wan-AI/Wan2.1-T2V-1.3B) |
| Wan2.1-T2V-1.3B-Diffusers (Wan-AI) | 1,3B | no disponible | Usado en la preflight histórica | no disponible en esta ficha | Disponible en Hugging Face |

La comparativa detallada con alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un informe de investigación: no se publican pesos y no existe endpoint de inferencia ni modelo fusionado validado.
- No hay afirmación de calidad de vídeo ni de preparación para producción; los autores declaran explícitamente que no emiten ninguna.
- En 320×192 las salidas son visiblemente sobresaturadas y distorsionadas tanto con base como con adaptador.
- En 832×480 la diferencia visual con el adaptador es sutil, con un único prompt y semilla; no hay evaluadores independientes ni puntuación en held-out.
- Los prompts y semillas de R3 son únicos; no se ha evaluado la generalización a prompts disjuntos.
- El conjunto de entrenamiento son ocho clips de dos familias de fuentes volcánicas; no es un corpus comercial amplio ni representativo de otros dominios.
- La licencia no está especificada, lo que impide determinar el uso comercial del adaptador o de los pesos base; las fuentes de datos son de dominio público según sus páginas oficiales.
- Sesgos conocidos, riesgo de alucinación visual y limitaciones de idioma no están documentados.
- Antes de cualquier liberación comercial faltan evaluaciones de seguridad, redistribución, datos licenciados y servicio en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-cineflow-external-research
- Estándar unificado de portfolio: https://huggingface.co/vamskrish/shamverse-research-portfolio-standard
- Experimento R0 en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-cineflow-external-r0-one-update?scriptVersionId=387893359
- Experimento R2 en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-cineflow-pinned-base-sanity-r2?scriptVersionId=388032853
- Experimento R3 en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-cineflow-paired-480p-r3?scriptVersionId=388109259
- Modelo base Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Variante Diffusers del base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
