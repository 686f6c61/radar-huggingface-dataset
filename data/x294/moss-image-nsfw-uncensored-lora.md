# X294/Moss-image-nsfw-uncensored-lora

## Resumen

`X294/Moss-image-nsfw-uncensored-lora` es un adaptador LoRA de tipo text-to-image publicado por el usuario X294 sobre el modelo base `OpenMOSS-Team/MOSS-Image-SFT`. Su proposito es anadir al modelo base la capacidad de generar imagenes fotorrealistas de contenido explicito de adultos, sin las restricciones de filtrado que suelen aplicar los checkpoints ajustados con alineamiento de seguridad. El adaptador se activa mediante el token de instancia `moss_xvstyle` incluido en el prompt.

El repositorio se distribuye en formato `safetensors` para la libreria `diffusers`, con la etiqueta `template:sd-lora` y relacion de adaptador respecto al modelo base. El tamano del repositorio es de 27,6 GB, un valor muy superior al habitual en LoRA convencionales, lo que sugiere que el paquete incluye pesos completos o multiples checkpoints intermedios ademas del adaptador. No se documentan parametros, longitud de contexto ni idiomas, ya que se trata de un modelo de difusion para imagenes y no de un modelo de lenguaje.

Su relevancia es acotada: se publico el 26 de diciembre de 2026 con cero descargas y cero likes, sin ficha tecnica de entrenamiento, sin datos de dataset ni sin resultados de evaluacion. Es un artefacto de nicho para investigacion sobre generacion de imagenes de adultos y para estudiar el comportamiento de adaptadores LoRA sobre modelos de difusion con alineamiento debil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image con adaptador LoRA (no se especifica si el backbone es UNet o DiT) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (precision no documentada) |
| Idiomas soportados | No disponible (los prompts del widget estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers, template sd-lora) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA pensado para inyectarse sobre `OpenMOSS-Team/MOSS-Image-SFT`, un modelo de difusion para generacion de imagenes a partir de texto. La model card declara `base_model_relation: adapter`, `library_name: diffusers` y `template:sd-lora`, lo que confirma que la carga se realiza con `peft`/`diffusers` mediante `load_lora_weights` o el pipeline equivalente. No se documenta el tipo de backbone del modelo base (UNet clasica frente a transformer de difusion), ni la dimension de las matrices de bajo rango, ni el rango (`r`) o el `alpha` del adaptador.

No hay informacion sobre el dataset de entrenamiento: no se indica numero de imagenes, resolucion, composicion, ni si se uso DreamBooth, fine-tuning con captions o entrenamiento directo del LoRA. Tampoco se documenta si hubo etapas de ajuste con preferencias, filtrado de contenido o regularizacion. El unico dato operativo es el token de instancia `moss_xvstyle`, presente en los prompts de ejemplo del widget, y la referencia a pesos `alternative_lora_sample_*` y `sft_lora_sample_*`, que sugiere comparativas entre el adaptador y la version SFT del modelo base. El repositorio incluye imagenes de muestra en la carpeta `images/`, pero no se detalla el proceso de generacion ni los valores de CFG, pasos o scheduler empleados.

## Capacidades

- Generacion de imagenes fotorrealistas a partir de prompts de texto en ingles, orientada a contenido explicito de adultos.
- Inyeccion del estilo o dominio del adaptador mediante el token `moss_xvstyle` al inicio del prompt.
- Control fino de la composicion, iluminacion, pose y encuadre mediante descripciones textuales detalladas (los ejemplos del widget describen poses, planos, iluminacion y vestuario).
- Integracion con la libreria `diffusers` y, presumiblemente, con `diffusers` LoRA loaders y ComfyUI si el adaptador es compatible con el formato estandar.
- No se documenta soporte de control de imagen a imagen, inpainting, ControlNet ni otros condicionamientos.
- No se documenta capacidad multilingue: todos los ejemplos estan en ingles.
- No se documenta modo de razonamiento, tool calling ni ninguna capacidad de tipo agente, por tratarse de un modelo generativo de imagenes.

## Casos de uso

- Estudio de adaptadores LoRA sobre modelos de difusion: el repositorio permite analizar como un adaptador de bajo rango modifica el comportamiento de un modelo alineado y donde aparecen las rupturas de seguridad del filtrado.
- Investigacion sobre generacion de contenido para adultos con consentimiento: util para estudiar realismo, coherencia anatomica y artefactos en imagenes sinteticas de desnudos, siempre con sujetos adultos y en marcos legales.
- Evaluacion de sesgos y riesgos en modelos open source: sirve como caso de prueba para auditorias de moderacion y para medir la eficacia de clasificadores de contenido NSFW.
- Reproduccion de pipelines text-to-image con `diffusers`: los ejemplos del widget permiten validar cargas de LoRA, gestion de tokens de instancia y parametros de inferencia en un entorno controlado.
- Generacion de contenido editorial de caracter adulto en plataformas con verificacion de edad, siempre que se cumpla la legislacion aplicable en la jurisdiccion del despliegue.
- Comparativa de checkpoints y escalas de LoRA: los nombres de muestra (`alternative-comparison-checkpoint-1750-scale-0p8-*`) indican que el autor comparo versiones y factores de escala, un uso util para calibrar pesos de adaptador en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se documenta la VRAM necesaria. El tamano del repositorio (27,6 GB) es un indicador indirecto: si incluye pesos completos en precision alta, la inferencia requerira, como minimo, una GPU con 24 GB de VRAM en cuantizacion de 8 bits y bastante mas en fp16.
- GPU recomendadas: no disponible en la model card. Por tamano de repositorio, cabria esperar A100 40/80 GB, H100 o L40S para cargar el conjunto completo; no hay confirmacion.
- Compatibilidad con GPU de consumo: no confirmada. Un adaptador LoRA puro podria cargarse junto al modelo base en tarjetas de 16-24 GB si el base se cuantiza, pero el tamano del repositorio hace dudosa la carga directa en RTX 4090 sin cuantizacion adicional.
- Opciones de despliegue: `diffusers` (libreria declarada) y, presumiblemente, ComfyUI o WebUI mediante conversion a formato compatible; no se documenta soporte de vLLM, TGI, llama.cpp ni Ollama, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X294/Moss-image-nsfw-uncensored-lora | LoRA text-to-image sobre MOSS-Image-SFT | No disponible | No aplica | Apache 2.0 | Hugging Face, 0 descargas |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base text-to-image | No disponible | No aplica | No disponible en la informacion | Hugging Face |
| Otros LoRA NSFW sobre SDXL / Flux | LoRA text-to-image | No disponible | No aplica | Variable (a menudo restrictivas o no comerciales) | Hugging Face, Civitai |

La comparacion tecnica con alternativas concretas no esta disponible: no hay datos de parametros, contexto ni rendimiento de este adaptador ni del modelo base, y no se identifican en la informacion proporcionada modelos comparables con especificaciones verificables.

## Limitaciones y advertencias

- Contenido explicito: el adaptador esta disenado para generar imagenes NSFW de adultos. La etiqueta `not-for-all-audiences` indica que el contenido no es apto para todos los publicos y puede incumplir las politicas de uso de plataformas, proveedores cloud y entornos laborales.
- Riesgo legal: la generacion y difusion de material de contenido sexual explicito esta regulada en funcion de la jurisdiccion. Es responsabilidad del operador verificar la mayoria de edad de los sujetos representados y cumplir la normativa aplicable, incluida la relativa a contenido sintetico.
- Sesgos: no se documenta la composicion del dataset, por lo que no puede evaluarse el sesgo etnico, de edad percibida, corporal o de genero de las imagenes generadas.
- Alucinacion y artefactos: como todo modelo de difusion, puede producir anatomias incoherentes, manos deformes, texto ilegible y prompts parcialmente ignorados; no hay evaluaciones publicadas.
- Idioma: los prompts de ejemplo estan en ingles y no se documenta soporte multilingue; prompts en castellano pueden degradar la fidelidad.
- Licencia: se declara Apache 2.0, pero el uso comercial de contenido NSFW generado puede quedar restringido por la legislacion y por los terminos de uso del modelo base, que no se detallan en la informacion disponible.
- Repositorio sin validacion de la comunidad: 0 descargas y 0 likes en la fecha de consulta, sin revisiones ni discusion. No hay garantia de que los pesos correspondan a la descripcion ni de que el adaptador cargue correctamente con el modelo base.
- Ausencia de informacion de entrenamiento: no se puede verificar el origen de las imagenes de entrenamiento ni la existencia de consentimiento de las personas representadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/X294/Moss-image-nsfw-uncensored-lora
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Documentacion de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/tutorials/using_peft_for_inference
