# Raul2718/Face2Doc

## Resumen

Face2Doc es un conjunto de adaptadores LoRA para el modelo de edicion de imagen Qwen-Image-Edit-2511, desarrollado por Raul Ismayilov, Dzemila Sero y Luuk Spreeuwers (University of Twente). Su proposito es convertir imagenes de rostro sin restricciones (capturas casuales, fotos de movil, condiciones de iluminacion variables) en retratos de estilo documental que preservan la identidad de la persona, es decir, imagenes aptas para documentos oficiales como pasaportes o DNI.

El proyecto se distribuye como tres LoRA en formato safetensors: una etapa 1 de adaptacion de dominio (solo como inicializacion), una etapa 2 entrenada con degradaciones sinteticas y una etapa 3, recomendada por defecto, que incorpora correcciones del mundo real como pelo sobre la cara, maquillaje o tocados. El repo pesa 1,8 GB y se usa con la libreria diffusers sobre el modelo base Qwen-Image-Edit-2511, junto con el Lightning LoRA de 4 pasos para acelerar la inferencia.

Es relevante porque aborda un problema practico de biometria y verificacion de identidad: generar retratos conformes a estandares documentales a partir de fotos no controladas, manteniendo la similitud facial. El pipeline declarado es image-to-image y la licencia de los pesos LoRA es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen-Image-Edit-2511 (modelo de difusion para edicion de imagen) |
| Parametros totales | no disponible (pesos LoRA; el modelo base no se detalla en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos LoRA); el GIF de ejemplo usa licencia EasyPortrait |
| Formato de pesos | safetensors (LoRA) |
| Libreria | diffusers |
| Tamano del repo | 1,8 GB |
| Modelo base | Qwen/Qwen-Image-Edit-2511 |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

Face2Doc no es un modelo completo, sino un conjunto de adaptadores LoRA que se aplican sobre Qwen-Image-Edit-2511, un modelo de difusion para edicion de imagen condicionada por texto y por imagen de entrada. El entrenamiento se organiza en tres etapas incrementales: la etapa 1 realiza adaptacion de dominio hacia retratos de estilo documental y sirve como inicializacion; la etapa 2 se entrena con degradaciones sinteticas y obtiene una similitud de identidad ligeramente superior, aunque tiende a conservar atributos como el maquillaje; la etapa 3, recomendada por defecto, anade correcciones del mundo real (pelo sobre la cara, maquillaje, tocados).

No se dispone de datos sobre el numero de tokens, composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO, ya que no es un modelo de lenguaje. La innovacion tecnica principal es la preservacion de identidad en la conversion a retrato documental, evaluada con la metrica OFIQ Unified Quality (escala 0-100, segun ISO/IEC 29794-5) en las imagenes originales y en las salidas. El uso recomendado combina estos LoRA con el Lightning LoRA de 4 pasos de Qwen-Image-Edit-2511 para reducir el coste de inferencia.

## Capacidades

- Conversion image-to-image de retratos no restringidos a retratos de estilo documental.
- Preservacion de identidad facial durante la edicion.
- Correccion de condiciones del mundo real en la etapa 3: pelo sobre la cara, maquillaje y tocados.
- Generacion rapida mediante el Lightning LoRA de 4 pasos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto (es un modelo de imagen).
- No dispone de modo thinking, vision adicional ni audio.

## Casos de uso

- Generacion de fotos para documentos oficiales: el modelo convierte una foto casual del usuario en un retrato conforme a estandares documentales, evaluado con la metrica OFIQ, lo que permite automatizar la preparacion de imagenes para pasaportes o DNI.
- Verificacion de identidad en onboarding remoto: en un flujo de alta de clientes, el sistema puede normalizar la foto aportada por el usuario a un formato documental antes de ejecutar la comparativa biométrica.
- Normalizacion de datasets biometricos: investigadores que trabajan con conjuntos como EasyPortrait pueden convertir imagenes no restringidas a un dominio documental homogeneo para entrenar o evaluar sistemas de reconocimiento facial.
- Procesamiento de fotos de movil en aplicaciones de RRHH o administracion publica: la etapa 3 corrige pelo sobre la cara, maquillaje y tocados, reduciendo el rechazo de imagenes validas por causas esteticas.
- Pipelines de edicion de imagen con diffusers: al ser LoRA en safetensors, se integra en scripts de inferencia y en despliegues con Docker, tal como documenta el repositorio.
- Investigacion en sintesis de imagenes con preservacion de identidad: el modelo permite estudiar el compromiso entre similitud de identidad (etapa 2) y correccion de atributos del mundo real (etapa 3).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones con OFIQ Unified Quality (0-100), pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: diffusers (libreria declarada), con arranque rapido mediante Docker segun el repositorio de GitHub; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponible; el uso del Lightning LoRA de 4 pasos sugiere una inferencia reducida en pasos, pero no se aportan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Face2Doc (LoRA sobre Qwen-Image-Edit-2511) | LoRA de edicion de imagen | no disponible | no aplica | MIT | Hugging Face |
| Qwen-Image-Edit-2511 | Modelo base de edicion de imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Qwen-Image-Edit-2511 Lightning LoRA | LoRA de aceleracion (4 pasos) | no disponible | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables de conversion a retrato documental en la informacion proporcionada.

## Limitaciones y advertencias

- La etapa 2 tiende a conservar atributos como el maquillaje, lo que puede no ser deseable en retratos documentales; la etapa 3 es la recomendada por defecto.
- La etapa 1 no debe usarse directamente, solo como inicializacion.
- Riesgo de alucinacion visual: al ser un modelo de difusion, puede alterar rasgos faciales; la preservacion de identidad se evalua con OFIQ, pero no se aportan garantias cuantitativas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: los pesos LoRA son MIT, pero el modelo base Qwen-Image-Edit-2511 tiene su propia licencia que debe revisarse; el GIF de ejemplo esta bajo licencia EasyPortrait.
- Caveat para produccion: el modelo depende de Qwen-Image-Edit-2511 y del Lightning LoRA de 4 pasos; no se documentan requisitos de hardware ni latencias, por lo que el despliegue en produccion requiere validacion propia.
- No se especifican idiomas soportados ni limitaciones de contexto (no aplica a un modelo de imagen).

## Enlaces

- Hugging Face: https://huggingface.co/Raul2718/Face2Doc
- Paper (arXiv): https://arxiv.org/abs/2612.32414
- Codigo y uso: https://github.com/Raul2718/Face2Doc
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Lightning LoRA: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- EasyPortrait (dataset de ejemplo): https://github.com/hukenovs/easyportrait
- OFIQ (evaluacion de calidad): https://github.com/BSI-OFIQ/OFIQ-Project
