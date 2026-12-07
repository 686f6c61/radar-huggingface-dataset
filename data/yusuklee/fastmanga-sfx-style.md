# yusuklee/fastmanga-sfx-style

## Resumen

FastManga SFX style es un modelo de vision especializado en el analisis de efectos de sonido (sound effects, SFX) en manga. Desarrollado por el usuario yusuklee, se construye mediante fine-tuning del encoder de vision google/siglip2-base-patch16-224 (Apache-2.0) al que se anade un pequeno transformer a nivel de pagina y dos cabezas de clasificacion. El modelo predice dos valores de renderizado para un recorte de SFX: inclinacion (skew) y estiramiento (stretch), cada uno con tres niveles posibles.

El modelo resuelve un problema muy concreto dentro de los pipelines de traduccion y localizacion automatica de manga: estimar como debe renderizarse tipograficamente un efecto de sonido para que se ajuste visualmente a la composicion original. No es un modelo generativo de texto ni un modelo de lenguaje, sino un clasificador multimodal ligado a la libreria FastManga, que lo consume desde `Process/sfx_model.py`.

Con 94.138.118 parametros y un tamano de repositorio de 0.4 GB, es un modelo ligero pensado para ejecutarse como paso intermedio dentro de una herramienta de procesamiento de manga. Su relevancia es de nicho: util para desarrolladores que trabajen en localizacion de manga o en investigacion sobre comprension de documentos visuales con texto estilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision SigLIP2 (ViT base patch16-224) + transformer a nivel de pagina + dos cabezas de clasificacion |
| Parametros totales | 94.138.118 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | pesos en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-224, un encoder de vision SigLIP2 con parches de 16x16 y resolucion de entrada de 224x224. Sobre ese encoder se anade un transformer a nivel de pagina y dos cabezas de clasificacion que producen, respectivamente, el nivel de inclinacion y el nivel de estiramiento (tres clases cada una) para un recorte de efecto de sonido. Los pesos se distribuyen en float16.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un clasificador de este tipo). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Existe una revision anterior (`5cffe834660096c4823c30b79adb4ddce45ccc49`) que empleaba un encoder de manga-ocr y producia cuatro salidas; la revision actual sustituye ese encoder por SigLIP2 y reduce las salidas a dos.

## Capacidades

- Clasificacion de renderizado de efectos de sonido de manga: predice inclinacion (skew) y estiramiento (stretch) en tres niveles cada uno.
- Procesamiento de recortes de SFX a nivel de pagina mediante un transformer especifico.
- Integracion con el pipeline FastManga para el ajuste tipografico de SFX traducidos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo de generacion de texto, codigo, matematicas ni vision general.
- Capacidades multilingues: no disponibles (el modelo opera sobre imagenes, no sobre texto).

## Casos de uso

- Localizacion automatica de manga: el modelo estima la inclinacion y el estiramiento de cada SFX para que el texto traducido se renderice con una deformacion coherente con el original.
- Pipeline de FastManga: se invoca desde `Process/sfx_model.py` como paso de preprocesado antes del renderizado tipografico.
- Ajuste tipografico asistido: herramientas de edicion de manga pueden usar las predicciones para sugerir transformaciones al rotulador humano.
- Investigacion sobre documentos visuales estilizados: sirve como componente de referencia para estudiar la comprension de texto deformado en imagenes.
- Preprocesado en sistemas de OCR de manga: las predicciones de skew y stretch pueden normalizar recortes antes de pasarlos a un OCR.
- Prototipado de pipelines de vision para comics: util como ejemplo de fine-tuning de SigLIP2 con cabezas de clasificacion multiple en un dominio muy especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 para los 94 millones de parametros; en la practica, el consumo depende del encoder SigLIP2 y del tamano de lote.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: carga directa con transformers o PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yusuklee/fastmanga-sfx-style | 94,1 M | Clasificacion de skew/stretch en SFX de manga | no aplica | apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-224 | no disponible | Vision-lenguaje (embedding imagen-texto) | no aplica | apache-2.0 | Hugging Face |
| Revision anterior (manga-ocr encoder, 4 salidas) | no disponible | Clasificacion de renderizado SFX | no aplica | no disponible | Hugging Face (revision) |

No se conocen modelos publicos comparables especificamente entrenados para la clasificacion de renderizado de efectos de sonido en manga.

## Limitaciones y advertencias

- Modelo de nicho: solo predice dos atributos de renderizado (skew y stretch) con tres niveles; no genera texto ni realiza tareas generales.
- Dependencia del pipeline FastManga: su uso previsto esta ligado a `Process/sfx_model.py`; fuera de ese contexto su utilidad es limitada.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un corpus concreto de manga puede generalizar mal a estilos visuales alejados del dominio.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las clasificaciones pueden ser erroneas en recortes ambiguos o de baja calidad.
- Limitaciones de idioma: no disponibles; el modelo opera sobre imagenes y no procesa texto de forma directa.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base SigLIP2 y de los datos de entrenamiento no documentados.
- Caveat para produccion: el modelo tiene muy pocas descargas (66) y cero likes, lo que sugiere poca validacion externa; no se han publicado metricas de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/yusuklee/fastmanga-sfx-style
- Repositorio FastManga: https://github.com/yusuklee/FastManga
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Revision anterior: https://huggingface.co/yusuklee/fastmanga-sfx-style/tree/5cffe834660096c4823c30b79adb4ddce45ccc49
