# playtranslate/hy-mt3-1.8b-mnn

## Resumen

Hy-MT3 1.8B (MNN) es una exportación cuantizada del modelo de traducción automática Hy-MT3-1.8B de Tencent, publicada por el usuario playtranslate en formato MNN de Alibaba. No se trata de un modelo nuevo ni de un ajuste fino: los pesos originales se han convertido a 4 bits con bloques de cuantización de 64 elementos mediante la herramienta `llmexport` del paquete MNN 3.6.2, con el objetivo de incluirlo en el catálogo de modelos offline de la aplicación PlayTranslate.

El modelo base resuelve la tarea de traducción automática neuronal con 1.800 millones de parámetros, y esta versión reduce el peso del repositorio a 1,0 GB, lo que permite ejecución local en dispositivos con recursos limitados sin necesidad de GPU dedicada. Su relevancia práctica radica en que MNN es un motor de inferencia optimizado para móvil y edge computing, de modo que esta exportación habilita traducción offline en Android, iOS o escritorio.

La ficha se centra en lo que la información publicada permite afirmar: formato de exportación, requisitos de runtime, licencia y procedencia. Los datos de arquitectura interna, idiomas o benchmarks del modelo base no están incluidos en la model card de esta exportación y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura interna del modelo base Hy-MT3-1.8B; no detallada en la model card) |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con bloque de cuantización de 64 (`--quant_bit 4 --quant_block 64`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (`llm.mnn` grafo + `llm.mnn.weight` pesos 4-bit), tokenizer `.mtok` |

## Arquitectura y entrenamiento

La model card de esta exportación no describe la arquitectura interna del modelo base Hy-MT3-1.8B más allá de identificarlo como un modelo de traducción de Tencent de 1.800 millones de parámetros. Tampoco se aportan datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. El autor declara explícitamente que no se han reentrenado ni ajustado los pesos: la única transformación aplicada es la cuantización a 4 bits durante la exportación.

El proceso de conversión se realizó con MNN 3.6.2 mediante el comando `python llmexport.py --path tencent/Hy-MT3-1.8B --export mnn --quant_bit 4 --quant_block 64`. El resultado es un grafo fusionado propio de esa versión de MNN, por lo que se requiere el runtime MNN 3.6.2 o superior; la versión 3.5.0 falla al cargarlo. El repositorio contiene cinco ficheros: `config.json` (configuración leída por `Llm::createLLM`), `llm_config.json` (metadatos del modelo y de la plantilla de chat), `llm.mnn` (grafo), `llm.mnn.weight` (pesos cuantizados) y `tokenizer.mtok` (tokenizador).

## Capacidades

- Traducción automática neuronal, tarea declarada en el pipeline de Hugging Face (`translation`).
- Ejecución offline en dispositivos locales mediante el runtime MNN, orientada a aplicaciones móviles y de escritorio.
- Inferencia con pesos de 4 bits, lo que reduce el consumo de memoria frente al modelo en precisión completa.
- Integración con la aplicación PlayTranslate a través de su catálogo de modelos offline.
- Soporte de plantilla de chat declarado en los metadatos (`llm_config.json`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción offline en aplicaciones móviles: el modelo se carga con el runtime MNN en Android o iOS y traduce texto sin conexión, lo que resulta adecuado para viajeros o entornos con conectividad intermitente gracias a su tamaño de 1,0 GB en disco.
- Integración en la aplicación PlayTranslate: el repositorio está pensado para el catálogo de modelos offline de ese proyecto, de modo que los usuarios pueden descargar el modelo y traducir localmente desde la propia app.
- Traducción de documentos en escritorio: con el runtime MNN en Linux, macOS o Windows se pueden procesar ficheros de texto por lotes sin enviar contenido a servicios en la nube, lo que ayuda a cumplir requisitos de privacidad.
- Subtitulado y traducción de contenido en tiempo real en dispositivos edge: la cuantización a 4 bits reduce la huella de memoria y facilita la inferencia en equipos sin GPU dedicada.
- Prototipado de pipelines de traducción en entornos con recursos limitados: desarrolladores que quieran evaluar la calidad de Hy-MT3 en un portátil o en una Raspberry Pi pueden usar esta exportación como alternativa ligera al modelo original.
- Investigación sobre cuantización en motores móviles: el repositorio sirve como referencia reproducible del comando `llmexport` con `--quant_bit 4 --quant_block 64` para comparar calidad y latencia frente a otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 1,0 GB con pesos de 4 bits; se necesita memoria adicional para el grafo y las activaciones, aunque la model card no especifica una cifra concreta.
- GPU recomendadas: no disponible; el formato MNN está orientado a ejecución en CPU y aceleradores móviles (NPU/GPU integradas) más que a GPUs de servidor.
- Compatibilidad con GPU de consumo: no se documenta; el caso de uso principal es CPU en dispositivos móviles y de escritorio.
- Opciones de despliegue: runtime MNN 3.6.2 o superior (versión 3.5.0 no es compatible con este grafo), a través de `Llm::createLLM` y la API de MNN; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3 1.8B (MNN) | 1.8B | no disponible | MNN 4-bit | Apache 2.0 | Exportación cuantizada para runtime MNN |
| tencent/Hy-MT3-1.8B | 1.8B | no disponible | safetensors (presumible, no confirmado) | Apache 2.0 | Modelo base original de Tencent |
| Otros modelos de traducción de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La única comparación directa posible es con el modelo base `tencent/Hy-MT3-1.8B`, del que esta exportación deriva y con el que comparte parámetros y licencia; la diferencia es el formato (MNN 4-bit frente al formato original) y el runtime requerido.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni cobertura lingüística, por lo que no se puede evaluar su comportamiento fuera de los idiomas previstos por el modelo base.
- Riesgo de alucinación en traducción: no se aportan métricas de calidad (BLEU, COMET u otras) para esta versión cuantizada, de modo que la pérdida de calidad por la cuantización a 4 bits no está cuantificada.
- Dependencia estricta del runtime: el grafo exportado requiere MNN 3.6.2 o superior; la versión 3.5.0 falla al cargarlo, lo que puede romper despliegues con versiones antiguas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar avisos de copyright y la licencia; el fichero `LICENSE.txt` se copia del repositorio del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se han publicado datos de contexto máximo, por lo que no se recomienda para traducción de documentos muy largos sin verificar antes el límite real del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/playtranslate/hy-mt3-1.8b-mnn
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Motor MNN (Alibaba): https://github.com/alibaba/MNN
- Aplicación PlayTranslate: https://github.com/dominostars/playtranslate
