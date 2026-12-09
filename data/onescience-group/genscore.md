# OneScience-Group/GenScore

## Resumen

GenScore es un framework de scoring proteína-ligando basado en redes neuronales de grafos (GNN), desarrollado por OneScience-Group. Su función principal es predecir la afinidad de unión entre una proteína (o una bolsa de unión extraída de ella) y un ligando de molécula pequeña, así como evaluar la calidad de poses de docking. El modelo extiende RTMScore, un método previo de scoring basado en grafos, incorporando encoders alternativos como GatedGCN y un modo "GT".

El modelo se distribuye como parte del ecosistema OneScience, una plataforma orientada a programación AI4S (inteligencia artificial para la ciencia) con soporte para GPUs NVIDIA y aceleradores Hygon DCU. La ficha de Hugging Face tiene 55 descargas y 0 likes, lo que indica un uso todavía muy limitado dentro de la comunidad. Es relevante para investigadores en descubrimiento de fármacos que necesiten una herramienta de scoring interpretable con análisis de contribuciones a nivel de átomo y residuo.

Un aspecto crítico a tener en cuenta: en el momento de la consulta, los pesos entrenados y los datasets **no están disponibles** en el repositorio. La model card indica que se subirán próximamente. Esto limita severamente su uso práctico inmediato, ya que sin pesos no es posible ejecutar inferencia con el modelo preentrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN); encoders GatedGCN y GT; extensión de RTMScore |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre grafos moleculares) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés, en documentación y metadatos) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch); pesos no disponibles actualmente en el repositorio |

## Arquitectura y entrenamiento

GenScore se basa en redes neuronales de grafos y extiende RTMScore. El modelo representa proteínas y ligandos como grafos moleculares: los átomos son nodos y los enlaces son aristas. El framework permite seleccionar distintos encoders de grafo, siendo `gatedgcn` el valor por defecto y `GT` (Graph Transformer) una alternativa disponible. La salida es una puntuación de afinidad de unión, con la posibilidad de descomponerla en contribuciones por átomo y por residuo para análisis de interpretabilidad.

El entrenamiento se realiza sobre datos de PDBbind preprocesados como grafos proteína-ligando. Los scripts de entrenamiento permiten configurar el número de épocas (por defecto 3000 en entrenamiento completo, 100 en smoke test), el tamaño de batch (64 en completo, 16 en smoke test), el número de muestras de validación (1500) y la paciencia de early stopping (70). No se especifica en la información disponible el número total de tokens ni la composición detallada del dataset, más allá de que proviene de PDBbind. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de scoring molecular y no de lenguaje.

## Capacidades

- Predicción de afinidad de unión proteína-ligando (binding score) a partir de una proteína completa o de una bolsa de unión extraída.
- Generación automática de la bolsa de unión a partir de la estructura completa de la proteína y la posición del ligando de referencia.
- Evaluación de la calidad de poses de docking (docking power).
- Cribado virtual (virtual screening) de compuestos.
- Análisis de contribuciones a nivel de átomo al score final.
- Análisis de contribuciones a nivel de residuo al score final.
- Entrenamiento del modelo con datos PDBbind preprocesados.
- Evaluación sobre el benchmark CASF-2016 en tres tareas: scoring/ranking, docking y screening.
- Soporte para GPUs NVIDIA y aceleradores Hygon DCU (con DTK 25.04.2 o superior).

## Casos de uso

- **Cribado virtual en descubrimiento de fármacos**: el modelo puntúa librerías de compuestos frente a una diana proteica, permitiendo priorizar candidatos antes de validación experimental. Es adecuado porque soporta evaluación de screening power sobre CASF-2016.
- **Re-scoring de poses de docking**: tras generar poses con herramientas como AutoDock o Glide, GenScore evalúa su calidad y ayuda a discriminar poses plausibles de artefactos. El modo docking está específicamente contemplado en el benchmark.
- **Análisis de interpretabilidad de interacciones**: mediante el análisis de contribuciones por átomo y residuo, un investigador puede identificar qué residuos de la bolsa de unión contribuyen más a la afinidad, guiando el diseño racional de mutaciones o modificaciones químicas.
- **Generación automática de bolsas de unión**: para estructuras proteicas sin bolsa predefinida, el modelo extrae la bolsa a partir de la posición de un ligando de referencia, facilitando pipelines automatizados de scoring.
- **Entrenamiento de modelos de scoring personalizados**: con datos PDBbind preprocesados, se puede reentrenar GenScore con distintos encoders (GatedGCN, GT) y ajustar hiperparámetros mediante los scripts proporcionados.
- **Evaluación comparativa de métodos de scoring**: el framework incluye scripts para ejecutar las tres pruebas de CASF-2016, lo que permite usarlo como referencia en estudios comparativos de métodos de scoring.
- **Integración en pipelines AI4S**: a través del entorno OneScience y OneCode, el modelo puede integrarse en flujos de trabajo de ciencia computacional con aceleradores Hygon DCU o GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el modelo soporta la evaluación sobre CASF-2016 en las tareas de scoring/ranking, docking y virtual screening, pero no proporciona valores numéricos de rendimiento en dichas pruebas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. Al ser una GNN de scoring molecular (no un LLM), los requisitos de memoria son previsiblemente mucho menores que los de un modelo de lenguaje, pero no se proporcionan cifras.
- **GPU recomendadas**: se recomienda ejecutar en GPU o DCU. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- **Aceleradores Hygon DCU**: soportados, requieren DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster en uso).
- **CPU**: puede usarse para comprobaciones de conectividad, pero es relativamente lento.
- **Opciones de despliegue**: instalación mediante `pip install onescience[bio]` desde el mirror de OneScience; scripts de shell para inferencia (`run_genscore.sh`), entrenamiento (`train_genscore_smoke.sh`, `train_genscore_full.sh`) y benchmarks (`run_genscore_benchmarks.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenScore | GNN (GatedGCN, GT); extensión de RTMScore | no aplica | no disponible (soporta CASF-2016) | MIT | Pesos no disponibles aún |
| RTMScore | GNN basado en grafos | no aplica | no disponible en esta ficha | no disponible | Modelo previo del que GenScore extiende |
| Modelos de scoring clásicos (p. ej. AutoDock Vina) | Función de scoring empírica | no aplica | no disponible en esta ficha | no disponible | Ampliamente disponibles |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparativa se limita a aspectos estructurales y de disponibilidad.

## Limitaciones y advertencias

- **Pesos y datasets no disponibles**: en el momento de la consulta, el repositorio no incluye los pesos entrenados ni los datos, lo que impide ejecutar inferencia con el modelo preentrenado. La model card indica que se subirán próximamente.
- **Sesgos conocidos**: no disponible. No se documentan sesgos específicos del modelo ni del dataset PDBbind utilizado.
- **Riesgo de alucinación**: no aplica en el sentido habitual de los LLM, pero existe el riesgo de predicciones de afinidad inexactas o sobreajustadas a la distribución de PDBbind, que pueden no generalizar a dianas o químicas fuera de ese conjunto.
- **Limitaciones de idioma**: el modelo no procesa lenguaje natural; los metadatos indican inglés para la documentación.
- **Restricciones de licencia**: licencia MIT, que permite uso comercial, modificación y redistribución con atribución. No obstante, deben verificarse las licencias de los datos PDBbind y de las dependencias del ecosistema OneScience.
- **Caveats para producción**: al ser una herramienta de investigación con muy pocas descargas y sin pesos publicados, no es recomendable para uso en producción sin una validación exhaustiva. La dependencia del ecosistema OneScience y de los mirrors propios puede complicar el despliegue en infraestructuras estándar.

## Enlaces

- [Hugging Face: OneScience-Group/GenScore](https://huggingface.co/OneScience-Group/GenScore)
- [Entorno OneCode para programación AI4S](https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home)
- Contacto para adaptación a DCU: liubiao@sugon.com
