# sanaka87/i2vt-cof

## Resumen

I2VT-CoF es un adaptador LoRA de edicion de video guiada por instrucciones de texto, publicado por el usuario sanaka87 y desarrollado en el marco del trabajo *Improving and Expanding Video Editing Capabilities Without Videos* (arXiv:2611.34941). Se construye sobre VideoCoF (XiangpengYang/VideoCoF), que a su vez es un LoRA sobre el modelo de difusion de video Wan2.1-T2V-14B, y anade capacidades de edicion de movimiento humano, expresiones faciales y reiluminacion de escenas.

La innovacion principal es el metodo I2VT (Image-to-Video Transfer): en lugar de requerir videos emparejados para el entrenamiento, se entrena el editor de video tratando cada imagen fuente como un video de un solo fotograma, con un editor de imagen congelado (JoyAI-Image-Edit) que guia la prediccion en cada paso de la trayectoria de denoising. No se introducen cambios de arquitectura y solo se ajusta un LoRA, lo que reduce drasticamente el coste de datos y computo.

El resultado es un editor que amplia las tareas cubiertas por VideoCoF a cuatro nuevas categorias (cambio de accion, cambio de expresion, movimiento corporal y reiluminacion de escena) y mejora las ediciones basicas del benchmark OpenVE-Bench. Su relevancia actual radica en que demuestra que es posible expandir las capacidades de un editor de video sin videos de entrenamiento nuevos, solo con imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un DiT (Diffusion Transformer) de video; backbone Wan2.1-T2V-14B, base VideoCoF |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 128 y alpha 64; el backbone Wan2.1-T2V-14B tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (edicion de video de 33 fotogramas por defecto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (instrucciones de texto; el model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`videocof_lora_step_200.safetensors`) |

## Arquitectura y entrenamiento

I2VT-CoF es un LoRA de rango 128 y alpha 64 aplicado sobre todas las capas lineales del DiT de VideoCoF, inicializado desde el LoRA oficial de VideoCoF, con el backbone (Wan2.1-T2V-14B) y el LoRA de aceleracion congelados. El entrenamiento usa el metodo I2VT: el editor de video procesa cada imagen fuente como un video de un fotograma, mientras un editor de imagen congelado (JoyAI-Image-Edit) guia su prediccion en cada paso de su propia trayectoria de denoising. No se necesitan videos emparejados nuevos ni cambios de arquitectura.

Los hiperparametros de ajuste son: tasa de aprendizaje 5e-5, tamano de lote de 48 imagenes fuente, 200 pasos, 10 pasos de rollout por imagen y escala de guia del editor de imagen de 2. VideoCoF genera un fotograma de razonamiento antes de los fotogramas editados y la perdida cubre solo el fotograma editado. El conjunto de datos de entrenamiento es I2VT-17K (17.000 imagenes). En inferencia se usan 4 pasos de muestreo con el LoRA de aceleracion FusionX para Wan2.1-T2V-14B, 33 fotogramas, un fotograma de razonamiento, time shift 5 y semilla 42.

## Capacidades

- Edicion de video guiada por instrucciones de texto (instruction-guided video editing).
- Edicion de movimiento humano: cambio de giro de cabeza, redireccion de mirada y modificacion de acciones de cuerpo completo.
- Edicion de expresiones faciales.
- Reiluminacion de escenas: la instruccion de texto especifica la fuente de luz y la direccion.
- Edicion de acciones humanas en video (video-action editing).
- Ediciones basicas mejoradas: cambio de estilo global, cambio local, cambio de fondo, eliminacion local y adicion local (benchmark OpenVE-Bench).
- Pipeline video-to-video con entrada de video fuente e instruccion textual.
- Generacion de un fotograma de razonamiento previo a los fotogramas editados.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multilingues especificas.

## Casos de uso

- **Edicion de movimiento humano en postproduccion**: el modelo puede cambiar el giro de la cabeza o redirigir la mirada de un sujeto en un plano existente mediante una instruccion de texto, util para retoques de actuacion sin regrabar. Es adecuado porque I2VT-CoF fue entrenado especificamente para estas tareas (action change, body movement) con el metodo I2VT.
- **Reiluminacion de escenas en VFX**: dada una instruccion que especifica fuente y direccion de luz, el modelo reilumina un clip para integrarlo en una secuencia con iluminacion distinta. Resulta adecuado porque la reiluminacion de escena es una de las cuatro tareas nuevas que el modelo anade a VideoCoF, con una puntuacion de 4.27 en OpenVE++ (juez Gemini 3.8 Flash).
- **Edicion de expresiones faciales para doblaje o localizacion**: se puede modificar la expresion de un actor en un video para sincronizarla con un nuevo audio o idioma. El modelo obtiene 4.53 en Expression Change en OpenVE++ (juez Gemini 3.8 Flash), la categoria con mejor resultado.
- **Prototipado rapido de ediciones sobre imagenes antes de producir video**: gracias al metodo I2VT, el editor puede aplicarse a imagenes individuales tratadas como videos de un fotograma, lo que permite previsualizar el efecto de una instruccion sobre un fotograma antes de procesar el clip completo.
- **Eliminacion y adicion de objetos locales**: el modelo conserva y mejora las ediciones basicas de VideoCoF (Local Remove 2.96 y Local Add 2.54 en OpenVE-Bench frente a 2.48 y 2.50 del base), util para limpieza de planos y sustitucion de elementos.
- **Cambio de estilo global y de fondo**: con una instruccion se puede reestilizar un clip o sustituir su fondo (Global Style 3.51 y Background Change 2.81 en OpenVE-Bench, frente a 1.31 y 1.55 de VideoCoF), aplicable a tareas de grading creativo o sustitucion de entornos.
- **Investigacion en edicion de video sin datos emparejados**: el modelo sirve como referencia reproducible del metodo I2VT, con configuracion de entrenamiento publicada (`train_config.yaml`) y dataset I2VT-17K, para validar tecnicas de transferencia imagen-a-video en edicion.

## Benchmarks y rendimiento

Los jueces puntuan de 1 a 5 el cumplimiento de la instruccion, la consistencia con la fuente y la calidad visual; la puntuacion de un clip es la media de las tres y Overall es la media de las medias por categoria. OpenVE-Bench se evalua con Gemini 2.5 Pro; OpenVE++ con Gemini 2.5 Pro y Gemini 3.8 Flash. Sin mejora de prompts.

**OpenVE-Bench (ediciones basicas)**

| Modelo | Global Style | Local Change | Background Change | Local Remove | Local Add | Overall |
|---|---|---|---|---|---|---|
| VideoCoF | 1.31 | 3.59 | 1.55 | 2.48 | 2.50 | 2.29 |
| I2VT-CoF | 3.51 | 3.81 | 2.81 | 2.96 | 2.54 | 3.13 |

**OpenVE++ (tareas nuevas)**

| Modelo | Juez | Action Change | Expression Change | Body Movement | Scene Relighting | Overall |
|---|---|---|---|---|---|---|
| VideoCoF | Gemini 3.8 Flash | 1.11 | 1.12 | 1.00 | 1.41 | 1.16 |
| I2VT-CoF | Gemini 3.8 Flash | 4.07 | 4.53 | 3.14 | 4.27 | 4.01 |
| VideoCoF | Gemini 2.5 Pro | 1.21 | 1.26 | 1.04 | 1.27 | 1.20 |
| I2VT-CoF | Gemini 2.5 Pro | 3.11 | 3.93 | 2.36 | 3.84 | 3.31 |

## Requisitos de hardware

- El adaptador LoRA ocupa 1.2 GB en el repositorio; el backbone Wan2.1-T2V-14B (14B parametros) requiere VRAM adicional no especificada en la informacion disponible.
- No se documentan GPU recomendadas ni VRAM estimada para inferencia en la informacion proporcionada.
- No se confirma si cabe en GPU de consumo; el backbone de 14B sugiere que no cabe en GPU consumer tipicas sin cuantizacion, pero este dato no esta disponible.
- Opciones de despliegue: libreria `diffusers`, con scripts de inferencia en el repositorio de codigo (github.com/HorizonWind2004/i2v-transfer). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Configuracion de inferencia conocida: 4 pasos de muestreo con el LoRA de aceleracion FusionX, 33 fotogramas, un fotograma de razonamiento, time shift 5, semilla 42. No se publican latencias ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / fotogramas | Rendimiento (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I2VT-CoF | LoRA sobre Wan2.1-T2V-14B (14B) | 33 fotogramas | OpenVE-Bench 3.13; OpenVE++ 4.01 (Flash) / 3.31 (Pro) | Apache 2.0 | Hugging Face (sanaka87/i2vt-cof) |
| VideoCoF | LoRA sobre Wan2.1-T2V-14B (14B) | 33 fotogramas | OpenVE-Bench 2.29; OpenVE++ 1.16 (Flash) / 1.20 (Pro) | Apache 2.0 | Hugging Face (XiangpengYang/VideoCoF) |
| Wan2.1-T2V-14B | 14B | No disponible | No disponible | No disponible en la informacion | Hugging Face (Wan-AI/Wan2.1-T2V-14B) |

No se dispone de datos de benchmarks de otros editores de video comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos pueden cambiar acciones y expresiones de personas reales en videos; el autor advierte explicitamente de no usarlos para crear contenido enganoso sobre personas reales ni contenido sin su consentimiento, y de etiquetar los videos editados como editados.
- Riesgo de alucinacion y de artefactos visuales inherente a los modelos de difusion de video; no se documentan tasas concretas.
- Limitacion de contexto en fotogramas: la configuracion de referencia usa 33 fotogramas, lo que limita la duracion de los clips editables.
- No se documentan sesgos conocidos ni limitaciones de idioma (los idiomas soportados figuran como no disponibles).
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base VideoCoF; conviene verificar las condiciones de Wan2.1-T2V-14B, que no se detallan en la informacion disponible.
- Requiere cargar el backbone Wan2.1-T2V-14B y el LoRA de aceleracion FusionX ademas del adaptador; el despliegue no es autocontenido en el repositorio de 1.2 GB.
- Los resultados de benchmarks provienen de jueces automaticos (Gemini 2.5 Pro y Gemini 3.8 Flash), no de evaluacion humana.

## Enlaces

- Hugging Face: https://huggingface.co/sanaka87/i2vt-cof
- Modelo base VideoCoF: https://huggingface.co/XiangpengYang/VideoCoF
- Backbone Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Pagina del proyecto: https://i2v-transfer.github.io/
- Codigo: https://github.com/HorizonWind2004/i2v-transfer
- Dataset I2VT-17K: https://huggingface.co/datasets/sanaka87/I2VT-17K
- Benchmark OpenVE++: https://huggingface.co/datasets/sanaka87/OpenVEPP-Bench
- Paper: https://arxiv.org/abs/2611.34941
