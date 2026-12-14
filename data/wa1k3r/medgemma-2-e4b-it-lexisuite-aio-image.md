# Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image

## Resumen

Este repositorio no contiene un modelo nuevo, sino una imagen de sistema completa lista para arrancar desde un USB que integra MedGemma 2 E4B (modelo base de Google, `google/medgemma-2-E4B-it`) junto con su codificador de imagen, el motor de inferencia LexiEngine, el panel de control LexiPanel, el sistema operativo LexiOS y el agente LexiAgent, todo desarrollado en Rust por el autor Wa1k3r. El objetivo es ejecutar un modelo medico multimodal localmente en una tarjeta Radeon RDNA3 (probado en una RX 7900 XTX de 24 GB) mediante Vulkan, sin depender de servicios en la nube ni de instalaciones complejas.

El modelo subyacente, MedGemma 2 E4B, es un modelo de la familia Gemma 4 orientado a aplicaciones sanitarias, con capacidades de texto e imagen (pipeline `image-text-to-text`). En esta distribucion se ofrece cuantizado a Q4_K_M en formato GGUF (5.538.381.888 bytes) y acompanado de un codificador visual en bf16 (338.740.128 bytes), ambos verificados por checksum tras la construccion de la imagen.

La relevancia de esta publicacion es practica: demuestra un despliegue de extremo a extremo de un LLM medico multimodal sobre hardware de consumo AMD, con arranque seguro (Secure Boot), servidor HTTPS autogenerado y soporte de tool calling. No obstante, se trata de una imagen en estado de desarrollo y el modelo no esta autorizado para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con codificador de vision; no se detalla la configuracion interna |
| Parametros totales | No disponible (la nomenclatura E4B sugiere ~4B efectivos, no confirmado en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como cifra oficial; en pruebas se respondieron prompts de hasta 48.368 tokens |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; bf16 para el codificador de vision |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Health AI Developer Foundations (Google), licencia `other` |
| Formato de pesos | GGUF (modelo y mmproj), empaquetados dentro de una imagen de disco `.img.xz` |
| Tamano del modelo | 5.538.381.888 bytes (LLM Q4_K_M) + 338.740.128 bytes (vision bf16) |
| Tamano del repositorio | 19,0 GB |
| Pipeline | image-text-to-text |
| Libreria | gguf |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se detalla es la arquitectura del sistema de despliegue: LexiSuite esta escrito integramente en Rust y se compone de LexiEngine (motor de inferencia), LexiPanel (panel de control con servidor HTTPS propio), LexiOS (sistema operativo de appliance arrancable desde USB), LexiKernel (kernel disenado en torno a la inferencia) y LexiAgent (agente de IA). La inferencia se ejecuta sobre Vulkan en GPUs RDNA3 de AMD.

El modelo se distribuye como GGUF cuantizado Q4_K_M, con un codificador visual separado en bf16 que se carga mediante el flag `--mmproj`. La vision esta desactivada por defecto y se habilita con la variable de entorno `LEXI_GEMMA4_VISION=1`. La imagen incorpora un certificado de desarrollo para Secure Boot y el panel genera su propio certificado TLS, cuya huella se muestra en pantalla para verificacion manual.

## Capacidades

- Generacion de texto en ingles y razonamiento sobre contenido medico.
- Comprension de imagenes (PNG y JPEG) mediante el codificador visual, tanto adjuntas en el chat como enviadas como data URL `image_url` al endpoint `/v1/chat/completions`.
- Tool calling: las llamadas a herramientas se devuelven como llamadas estructuradas.
- API compatible con el formato de chat completions de OpenAI (`/v1/chat/completions`).
- Ejecucion local completa sobre GPU AMD RDNA3 mediante Vulkan.
- Servidor HTTPS integrado con certificado autogenerado y verificacion por huella.
- Arranque desde USB con soporte de Secure Boot (certificado de desarrollo).
- Instalacion del panel sobre un sistema Linux existente mediante el instalador del stick.
- Monitor de sistema en el panel de control.
- No se documentan capacidades de audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Evaluacion de modelos medicos multimodales en local: un investigador puede arrancar la imagen en una RX 7900 XTX y probar MedGemma 2 E4B con imagenes medicas sin configurar CUDA, Python ni dependencias, gracias al motor Vulkan incluido.
- Prototipado de asistentes clinicos de triaje: el modelo puede procesar texto e imagenes en una misma conversacion y devolver respuestas estructuradas, util para validar flujos antes de integrarlos en un producto sanitario.
- Demostraciones en entornos sin conectividad: al ser una imagen USB autocontenida, permite llevar un LLM medico a ferias, aulas o entornos aislados donde no se puede descargar software.
- Integracion en pipelines con tool calling: el soporte de llamadas estructuradas permite conectar el modelo a funciones externas (calculadoras clinicas, bases de datos de referencia) a traves del endpoint compatible con OpenAI.
- Desarrollo de agentes medicos multi-paso: LexiAgent y el soporte de tool calling permiten construir flujos de razonamiento encadenado sobre historiales y estudios de imagen.
- Validacion de hardware AMD para inferencia: sirve como banco de pruebas reproducible para medir rendimiento de modelos GGUF multimodales en RDNA3 con Vulkan frente a alternativas CUDA.
- Formacion y docencia: el arranque desde USB con verificacion de checksum y Secure Boot facilita distribuir un entorno identico a varios alumnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son las pruebas funcionales del autor sobre una RX 7900 XTX (24 GB) con el binario del motor incluido en la imagen:

| Prueba | Resultado |
|---|---|
| Solicitudes de prueba respondidas | 62 de 62 |
| Respuestas identicas a la imagen de version `ad31b74` | 62 de 62 |
| Longitud maxima de prompt respondida | 48.368 tokens |
| Tool calling | devuelto como llamadas estructuradas |
| Comprobaciones de arranque en VM | 9 de 9 superadas (10 de diciembre de 2026) |

No se proporcionan cifras de latencia ni de throughput (tokens por segundo).

## Requisitos de hardware

- VRAM estimada: el modelo Q4_K_M ocupa unos 5,5 GB y el codificador visual bf16 unos 0,34 GB; con overhead del motor y cache KV, se recomienda al menos 8-12 GB de VRAM, aunque la cifra exacta no esta documentada.
- GPU probada: AMD Radeon RX 7900 XTX (24 GB, RDNA3) mediante Vulkan.
- Compatibilidad declarada: GPUs Radeon RDNA3 con Vulkan; no se menciona soporte para NVIDIA ni para GPUs integradas.
- Almacenamiento: stick USB de 16 GB o mas (la imagen descomprimida ocupa 11.676.942.336 bytes).
- Despliegue: sistema propio LexiSuite (LexiEngine + LexiPanel) arrancando desde USB o instalado en disco Linux; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada. La siguiente tabla recoge solo los datos verificables del modelo base frente a la variante empaquetada; las filas de rendimiento quedan como no disponibles.

| Aspecto | MedGemma 2 E4B (base, Google) | Esta distribucion (Wa1k3r) |
|---|---|---|
| Parametros | No disponible | No disponible |
| Contexto | No disponible | No disponible (probado hasta 48.368 tokens) |
| Cuantizacion | Original sin cuantizar | Q4_K_M + vision bf16 |
| Licencia | Health AI Developer Foundations | Health AI Developer Foundations |
| Despliegue | Requiere stack propio | Imagen USB con motor Vulkan incluido |
| Rendimiento en benchmarks | No disponible | No disponible |

## Limitaciones y advertencias

- No apto para uso clinico: el propio autor indica que la salida no es un diagnostico ni consejo de tratamiento y debe validarse antes de cualquier uso sanitario.
- Licencia restrictiva: se aplican los terminos Health AI Developer Foundations de Google, que condicionan el uso comercial y exigen cumplimiento especifico; revisar antes de desplegar.
- Solo ingles: el modelo no declara soporte de castellano ni de otros idiomas.
- Estado de desarrollo: la imagen se etiqueta como `development` y su validacion se limita a nueve comprobaciones de arranque en maquina virtual y a pruebas funcionales en una unica GPU.
- Riesgo de alucinacion inherente a los LLM, agravado en dominio medico donde los errores pueden ser graves.
- Compatibilidad de hardware limitada: probado solo en RX 7900 XTX con Vulkan; otras GPUs RDNA3 o sistemas pueden no funcionar.
- Secure Boot: requiere inscribir un certificado de desarrollo en el firmware o desactivar Secure Boot, lo que reduce la seguridad del sistema.
- Certificado TLS autogenerado: el navegador mostrara una advertencia y la verificacion de la huella es manual, con riesgo de error humano.
- La vision esta desactivada por defecto y requiere configuracion explicita del motor.
- El repositorio es una imagen de disco, no un conjunto de pesos suelto: no se puede cargar directamente en frameworks estandar sin extraer los GGUF de la particion de datos.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Imagen sin modelo: https://huggingface.co/Wa1k3r/LexiSuite
- Notas de version (wiki): https://github.com/W61k3r/LexiSuite-Releases/wiki/Release-Notes
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
