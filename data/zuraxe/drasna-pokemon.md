# zuraxe/drasna-pokemon

## Resumen

Drasna - Pokemon es un adaptador LoRA de personaje para modelos de difusion de imagen, desarrollado por NSFWstudio y distribuido a traves de la plataforma Renderoverse. El repositorio de Hugging Face, publicado por el usuario zuraxe, actua como espejo del release original 1.0.0 y preserva los pesos sin modificacion. El modelo permite generar representaciones del personaje Drasna, perteneciente a la franquicia Pokemon, sobre checkpoints basados en SDXL.

Tecnicamente se trata de un LoRA de aproximadamente 185,7 MB en formato safetensors, disenado para operar sobre la base AnyIllustrious XL v011, una variante de SDXL orientada a ilustracion. No es un modelo autonomo: requiere un checkpoint SDXL compatible para funcionar. El adaptador incluye dos tokens de activacion, uno para el personaje y otro para su vestuario.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho con cero descargas y cero interacciones en el momento de la consulta, sin evaluacion de calidad publicada. Su interes radica en documentar el ecosistema de LoRAs de personaje sobre SDXL y en advertir sobre las implicaciones de licencia al tratarse de propiedad intelectual de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / AnyIllustrious XL v011 |
| Parametros totales | no disponible (pesos del adaptador: 185.719.296 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors, precision original del adaptador) |
| Idiomas soportados | no disponible (los prompts dependen del codificador de texto del checkpoint base) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA (Low-Rank Adaptation), que introduce matrices de bajo rango en las capas del modelo base para especializarlo en un concepto concreto sin reentrenar todos los pesos. En este caso el concepto es el personaje Drasna y su vestuario, con tokens de activacion dedicados (`drasna_renderoverse` para el personaje y `Drasnaoutfit` para el atuendo). El checkpoint base declarado en los metadatos embebidos es AnyIllustrious XL v011, una variante de SDXL especializada en ilustracion.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos, la tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion o captions automaticos. Los metadatos indican que el conjunto de entrenamiento incluye imagenes con y sin ropa, motivo por el cual el repositorio se marca como no apto para todas las audiencias. No se documenta ninguna innovacion tecnica adicional mas alla del uso estandar de LoRA sobre SDXL.

## Capacidades

- Generacion text-to-image de retratos y escenas del personaje Drasna sobre checkpoints SDXL compatibles.
- Control del vestuario mediante el token `Drasnaoutfit`, separado del token de identidad del personaje.
- Integracion como capa adicional en pipelines de difusion basados en SDXL, con ajuste de fuerza (strength) por parte del usuario.
- Compatibilidad con ComfyUI mediante el nodo Load LoRA y con otras interfaces que acepten adaptadores safetensors para SDXL.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de codigo: es exclusivamente un modelo de imagen.
- No se documentan capacidades multilingues propias; la comprension de prompts depende del codificador de texto del checkpoint base.

## Casos de uso

- Ilustracion de fan art: generacion de retratos y escenas del personaje sobre AnyIllustrious XL v011, usando el token de personaje y ajustando la fuerza del LoRA para preservar el estilo del checkpoint.
- Creacion de variaciones de vestuario: el token `Drasnaoutfit` permite activar o desactivar el atuendo canonico y combinarlo con prompts de ropa alternativa, util para diseno de personajes derivados.
- Prototipado de assets para proyectos de fan game: generacion rapida de retratos de personaje para dialogos o menus, siempre que el proyecto asuma las restricciones de propiedad intelectual.
- Pruebas de pipelines ComfyUI: el adaptador sirve como caso de prueba para validar la carga de LoRAs de personaje y el ajuste de strength en flujos de trabajo SDXL.
- Experimentacion con tecnicas de composicion: combinacion del LoRA con ControlNet u otros adaptadores sobre la misma base para estudiar interacciones entre capas.
- Investigacion sobre sesgos y representacion: analisis de como un adaptador de personaje entrenado con imagenes mixtas (con y sin ropa) afecta a la distribucion de salidas del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se suministra ninguna evaluacion de calidad de imagen ni benchmark con este espejo.

## Requisitos de hardware

- VRAM estimada: la del checkpoint base SDXL, tipicamente entre 6 y 10 GB en inferencia segun precision y optimizaciones; el adaptador anade unos 186 MB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso en consumer; A100 o H100 para generacion por lotes a gran escala.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos 6-8 GB de VRAM para el checkpoint SDXL completo.
- Opciones de despliegue: ComfyUI (ruta `ComfyUI/models/loras`), Automatic1111, Diffusers con `load_lora_weights`, y otros frontends compatibles con safetensors SDXL.
- Latencia y throughput: no disponibles; dependen enteramente del checkpoint base, la GPU y los pasos de muestreo configurados.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drasna - Pokemon (este) | LoRA de personaje | AnyIllustrious XL v011 / SDXL | 185,7 MB | MIT | Hugging Face (espejo), Renderoverse |
| LoRAs de personaje en Civitai | LoRA de personaje | SDXL / Illustrious | variable (50-200 MB tipico) | variable por autor | Civitai |
| LoRAs de personaje en Renderoverse | LoRA de personaje | SDXL / Illustrious | variable | variable por autor | Renderoverse |

No se dispone de datos de rendimiento comparativo entre estos adaptadores, ya que ninguno de ellos publica evaluaciones cuantitativas en la informacion disponible.

## Limitaciones y advertencias

- Es un adaptador, no un checkpoint autonomo: no funciona sin un modelo base SDXL compatible.
- La calidad del resultado depende criticamente del checkpoint base, del prompt y del valor de strength; no hay evaluacion publicada que garantice resultados consistentes.
- Contenido marcado como no apto para todas las audiencias: los metadatos describen imagenes de entrenamiento con y sin ropa.
- La licencia MIT cubre el artefacto del adaptador, pero no otorga derechos sobre el personaje, nombre o marcas de Pokemon, que pertenecen a sus titulares. El uso comercial del personaje puede constituir infraccion de propiedad intelectual.
- Riesgo de sobreajuste al estilo del dataset de entrenamiento y de reproduccion de sesgos presentes en las imagenes originales.
- Sin descargas ni validacion comunitaria en el momento de la consulta: no hay evidencia externa de calidad o estabilidad.
- El repositorio es un espejo no oficial del release de Renderoverse; conviene verificar el SHA-256 (`73145f310d4f98203e878f9b1bc1354e750d72fa77738dfb489dcefbdac37cf9`) antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zuraxe/drasna-pokemon
- Release original en Renderoverse: https://renderoverse.com/model/drasna-pokemon
- Renderoverse (plataforma): https://renderoverse.com/
