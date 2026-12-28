# Pearlyaradja/Pearlyaradja-LungLoRA

## Resumen

HistoPearl-Diffusion (publicado originalmente como Pearlyaradja-LungLoRA) es un conjunto de adaptadores LoRA para Stable Diffusion 1.5 desarrollados por Muhammad Hanif Pearlyaradja y Rifki Wijaya, orientados a la generacion de parches sinteticos de histopatologia de cancer de pulmon teñidos con H&E. En concreto, generan imagenes de adenocarcinoma (ADC) o carcinoma escamoso (SCC) a partir de prompts de texto, pensadas como datos sinteticos para entrenar y aumentar clasificadores de patologia digital.

El repositorio contiene diez adaptadores (dos por clase, ADC y SCC, en cada una de las cinco particiones de validacion cruzada a nivel de paciente sobre el dataset LungHist700), con rango LoRA 16 y entrenados sobre las capas de atencion del UNet de SD 1.5 con los pesos base congelados. La relevancia actual radica en su uso como herramienta de aumento de datos en un dominio donde los datos etiquetados escasean: el estudio asociado (galardonado con el Best Paper Award en ICICyTA 2026) reporta una mejora de aproximadamente 6 puntos en el recall de ADC al incorporar imagenes sinteticas filtradas por realismo.

Es un modelo de investigacion y docencia, no un sistema de diagnostico: las imagenes no corresponden a pacientes reales y la licencia CreativeML OpenRAIL-M prohibe explicitamente su uso para diagnostico o interpretacion de resultados medicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 1.5 (solo capas de atencion del UNet, pesos base congelados) |
| Parametros totales | No disponible (adaptadores LoRA; rango 16; tamano del repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos LoRA en safetensors; el modelo base admite fp16 y cuantizaciones de la comunidad) |
| Idiomas soportados | No disponible (los prompts de entrenamiento estan en ingles) |
| Licencia | CreativeML OpenRAIL-M (heredada del modelo base) |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors) por adaptador; configuracion en train_config.json |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA de rango 16 aplicados exclusivamente a las capas de atencion del UNet de Stable Diffusion 1.5, manteniendo congelados los pesos base. El entrenamiento empleo el dataset LungHist700 (imagenes ADC y SCC recortadas en parches de 512x512), utilizando unicamente los pacientes de entrenamiento de cada fold; las particiones son a nivel de paciente, de modo que un adaptador del fold k nunca vio los pacientes de validacion ni de test de ese fold. Se entreno un adaptador independiente por clase porque un unico adaptador entrenado con ambas clases ignoraba la palabra de clase en el prompt (la misma semilla producia imagenes casi identicas para ADC y SCC).

Los hiperparametros reportados son: tasa de aprendizaje 1e-4 con 100 pasos de warmup, batch 1 con acumulacion de gradiente 4 (efectivo 4), 1.000 pasos por adaptador, perdida MSE entre el ruido predicho y el real, y precision fp16 con gradient checkpointing en una GPU de portatil de 6 GB. El prompt de entrenamiento y generacion es `H&E stained lung histopathology, {adenocarcinoma | squamous cell carcinoma}, {20x | 40x} magnification`; los adaptadores aprendieron bien la clase pero practicamente ignoran la palabra de magnificacion.

## Capacidades

- Generacion de imagenes text-to-image de parches histopatologicos de pulmon teñidos con H&E, diferenciando adenocarcinoma (ADC) y carcinoma escamoso (SCC) mediante adaptadores separados.
- Control de la clase tumoral a traves de la seleccion del adaptador (fold y clase), no del prompt.
- Generacion reproducible con semilla fija mediante `torch.Generator`.
- Integracion con el ecosistema diffusers (`StableDiffusionPipeline` y planificadores como DPMSolverMultistepScheduler).
- Generacion de datos sinteticos para aumento de datasets de clasificacion (el estudio genero 1.000 imagenes por clase y fold, 10.000 en total).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking ni de capacidades de vision o audio.

## Casos de uso

- Aumento de datos para clasificadores ADC vs SCC: generar miles de parches sinteticos por clase y fold para equilibrar o ampliar cohortes pequenas; el estudio reporta un aumento de ~6 puntos en el recall de ADC al mezclar imagenes sinteticas con reales.
- Investigacion en filtrado de realismo: usar los adaptadores como fuente controlada de imagenes sinteticas para evaluar filtros automaticos (como HistoPearl-Filter) y medir su efecto en el rendimiento downstream.
- Docencia en patologia digital: mostrar ejemplos sinteticos de patrones histologicos de ADC y SCC sin exponer datos de pacientes reales, respetando la restriccion de uso docente del modelo.
- Validacion de pipelines de preprocesado: generar lotes sinteticos con coloracion conocida para probar tecnicas de normalizacion de color o aumento de datos antes de aplicarlas a datos reales.
- Pruebas de infraestructura de generacion: validar despliegues de diffusers o servicios de inferencia text-to-image con un dominio especializado y ligero (adaptadores de ~0,1 GB en total).
- Experimentos de validacion cruzada reproducible: al disponer de adaptadores por fold con particiones a nivel de paciente, se puede replicar el protocolo del estudio eligiendo el fold correspondiente a los datos de evaluacion.
- Generacion de figuras ilustrativas para publicaciones o materiales formativos, siempre que se etiqueten explicitamente como imagenes sinteticas y no se usen con fines clinicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de metricas estandar de generacion. El estudio asociado reporta resultados de clasificacion downstream sobre un cohorte de 45 pacientes:

| Configuracion | Macro-F1 |
|---|---|
| Solo imagenes reales | 0,727 |
| Real + sinteticas filtradas por realismo | 0,765 |

El autor advierte que la ventaja del conjunto filtrado desaparecio tras normalizar los colores de las imagenes sinteticas, que el cohorte es pequeno (45 pacientes) y que la mayor parte de la ganancia provino de un solo fold, por lo que deben leerse como resultados piloto. No se proporcionan resultados de FID, CLIP score ni otras metricas de calidad de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento se realizo en una GPU de portatil con 6 GB usando fp16 y gradient checkpointing; la inferencia con SD 1.5 en fp16 requiere aproximadamente 4-6 GB de VRAM (no se reporta una medicion exacta).
- GPU recomendadas: cualquier GPU NVIDIA con al menos 6 GB de VRAM para SD 1.5 en fp16; el autor no indica modelos concretos.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas (el propio autor entreno en una GPU de portatil de 6 GB).
- Opciones de despliegue: diffusers con `StableDiffusionPipeline` y `load_lora_weights` (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. Existe una demo web sin codigo en https://pearlyaradja-lung-lab.pages.dev.
- Latencia y throughput: no disponibles. La configuracion recomendada usa 25 pasos de inferencia con guidance scale 4,5.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables publicados con los que contrastar parametros, contexto, rendimiento o licencia. Los unicos datos de referencia disponibles son los del propio modelo base:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HistoPearl-Diffusion (este) | LoRA sobre SD 1.5 para histopatologia de pulmon | No disponible (adaptadores rango 16) | No aplica | CreativeML OpenRAIL-M | Hugging Face y demo web |
| Stable Diffusion 1.5 | Text-to-image generalista | No disponible en la informacion | No aplica | CreativeML OpenRAIL-M | Hugging Face |
| Alternativas especializadas en histopatologia | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las imagenes sinteticas tienden a ser mas magenta y saturadas que las laminas reales, y el sesgo es mayor en SCC que en ADC.
- Entrenado con un unico dataset publico (LungHist700) de un solo centro; no se probaron otras tinciones, escaneres ni tipos de tejido.
- Ningun patologo evaluo la calidad de las imagenes generadas.
- Los adaptadores practicamente ignoran la palabra de magnificacion (20x/40x) del prompt.
- Riesgo de alucinacion morfologica: al ser un modelo generativo, puede producir estructuras histologicas no fisiologicas; no se ha cuantificado su tasa de fallos.
- Licencia CreativeML OpenRAIL-M: prohibe explicitamente el uso para diagnostico o interpretacion de resultados medicos; restricciones adicionales de uso derivadas del modelo base.
- Uso declarado por el autor: solo investigacion y docencia; las imagenes no corresponden a pacientes reales.
- Resultados de clasificacion downstream basados en un cohorte pequeno (45 pacientes) y con la mayor parte de la ganancia concentrada en un solo fold; tratar como resultado piloto.
- El modelo no tiene capacidades linguisticas, de razonamiento ni de tool calling; no es apto para tareas fuera de la generacion de imagenes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pearlyaradja/Pearlyaradja-LungLoRA
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Filtro asociado (HistoPearl-Filter): https://huggingface.co/Pearlyaradja/HistoPearl-Filter
- Demo web (Pearlyaradja Lung Lab): https://pearlyaradja-lung-lab.pages.dev
- LinkedIn del autor: https://www.linkedin.com/in/hanif-pearlyaradja/
- Paper (referencia bibliografica en la model card, sin URL): Comparaing Filters for Synthetic Images from LoRA-Tuned Stable Diffusion in Lung Cancer Histopathology Classification, Pearlyaradja y Wijaya, ICICyTA 2026 (Best Paper Award)
- Dataset LungHist700: no se proporciona URL en la informacion disponible
