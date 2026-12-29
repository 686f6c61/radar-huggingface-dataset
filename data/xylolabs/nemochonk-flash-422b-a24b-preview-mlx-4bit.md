# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit

## Resumen
NemoChonk-Flash-422B-A24B-Preview-MLX-4bit es una cuantizacion a 4 bits en formato MLX de los pesos del modelo Mistral 5 Flash Preview (familia NemoChonk), desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition y redistribuido por Xylolabs para ejecucion en Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) de 422.1B parametros totales con 24.1B activos por token, disenado para cargas de trabajo agenticas y de generacion de codigo con ventana de contexto de 1M tokens.

El modelo base destaca por su equilibrio entre inteligencia de frontera, velocidad y coste, con soporte de entradas multimodales (texto e imagen) y multiples niveles de esfuerzo de razonamiento (low, high, max). Esta version cuantizada ocupa 236.535 GB en el repositorio y alcanza un 98.2% de acuerdo Top-1 medio con el modelo original segun los datos publicados por Xylolabs.

Es relevante para desarrolladores que trabajan en entornos macOS/Apple Silicon y necesitan evaluar modelos de frontera de gran escala con cuantizacion agresiva sin salir del ecosistema local, aunque su tamano sigue exigiendo hardware de gama muy alta o multiples equipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tag de modelo `mistral_large5` |
| Parametros totales | 422.1B |
| Parametros activos | 24.1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4-bit (mxfp4, cuantizacion MLX); versiones alternativas 2-bit y 3-bit publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento
Arquitectura de mezcla de expertos con 422.1B parametros totales y 24.1B activos, etiquetada en el repositorio como `mistral_large5`. El tokenizador es `n4-v6` con vocabulario de aproximadamente 262k tokens y se distribuye con el archivo `tekken.json`. El modelo base fue preentrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition; los detalles sobre numero de tokens de entrenamiento, composicion del dataset y uso de RLHF/DPO no estan disponibles en la informacion proporcionada.

La version cuantizada aplica cuantizacion MLX a 4 bits (mxfp4) sobre los pesos del modelo base. Segun las metricas publicadas por Xylolabs sobre WikiText-2, Mistral v15 chat y prosa reservada, la cuantizacion 4-bit mantiene una divergencia KL media de 0.0027 y un 98.2% de acuerdo Top-1 con el modelo MXFP4/BF16 nativo, frente al 0.0553/92.5% de la 3-bit y el 0.3089/81.6% de la 2-bit.

## Capacidades
- Generacion de texto y razonamiento con soporte de multiples niveles de esfuerzo (low, high, max; por defecto high).
- Generacion y asistencia de codigo, con fuerza particular en cargas agenticas segun la model card del modelo base.
- Uso de herramientas en multiples pasos (multi-step tool use) y tareas de horizonte largo.
- Entrada multimodal: texto e imagen como entrada, texto como salida (pipeline `image-text-to-text`).
- Contexto extendido de 1M tokens para documentos largos y sesiones agenticas prolongadas.
- Capacidad de gestion de conversaciones multi-turno con el tokenizador Tekken (`tekken.json`).
- No se documentan capacidades de audio ni de salida de imagen.

## Casos de uso
- Copiloto de codigo en entornos Apple Silicon: el modelo puede integrarse en flujos de edicion asistida y revision de codigo ejecutandose localmente con MLX, aprovechando sus 24.1B parametros activos y su fuerza documentada en tareas de codigo.
- Agentes autonomos de horizonte largo: la ventana de 1M tokens permite mantener el historial completo de una sesion agentica con multiples llamadas a herramientas sin truncado agresivo; el esfuerzo de razonamiento alto o max se selecciona por peticion.
- Analisis de documentos extensos con imagenes: el pipeline image-text-to-text permite procesar informes con graficos, capturas o diagramas junto con texto largo, por ejemplo en tareas de extraccion estructurada.
- Automatizacion de pipelines de CI/CD con decisiones asistidas: el soporte de tool calling y razonamiento multi-paso encaja en la generacion de parches, triaje de errores y resumen de cambios.
- Atencion al cliente asistida de nivel avanzado: conversaciones multi-turno con contexto muy largo y, opcionalmente, adjuntos de imagen del usuario; el esfuerzo low reduce la latencia en consultas simples.
- Investigacion y prototipado de modelos cuantizados: la publicacion de las variantes 2-bit, 3-bit y 4-bit con metricas comparadas permite estudiar el compromiso entre degradacion (KL, Top-1) y huella de disco en Apple Silicon.
- Evaluacion comparativa de agentes en entorno local: investigadores pueden reproducir el modelo cuantizado en hardware Apple y medir el efecto de la cuantizacion en tareas reales antes de desplegar la version de servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de la cuantizacion frente al modelo original (KL media y acuerdo Top-1 sobre WikiText-2, Mistral v15 chat y prosa reservada):

| Version | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 2-bit | 125.392 | 0.3089 | 81.6% |
| Xylolabs MLX 3-bit | 198.484 | 0.0553 | 92.5% |
| Xylolabs MLX 4-bit | 236.535 | 0.0027 | 98.2% |

## Requisitos de hardware
- VRAM/RAM unificada estimada: no disponible como cifra oficial; el repositorio ocupa 236.535 GB en disco, por lo que se necesita memoria unificada disponible equivalente o superior para cargar los pesos completos en Apple Silicon.
- GPU recomendadas segun la model card del modelo base: 8xH100, 4xH200, 2xB200 o 2xB300 para la version no cuantizada (entorno CUDA); la cuantizacion MLX esta pensada para Apple Silicon con memoria unificada muy grande.
- Cabe en GPU de consumo? No se dispone de datos que confirmen ejecucion en GPU consumer; por tamano de pesos (236.535 GB) es inviable en GPUs de consumo convencionales. En Apple Silicon requeriria configuraciones de memoria unificada muy superiores a las habituales.
- Opciones de despliegue: MLX con el script `mlx_mistral_large5.py` incluido en el repositorio y el tokenizador `tekken.json`; el soporte en `mlx-lm` esta pendiente segun la model card. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para esta version MLX.
- Latencia y throughput: no disponible.
- Dependencias del quickstart: `mlx`, `mistral-common` y `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-MLX-4bit (este) | 422.1B | 24.1B | 1M | 98.2% Top-1, KL 0.0027 frente al original | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX 4-bit |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422.1B | 24.1B | 1M | Referencia de fidelidad | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Xylolabs MLX 3-bit | 422.1B (nominal) | 24.1B (nominal) | 1M | KL 0.0553, Top-1 92.5% | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Xylolabs MLX 2-bit | 422.1B (nominal) | 24.1B (nominal) | 1M | KL 0.3089, Top-1 81.6% | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se proporcionan modelos de terceros comparables en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la documentacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como en cualquier modelo de lenguaje de gran escala debe asumirse riesgo en tareas factuales.
- Limitaciones de contexto o idioma: la ventana es de 1M tokens, pero la lista de idiomas soportados no esta disponible publicada; un contexto de 1M no garantiza uso efectivo uniforme en todo su rango.
- Restricciones de licencia: se rige por la Mistral 5 Ecosystem Open-Weight License, con atribucion obligatoria segun el archivo NOTICE; revisar terminos antes de uso comercial.
- Uso previsto: la model card del base excluye explicitamente diagnostico medico, asesoramiento legal y otras decisiones de alto riesgo sin revision humana.
- Despliegue: el soporte en `mlx-lm` esta pendiente; se requiere el script `mlx_mistral_large5.py` y `mistral-common`, lo que implica friccion adicional en produccion.
- Huella de memoria y disco muy elevada (236.535 GB), fuera del alcance de estaciones de trabajo convencionales.
- La cuantizacion 4-bit introduce una degradacion no nula (98.2% Top-1, no 100%) que puede notarse en tareas sensibles.
- Los recuentos de parametros figuran marcados como no verificados por Hugging Face; no deben usarse para inferir tamano de pesos ni VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-mlx-4bit/
- Variante 2-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Variante 3-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit/blob/main/BENCHMARKS.md
- LICENSE.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit/blob/main/NOTICE
- Repositorio relacionado de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
