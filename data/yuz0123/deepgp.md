# Yuz0123/DeepGP

## Resumen

DeepGP es un conjunto de modelos preentrenados para la predicción de espectros de masas en tándem (MS/MS) y tiempos de retención cromatográfica de N-glicopéptidos intactos. Lo desarrolla el grupo de Liang Qiao (Universidad Fudan), con publicación en Nature Machine Intelligence en 2024, y este repositorio de Hugging Face (Yuz0123/DeepGP) distribuye únicamente los pesos preentrenados; el código, la instalación y los ejemplos se encuentran en el repositorio de GitHub lmsac/DeepGP.

El paquete incluye cinco checkpoints: tres para predicción de espectros MS/MS (entrenados en datos humanos, de ratón y conjuntos), uno para predicción de tiempos de retención en ratón (mouse_rt) y el checkpoint base DeepFLR usado para inicializar el entrenamiento. Los pesos se distribuyen en dos archivos ZIP (1,60 GB y 1,29 GB) con checkpoints en formato .pt (PyTorch).

Es relevante para el campo de la glicoproteómica porque permite generar bibliotecas espectrales teóricas y predecir tiempos de retención sin necesidad de adquirir espectros experimentales, lo que acelera la identificación de glicopéptidos en estudios de proteómica. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni dispone de ventana de contexto en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deep learning para predicción espectral; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo cientifico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | checkpoints .pt (PyTorch) empaquetados en archivos ZIP |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna (capas, tipo de red, mecanismo de atención). Se sabe que el checkpoint base se denomina DeepFLR y que se usa para inicializar DeepGP durante el entrenamiento, lo que sugiere una arquitectura de tipo red neuronal profunda preentrenada y posteriormente ajustada para las tareas de predicción espectral y de retención.

El entrenamiento se realizó sobre datos de glicopéptidos de origen humano y de ratón, con variantes entrenadas por separado y de forma conjunta (human&mouse). El modelo mouse_rt se entrenó específicamente para predicción de tiempos de retención e incluye un flujo de calibración iRT (indexed retention time). No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO, ya que no son conceptos aplicables a este tipo de modelo.

## Capacidades

- Predicción de espectros MS/MS de N-glicopéptidos intactos (modelos human, mouse y human&mouse).
- Predicción de tiempos de retención cromatográfica (modelo mouse_rt), con flujo de calibración iRT.
- Generación de bibliotecas espectrales teóricas a partir de identificaciones de glicopéptidos (por ejemplo, salidas de pGlyco3) y espectros MGF.
- Integración con un pipeline Python documentado en el repositorio de GitHub (scripts 1_dataset_format.py, 3_replace_predict_byBY.py, 3_replace_predict_rt.py).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo científico especializado.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Identificación de glicopéptidos en estudios de glicoproteómica: el modelo human predice espectros MS/MS teóricos que se comparan con espectros experimentales para validar identificaciones, reduciendo la dependencia de bibliotecas experimentales.
- Análisis de datos de ratón en modelos animales: el checkpoint mouse permite predecir espectros para muestras murinas y contrastar con adquisiciones reales en estudios preclínicos.
- Estudios comparativos humano-ratón: el checkpoint human&mouse, entrenado conjuntamente, es adecuado cuando se analizan muestras de ambas especies en un mismo flujo de trabajo.
- Predicción de tiempos de retención en cromatografía: el modelo mouse_rt permite estimar tiempos de retención y calibrarlos con iRT para mejorar la confianza en la identificación de glicopéptidos en experimentos LC-MS.
- Generación de bibliotecas espectrales in silico: a partir de identificaciones pGlyco3 y archivos MGF, el pipeline convierte los datos en CSV y genera espectros predichos que pueden reutilizarse en búsquedas posteriores.
- Reproducción de resultados publicados: los checkpoints permiten ejecutar el ejemplo humano de la guía oficial sin reentrenar, facilitando la validación independiente del método descrito en Nature Machine Intelligence (2024).
- Formación y docencia en glicoproteómica computacional: el ejemplo incluido en demo_data/human/demo/ sirve como caso práctico reproducible con pesos preentrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card.
- GPU recomendadas: no disponible; el tamaño de los checkpoints (ZIP de 1,60 GB y 1,29 GB) sugiere que caben en GPUs de consumo, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; el formato .pt y el pipeline Python sugieren ejecución en GPU con PyTorch.
- Opciones de despliegue: ejecución mediante los scripts Python del repositorio lmsac/DeepGP; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio repositorio menciona DeepFLR como checkpoint base, pero no se ofrecen datos comparativos de rendimiento, parámetros ni contexto. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Modelo especializado en glicopéptidos: no es un modelo de lenguaje y no debe evaluarse con métricas de NLP (MMLU, HumanEval, GSM8K).
- Cobertura de especies limitada a las entrenadas (humano y ratón); el rendimiento en otras especies no está documentado.
- Dependencia de la calidad de los datos de entrada: las predicciones parten de identificaciones (por ejemplo, pGlyco3) y espectros MGF, por lo que errores en el preprocesado afectan al resultado.
- Riesgo de sobreajuste a los datasets de entrenamiento originales; no se documentan métricas de generalización en la model card.
- Licencia MIT: permite uso comercial y modificación, pero conviene citar la publicación original (Zong et al., Nature Machine Intelligence, 2024) y revisar las condiciones de los datos de entrenamiento subyacentes.
- Los pesos se distribuyen en ZIP, algunos anidados; es necesario extraer respetando la estructura de carpetas para que los scripts localicen los checkpoints.
- No se documentan sesgos en el sentido estadístico habitual; el principal caveat es la validez biológica de las predicciones fuera del dominio entrenado.
- Fecha de creación del repositorio (2026-12-03) posterior a la publicación del artículo (2024): verificar que los checkpoints corresponden a la versión descrita en el paper.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yuz0123/DeepGP
- DOI del repositorio de pesos: https://doi.org/10.57967/hf/12098
- Código fuente DeepGP: https://github.com/lmsac/DeepGP
- Guía de usuario (instalación, datos demo y comandos): https://github.com/lmsac/DeepGP/blob/main/User_guide.md
- Publicación original: Yu Zong, Yuxin Wang, Xipeng Qiu, Xuanjing Huang, Liang Qiao. Deep learning prediction of glycopeptide tandem mass spectra powers glycoproteomics. Nature Machine Intelligence (2024). https://doi.org/10.1038/s42256-024-00875-x
