# sebast242/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3-S-STRATA

## Resumen

Muse-Glimmer 1.5 30B GSQ-RCO IQ3_S (ShaetherLm Kit for Strata on Windows) es la ficha de despliegue que publica el usuario sebast242 para ejecutar en Windows el modelo Meta Muse-Glimmer 1.5 30B en su cuantizacion GSQ-RCO IQ3_S, originalmente publicada por ISTA-DASLab. Es un modelo denso de 30.000 millones de parametros orientado a razonamiento, generacion de codigo y conversaciones largas, empaquetado como GGUF de 13,44 GB (3,24 bits por peso) que cabe en una GPU de 16 GB de VRAM.

El repositorio no contiene pesos: solo aporta el instalador, la configuracion del servidor local y la documentacion para conectar el cliente ShaetherLm a un endpoint compatible con la API de OpenAI en `http://127.0.0.1:8197/v1`. El runtime empleado es Strata 0.2.41 con CUDA 13, con un kit v1.0 de solo texto y modo de razonamiento DFlash-2 Auto.

Su relevancia es practica: permite ejecutar un modelo de 30B con cuantizacion agresiva en un entorno Windows de consumo (16 GB de VRAM y 32 GB de RAM) manteniendo, segun las mediciones publicadas por ISTA-DASLab, un 98,8 % de la calidad relativa del modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Dense 30B) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (contexto inicial del kit) |
| Tipos de cuantizacion | GGUF IQ3_S (3,24 bpw) bajo esquema GSQ-RCO |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio; el modelo original y la cuantizacion upstream se declaran Apache 2.0; Strata es MIT |
| Formato de pesos | GGUF (pesos descargados desde ISTA-DASLab, no alojados en este repositorio) |

Datos adicionales del kit: peso de los ficheros 13,44 GB; runtime Strata 0.2.41, Control / Glimmer 0.1.93, CUDA 13; kit v1.0, solo texto, DFlash-2 Auto; hardware recomendado 16 GB de VRAM NVIDIA, 32 GB de RAM y 25 GB de SSD libre; identificador de modelo en el endpoint `glimmer-gsq-rco-iq3_s`.

## Arquitectura y entrenamiento

La informacion disponible solo indica que se trata de un modelo denso de 30B, en contraposicion a una arquitectura MoE. No se detallan en la documentacion del repositorio el tipo de atencion, el numero de capas, las dimensiones ocultas ni si emplea atencion lineal o decodificacion especulativa.

Tampoco se publican en esta ficha el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o aprendizaje por refuerzo. El unico dato de proceso disponible es que las evaluaciones citadas corresponden a un modo de razonamiento de esfuerzo XHigh ("XHigh reasoning"), lo que implica un ajuste orientado a razonamiento extendido con etiquetas think.

La innovacion tecnica destacable desde el punto de vista de despliegue es la cuantizacion GSQ-RCO en formato GGUF con esquema IQ3_S a 3,24 bits por peso, que reduce un modelo de 30B a 13,44 GB y permite inferencia local en GPU de consumo con una perdida media de calidad del 1,2 % frente a BF16 segun las mediciones upstream.

## Capacidades

- Generacion de texto y razonamiento complejo con modo de razonamiento extendido (XHigh reasoning, etiquetas think).
- Generacion y resolucion de codigo, respaldada por los resultados de LiveCodeBench v6 publicados.
- Razonamiento matematico de competicion (evaluado en AIME25).
- Razonamiento cientifico de nivel avanzado (evaluado en GPQA-Diamond).
- Conversaciones largas: el kit configura un contexto inicial de 32.768 tokens, apto para sesiones multi-turno extensas.
- Modo DFlash-2 Auto para gestionar automaticamente el nivel de razonamiento.
- Exposicion como servidor local compatible con API de OpenAI (`/v1`), lo que habilita clientes y agentes externos.
- Capacidades de vision, audio y tool calling: no disponible en la informacion publicada en esta ficha.
- Soporte multilingue: no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 99,38 en AIME25 en modo XHigh, por lo que es adecuado para resolver problemas de competicion y verificar demostraciones paso a paso de forma local, sin depender de API externa.
- Generacion de codigo en desarrollo local: con 90,29 en LiveCodeBench v6, sirve para completar funciones, refactorizar y depurar en un flujo de trabajo sobre Windows, exponiendo el servidor en `http://127.0.0.1:8197/v1` para integrarlo en editores compatibles con la API de OpenAI.
- Analisis cientifico y tecnico: el 88,72 en GPQA-Diamond permite usar el modelo como apoyo en preguntas de fisica, quimica y biologia de nivel posgrado en un portatil o estacion de trabajo con GPU de 16 GB.
- Conversaciones largas de analisis documental: el contexto de 32.768 tokens permite mantener hilos extensos con multiples documentos y conservar coherencia entre turnos sin recortar historial.
- Agentes locales orquestados desde ShaetherLm: el kit integra el modelo en un espacio de trabajo con herramientas, voz y memoria; el endpoint compatible con OpenAI permite que un agente lance subtareas sincronas contra el modelo local.
- Prototipado offline y privacidad de datos: al ejecutarse integramente en local (pesos GGUF de 13,44 GB, CUDA 13), es adecuado para entornos con requisitos de confidencialidad donde no se admite enviar prompts a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el kit descarga los GGUF originales de ISTA-DASLab y permite medir la degradacion a 3,24 bpw frente al modelo BF16 en un mismo equipo.

## Benchmarks y rendimiento

Resultados publicados por ISTA-DASLab en el repositorio de la cuantizacion GSQ-RCO GGUF (razonamiento XHigh). Son mediciones upstream de calidad, no de velocidad local.

| Benchmark | Resultado |
|---|---:|
| AIME25 | 99,38 |
| GPQA-Diamond | 88,72 |
| LiveCodeBench v6 | 90,29 |
| Media relativa frente a BF16 | 98,8 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni medidas locales de latencia o throughput en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 14 y 16 GB con la cuantizacion IQ3_S (3,24 bpw, 13,44 GB de pesos) mas el margen para la cache KV con contexto de 32.768 tokens.
- Requisitos recomendados por el autor: 16 GB de VRAM NVIDIA, 32 GB de RAM de sistema y 25 GB de SSD libre.
- GPU recomendadas: cualquier NVIDIA con 16 GB de VRAM o mas soportada por CUDA 13 (clase RTX 4080/4090/5080, A4000/A5000, A100 o H100, estas ultimas con holgura sobrada). GPUs de 12 GB o menos no son suficientes para el contexto configurado por defecto.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas; con menos VRAM habria que reducir el contexto o descargar capas a CPU, con impacto fuerte en latencia.
- Opciones de despliegue: Strata 0.2.41 como runtime principal del kit (Glimmer 0.1.93); inferencia posibles con cualquier runtime que cargue GGUF IQ3_S, como llama.cpp u Ollama, y servidores compatibles con la API de OpenAI como cliente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Muse-Glimmer 1.5 30B GSQ-RCO IQ3_S (kit Windows) | 30B denso | 32.768 tokens en el kit | GGUF IQ3_S, 13,44 GB | no disponible en el repositorio; upstream Apache 2.0 | Hugging Face + kit en GitHub |
| Muse-Glimmer 1.5 30B GSQ-RCO GGUF (ISTA-DASLab) | 30B denso | no disponible | GGUF GSQ-RCO | Apache 2.0 | Hugging Face |
| Meta Muse-Glimmer 1.5 30B (original) | 30B denso | no disponible | pesos originales (BF16) | Apache 2.0 | Hugging Face |

El repositorio de sebast242 es una capa de integracion para Windows sobre el GGUF de ISTA-DASLab, con anadido de instalador y servidor local; no un modelo distinto. Los datos de contexto y rendimiento del modelo original en BF16 no se detallan en la informacion disponible, salvo la referencia de que la cuantizacion IQ3_S conserva el 98,8 % de su calidad.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: solo el kit de instalacion y documentacion. Cualquier uso requiere descargar los GGUF originales desde ISTA-DASLab.
- La cuantizacion IQ3_S a 3,24 bpw introduce degradacion mensurable: se declara una media del 98,8 % respecto a BF16, es decir, algo mas de un 1 % de perdida, que puede notarse en tareas de codigo y matematicas de mayor dificultad.
- La licencia del propio repositorio figura como no disponible; el autor remite a las condiciones upstream (Apache 2.0 para el modelo y la cuantizacion, MIT para Strata) y recomienda consultar sus avisos de uso. Verificar esas condiciones antes de un uso comercial.
- Se trata de una integracion independiente, no oficial de Meta ni de ISTA-DASLab, sin soporte ni garantia de esos proyectos.
- No se publican datos sobre sesgos, idiomas soportados ni comportamiento en lenguas distintas del ingles; el uso en castellano no esta verificado.
- Riesgo de alucinacion inherente a un modelo generativo de 30B; el modo de razonamiento XHigh aumenta el coste de tokens por respuesta sin eliminar ese riesgo.
- Requisito minimo de 16 GB de VRAM para el contexto de 32.768 tokens configurado; en hardware inferior hay que reducir contexto o descargar capas, con degradacion de rendimiento.
- La ficha que se comenta no documenta tool calling, vision ni audio; si se necesitan, hay que verificar la documentacion del modelo original.
- El proyecto tiene 0 descargas y 0 likes en el momento de redactar la ficha, por lo que no existe evidencia de comunidad ni de pruebas independientes del kit.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebast242/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3-S-STRATA
- Kit para Windows en GitHub: https://github.com/sebast242-creator/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-Strata-for-Windows
- Espacio ShaetherLm: https://huggingface.co/spaces/sebast242/ShaetherLm
- Modelo original Meta Muse-Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion GSQ-RCO GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Runtime Strata: https://github.com/Niko1221/Strata
- Repositorio GitHub de ShaetherLm: https://github.com/sebast242-creator/ShaetherLm
