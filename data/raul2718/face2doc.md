# Raul2718/Face2Doc

## Resumen

Face2Doc es un conjunto de adaptadores LoRA para el modelo de edicion de imagen Qwen-Image-Edit-2511, desarrollado por Raul Ismayilov, Dzemila Sero y Luuk Spreeuwers en la University of Twente. Su proposito es convertir imagenes de rostros sin restricciones (capturas casuales, fotos de movil, entornos no controlados) en retratos de estilo documental que preservan la identidad de la persona, es decir, imagenes aptas para documentos de identificacion segun criterios de calidad biométrica.

El proyecto se distribuye como tres LoRA en formato safetensors: Stage 1 (adaptacion de dominio, no para uso directo), Stage 2 (entrenado con degradaciones sinteticas, mayor similitud de identidad pero conserva atributos como el maquillaje) y Stage 3 (recomendado por defecto, anade correcciones del mundo real como pelo sobre la cara, maquillaje y tocados). El repositorio ocupa 1,8 GB y se integra en el ecosistema diffusers con pipeline image-to-image.

Es relevante porque aborda un problema practico de los sistemas de verificacion biométrica: la brecha de dominio entre fotos reales no controladas y los requisitos estrictos de calidad de ISO/IEC 29794-5 que exigen los documentos oficiales. Los autores evaluan la calidad resultante con la herramienta OFIQ del BSI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Qwen-Image-Edit-2511 (modelo de difusion para edicion de imagen) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT (pesos LoRA); el GIF de ejemplo usa licencia EasyPortrait |
| Formato de pesos | safetensors (adaptadores LoRA para diffusers) |

## Arquitectura y entrenamiento

Face2Doc no es un modelo completo sino un conjunto de adaptadores LoRA que se aplican sobre el modelo base Qwen-Image-Edit-2511, un modelo de difusion para edicion de imagenes por instrucciones. El entrenamiento se organiza en tres etapas incrementales: la Stage 1 realiza adaptacion de dominio hacia retratos de estilo documental y sirve como inicializacion para las siguientes; la Stage 2 se entrena con degradaciones sinteticas y logra una similitud de identidad ligeramente superior, aunque tiende a conservar atributos como el maquillaje; la Stage 3 anade correcciones del mundo real (pelo sobre la cara, maquillaje, tocados) y es la recomendada por defecto.

Las Stages 2 y 3 funcionan con el LoRA Lightning de 4 pasos de Qwen-Image-Edit-2511 (lightx2v), lo que reduce el numero de pasos de inferencia necesarios. No se dispone de datos sobre el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que no estan publicados en la informacion disponible.

## Capacidades

- Conversion image-to-image de rostros no controlados a retratos de estilo documental.
- Preservacion de la identidad de la persona durante la conversion.
- Correccion de atributos del mundo real en la Stage 3: pelo sobre la cara, maquillaje y tocados.
- Generacion de imagenes con calidad biométrica alineada con ISO/IEC 29794-5 (evaluable con OFIQ).
- Compatibilidad con el ecosistema diffusers y con el LoRA Lightning de 4 pasos.
- Soporte de tres variantes (Stage 1, 2 y 3) para distintos compromisos entre similitud de identidad y correccion de atributos.
- No dispone de capacidades de texto, tool calling, agentes ni multilingues, al ser un modelo de imagen.

## Casos de uso

- Renovacion de documentos de identificacion: a partir de una foto casual del usuario, el modelo genera un retrato con calidad documental que cumple los requisitos de OFIQ, evitando rechazos en el proceso de verificacion.
- Onboarding remoto con KYC: en procesos de alta de clientes en banca o servicios financieros, se normaliza la selfie del usuario a un formato documental antes de la comparacion biométrica.
- Sistemas de verificacion de identidad: preprocesado de imagenes de entrada para reducir la brecha de dominio entre fotos reales y las plantillas de referencia de los documentos.
- Generacion de avatares corporativos: conversion de fotos personales en retratos uniformes de estilo documental para tarjetas de empleado o directorios internos.
- Investigacion en biometria: generacion de datasets aumentados con retratos documentales a partir de imagenes no controladas para entrenar o evaluar sistemas de reconocimiento facial.
- Normalizacion de imagenes para pipelines de vision: preprocesado que elimina variaciones de iluminacion, pose y fondo antes de alimentar modelos de reconocimiento facial.
- Pruebas de calidad de imagen: evaluacion automatica con OFIQ de la mejora de calidad obtenida tras la conversion, util para validar pipelines de captura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona evaluaciones cualitativas con la metrica OFIQ Unified Quality (escala 0-100, ISO/IEC 29794-5) sobre imagenes de EasyPortrait y sus salidas, pero no se incluyen valores concretos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen-Image-Edit-2511 y del pipeline diffusers empleado.
- GPU recomendadas: no disponible; el modelo base de edicion de imagen requiere GPUs con VRAM suficiente para modelos de difusion, pero no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: diffusers (libreria declarada), con scripts de inferencia y Docker quick start en el repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput estimados: no disponible; se menciona el uso del LoRA Lightning de 4 pasos, que reduce el numero de pasos de inferencia, pero sin cifras de latencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de conversion de rostros a retratos documentales con preservacion de identidad basados en LoRA sobre modelos de edicion de imagen. El unico punto de referencia es el modelo base Qwen-Image-Edit-2511, sobre el que se aplican estos adaptadores.

## Limitaciones y advertencias

- La Stage 1 no debe usarse directamente; solo sirve como inicializacion para las Stages 2 y 3.
- La Stage 2 tiende a conservar atributos como el maquillaje, lo que puede ser indeseable en contextos documentales estrictos.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni comportamiento en demografias concretas.
- No se especifican limitaciones de resolucion, formato de imagen ni condiciones de captura soportadas.
- La licencia MIT de los pesos LoRA permite uso comercial, pero el GIF de ejemplo esta sujeto a la licencia EasyPortrait, que debe revisarse si se reutilizan esas imagenes.
- El uso de un modelo de edicion de imagen para generar retratos documentales plantea consideraciones eticas y legales sobre la manipulacion de imagenes de identidad; debe verificarse el cumplimiento normativo en el caso de uso concreto.
- El repositorio tiene 6 descargas y 0 likes, lo que indica un proyecto reciente y poco validado por la comunidad.
- No se proporcionan resultados de benchmarks numericos que permitan evaluar el rendimiento de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/Raul2718/Face2Doc
- Repositorio GitHub: https://github.com/Raul2718/Face2Doc
- Modelo base Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- LoRA Lightning de 4 pasos: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- Dataset EasyPortrait: https://github.com/hukenovs/easyportrait
- Licencia EasyPortrait: https://github.com/hukenovs/easyportrait/blob/main/license/en_us.pdf
- Herramienta OFIQ (BSI): https://github.com/BSI-OFIQ/OFIQ-Project
- GIF de ejemplos: https://raw.githubusercontent.com/Raul2718/Face2Doc/main/assets/examples.gif
