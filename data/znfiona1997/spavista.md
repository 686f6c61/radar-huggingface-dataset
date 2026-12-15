# ZNfiona1997/SpaVista

## Resumen

SpaVista es un codificador de imágenes de histopatología H&E preentrenado, orientado a análisis molecular con resolución espacial. Lo desarrolla el usuario ZNfiona1997 (repositorio de código en GitHub bajo NingZhangCSUBio) y se distribuye como checkpoint `SpaVistav1.pth` en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es un encoder visual especializado en parches RGB de tejido teñido con hematoxilina-eosina.

El modelo resuelve el problema de extraer representaciones útiles de imágenes histológicas para tareas downstream como predicción de expresión génica espacial (HER2ST, cSCC), detección de tumores, predicción de abundancia proteica, generación de imágenes mIF a partir de H&E e inferencia de expresión génica de alta resolución en Visium HD. Su relevancia radica en que permite congelar el encoder y entrenar cabezales ligeros específicos por tarea, reduciendo el coste computacional frente a entrenar desde cero.

La arquitectura se corresponde con `mamba_vision_base` en el código de SpaVista, un backbone de visión basado en Mamba (state space models) en lugar de attention cuadrática. El repo de Hugging Face ocupa 52,8 GB, aunque no se detalla el desglose entre pesos y otros artefactos. El preprocesado por defecto redimensiona cada parche a 224 × 224 píxeles y aplica normalización por canal de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba Vision (`mamba_vision_base`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, entrada 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (código fuente con licencia separada; revisar términos de pesos y datasets) |
| Formato de pesos | PyTorch (`.pth`) |
| Entrada | Parches RGB H&E, 224 × 224 píxeles, normalización ImageNet |
| Salida | Vector de características por parche (agregación HFAM) |

## Arquitectura y entrenamiento

SpaVista emplea un backbone `mamba_vision_base`, es decir, una arquitectura de visión basada en modelos de espacio de estados (Mamba) en lugar de transformers con self-attention. El checkpoint público `SpaVistav1.pth` contiene únicamente los pesos del encoder preentrenado. La extracción de características se realiza con el `SpaVistaFeatureExtractor`, que congela el encoder y aplica la agregación de características HFAM del proyecto para producir un vector por imagen.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en encoders visuales). Tampoco se especifica el régimen de preentrenamiento (autosupervisado, contrastivo, etc.). El código de evaluación y reproducción de tareas downstream está en el repositorio de GitHub, que incluye flujos para expresión génica espacial, detección tumoral, abundancia proteica, generación mIF y Visium HD.

## Capacidades

- Extracción de características visuales de parches H&E de 224 × 224 píxeles con normalización ImageNet.
- Predicción de expresión génica espacial en datasets HER2ST y cSCC.
- Detección de tumores en imágenes histológicas digitalizadas.
- Predicción de abundancia proteica.
- Generación de imágenes mIF (multiplex immunofluorescence) a partir de H&E.
- Inferencia de expresión génica de alta resolución en Visium HD.
- Encoder congelado utilizable con cabezales específicos por tarea.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo exclusivamente visual.

## Casos de uso

- Predicción de expresión génica espacial en investigación oncológica: se congela el encoder y se entrena un cabezal de regresión sobre HER2ST o cSCC para estimar perfiles de expresión a partir de parches H&E, aprovechando las representaciones preentrenadas para reducir datos etiquetados necesarios.
- Detección automática de tumores en biopsias digitalizadas: el extractor genera vectores por parche que alimentan un clasificador binario o multiclase para localizar regiones tumorales en portaobjetos completos.
- Predicción de abundancia proteica: a partir de H&E se estiman niveles de proteínas marcadoras, útil en estudios de correlación fenotipo-molecular sin disponer de tinción adicional.
- Generación de imágenes mIF a partir de H&E: el pipeline H&E-to-mIF permite simular imágenes de inmunofluorescencia múltiple para planificar paneles o aumentar datasets de entrenamiento.
- Inferencia de expresión génica en Visium HD: el flujo de alta resolución permite estimar expresión génica en rejillas de Visium HD usando únicamente imagen histológica como entrada.
- Reproducción de experimentos en pipelines de investigación: el repositorio de GitHub incluye configuraciones de tarea, evaluación y visualizaciones, lo que facilita reproducir resultados y comparar cabezales sobre el mismo encoder congelado.
- Extracción de features para búsqueda o clustering de parches: los vectores HFAM pueden indexarse para recuperación de parches morfológicamente similares o agrupamiento no supervisado de tejidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 52,8 GB, aunque no se desglosa el tamaño del checkpoint `.pth`. Para un backbone `mamba_vision_base` a 224 × 224 se espera un consumo moderado en GPU, pero no hay cifra confirmada.
- GPU recomendadas: el autor valida Linux x86_64, Python 3.9.23, PyTorch 2.0.0+cu118, CUDA 11.8 y GPU NVIDIA compatible con esa combinación.
- Cabe en GPU de consumo: no confirmado; depende del tamaño real del checkpoint y del batch, no especificados.
- Opciones de despliegue: uso mediante el paquete `spavista` del repositorio de GitHub (`SpaVistaFeatureExtractor`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables aquí).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, encoders de patología como CTransPath, UNI o Virchow cubren tareas similares de extracción de características H&E, pero no se dispone de cifras de parámetros, contexto ni rendimiento de SpaVista para establecer una comparación numérica rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre imágenes histológicas, puede heredar sesgos de los datasets de tejido y centros de origen.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos de texto, pero las predicciones downstream (expresión génica, abundancia proteica) son estimaciones y requieren validación experimental.
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión sin capacidades lingüísticas. La entrada está fijada a parches de 224 × 224 píxeles con normalización ImageNet.
- Restricciones de licencia: el código fuente tiene licencia separada en GitHub; la licencia MIT del repo de Hugging Face no cubre necesariamente los pesos ni los datasets de terceros. Revisar términos antes de redistribución o uso comercial.
- Caveats para producción: el entorno está fijado a versiones concretas (Python 3.9.23, PyTorch 2.0.0+cu118, CUDA 11.8) y las wheels de extensión CUDA apuntan a esa combinación; desviarse puede romper la instalación. No hay pipeline declarado en Hugging Face ni idiomas definidos, lo que indica que el repo es un artefacto de investigación más que un paquete listo para producción.
- El modelo está pensado para investigación sobre imágenes H&E digitalizadas; no debe usarse como dispositivo médico ni para diagnóstico clínico sin validación regulatoria.

## Enlaces

- Hugging Face: https://huggingface.co/ZNfiona1997/SpaVista
- Repositorio de código: https://github.com/NingZhangCSUBio/SpaVista
- Instrucciones de instalación: https://github.com/NingZhangCSUBio/SpaVista#installation
- Reproducción por línea de comandos: https://github.com/NingZhangCSUBio/SpaVista#command-line-reproduction
- Licencia del código: https://github.com/NingZhangCSUBio/SpaVista/blob/main/LICENSE
