# Pearlyaradja/Pearlyaradja-LungLoRA

## Resumen

Pearlyaradja-LungLoRA es un conjunto de diez adaptadores LoRA para Stable Diffusion 1.5 diseñados para generar parches sintéticos de histopatología de pulmón teñidos con hematoxilina y eosina (H&E), concretamente de adenocarcinoma (ADC) y carcinoma escamoso (SCC). Lo desarrolla el investigador Muhammad Hanif Pearlyaradja y se enmarca en el estudio *Comparing Filters for Synthetic Images from LoRA-Tuned Stable Diffusion in Lung Cancer Histopathology Classification*, galardonado con el Best Paper Award en ICICyTA 2026.

El repositorio contiene cinco particiones de validación cruzada (folds 0 a 4), con un adaptador por tipo de tumor en cada fold; en total, diez adaptadores entrenados sobre el dataset público LungHist700. La propuesta responde a la escasez de datos etiquetados en histopatología oncológica: mediante aumento de datos sintéticos se trata de mejorar la clasificación ADC frente a SCC, en concreto la sensibilidad (recall) de la clase adenocarcinoma.

El modelo es relevante por su enfoque metodológico más que por su escala: un LoRA de rango 16 entrenable en una GPU de portátil con 6 GB de VRAM, acompañado de un estudio empírico reproducible sobre la utilidad real de las imágenes sintéticas en un clasificador downstream. Su uso está restringido a investigación y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 1.5 (capas de atención del UNet; pesos base congelados) |
| Parametros totales | No disponible el número exacto; rango LoRA = 16 por adaptador |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No aplicable (modelo text-to-image; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en fp16 (safetensors) |
| Idiomas soportados | No disponible; las peticiones se redactan en inglés según los prompts del autor |
| Licencia | CreativeML OpenRAIL-M (derivada de Stable Diffusion 1.5) |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`, carpeta `fold{0..4}/{adc|scc}/`) |
| Modelo base | stable-diffusion-v1-5/stable-diffusion-v1-5 |
| Biblioteca | diffusers |
| Pipeline | text-to-image |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Los adaptadores aplican LoRA únicamente sobre las capas de atención del UNet de Stable Diffusion 1.5, manteniendo congelados los pesos del modelo base. Cada adaptador tiene rango 16 y un tamaño típico de decenas de megabytes (el repositorio completo, con los diez adaptadores, ocupa 0,1 GB). El entrenamiento usa un learning rate de 1e-4 con 100 pasos de warmup, batch de 1 con acumulación de gradiente de 4 (tamaño efectivo 4), 1.000 pasos por adaptador, pérdida MSE entre el ruido predicho y el real, y precisión fp16 con gradient checkpointing en una GPU de portátil con 6 GB de VRAM.

Los datos de entrenamiento son imágenes de adenocarcinoma y carcinoma escamoso de LungHist700 cortadas en parches de 512×512, restringidas a los pacientes de entrenamiento de cada fold (las particiones son a nivel de paciente, de modo que un adaptador del fold k nunca vio a los pacientes de validación o test de ese fold). El autor entrenó un adaptador por clase de forma deliberada: un único adaptador entrenado con ambas clases ignoraba la palabra de clase del prompt y producía casi la misma imagen con la misma semilla para ADC y SCC.

El prompt empleado en entrenamiento y generación es `H&E stained lung histopathology, {adenocarcinoma | squamous cell carcinoma}, {20x | 40x} magnification`. Los adaptadores aprendieron bien la clase pero en gran medida ignoran la palabra de magnificación. El autor recomienda `guidance_scale` de 4,5 para obtener colores cercanos a los parches reales; a 7,5 las imágenes resultan demasiado saturadas y magenta. El estudio evaluó 1.000 imágenes por clase y fold (10.000 en total), las filtró con tres comprobaciones automáticas (Pearlyaradja-LungFilter) y entrenó un clasificador ADC-vs-SCC con distintas mezclas.

## Capacidades

- Generación de texto a imagen de parches histopatológicos de pulmón con tinción H&E.
- Diferenciación condicionada por adaptador: un adaptador dedicado para adenocarcinoma y otro para carcinoma escamoso, evitando la confusión entre clases que se producía con un único adaptador.
- Generación reproducible mediante semilla de ruido y prompt en inglés de la forma `H&E stained lung histopathology, {clase}, {magnificación} magnification`.
- Control de la clasificación de salida mediante la selección de fold y adaptador, no mediante el texto del prompt.
- Aumento de datos sintéticos integrado en el estudio: 1.000 imágenes por clase y fold, con tres comprobaciones automáticas de calidad (Pearlyaradja-LungFilter).
- No dispone de capacidades de razonamiento, código, tool calling, agentes, visión, audio ni multilingüismo: es un adaptador de difusión únicamente.
- No garantiza control fiable de la magnificación (20x/40x); los adaptadores mayoritariamente la ignoran.

## Casos de uso

- Aumento de datos para clasificadores de histopatología: entrenar clasificadores ADC-vs-SCC añadiendo parches sintéticos a un conjunto etiquetado escaso, con el fin de mejorar el recall de adenocarcinoma, según el resultado descrito en el estudio.
- Investigación metodológica sobre filtrado de imágenes sintéticas: comparar conjuntos creados con distintos filtros automáticos y medir el impacto en Macro-F1, tal como se hizo con Pearl yaradja-LungFilter.
- Docencia y formación en patología digital: generar ejemplos ilustrativos de adenocarcinoma y carcinoma escamoso de pulmón con tinción H&E sin usar imágenes de pacientes reales, siempre con finalidad docente no clínica.
- Estudio de generalización a nivel de paciente: usar las particiones por fold para comprobar si un modelo entrenado con datos de ciertos pacientes generaliza a pacientes no vistos.
- Experimentación con LoRA y diffusers: servir como referencia práctica de entrenamiento LoRA rango 16 sobre SD 1.5 en hardware limitado (GPU de 6 GB) y con recetas reproducibles (`train_config.json` por fold).
- Evaluación de efectos de dominio en datos sintéticos: analizar la deriva de color (tendencia a magenta y saturación) y su impacto en clasificadores, como hace el estudio al normalizar colores.
- Pruebas de estrés en pipelines de aumento de datos: generar lotes con distinta semilla y `guidance_scale` (4,5 frente a 7,5) para cuantificar cómo afecta la configuración a la calidad y al resultado downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El estudio sí reporta resultados del clasificador downstream: añadir imágenes sintéticas aumentó el recall de adenocarcinoma en torno a 6 puntos; el conjunto filtrado por realismo obtuvo inicialmente Macro-F1 0,765 frente a 0,727 con solo imágenes reales, pero la ventaja desapareció al normalizar los colores sintéticos. La cohorte es pequeña (45 pacientes) y la mayor parte de la ganancia provino de un único fold, por lo que son resultados piloto.

## Requisitos de hardware

- VRAM estimada para inferencia: Stable Diffusion 1.5 en fp16 requiere aproximadamente 4-6 GB, por lo que los adaptadores (de orden similar, decenas de MB cada uno) añaden un sobrecoste mínimo.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM (el autor entrenó en una GPU de portátil de 6 GB); GPUs como RTX 3060/4060, RTX 4070, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí; con 8 GB de VRAM se puede ejecutar la inferencia en fp16; con 4 GB se puede usar en cuantizaciones de la propia SD 1.5, aunque el autor no documentó cuantizaciones de los adaptadores.
- Opciones de despliegue: `diffusers` (recomendado en la model card, con `StableDiffusionPipeline` y `DPMSolverMultistepScheduler`), APIs web de `diffusers`/Gradio y la Space oficial Pearlyaradja-Lung-Lab; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusión.
- Latencia y throughput estimados: no disponibles. El autor indica 25 pasos de inferencia con `guidance_scale` 4,5 como configuración de referencia, sin publicar tiempos medidos.

## Comparativa con modelos similares

Este repositorio es un adaptador LoRA especializado, no un modelo base, por lo que la comparación más razonable es contra su base y frente a la alternativa de un adaptador único entrenado con ambas clases.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Diffusion 1.5 (base) | Tamaño total no disponible; UNet de ~860 M | No aplicable (text-to-image) | No genera histopatología condicionada por clase cancerosa | CreativeML OpenRAIL-M | Hugging Face y ecosistema diffusers |
| Pearlyaradja-LungLoRA (10 adaptadores, 1 por clase y fold) | LoRA rango 16 por adaptador; pesos base congelados | No aplicable | ADC recall +~6 puntos en el clasificador downstream; Macro-F1 0,765 con filtrado por realismo | CreativeML OpenRAIL-M | Hugging Face + Space |
| Adaptador único entrenado con ADC y SCC | LoRA rango 16 (no publicado) | No aplicable | El autor reporta que ignoraba la clase del prompt: misma semilla producía imágenes casi idénticas para ADC y SCC | No disponible | No disponible |
| Pearl yaradja-LungFilter | No disponible | No disponible | Filtro de calidad de imágenes sintéticas (componente del estudio) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Las imágenes sintéticas tienden a un color más magenta y saturado que las láminas reales, y el carcinoma escamoso más que el adenocarcinoma.
- Entrenado con un único dataset público (LungHist700) de un único centro: no se han probado otras tinciones, escáneres ni tipos de tejido.
- Ningún patólogo ha valorado las imágenes: no hay validación de calidad por expertos.
- Los adaptadores aprendieron la clase pero en su mayoría ignoran la magnificación (20x/40x); no es un control fiable.
- La cohorte del estudio es pequeña (45 pacientes) y la mayor parte de la mejora en Macro-F1 provino de un único fold: el resultado debe leerse como piloto, y la ventaja sobre datos reales desapareció al normalizar colores.
- Uso restringido a investigación y docencia: las imágenes no proceden de pacientes reales y no deben utilizarse para diagnóstico ni para interpretar resultados médicos; la licencia de Stable Diffusion también lo prohíbe.
- Licencia CreativeML OpenRAIL-M: incluye restricciones de uso añadidas que hay que respetar en producción.
- Riesgo de alucinación morfológica: al ser un modelo generativo, puede producir estructuras histológicas plausibles pero inexistentes; no es una herramienta de diagnóstico.
- Los archivos de configuración por fold incluyen los identificadores de pacientes de entrenamiento, dato a tener en cuenta si se maneja información de cohortes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pearlyaradja/Pearlyaradja-LungLoRA
- Space de demostración: https://huggingface.co/spaces/Pearlyaradja/Pearlyaradja-Lung-Lab
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Filtro de calidad de imágenes Pearson-LungFilter: https://huggingface.co/Pearlyaradja/Pearlyaradja-LungFilter
- Dataset LungHist700 (CC BY 4.0): no disponible enlace directo en la información proporcionada
- Artículo: Comparing Filters for Synthetic Images from LoRA-Tuned Stable Diffusion in Lung Cancer Histopathology Classification, ICICyTA 2026 (Best Paper Award); no disponible enlace directo en la información proporcionada
- Libro de estilo de la licencia: https://huggingface.co/Pearlyaradja/Pearlyaradja-LungLoRA (la licencia CreativeML OpenRAIL-M se adjunta en el repositorio)
