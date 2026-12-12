# simaai/Gemma-4-E4B-it-parking-assist-LoRA

## Resumen

Gemma-4-E4B-it-parking-assist-LoRA es un adaptador PEFT de tipo LoRA desarrollado por SiMa.ai para el modelo base google/gemma-4-E4B-it. Su proposito concreto es la comprension de escenas de aparcamiento (parking-scene understanding) dentro de la aplicacion Palette IVI, un sistema de infoentretenimiento vehicular. El repositorio contiene unicamente los pesos del adaptador, no un checkpoint base ni un despliegue ejecutable de Modalix.

El adaptador tiene rango 16 y alpha 32, y ataca explicitamente 258 modulos de atencion y MLP del componente de lenguaje. Se selecciono el checkpoint de entrenamiento en el paso 342. El modelo base emplea el codificador nativo gemma4_vision (16 capas, tamano oculto 768, patch size 16), en lugar del codificador SigLIP448 de demos anteriores.

La relevancia de esta ficha es acotada: se trata de un artefacto de evaluacion para un pipeline de compilacion hardware-especifico (LLiMa sobre Modalix), no de un modelo de proposito general. La model card advierte explicitamente de que no es software de control vehicular critico para la seguridad ni una version firmada para cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Gemma 4 con codificador gemma4_vision |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens maximos en la compilacion historica |
| Tipos de cuantizacion | En despliegue compilado: BF16 (vision), INT8 pesos + BF16 activaciones (prefill/grupo de lenguaje), INT4 pesos + BF16 activaciones (decode de lenguaje) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Modulos objetivo | 258 modulos de atencion y MLP de lenguaje |
| Checkpoint de entrenamiento | paso 342 |
| Revision del modelo base | ee0ef6023621cff504d758262d4e04895a5af4a2 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un modelo multimodal que combina un codificador de vision nativo gemma4_vision (16 capas, hidden size 768, patch size 16) con un componente de lenguaje transformer. El LoRA se limita a las ramas de lenguaje: 258 modulos de atencion y MLP estan explicitamente seleccionados como objetivo, con rango 16 y alpha 32. La vision permanece congelada (LoRA deshabilitado en ese componente durante la compilacion).

El entrenamiento se realizo con una politica de preprocesado de imagen concreta: las imagenes se estiran a 288 de alto por 864 de ancho usando OpenCV INTER_CUBIC, sin padding. La compilacion historica de Modalix parte de pesos originales FP/BF16, no de un checkpoint GPTQ pre-cuantizado, y aplica una politica LLiMa diferenciada por componente (vision en BF16, prefill de lenguaje con pesos INT8 y decode con pesos INT4). No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Comprension de escenas de aparcamiento: identificacion y conteo de plazas de aparcamiento en imagenes, orientada a la aplicacion Palette IVI.
- Generacion de comandos estructurados: produce envoltorios JSON validos (50/50 en la evaluacion de aplicacion).
- Conversacion multi-turno: soporta turnos de seguimiento (12/12 en la evaluacion).
- Procesamiento multimodal: entrada de imagen junto con texto, mediante el codificador gemma4_vision.
- Integracion en pipelines de compilacion LLiMa sobre hardware Modalix.
- Capacidades generales del modelo base (generacion de texto, razonamiento, codigo) potencialmente disponibles, aunque no evaluadas en este adaptador.

## Casos de uso

- Asistencia al aparcamiento en cabina: el adaptador interpreta la imagen de la camara y genera comandos o respuestas en JSON para el sistema de infoentretenimiento, aprovechando el envoltorio estructurado validado en la evaluacion.
- Conteo de plazas libres en parkings: dado que las etiquetas cubren solo un subconjunto de las plazas visibles, es adecuado para estimaciones por zona mas que para recuentos de escena completa.
- Dialogo de seguimiento con el conductor: los 12/12 turnos de seguimiento validos indican que puede mantener conversaciones multi-turno sobre la escena de aparcamiento.
- Prototipado de funciones IVI en hardware Modalix: sirve como adaptador de referencia para validar el pipeline de compilacion LLiMa con soporte LoRA.
- Evaluacion de preprocesado de imagen en produccion: util para verificar que las dimensiones 288x864 y el remuestreo INTER_CUBIC se preservan en el runtime desplegado.
- Investigacion de cuantizacion mixta: el despliegue combina INT8 en prefill e INT4 en decode, lo que lo convierte en un caso de estudio para tecnicas de cuantizacion por fase.

## Benchmarks y rendimiento

Evaluacion a nivel de aplicacion realizada el 1 de diciembre de 2026 sobre un Modalix de 32 GB con Platform 3.0.0 y Neat/LLiMa/PyNeat 0.6.1. Los resultados son del sistema completo, no una medida aislada de la mejora aportada por el LoRA.

| Metrica | Resultado |
|---|---|
| Coincidencias estrictas de comando | 45/50 |
| Envoltorios JSON validos | 50/50 |
| Turnos de seguimiento validos | 12/12 |
| TTFT mediano del modelo | 0,418 s |
| Tiempo completo de respuesta del backend | 1,065 s |
| Latencia de la primera peticion | 4,430 s |

La evaluacion se realizo en una unica pasada secuencial con temperatura 0. No son medidas de latencia voz-a-audio e incluyen comportamiento de cache en caliente. No se proporcionan resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma independiente; el despliegue de referencia se ejecuto en un Modalix de 32 GB.
- GPU recomendadas: hardware Modalix con Platform 3.0.0 y Neat/LLiMa/PyNeat 0.6.1 (entorno validado). Otras GPU no estan cualificadas en la informacion disponible.
- Cabe en GPU de consumo: no disponible; el adaptador requiere el checkpoint base completo, cuyo tamano no se especifica.
- Opciones de despliegue: compilacion LLiMa con `--lora_name parking_assist --lora_path /path/to/parking_assist` y una configuracion de compilacion compatible con LoRA. Esas flags por si solas no constituyen una receta completa de compilacion.
- Latencia: TTFT mediano de 0,418 s y respuesta completa de 1,065 s en el entorno de referencia; primera peticion de 4,430 s.
- El funcionamiento en 16 GB y con Platform 3.0.1 / Neat 0.6.2 no esta cualificado por estos resultados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para comprension de escenas de aparcamiento sobre Gemma 4) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El repositorio contiene solo pesos de adaptador: no es un checkpoint base ni un despliegue ejecutable de Modalix.
- No es software de control vehicular critico para la seguridad ni una version firmada para cliente; es una release de evaluacion.
- El conteo de plazas es sensible al prompt y las etiquetas existentes cubren solo un subconjunto de las plazas visibles, por lo que no se reclama ninguna precision de escena completa.
- La equivalencia de pixeles entre runtime y entrenamiento quedo marcada como NOT_CHECKED; coincidir en dimensiones no garantiza un preprocesado identico. Deben preservarse los ajustes del procesador desplegado.
- La precision de embeddings y de la cache KV no esta verificada de forma independiente.
- La compilacion basada en GPTQ no ha sido cualificada con este adaptador.
- No se debe sustituir el modelo base ni usar un checkpoint cuantizado diferente sin validacion.
- Los pesos fuente y los tensores del adaptador compilado son artefactos distintos.
- Se produjo un timeout inicial de MLA del modelo base cuyo origen sigue sin resolverse.
- Las metricas de latencia incluyen comportamiento de cache y no son medidas de latencia voz-a-audio; los modelos de voz no se cargaron en la auditoria.
- Licencia no disponible: no puede confirmarse el uso comercial.
- Idiomas soportados no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/simaai/Gemma-4-E4B-it-parking-assist-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio PEFT: https://github.com/huggingface/peft
- No se han encontrado en la informacion disponible papers, blogs, repos de codigo ni demos adicionales.
