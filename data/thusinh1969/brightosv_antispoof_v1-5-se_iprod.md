# thusinh1969/BrightoSV_AntiSpoof_V1.5-SE_iPROD

## Resumen

BrightoSV_AntiSpoof_V1.5-SE_iPROD es un modelo de deteccion de ataques de suplantacion de voz (anti-spoofing) y deepfakes de audio, desarrollado por el usuario thusinh1969 y publicado en Hugging Face bajo acceso restringido. Su funcion es clasificar una muestra de audio como voz genuina o como voz sintetica o reproducida, con el objetivo declarado de servir como capa de seguridad biometrica de grado bancario. Se distribuye como un clasificador de audio basado en PyTorch con pesos tambien exportados a ONNX, lo que facilita su integracion en pipelines de produccion fuera del ecosistema Python.

El modelo se presenta en una edicion especial (Special Edition) e iPROD, orientada a despliegue comercial, y declara soporte multilingue y agnostico al idioma para vietnamita, ingles, chino, aleman, frances, neerlandes, japones y arabe. La model card incluye un segundo componente, un detector de ataques de replay (AntiReplay-V7), que se distribuye como modelo separado dentro del mismo repositorio y sustituye a la version anterior a fecha de 27 de septiembre de 2026.

La relevancia actual del modelo radica en la expansion de deepfakes de voz de alta calidad y en la necesidad de verificacion biometrica en telefonia y banca. El autor declara tasas de error muy bajas (EER del 0,17 % con ventana de 2 segundos y precision del 99,85 %), si bien estos resultados no estan verificados de forma independiente y deben tratarse como cifras declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio basado en WavLM (segun tags del repositorio); detalles de capas y cabecera no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; evaluado con ventanas de audio de 2 s y 4 s |
| Tipos de cuantizacion | no disponible; se distribuyen pesos PyTorch y ONNX |
| Idiomas soportados | vi, en, zh, de, fr, nl, ja, ar (declarado agnostico al idioma) |
| Licencia | other (licencia personalizada; acceso restringido con aceptacion de condiciones) |
| Formato de pesos | PyTorch y ONNX |
| Tamano del repositorio | 4,3 GB |
| Tarea | Clasificacion de audio (anti-spoofing de voz, deteccion de replay) |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo se apoya en WavLM, un transformer preentrenado sobre habla que procesa la forma de onda directamente y produce representaciones robustas frente a ruido y variabilidad de canal. Sobre esa base se anade una cabecera de clasificacion binaria (genuino frente a suplantado), aunque el repositorio no detalla el numero de capas, la dimension oculta ni el mecanismo exacto de agregacion temporal. El sistema se evalua con puertas (gates) de 2 y 4 segundos, lo que sugiere un diseno orientado a decisiones sobre fragmentos cortos de audio en entornos de llamada.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de aumento de datos, ni sobre si se aplicaron tecnicas de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. La model card menciona un componente adicional, AntiReplay-V7, entrenado especificamente para detectar ataques de replay (reproduccion de grabaciones), que se distribuye como modelo separado y sustituye a la version V1 desde el 27 de septiembre de 2026.

## Capacidades

- Deteccion de voz sintetica y deepfakes de audio (anti-spoofing) con salida de decision binaria y puntuacion asociada.
- Deteccion de ataques de replay mediante el modelo complementario AntiReplay-V7 incluido en el repositorio.
- Operacion sobre ventanas cortas de audio (2 s y 4 s), adecuada para verificación en tiempo casi real.
- Soporte multilingue declarado y agnostico al idioma: vietnamita, ingles, chino, aleman, frances, neerlandes, japones y arabe.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un clasificador, no un modelo generativo.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Verificacion biometrica en banca telefonica: el modelo puede actuar como segunda capa de seguridad sobre la autenticacion por voz, rechazando muestras sinteticas antes de validar la identidad del cliente, gracias a su evaluacion en ventanas de 2 y 4 segundos.
- Onboarding remoto de clientes: durante la grabacion de la frase de contrasena, el clasificador filtra intentos de suplantacion con audio generado o reproducido, reduciendo el fraude en la apertura de cuentas.
- Centros de atencion al cliente: integrado en la pasarela de voz, puede marcar llamadas sospechosas en tiempo casi real y derivarlas a revision humana, con el modelo de replay como filtro adicional.
- Prevencion de fraude en pagos por telefono: antes de autorizar una operacion sensible, se valida que la voz del interlocutor no sea sintetica ni una grabacion reutilizada.
- Moderacion de contenido en plataformas de audio: deteccion de clips generados con sintesis de voz para etiquetado o retirada, aprovechando su naturaleza agnostica al idioma.
- Analisis forense de evidencia sonora: uso como indicador preliminar en investigaciones sobre grabaciones manipuladas, siempre acompanado de peritaje humano.
- Integracion en pipelines de seguridad con ONNX: despliegue en servicios de inferencia ligeros o en el borde, sin dependencia de PyTorch, para filtrado previo de audio antes de modelos mas costosos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor | Modelo / componente |
|---|---|---|
| EER (%) con ventana de 2 s | 0,17 | BrightoSV-AntiSpoof-V1.5-Special-Edition |
| EER (%) con ventana de 4 s | 0,22 | BrightoSV-AntiSpoof-V1.5-Special-Edition |
| Precision (%) | 99,85 | BrightoSV-AntiSpoof-V1.5-Special-Edition |
| FRR @ FAR = 0,01 % (%) con ventana de 2 s (LAV-DF) | 1,21 | BrightoSV-AntiSpoof-V1.5-Special-Edition |
| FRR @ FAR = 0,01 % (%) con ventana de 4 s (LAV-DF) | 1,53 | BrightoSV-AntiSpoof-V1.5-Special-Edition |
| FAR desplegado @ 1 en 100 (%) | 1,47 | AntiReplay-V7 |
| FRR desplegado @ 1 en 100 (%) | 4,96 | AntiReplay-V7 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni en benchmarks estandar de anti-spoofing como ASVspoof.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 4,3 GB, por lo que una GPU con 8 GB o mas deberia alojar los pesos en precision completa, aunque no se confirma.
- GPU recomendadas: no disponibles de forma oficial; por el perfil de WavLM y el tamano del repositorio, una RTX 3090, RTX 4090, A10, A100 o H100 serian opciones razonables para inferencia por lotes.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8-16 GB de VRAM, sin datos oficiales de latencia.
- Opciones de despliegue: PyTorch nativo y ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrightoSV_AntiSpoof_V1.5-SE_iPROD | Clasificador anti-spoofing (WavLM) | no disponible | ventanas de 2 s y 4 s | other (acceso restringido) | Hugging Face, gated |
| AASIST | Clasificador anti-spoofing | no disponible | segmentos cortos de audio | codigo abierto (repositorio academico) | publico |
| RawNet2 | Clasificador anti-spoofing end-to-end | no disponible | segmentos cortos de audio | codigo abierto (repositorio academico) | publico |
| WavLM base (fine-tuned para anti-spoofing) | Clasificador sobre WavLM | no disponible | variable | MIT (pesos base) | publico |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparacion cuantitativa fiable con estos modelos.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; deben validarse en el dominio de despliegue antes de usarse en produccion.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face y revisar la licencia personalizada antes de cualquier uso comercial.
- No se documentan sesgos conocidos ni la composicion demografica de los datos de entrenamiento, lo que impide evaluar equidad entre acentos, generos o edades.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si existe riesgo de falsos positivos y falsos negativos; el FRR del 4,96 % en AntiReplay-V7 implica rechazos de usuarios legitimos.
- El rendimiento puede degradarse con audio de baja calidad, ruido, codecs telefonicos o canales no representados en el entrenamiento.
- La ventana de evaluacion es corta (2-4 s); no se documenta comportamiento en audios largos ni en conversaciones completas.
- No se especifican los terminos exactos de la licencia "other"; es imprescindible revisarlos para uso comercial o redistribucion.
- No se documenta el numero de parametros ni los requisitos de hardware, lo que complica la planificacion de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thusinh1969/BrightoSV_AntiSpoof_V1.5-SE_iPROD
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
