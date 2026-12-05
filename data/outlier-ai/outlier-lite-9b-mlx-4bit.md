# Outlier-Ai/Outlier-Lite-9B-MLX-4bit

## Resumen

Outlier-Lite-9B-MLX-4bit es una conversión a MLX de 4 bits del modelo Qwen3.5-9B, publicada por Outlier-Ai. No se trata de un fine-tune ni de un merge: el autor declara explícitamente que solo se han cuantizado los pesos del modelo base sin modificar su comportamiento. Su objetivo es ejecutar un LLM de casi 9.000 millones de parámetros de forma local y totalmente offline en ordenadores Apple Silicon con al menos 12 GB de memoria unificada, empaquetado como el nivel "Lite" de la aplicación Outlier para macOS.

El modelo conserva las capacidades del Qwen3.5-9B original: generación de texto, razonamiento con modo de pensamiento (etiquetas think), tool calling y soporte para 15 idiomas, incluido el castellano. La relevancia actual reside en que ofrece una vía práctica de inferencia privada en hardware de consumo (MacBook Air, Mac mini, MacBook Pro), sin dependencia de la nube, con un tamaño de descarga de 5,04 GB y una licencia Apache 2.0 que permite uso comercial.

La ficha se basa únicamente en la información publicada en Hugging Face y en la model card del autor. Los datos de benchmarks son escasos y de muestra pequeña, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), pesos cuantizados en MLX 4-bit |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX), formato 4bit |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3.5-9B, un transformer denso de la familia Qwen3.5 desarrollada por el equipo de Qwen (Alibaba). Outlier-Ai no aporta informacion sobre el entrenamiento original del modelo base: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La unica intervencion del autor es la conversion de pesos a MLX en precision de 4 bits, sin fine-tuning ni fusion de modelos, segun declara la model card.

La innovacion tecnica relevante no esta en el modelo en si, sino en el formato: la cuantizacion MLX 4-bit permite cargar un modelo de casi 9B en aproximadamente 5 GB de disco y ejecutarlo sobre Metal en Apple Silicon con 12 GB de memoria unificada como minimo. El modelo base incluye modo de razonamiento (etiquetas think) y soporte de tool calling, capacidades que se conservan tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional y de instrucciones (chat, instruct).
- Razonamiento explicito mediante modo de pensamiento (etiquetas think).
- Tool calling y function calling, segun los tags del repositorio.
- Uso en agentes y razonamiento multi-paso (tag tool-use, reasoning).
- Soporte multilingue en 15 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local y offline en Apple Silicon (M1, M2, M3, M4), sin conexion a la nube.
- Inferencia privada en dispositivo (private-ai, on-device, no-cloud).
- Integracion con la aplicacion Outlier para macOS como nivel Lite.

## Casos de uso

- Asistente personal offline en MacBook Air: el modelo se ejecuta con 12 GB de memoria unificada y 5,04 GB de descarga, lo que permite un asistente conversacional privado sin enviar datos a la nube, adecuado para notas, redaccion y consultas cotidianas.
- Automatizacion de flujos con tool calling: al conservar las capacidades de function calling del Qwen3.5-9B, puede integrarse en scripts locales que invoquen APIs o herramientas del sistema mediante mlx-lm, por ejemplo para consultar calendarios o ejecutar comandos.
- Procesamiento de documentos confidenciales: sectores como legal o salud pueden resumir y clasificar textos sensibles en local, evitando la exposicion de datos a servicios externos, gracias a la licencia Apache 2.0 y a la ejecucion en dispositivo.
- Desarrollo y prototipado en Mac: investigadores y desarrolladores pueden probar prompts, modos de razonamiento y esquemas de tool calling con `python -m mlx_lm.generate` antes de desplegar en infraestructura mayor.
- Atencion al cliente multilingue en pequeno comercio: el soporte de 15 idiomas permite responder consultas en castellano, ingles, frances o aleman desde una maquina local, sin costes de API.
- Educacion y tutoria: el modo de razonamiento permite generar explicaciones paso a paso de problemas de matematicas o logica en un equipo de sobremesa Mac mini, con privacidad para el alumnado.
- Generacion de codigo asistida en el editor: aunque no hay benchmarks de codigo publicados, el modelo base Qwen3.5 esta orientado a tareas de programacion; puede usarse como autocompletado local en entornos integrados de desarrollo sobre macOS.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los siguientes (declarados, no verificados de forma independiente):

| Test | Resultado | Metodologia |
|---|---|---|
| MMLU | 77,0 % (154/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | No medido | - |
| SWE-bench Verified (agentico) | No medido | - |
| Velocidad de decodificacion en M1 Ultra | 53,4 tok/s | Medido el 2026-04-29 |

El propio autor advierte que con n=200 el margen de error del MMLU puede alcanzar 7 puntos porcentuales en cualquier direccion, y que la aplicacion distribuida es una build posterior a la medida, por lo que las cifras no se han vuelto a ejecutar sobre ella. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 12 GB (Apple Silicon).
- Tamano de descarga: 5,04 GB en cuantizacion 4-bit.
- GPU compatibles: chips Apple M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac mini, Mac Studio); no se contemplan GPU NVIDIA ni AMD en esta conversion.
- No cabe en GPU de consumo tipo RTX 4090 mediante este formato; para CUDA seria necesario un formato GGUF o similar no incluido en este repositorio.
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm.generate`), aplicacion Outlier para macOS (`brew install --cask outlier-host/tap/outlier`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Rendimiento medido: 53,4 tok/s de decodificacion en un M1 Ultra (dato del autor, 2026-04-29); no se dispone de datos de latencia ni throughput para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Lite-9B-MLX-4bit | 8,95B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face, app Outlier (gratis) |
| Outlier-Nano-4B-MLX-4bit | Aproximadamente 4B (no confirmado) | No disponible | MLX 4-bit | No disponible | Hugging Face, app Outlier (gratis) |
| Outlier-Quick-26B-MLX-4bit | Aproximadamente 26B, MoE | No disponible | MLX 4-bit | No disponible | Hugging Face, app Outlier (Pro) |
| Outlier-Core-27B-MLX-4bit | Aproximadamente 27B | No disponible | MLX 4-bit | No disponible | Hugging Face, app Outlier (Pro) |

Los datos de los modelos comparables provienen unicamente de los enlaces listados en la model card y no se han verificado; los parametros se infieren de los nombres y deben confirmarse en sus respectivas fichas. No se dispone de comparativas de rendimiento con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit puede degradar la calidad respecto al Qwen3.5-9B en precision completa; el autor no publica una comparativa entre ambos.
- El benchmark MMLU se basa en solo 200 preguntas, con un margen de error declarado de hasta 7 puntos porcentuales.
- No hay resultados publicados de HumanEval, SWE-bench ni otras tareas de codigo o agenticas, por lo que el rendimiento en programacion no esta verificado.
- Riesgo de alucinacion inherente a los LLM; no se documentan medidas especificas de mitigacion en esta conversion.
- No se detallan sesgos conocidos del modelo base ni evaluaciones de seguridad en la informacion disponible.
- La longitud de contexto no se especifica; conviene consultar la ficha del Qwen3.5-9B original antes de usarlo con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el autor recuerda que el merito del modelo corresponde a los autores del modelo base y que Outlier solo realizo la conversion de pesos.
- El modelo esta pensado exclusivamente para Apple Silicon; no es portable a CUDA, ROCm ni CPU x86 en este formato.
- La aplicacion Outlier incluida en la comparativa es de pago en sus niveles Pro (16,99 USD en oferta de Black Friday hasta el 2 de diciembre, despues 39 USD), aunque el nivel Lite es gratuito.
- Las cifras de rendimiento se midieron en una build anterior a la distribuida y no se han revalidado.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Aplicacion Outlier: https://outlier.host/
- Benchmarks por nivel: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Plus 397B (Qwen3.5-397B-A17B): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (Qwen3.8-27B): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
