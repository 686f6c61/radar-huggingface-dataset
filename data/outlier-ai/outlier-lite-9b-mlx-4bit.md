# Outlier-Ai/Outlier-Lite-9B-MLX-4bit

## Resumen

Outlier-Lite-9B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por Outlier-Ai. Segun la model card, no se ha aplicado ningun ajuste fino ni fusion: los pesos son los del modelo base convertidos a MLX 4-bit y pensados para ejecutarse en Apple Silicon. Se trata del tier Lite de la aplicacion Outlier para Mac y Windows, que descarga exactamente estos ficheros; la app lo ofrece de forma gratuita y sin cuenta.

El modelo es solo de texto y funciona con la libreria mlx-lm sobre Metal. El repositorio ocupa 5,1 GB, con un tamano de descarga declarado de 5,04 GB, y requiere un minimo de 12 GB de memoria unificada en Apple Silicon (etiquetado como "16gb-mac" en los tags). La licencia es Apache 2.0, la del modelo base.

Su relevancia practica reside en la ejecucion local sin nube: un 9B en 4 bits permite inferencia offline en Mac con 16 GB de RAM, con soporte de razonamiento (etiquetas think), function calling y 15 idiomas declarados. El autor reporta un 77,0% de acierto en una muestra de 200 preguntas de MMLU (no verificada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (modelo base Qwen/Qwen3.5-9B), etiqueta `qwen3_5`; no se detallan capas ni mecanismos de atencion en la informacion disponible |
| Parametros totales | 9B (segun la denominacion del modelo y del base; el recuento del ID de HF no esta verificado y no se infiere tamano a partir de el) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (unica version publicada en este repo) |
| Idiomas soportados | 15: en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`mlx`, `safetensors`); tamano del repo: 5,1 GB |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento del modelo base mas alla de la referencia a Qwen/Qwen3.5-9B: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La tarjeta se limita a describir la transformacion hecha por Outlier-Ai: conversion de los pesos a MLX 4-bit sin ajuste fino ni merge, preservando intacto cualquier comportamiento del base.

Por las etiquetas de la tarjeta se deduce que el base es un modelo de texto con modo de razonamiento (etiquetas `thinking`, `reasoning`) y soporte de herramientas (`tool-use`, `function-calling`). La model card no describe innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, hibridos SSM, etc.), por lo que deben tratarse como no disponibles salvo verificar en la documentacion de Qwen3.5-9B.

## Capacidades

- Generacion de texto y conversacion multi-turno en tono de chat/instruct, orientado a uso cotidiano ("everyday", "balanced").
- Modo de razonamiento con etiquetas think en la salida.
- Function calling y tool use, segun las etiquetas del repositorio.
- Soporte multilingue declarado en 15 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local offline en Apple Silicon mediante mlx-lm sobre Metal, sin conexion a la nube.
- Capacidades de vision o audio: no disponibles (el modelo es solo de texto, segun la tarjeta).
- No se detallan capacidades de codigo, matematicas o agentes multi-paso mas alla de lo implicito por heredar el comportamiento del base.

## Casos de uso

- Asistente local en macOS: usar `mlx_lm` o la app Outlier con `--model Outlier-Ai/Outlier-Lite-9B-MLX-4bit` para resumir correos, redactar borradores y responder preguntas sobre documentos, sin enviar datos a la nube y dentro de 12-16 GB de memoria unificada.
- Automatizacion de flujos con herramientas: el soporte etiquetado de function calling permite exponer funciones (lectura de archivos, busqueda local) y orquestar llamadas desde scripts Python sobre mlx-lm en un Mac mini o MacBook.
- Atencion a usuarios multilingue offline: al cubrir 15 idiomas, puede clasificar y responder en espanol, frances, aleman, arabe, etc., en aplicaciones de escritorio que no pueden depender de API externas.
- Prototipado de razonadores en entorno de investigacion: las etiquetas thinking permiten experimentar con cadenas de razonamiento y evaluar prompts a coste cero de inferencia, sin cuotas ni latencia de red.
- Ensenanza y demostraciones: desplegar el modelo en un aula o conferencia con unidades Apple ocultas o sin Wi-Fi, descargando un unico paquete de 5,04 GB.
- Integracion en la app Outlier: elegir Outlier Lite en el selector de modelos para obtener la misma calidad que el base con 4 bits y sin cuenta, lo que lo hace adecuado para pruebas rápidas de escritorio.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Test | Resultado | Metodologia |
|---|---|---|
| MMLU | 77,0% (154/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 (`cais/mmlu`) |
| HumanEval | No medido | |
| SWE-bench Verified | No medido | |

El propio autor advierte que en n=200 la cifra de MMLU puede desviarse hasta 7 puntos porcentuales en cualquier direccion y que la app distribuida es una build posterior a la medida, sin reevaluacion. No hay resultados publicados para comparar con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima declarada: 12 GB en Apple Silicon; la tarjeta lo etiqueta como "16gb-mac", por lo que 16 GB es el entorno recomendado.
- Espacio en disco: descarga de 5,04 GB (repo de 5,1 GB).
- GPU compatibles: unicamente Apple Silicon con Metal (M1, M2, M3 y M4, segun los tags); Mac mini, MacBook Air, MacBook Pro y Mac Studio. No hay version CUDA ni para GPU NVIDIA en este repositorio.
- Caben en GPU de consumo si, en el caso de Apple Silicon con al menos 16 GB de memoria unificada; no aplica a RTX 4090/A100/H100 con este formato.
- Despliegue: `mlx-lm` (comando `python -m mlx_lm.generate --model Outlier-Ai/Outlier-Lite-9B-MLX-4bit`) o la app Outlier para Mac y Windows (en Windows la inferencia se hace dentro de la app, no con MLX nativo segun la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Outlier-Lite-9B-MLX-4bit | 9B | No disponible | MMLU 77,0% en muestra de 200 (autor, no verificado) | Apache 2.0 | MLX 4-bit, Apple Silicon |
| Outlier-Nano-4B-MLX-4bit (mismo autor) | 4B | No disponible | No disponible | No disponible en la informacion | MLX 4-bit |
| Outlier-Quick-26B-MLX-4bit (mismo autor, MoE) | 26B (MoE) | No disponible | No disponible | No disponible en la informacion | MLX 4-bit |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en la informacion | Apache 2.0 | Pesos originales |

No se dispone de comparativas con modelos de 9B de terceros (Llama, Gemma, Phi, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado de MMLU es una muestra pequena (200 preguntas) con margen de error declarado de hasta 7 puntos; no es comparable con evaluaciones completas de 5-shot.
- HumanEval y SWE-bench Verified no estan medidos: no hay evidencia publicada de rendimiento en codigo o tareas de ingenieria.
- El modelo es solo de texto; no procesa imagenes ni audio.
- No se documenta la longitud de contexto: no deberia asumirse la ventana del base sin consultar la ficha de Qwen/Qwen3.5-9B.
- Al ser una cuantizacion 4-bit sin ajuste, puede haber degradacion respecto al base especialmente en tareas de razonamiento largo y en idiomas menos representados (tailandes, vietnamita, neerlandes, polaco).
- Licencia Apache 2.0 (la del base): uso comercial permitido con obligaciones de atribucion; el modelo es trabajo de los autores de Qwen, no de Outlier.
- La model card enlaza a outrlier.host con promociones comerciales y un precio Pro con descuento; no hay relacion documentada entre Outlier-Ai (esta organizacion) y outlier.ai (red de expertos / juegos de palabras) mas alla de la coincidencia de nombre.
- Riesgo de alucinacion no evaluado en la informacion disponible; los modelos de 9B en 4-bit suelen requerir validacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Modelo base: Qwen/Qwen3.5-9B (referenciado en la model card; no se aporta URL directa)
- App Outlier: https://outlier.host/ (con parametros utm_source=huggingface&utm_medium=modelcard)
- Benchmarks por tier: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Conversion comunitaria Qwen3.5-397B-A17B 4-bit: https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Conversion comunitaria Qwen3.8-27B 4-bit: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
