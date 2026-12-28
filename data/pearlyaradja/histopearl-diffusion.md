# Pearlyaradja/HistoPearl-Diffusion

## Resumen

HistoPearl-Diffusion es un conjunto de diez adaptadores LoRA para Stable Diffusion 1.5, publicados bajo el identificador Pearlyaradja/HistoPearl-Diffusion, que generan parches sinteticos de histopatologia pulmonar con tincion H&E de dos clases tumorales: adenocarcinoma (ADC) y carcinoma escamoso (SCC). Lo desarrolla Muhammad Hanif Pearlyaradja junto a Rifki Wijaya en el marco de un estudio sobre filtros de imagenes sinteticas que obtuvo el Best Paper Award en ICICyTA 2026.

El proposito es aumentar datasets de patologia con imagenes sinteticas de apoyo a la investigacion y la docencia, no el diagnostico clinico. La relevancia practica reside en la validacion experimental que acompania a los pesos: los autores demuestran que anadir imagenes sinteticas a un clasificador ADC-vs-SCC incrementa el recall de ADC en unos 6 puntos porcentuales en un cohorte piloto de 45 pacientes.

Tecnicamente son adaptadores de rango 16 aplicados solo a las capas de atencion del UNet de Stable Diffusion 1.5, con pesos base congelados, entrenados sobre parches de 512x512 procedentes de LungHist700 en 1.000 pasos por adaptador. El repositorio ocupa 0,1 GB y se distribuye con licencia CreativeML OpenRAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 sobre las capas de atencion del UNet de Stable Diffusion 1.5 (el modelo base es un diffusion transformer/UNet con text encoder CLIP); pesos base congelados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen; ventana de texto limitada por CLIP del modelo base) |
| Tipos de cuantizacion | no disponible (adaptadores en safetensors, entrenados en fp16; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (prompts en ingles bajo la plantilla "H&E stained lung histopathology, {adenocarcinoma \| squamous cell carcinoma}, {20x \| 40x} magnification") |
| Licencia | CreativeML OpenRAIL-M (los adaptadores derivan de Stable Diffusion 1.5 y heredan sus restricciones) |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors por adaptador) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 16 insertado unicamente en las capas de atencion del UNet de Stable Diffusion 1.5, con los pesos base congelados. La configuracion de entrenamiento documentada por el autor es: learning rate 1e-4 con 100 pasos de warmup, batch size 1 con acumulacion de gradientes de 4 (lote efectivo 4), 1.000 pasos por adaptador, perdida MSE entre el ruido predicho y el real, precision fp16 con gradient checkpointing en una GPU de portatil de 6 GB.

Los datos provienen de LungHist700 (CC BY 4.0), recortado en parches de 512x512 y dividido en cinco folds a nivel de paciente. Se entrenaron dos adaptadores por fold (ADC y SCC), de modo que la clase se determina por los pesos cargados y no por el prompt: un unico adaptador entrenado con ambas clases ignoraba la palabra de clase y producia imagenes practicamente identicas para ADC y SCC a igual semilla. El prompt de entrenamiento y generacion es "H&E stained lung histopathology, {adenocarcinoma | squamous cell carcinoma}, {20x | 40x} magnification"; segun el autor, los adaptadores aprenden bien la clase pero practicamente ignoran la palabra de magnificacion.

## Capacidades

- Generacion texto-a-imagen de parches histopatologicos H&E de pulmon de 512x512 para oncologia pulmonar.
- Especializacion por clase: cinco adaptadores para adenocarcinoma y cinco para carcinoma escamoso, uno por fold de validacion cruzada.
- Compatibilidad con el pipeline text-to-image de la libreria diffusers mediante load_lora_weights con subcarpeta (fold0/adc, fold1/scc, etc.).
- Prompt en ingles con plantilla controlada; la clase se selecciona por adaptador y no por texto.
- Parametros de generacion recomendados: 25 pasos de inferencia con DPMSolverMultistepScheduler, guidance scale 4.5 y semilla fija reproducible.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de audio, vision de entrada ni soporte de agentes.
- No es un clasificador: la evaluacion de realismo corresponde al modelo separado HistoPearl-Filter.

## Casos de uso

- Aumento de datos para clasificadores de adenocarcinoma y carcinoma escamoso: generar 1.000 imagenes por clase y fold (10.000 en total, como en el estudio) y anadirlas al entrenamiento; el autor reporta un incremento de recall de ADC de unos 6 puntos.
- Validacion de filtros de calidad: servir como fuente controlada de imagenes sinteticas para comparar filtros automaticos de realismo (HistoPearl-Filter) frente a conjuntos reales.
- Docencia en patologia digital: mostrar variabilidad morfologica de ADC y SCC con parches 512x512 etiquetados por adaptador, sin riesgo de exponer datos de pacientes reales.
- Investigacion sobre sesgos de color: los parches sinteticos se inclinan hacia magenta y saturacion (especialmente SCC), lo que permite estudiar normalizacion de tincion y su efecto en metricas de clasificacion.
- Prototipado de pipelines generativos medicos: evaluar el flujo LoRA + Stable Diffusion 1.5 para generacion sintetica en dominios histologicos estrechos antes de escalar a otros tejidos o centros.
- Reproducibilidad de estudios: usar el fold k cuyo conjunto de validacion/test nunca vio el adaptador y las semillas documentadas para replicar los experimentos publicados.
- Pruebas de robustez a procedencia de datos: entrenar un clasificador solo con sintetico y evaluarlo con real para medir domain shift y filtrar imagenes adversas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo generativo de imagenes. El estudio si reporta metricas de clasificacion downstream en un cohorte piloto de 45 pacientes:

| Escenario | Macro-F1 |
|---|---|
| Entrenamiento solo con imagenes reales | 0,727 |
| Real + sintetico con filtro de realismo | 0,765 |
| Real + sintetico tras normalizar color | la ventaja del filtro desaparece (valor exacto no disponible) |

El autor advierte de que la mejora proviene principalmente de un unico fold y que debe leerse como resultado piloto.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento documento se hizo en 6 GB (fp16 con gradient checkpointing); la inferencia del pipeline Stable Diffusion 1.5 completo a fp16 se situa en el rango de 4-6 GB, aunque la cifra exacta no esta publicada.
- GPU recomendadas: RTX 3060 6 GB o superior para inferencia del pipeline base; A100 o H100 solo si se generan lotes grandes.
- Cabe en GPU de consumo: si, cualquier GPU NVIDIA con al menos 6 GB de VRAM puede ejecutar el pipeline en fp16.
- Opciones de despliegue: diffusers con StableDiffusionPipeline y load_lora_weights (metodo documentado); no se documentan pesos GGUF ni soporte de ComfyUI/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajustes de generacion: 25 pasos, guidance scale 4.5; a 7.5 las imagenes resultan demasiado saturadas y magenta.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HistoPearl-Diffusion | LoRA rango 16 sobre SD 1.5 | loRA de pequeno tamano; base SD 1.5 no disponible en cuanto a numero de parametros | no disponible | CreativeML OpenRAIL-M | Hugging Face, 0 descargas, 0 likes |
| Stable Diffusion 1.5 (base) | Generacion texto-a-imagen general | no disponible en la informacion | no disponible | CreativeML OpenRAIL-M | Hugging Face |
| HistoPearl-Filter | Clasificador/filtro de imagenes sinteticas | no disponible | no disponible | no disponible | Hugging Face (Pearlyaradja/HistoPearl-Filter) |

No se dispone en la informacion proporcionada de otros modelos LoRA comparables para histopatologia pulmonar; cualquier comparativa adicional seria no disponible.

## Limitaciones y advertencias

- Las imagenes sinteticas presentan un sesgo de color hacia magenta y saturacion respecto a las laminas reales, mas acusado en SCC que en ADC.
- Entrenado con un unico dataset publico (LungHist700) de un solo centro; no se han probado otras tinciones, escaneres ni tipos de tejido.
- Los adaptadores ignoran practicamente la palabra de magnificacion (20x/40x) del prompt.
- El estudio tiene un cohorte muy pequeno (45 pacientes) y la mejora de rendimiento depende en gran parte de un solo fold.
- Ningun patologo ha valorado ni puntuado las imagenes generadas.
- Uso restringido a investigacion y docencia: las imagenes no corresponden a pacientes reales y no deben emplearse para diagnostico ni para interpretar resultados medicos; la licencia CreativeML OpenRAIL-M del modelo base prohibe ese uso.
- Riesgo de alucinacion morfologica: los parches pueden contener estructuras plausibles pero no reales bioquimicamente, por lo que no deben usarse como referencia anatomopatologica.
- Al ser derivados de Stable Diffusion 1.5 heredan las restricciones de uso de la licencia OpenRAIL-M, incluida la prohibicion de usos clinicos.
- Dos adaptadores distintos generan imagenes de la misma clase segun el fold; es necesario elegir el fold coherente con el conjunto de evaluacion para evitar fuga de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearlyaradja/HistoPearl-Diffusion
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Filtro HistoPearl-Filter: https://huggingface.co/Pearlyaradja/HistoPearl-Filter
- Demo web: https://pearlyaradja-lung-lab.pages.dev
- LinkedIn del autor: https://www.linkedin.com/in/hanif-pearlyaradja/
- Cita del articulo: Pearlyaradja, M. H. y Wijaya, R. (2026), "Comparing Filters for Synthetic Images from LoRA-Tuned Stable Diffusion in Lung Cancer Histopathology Classification", ICICyTA 2026, Best Paper Award.
