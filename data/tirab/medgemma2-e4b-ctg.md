# tirab/medgemma2-e4b-ctg

## Resumen

MedGemma 2 E4B-CTG es un ajuste fino multimodal de `google/medgemma-2-E4B-it` orientado a la interpretacion de cardiotocografias (CTG) y al triaje obstetrico segun las guias FIGO 2015 y NICE NG229. Lo desarrolla Avi Barit, del Departamento de Obstetricia y Ginecologia de la Universidad de Witwatersrand (Johannesburgo), y se distribuye como pesos completos bfloat16 fusionados en SafeTensors (15 GB). El modelo parte de la arquitectura Gemma 4 multimodal, con 8.010 millones de parametros totales y aproximadamente 4.000 millones activos por token.

El problema que aborda es concreto: la lectura de tiras de CTG de 30 minutos y la clasificacion en tres categorias (Normal, Suspicious, Pathological) con una recomendacion de acuidad de triaje en cuatro niveles. El ajuste se realizo con QLoRA sobre 259 capas lineales del backbone de lenguaje y del proyector multimodal, con 69.869.568 parametros entrenables (0,87 % del total), dos epocas y 414 pasos sobre una NVIDIA L4, y posterior fusion a BF16.

Es relevante ahora porque demuestra que un modelo fundacional medico abierto puede adaptarse a una tarea clinica estrecha con un presupuesto de computo modesto y obtener una sensibilidad del 100 % en cribado de anomalias sobre un conjunto de prueba con separacion estricta por paciente. El autor publica ademas una cuantizacion MLX de 4 bits (4,8 GB) para Apple Silicon y un front-end optico de 1,96 MB para fotografiar tiras en papel desde el movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 multimodal (transformer decoder con proyector multimodal) |
| Parametros totales | 7.941.100.874 (8.010 M segun model card) |
| Parametros activos | Aproximadamente 4.000 M (arquitectura E4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); MLX 4 bits en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Health AI Developer Foundations (HAI-DEF), terminos de Google |
| Formato de pesos | safetensors (BF16 fusionado); MLX en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 multimodal de `google/medgemma-2-E4B-it`: un decoder transformer con proyector de imagen a tokens de texto, disenado para entrada image-text-to-text. El ajuste fino se aplico mediante QLoRA con rango 32, alpha 64 y dropout 0,05 sobre 259 capas `torch.nn.Linear` y `Linear4bit` repartidas entre el backbone de lenguaje y el proyector multimodal, lo que dejo 69.869.568 parametros entrenables (0,87 %). El entrenamiento se ejecuto durante dos epocas y 414 pasos en una NVIDIA L4, y los adaptadores se fusionaron de vuelta a SafeTensors BF16 completos.

Los datos proceden de 23.737 registros de CTG de acceso abierto (JNU-CTG, CTU-UHB, FHRMA y UCI), armonizados en 4.097 ventanas multimodales de 30 minutos con separacion estricta por embarazo y balance 1:1:1 de clases (3.304 de entrenamiento, 409 de validacion, 384 de prueba). Se excluyeron de forma permanente 12 partos intraparto de CTU-UHB con pH de cordon entre 6,87 y 7,38, que se reservaron como conjunto de ablacion controlada. La perdida de validacion sobre 409 madres no vistas descendio de forma monotona (0,00378, 0,00313 y 0,00252). No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Interpretacion de tiras de CTG de 30 minutos en formato europeo/britanico de 1 cm/min, con clasificacion FIGO 2015 / NICE NG229 en tres clases.
- Salida estructurada en JSON con `figo_nice_classification` y `triage_acuity` (L1_STAT_Immediate, L2_Emergent_10min, L3_Urgent_30min, L4_Low_Acuity_Routine).
- Razonamiento clinico textual previo a la salida estructurada, con justificacion basada en las guias citadas.
- Estimacion de la linea base de frecuencia cardiaca fetal (FHR) con error absoluto medio de 0,67 bpm en el conjunto de ablacion.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Capacidad de abtencion verificada mediante puerta TLA+ en el front-end optico asociado, no en el modelo principal.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Triaje obstetrico asistido en entornos con recursos limitados: el modelo clasifica una tira de CTG en Normal, Suspicious o Pathological y sugiere un nivel de acuidad, lo que permite priorizar la revision por parte del obstetra de guardia cuando la carga asistencial es alta.
- Prototipado de sistemas de decision clinica con humano en el bucle: la salida JSON estructurada se integra directamente en un sistema de historia clinica electronica para generar alertas revisables, sin sustituir el juicio bedside.
- Formacion y simulacion medica: los residentes pueden contrastar su lectura de tiras historicas con la clasificacion del modelo y la justificacion FIGO/NICE que genera, como herramienta docente.
- Investigacion en cribado de sufrimiento fetal: el modelo sirve como baseline reproducible para comparar nuevas tecnicas de analisis de CTG, dado que el autor publica la particion train/val/test y el conjunto de ablacion con pH de cordon.
- Despliegue en portatiles Apple Silicon: la cuantizacion MLX 4 bits (4,8 GB) permite ejecutar la inferencia de forma completamente offline en un MacBook, util para entornos sin conectividad o con requisitos de privacidad estrictos.
- Digitalizacion de tiras en papel desde el movil: combinado con el front-end `ctg-photo-unet-mlx` (1,96 MB), el sistema rectifica paneles curvos, calibra el plegado en Z y aplica una puerta de abtencion verificada antes de pasar la imagen al modelo de lenguaje.
- Auditoria retrospectiva de partos: el modelo puede reclasificar tiras archivadas y senalar casos etiquetados como normales que cumplen criterios de sospecha, para revision de calidad interna.

## Benchmarks y rendimiento

Conjunto de prueba con madres no vistas (n = 60, 20 por clase, sin solapamiento de pacientes), salida cruda del modelo:

| Metrica | MedGemma 2 E4B-CTG | IC 95 % Clopper-Pearson |
|---|---|---|
| Exactitud 3 clases | 88,3 % (53/60); 89,8 % (53/59) sin truncamiento | 77,4-95,2 % |
| Kappa de Cohen ponderada cuadratica | 0,92 (kappa sin ponderar 0,85) | no disponible |
| Sensibilidad de cribado de anomalias | 100,0 % (40/40) | 91,2-100,0 % |
| Recall exacto de patologico / PPV | 80,0 % (16/20) / 100,0 % (16/16) | 56,3-94,3 % |
| Recall de sospechoso | 95,0 % (19/20) | 75,1-99,9 % |
| Especificidad de normal | 90,0 % (18/20) | 68,3-98,8 % |

Ablacion sobre 12 tiras intraparto de CTU-UHB con pH de cordon entre 6,87 y 7,38:

| Configuracion | Exactitud 3 clases | Recall patologico (pH 6,87-7,02) | Sensibilidad de anomalias | MAE de FHR basal |
|---|---|---|---|---|
| Exp A: MedGemma 2 E4B sin ajustar (solo imagen) | 41,7 % (5/12) | 0/4 (0 %) | 50,0 % (4/8) | 6,33 bpm |
| Exp B: sin ajustar + digitalizador PNG sin puente | 66,7 % (8/12) | 1/4 (25 %) | 100,0 % (8/8) | 0,67 bpm |
| Exp C: MedGemma 2 E4B-CTG (crudo) | 100,0 % (12/12); Cochran Q = 9,25, p = 0,0098 | 4/4 (100 %) | 100,0 % (8/8) | 0,67 bpm; Wilcoxon p = 0,0020 |

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para secuencias cortas y 40 GB o mas para contextos largos.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento), A100 40/80 GB, H100, RTX 4090 (24 GB, ajustada para BF16 con `device_map="auto"`), RTX A6000.
- GPU de consumo: cabe en RTX 4090 y en RTX 3090 con BF16 si se limita la longitud de secuencia; en GPUs de 12-16 GB es necesario cuantizar.
- Apple Silicon: la cuantizacion MLX 4 bits ocupa 4,8 GB y esta pensada para MacBook con memoria unificada de 16 GB o superior.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`; MLX para Apple Silicon. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B-CTG (este) | 8.010 M totales / ~4.000 M activos | no disponible | CTG FIGO/NICE, multimodal | HAI-DEF | Hugging Face, BF16 y MLX 4 bits |
| google/medgemma-2-E4B-it | 8.010 M totales / ~4.000 M activos | no disponible | Fundacional medico multimodal | HAI-DEF | Hugging Face |
| MedGemma 2 E4B sin ajustar (Exp A del autor) | 8.010 M totales / ~4.000 M activos | no disponible | Uso general medico; 41,7 % de exactitud en CTG | HAI-DEF | Hugging Face |

No se dispone de datos publicados de otros modelos especializados en CTG comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico autorizado: el autor lo restringe a investigacion, simulacion educativa y prototipado de apoyo a la decision con humano en el bucle. No debe usarse como herramienta diagnostica autonoma.
- Solo admite ingles como idioma; no se ha validado en otros idiomas ni en poblaciones fuera de los conjuntos de datos de origen.
- El conjunto de prueba con madres no vistas es pequeno (n = 60), con intervalos de confianza amplios en varias metricas (por ejemplo, recall patologico entre 56,3 % y 94,3 %).
- El conjunto de ablacion tiene solo 12 casos, lo que limita la potencia estadistica de las comparaciones (Cochran Q con p = 0,0098).
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinaciones fuera de la tarea CTG; el modelo podria generar justificaciones clinicas verosimiles pero incorrectas.
- Sesgos conocidos: no disponibles; los datasets de origen (JNU-CTG, CTU-UHB, FHRMA, UCI) proceden de poblaciones y practicas obstetricas concretas y pueden no generalizar.
- Dependencia del formato de entrada: el modelo esta ajustado para tiras renderizadas digitales a 1 cm/min; las fotografias de movil requieren el front-end optico `ctg-photo-unet-mlx` con rectificacion y calibracion, y el autor advierte de la diferencia entre tiras renderizadas y fotos.
- Restricciones de licencia: los terminos HAI-DEF de Google pueden limitar el uso comercial; es necesario revisarlos antes de cualquier despliegue en produccion.
- El autor cuarentena 12 partos de CTU-UHB para la ablacion, lo que reduce el corpus disponible para entrenamiento y prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/medgemma2-e4b-ctg
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Cuantizacion MLX 4 bits: https://huggingface.co/tirab/medgemma2-e4b-ctg-mlx-4bit
- Front-end optico para fotografia de CTG: https://huggingface.co/tirab/ctg-photo-unet-mlx
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- ORCID del autor: https://orcid.org/0009-0007-2967-4825
