# yotterni/agarwal-mpra-duo

## Resumen

DUO on Agarwal MPRA es un modelo generativo de secuencias de ADN desarrollado por el autor yotterni y publicado en Hugging Face. Se trata de los pesos del generador DUO (probablemente "Diffusion for Unified Optimization" o similar, aunque la model card no lo explicita) entrenados sobre el benchmark Agarwal Joint, en el contexto del trabajo *Controllable nucleic acid sequence design via inpainting and activity profile conditioning*. El modelo resuelve el problema del diseño controlable de ácidos nucleicos: generar secuencias de ADN con perfiles de actividad especificados en un ensayo MPRA (Massively Parallel Reporter Assay).

El checkpoint contiene 40.220.781 parámetros en FP32 (153 tensores) y se distribuye en formato safetensors con un tamaño de repositorio de 0,2 GB. No es un modelo de lenguaje: no procesa texto ni sigue instrucciones, sino que opera sobre secuencias biológicas. Su relevancia radica en que implementa una aproximación generativa (inpainting y condicionamiento por perfil de actividad) al diseño de secuencias reguladoras, un área activa en biología sintética y genómica computacional.

La model card advierte de un detalle crítico: el orden biológico de los canales almacenados es HepG2, WTC11, K562, mientras que la implementación original usaba nombres legacy (HepG2, K562, WTC11). El mapeo debe aplicarse una sola vez en la frontera del modelo; los pesos y las estadísticas de normalización conservan el orden original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GenerativeLegNet (framework propio del proyecto dna-inpaint); red neuronal para secuencias de ADN, detalles no disponibles |
| Parametros totales | 40.220.781 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | no aplica (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (153 tensores FP32, incluye buffers persistentes) |

## Arquitectura y entrenamiento

El modelo utiliza el framework GenerativeLegNet, definido en el repositorio del proyecto dna-inpaint (revisión pública 9cc3c8f). La model card indica que esa revisión pública tiene una disposición de módulos distinta de la implementación probada, por lo que cargar los tensores requiere únicamente safetensors y PyTorch, pero ejecutar el modelo exige código de framework compatible que no se incluye en el repositorio. No se proporciona un adaptador AutoModel de Transformers.

El checkpoint corresponde al paso 30.000 de entrenamiento y fue validado sobre el benchmark Agarwal Joint. El mismo generador se evaluó en generación de novo e inpainting. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de su vinculación al benchmark Agarwal y a las tablas de réplicas de la librería conjunta de ENCODE. Se menciona una auditoría de etiquetas que cruzó los identificadores de Agarwal con las tablas de ENCODE para corregir el mapeo de canales celulares. No se documenta RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Generación de secuencias de ADN condicionada por perfil de actividad en ensayos MPRA.
- Inpainting de secuencias: reconstrucción o diseño de regiones concretas manteniendo el resto fijo.
- Generación de novo de secuencias reguladoras.
- Condicionamiento multi-canal sobre tres líneas celulares (HepG2, WTC11, K562), con mapeo de canales documentado en config.json.
- Salida de tensores PyTorch cargables con safetensors; no incluye pipeline de inferencia ni tokenizador.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Diseño de librerías MPRA: generar secuencias candidatas con perfiles de actividad especificados para experimentos de alto rendimiento en HepG2, WTC11 o K562, aprovechando el condicionamiento por perfil del modelo.
- Optimización de secuencias reguladoras: usar el modo inpainting para modificar motivos o regiones concretas de un promotor o enhancer preservando el contexto, y evaluar el efecto predicho sobre la actividad.
- Generación de novo de elementos cis-reguladores: producir secuencias sintéticas con actividad objetivo en una línea celular concreta como punto de partida para validación experimental.
- Estudio comparativo de líneas celulares: explotar el condicionamiento multi-canal para generar secuencias con actividad diferencial entre HepG2, WTC11 y K562, útil en análisis de especificidad de tejido.
- Investigación en biología sintética: integrar el generador en pipelines de diseño de circuitos genéticos donde se requiera control fino de la expresión.
- Reproducción de resultados académicos: cargar el checkpoint para replicar las evaluaciones del paper sobre el benchmark Agarwal Joint en generación de novo e inpainting.
- Análisis de atribución de canales: auditar el efecto del mapeo HepG2/WTC11/K562 en las predicciones, dado que la model card documenta una discrepancia entre nombres legacy e identidad biológica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo fue evaluado en el benchmark Agarwal Joint (generación de novo e inpainting), pero no incluye cifras numéricas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 40,2 M de parámetros (aproximadamente 161 MB de pesos); el resto depende de los buffers y del framework.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; una RTX 3060 o superior sobra para inferencia.
- Cabe en cualquier GPU de consumo actual e incluso en CPU para lotes pequeños.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles; dependen del framework GenerativeLegNet, que no se incluye en el repositorio.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generadores de secuencias de ADN condicionados por MPRA) con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el benchmark evalúa predicciones del modelo y no establece actividad experimental ni especificidad biológica; los resultados requieren validación de laboratorio.
- El orden biológico de los canales (HepG2, WTC11, K562) difiere de los nombres legacy almacenados (HepG2, K562, WTC11); aplicar el mapeo incorrectamente invierte las predicciones de WTC11 y K562.
- El repositorio no incluye el código del framework GenerativeLegNet ni un adaptador AutoModel; la revisión pública del proyecto tiene una disposición de módulos distinta de la implementación probada, lo que puede impedir la carga directa.
- Licencia no disponible: no se puede confirmar el uso comercial.
- No hay información sobre sesgos, riesgo de alucinación en el sentido de generar secuencias no funcionales, ni límites de longitud de secuencia.
- El checkpoint excluye estado del optimizador, callbacks y datos de entrenamiento, por lo que no es reentrenable tal cual.
- Verificación limitada a fidelidad de conversión (coincidencia byte a byte con el checkpoint original y salidas idénticas en un lote sintético en CPU); no se documenta validación biológica adicional.

## Enlaces

- Hugging Face: https://huggingface.co/yotterni/agarwal-mpra-duo
- Repositorio del proyecto: https://github.com/synbioml/dna-inpaint (revisión pública 9cc3c8f)
- Paper de referencia (citado en la model card): *Controllable nucleic acid sequence design via inpainting and activity profile conditioning* (sin enlace directo en la información disponible)
