# rdg0409/ideogram-4.6-dev-skin-texture-lora

## Resumen

Real Skin Texture LoRA es un adaptador LoRA de bajo rango para el modelo de generacion de imagenes text-to-image Ideogram 4.6 Dev, publicado por el usuario rdg0409 en Hugging Face. Su proposito es corregir el aspecto excesivamente liso y "plastificado" de la piel que produce el modelo base, introduciendo poros, textura realista e iluminacion natural en retratos generados localmente en apenas 12 pasos de muestreo.

El adaptador se entreno usando como modelo profesor las salidas de Google Nano Banana 3, de modo que el LoRA destila la textura de piel y el detalle natural de ese modelo sobre el modelo base de Ideogram. El repositorio ocupa 0,2 GB, lo que corresponde a un unico fichero de pesos LoRA, y se activa mediante la palabra disparadora `skntxtr`. La licencia es "other", heredada del modelo base, por lo que las condiciones de uso comercial deben consultarse en la licencia de Ideogram 4.6 Dev.

Este tipo de adaptadores resulta relevante porque permite a desarrolladores y artistas obtener retratos fotorrealistas con textura de piel creible sin depender de APIs cerradas ni de postprocesado, manteniendo el coste de inferencia bajo (12 pasos, CFG 1.0, FlowMatch).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image Ideogram 4.6 Dev |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | fichero LoRA (formato exacto no disponible); tamano de repo 0,2 GB |

## Arquitectura y entrenamiento

Se trata de un LoRA entrenado sobre el modelo base `ideogram-ai/ideogram-4.6-dev` con la herramienta ai-toolkit. El autor indica que el entrenamiento se realizo usando Google Nano Banana 3 como modelo profesor, es decir, generando o filtrando imagenes con ese modelo para destilar su representacion de textura de piel, poros e iluminacion natural. No se especifican el numero de imagenes del dataset, el rango del LoRA ni la tasa de aprendizaje.

El dataset estuvo mayoritariamente compuesto por retratos en primer plano, lo que explica que el detalle facial sea superior al de brazos, hombros o rodillas en planos medios. El LoRA se entreno en todos los timesteps, lo que provoca que influya tambien en los pasos estructurales iniciales y pueda desplazar ligeramente rasgos faciales; el autor recomienda programar su activacion a partir del 30-35 % de los pasos (paso 4 de 12) o reducir el peso a 0,45-0,55 para mitigarlo. Los ajustes recomendados de inferencia son 12 pasos, sampler FlowMatch y CFG 1.0.

## Capacidades

- Generacion text-to-image de retratos fotorrealistas con textura de piel realista (poros, arrugas, manchas solares) sobre Ideogram 4.6 Dev.
- Palabra disparadora `skntxtr` para activar el efecto de textura de piel.
- Funciona en planos cercanos (peso 0,75-0,80) y en planos tres cuartos o cuerpo completo (peso 0,60-0,65).
- Escala con la distancia: no fuerza poros grandes en caras pequenas de planos amplios.
- Compatible con escenas multi-persona y distintas condiciones de luz (estudio, luz natural, sombra, lamparas interiores).
- Mantiene brillos naturales en tonos de piel oscuros sin efecto metalico.
- Compatible con img2img y edicion, aunque requiere `snapback=False` para no revertir la textura.
- Compatible con apilado de LoRA de personaje (con programacion de pasos y peso reducido).
- No dispone de tool calling, agentes ni capacidades multilingues propias: es un adaptador de imagen.

## Casos de uso

- Retratos de estudio para marcas y publicidad: el LoRA elimina el aspecto ceroso del modelo base en primeros planos con luz direccional suave, usando peso 0,75-0,80 y 12 pasos, sin necesidad de face detailer ni upscaler.
- Fotografia editorial de moda: en planos tres cuartos con ropa sin mangas, el peso 0,60-0,65 equilibra el detalle entre rostro y brazos, produciendo imagenes listas para revision editorial.
- Retratos documentales y reportaje: la combinacion de luz natural de ventana y peso 0,65 reproduce arrugas y manchas solares en personas mayores de forma creible, adecuada para piezas de estilo documental a 35 mm.
- Generacion de avatares y personajes consistentes: al programar el LoRA a partir del paso 4 de 12 con peso 0,45-0,55, se puede apilar con LoRA de personaje sin alterar la geometria facial, util en pipelines de creacion de personajes recurrentes.
- Edicion de imagenes existentes (img2img): con `snapback=False` el adaptador anade textura de piel a retratos ya generados o fotografiados, util en flujos de retoque asistido.
- Escenas de grupo y lifestyle: en planos medios con dos o mas personas en sombra o luz de tarde, el LoRA mantiene textura coherente sin artefactos de rejilla ni sobresaturacion, adecuado para contenido de redes sociales.
- Prototipado rapido local: al requerir solo 12 pasos y CFG 1.0, permite iterar decenas de variaciones de retrato en una GPU de consumo antes de elegir candidatas para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del LoRA ocupa 0,2 GB; el requisito real de VRAM lo determina el modelo base Ideogram 4.6 Dev, cuyos pesos y huella de inferencia no se detallan en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el autor menciona generacion local en 12 pasos, lo que sugiere viabilidad en hardware de consumo, pero sin cifras confirmadas.
- Opciones de despliegue: el autor incluye un workflow listo para usar en la pestana Files and versions; no se especifica el runtime concreto (ComfyUI, Diffusers u otro) ni soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Real Skin Texture LoRA (este) | LoRA sobre Ideogram 4.6 Dev | no disponible (repo 0,2 GB) | no aplica | sin benchmarks publicados | other | Hugging Face, 18 likes, 0 descargas |
| Ideogram 4.6 Dev (base) | Modelo text-to-image | no disponible | no aplica | sin datos en la informacion | no disponible | Hugging Face (ideogram-ai/ideogram-4.6-dev) |
| Google Nano Banana 3 (profesor) | Modelo text-to-image | no disponible | no aplica | sin datos en la informacion | no disponible | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria; la unica comparacion cualitativa aportada por el autor es que el LoRA corrige el aspecto liso de la piel del modelo base acercandolo al del modelo profesor.

## Limitaciones y advertencias

- Desplazamiento de rasgos faciales (nariz, ojos, boca) por entrenamiento en todos los timesteps; se mitiga programando el LoRA a partir del paso 4 de 12 o bajando el peso a 0,45-0,55.
- Desajuste de detalle entre rostro y cuerpo: el dataset era mayoritariamente de primeros planos, por lo que brazos, hombros y rodillas pueden quedar menos detallados en planos medios.
- Manos y dientes a distancia media: limitacion heredada del modelo base a 12 pasos; el autor recomienda pedir boca cerrada y manos relajadas.
- Riesgo de que el modelo base dibuje equipo de estudio si se mencionan terminos como "softbox"; conviene describir la luz, no el aparato.
- Terminos como "smooth skin", "flawless", "airbrushed" o "beauty lighting" contrarrestan el efecto del LoRA.
- En img2img y edicion es obligatorio `snapback=False` o la textura se suaviza de nuevo.
- Licencia "other" heredada del modelo base: las condiciones de uso comercial deben verificarse en la licencia de Ideogram 4.6 Dev antes de produccion.
- Es la version v1 del adaptador; el autor anuncia correcciones en v2.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rdg0409/ideogram-4.6-dev-skin-texture-lora
- Ficheros y workflow: https://huggingface.co/rdg0409/ideogram-4.6-dev-skin-texture-lora/tree/main
- Modelo base: https://huggingface.co/ideogram-ai/ideogram-4.6-dev
