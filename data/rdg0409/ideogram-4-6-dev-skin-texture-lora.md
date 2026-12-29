# rdg0409/ideogram-4.6-dev-skin-texture-lora

## Resumen
`rdg0409/ideogram-4.6-dev-skin-texture-lora` es un LoRA (Low-Rank Adaptation) de text-to-image publicado por el usuario rdg0409 sobre el modelo base `ideogram-ai/ideogram-4.6-dev`. Su función concreta es corregir el aspecto excesivamente suave y "plástico" de la piel que genera Ideogram 4.6 Dev de forma predeterminada, añadiendo poros, microdetalles y una iluminación más natural en retratos y figuras humanas.

El adaptador se entrenó tomando como modelo profesor ("teacher") salidas de Google Nano Banana 3, de modo que el LoRA transfiere esa textura de piel real a una generación local de solo 12 pasos. La versión actual es la v1.5 (14 de diciembre de 2026), que corrige los principales defectos de la v1: desplazamientos de geometría facial, envejecimiento artificial de los sujetos y pérdida de detalle en brazos y piernas.

Es relevante ahora porque el ajuste se aplica como un LoRA ligero (repo de 0,4 GB) que se apila sobre el modelo base sin reentrenarlo, y porque la propia autora reconoce que la v2 está en preparación con un dataset del doble de tamaño. El modelo tiene 22 likes y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion `ideogram-ai/ideogram-4.6-dev` |
| Parametros totales | no disponible (peso del adaptador: 0,4 GB en el repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas; las prompts de ejemplo estan en ingles) |
| Licencia | other (etiqueta `license:other`; terminos no detallados en la model card) |
| Formato de pesos | no disponible (la model card remite a la pestana Files and versions sin especificar formato) |
| Modelo base | ideogram-ai/ideogram-4.6-dev |
| Modelo profesor | Google Nano Banana 3 |
| Palabra gatillo | `skntxtr` |
| Pasos de muestreo recomendados | 12, FlowMatch, CFG 1.0 |
| Peso recomendado del LoRA | 0,75-0,80 en primeros planos; 0,60-0,65 en planos 3/4 y cuerpo entero |
| Pipeline | text-to-image |
| Tamano del repositorio | 0,4 GB |
| Fecha de creacion | 2026-12-14 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento
El artefacto es un LoRA entrenado con el framework `ai-toolkit` y acoplado al modelo de difusión Ideogram 4.6 Dev. El autor no detalla la arquitectura interna del modelo base ni el rango de las matrices del adaptador; la tarjeta solo indica que el adaptador modifica el comportamiento del modelo base en la fase de generación de textura de piel, y que la inferencia se plantea con el sampler FlowMatch en 12 pasos. La licencia del modelo base y los detalles de su arquitectura no aparecen descritos en la información disponible.

En cuanto al proceso de entrenamiento, la v1.5 se reentrenó desde cero aplicando un sesgo temporal de bajo ruido (*Low Noise* timestep bias) para que el LoRA no interfiera en las primeras etapas estructurales de la difusión; con ello se reducen los desplazamientos de ojos, nariz, boca y composición cuando se apila con otros LoRA o se usa img2img. El dataset se rebalanceó con más sujetos jóvenes para evitar el efecto de envejecimiento facial a pesos estándar, y se añadieron planos de cuerpo entero ajustados para mantener la coherencia de textura entre cara y extremidades. No se especifica el número de imágenes, el número de pasos de entrenamiento ni el tipo de anotación del dataset.

## Capacidades
- Variación de text-to-image sobre el modelo base, orientada específicamente a piel realista: poros, microdetalles y eliminación del aspecto ceroso o de aerógrafo.
- Generación de retratos en primer plano, planos de tres cuartos, cuerpo entero y escenas con dos sujetos, con pesos del LoRA diferenciados en cada caso.
- Conversión img2img y edición de imagen, con la salvedad de fijar `snapback=False` para que el LoRA no sea revertido por el smoothing del modelo base.
- Apilado con otros LoRA (por ejemplo, LoRA depersonaje), porque la v1.5 conserva mejor la geometría facial; se recomienda bajar el peso a 0,45-0,55 o retrasar el inicio al 30 % para bloquear por completo el parecido del sujeto.
- Mantenimiento de altas luces naturales en tonos de piel oscuros (sin efecto metálico) y renderizado de arrugas y manchas solares en rostros maduros.
- No se declara soporte de tool calling, agentes, capacidades multilingües ni otros modos (audio, vídeo); el LoRA no incorpora esas funciones por separado del modelo base.

## Casos de uso
- Retratos de estudio en primer plano: aplicar el LoRA con peso 0,75-0,80 y 12 pasos sobre el modelo base para obtener poros y microtexturas sin postprocesado, tal como muestran los ejemplos con lente de 85 mm y fondo gris neutro.
- Generación de personajes locales con LoRA de personaje: apilar este adaptador con un LoRA de identidad reduciendo la fuerza a 0,45-0,55 (o retrasando el inicio al 30 %) para que la piel gane realismo sin desplazar la estructura facial del personaje.
- Retoque img2img de retratos existentes: usar el LoRA con `snapback=False` para reintroducir textura de piel en imágenes ya generadas que permanecen demasiado suaves, manteniendo la composición original.
- Series de retratos corporativos y de marca: los ejemplos con escenas "documentales" (carpintero en taller, mujer en salón iluminado por ventana) demuestran que el LoRA funciona en contextos de medio plano y luz natural, útil para material de comunicación con apariencia fotográfica no retocada.
- Generación de imágenes de pieles diversas: los propios ejemplos incluyen un sujeto Black con luz de ventana y una mujer de 58 años, de modo que el adaptador permite producir muestras de portafolio con diversidad de tonos y edades sin brillo metálico en tonos oscuros.
- Escenas cotidianas con varias personas: el ejemplo de dos sujetos en cafetería con luz de sombra (peso 0,65) indica que el LoRA se puede usar para ilustración de artículos y blogs con figuras humanas en planos medios.
- Prototipado rápido de decisiones visuales: al ejecutarse en 12 pasos con CFG 1,0 sobre el modelo base de Ideogram, sirve para iterar prompts de retrato localmente antes de llevar las variantes seleccionadas a un modelo de mayor coste.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El repositorio del LoRA ocupa 0,4 GB, pero la VRAM necesaria viene determinada por el modelo base `ideogram-ai/ideogram-4.6-dev`, cuyos requisitos no están detallados en la información proporcionada.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) ni si el conjunto cabe en GPU de consumo; no disponible.
- Opciones de despliegue: el autor menciona un workflow listo para usar disponible en la pestaña Files and versions, sin detallar el backend (no se confirma vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo de difusión de imagen).
- Rendimiento: se indica que la generación se realiza en 12 pasos con FlowMatch y CFG 1.0, pero no se publican latencias ni throughput.
- No se requiere proceso de upscaler ni de face detailer según los ejemplos mostrados, lo que reduce la carga de postprocesado.

## Comparativa con modelos similares

| Modelo | Tipo | Funcion | Palabra gatillo | Peso recomendado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rdg0409/ideogram-4.6-dev-skin-texture-lora (v1.5) | LoRA sobre Ideogram 4.6 Dev | Textura de piel realista en retratos | `skntxtr` | 0,60-0,80 | other | Hugging Face |
| rdg0409/ideogram-4.6-dev-skin-texture-lora (v1) | LoRA sobre Ideogram 4.6 Dev | Version anterior, mas desplazamiento facial | `skntxtr` | no disponible | other | Misma pestana de archivos |
| Modelo base ideogram-ai/ideogram-4.6-dev sin LoRA | Difusion text-to-image | Generacion general, piel excesivamente suave | no aplica | no aplica | no disponible | Hugging Face |
| Google Nano Banana 3 (modelo profesor) | Modelo generativo de imagen | Referencia de textura de piel real | no aplica | no aplica | no disponible | No disponible en local segun la tarjeta |

No se dispone de otros LoRA comparables de textura de piel para Ideogram 4.6 Dev en la información proporcionada.

## Limitaciones y advertencias
- Licencia `other`: los términos concretos de uso comercial no aparecen en la model card, por lo que no se puede asumir su permitido en producción sin revisar la licencia enlazada.
- Sesgos: la propia autora indica que la v1 tendía a envejecer los rostros; la v1.5 lo corrige rebalanceando el dataset con más sujetos jóvenes, pero no se documentan sesgos étnicos o de género más allá de la inclusión de un sujeto Black y una mujer de 58 años en los ejemplos.
- Riesgo de alucinación y distorsión: la v1.5 reduce los desplazamientos de ojos, nariz, boca y composición, pero el autor declara expresamente que no es perfecta y que la versión definitiva será la v2; conviene evitar pesos altos con LoRA de personaje.
- Interacción con prompts: palabras como "smooth skin", "flawless", "airbrushed" o "beauty lighting" contradicen al LoRA y deben evitarse en las prompts.
- En img2img es obligatorio desactivar `snapback` (`snapback=False`), o el modelo base volverá a suavizar la piel.
- La model card no declara idiomas soportados ni detalles de formato de pesos, lo que limita la planificación de integraciones con otros backends.
- El adaptador solo controla la textura de piel; no aporta capacidades de razonamiento, tool calling, agentes ni soporte multilingüe distintos de los del modelo base.
- Estado de desarrollo: la v2 se anuncia con un dataset del doble de tamaño y posibles retrasos, por lo que la v1.5 debe tratarse como una solución intermedia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rdg0409/ideogram-4.6-dev-skin-texture-lora
- Archivos y workflow: https://huggingface.co/rdg0409/ideogram-4.6-dev-skin-texture-lora/tree/main
- Modelo base: https://huggingface.co/ideogram-ai/ideogram-4.6-dev
