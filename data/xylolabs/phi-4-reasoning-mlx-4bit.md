# Xylolabs/Phi-4-reasoning-MLX-4bit

## Resumen

Phi-4-reasoning-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs en formato MLX nativo para Apple Silicon. La cuantizacion emplea una mezcla de precisiones de 4, 6 y 8 bits en capas de atencion y FFN con escalas y sesgos en BF16 (esquema affine con grupo de 64), un enfoque mas agresivo que una cuantizacion 4-bit uniforme que persigue reducir el peso del modelo a 8.57 GB manteniendo una fidelidad alta frente a la referencia BF16.

El objetivo es claro: llevar un modelo de razonamiento de calidad a portatiles y equipos de escritorio con memoria unificada de 16 a 64 GB, algo imposible con la version original en BF16. La model card documenta una divergencia KL media de 0.0167 en WikiText-2 y una concordancia top-1 del 93.70% frente al BF16 de referencia, lo que lo converti en una opcion atractiva para inferencia local sin GPU dedicada.

El modelo conserva las capacidades de razonamiento de Phi-4-reasoning (cadena de pensamiento, matematicas y codigo) y se distribuye bajo licencia MIT, sin restricciones comerciales. Su relevancia actual esta en ser una de las pocas cuantizaciones de alta calidad publicadas para el stack MLX de Apple, con instrucciones de ejecucion directas via mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo de texto, base microsoft/Phi-4-reasoning (codigo de configuracion "phi3" en la cuantizada) |
| Parametros totales | no disponible (recuento de repositorio sin verificar en la ficha) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32K por defecto en Mac con 24 GB o mas; 8K documentado para Mac de 16 GB |
| Tipos de cuantizacion | MLX 4-bit mixed-precision (4-bit / 6-bit / 8-bit en capas affine con group size 64; escalas, sesgos y normas en BF16) |
| Idiomas soportados | no disponible en la informacion de la tarjeta; hereda el soporte de idiomas del modelo base microsoft/Phi-4-reasoning |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de microsoft/Phi-4-reasoning realizada sobre el commit `1de18ec9` del modelo original. La arquitectura subyacente es la de Phi-4-reasoning, un transformer generativo de texto auto-regresivo, y no se introduce ningun cambio arquitectonico; unicamente se reduce la precision de los pesos mediante cuantizacion OBS (optimal brain surgery/surgeon, segun la nomenclatura de la model card) en un esquema mixto affine con factor de grupo 64, manteniendo escalas, sesgos y capas de normalizacion en BF16.

No se ha publicado en la informacion disponible el detalle del entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni si existen innovaciones tecnicas adicionales en el proceso de cuantizacion mas alla del esquema de precision mixta. Xylolabs publica ademas una variante 8-bit (15.58 GB) y documenta metricas comparativas de KL y top-1 frente a la referencia BF16, pero no datos de entrenamiento ni del proceso completo.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento: el modelo base Phi-4-reasoning esta orientado a producir cadenas de pensamiento antes de la respuesta final (etiquetas think en la model card del modelo base; no se reproducen literales aqui).
- Razonamiento matematico y logico de varios pasos: el modelo base se ha disenado para tareas que requieren descomposicion y verificacion, con soporte de cadenas de pensamiento largas dentro del contexto de 32K.
- Generacion de codigo y asistencia de programacion: al heredar las capacidades del modelo base, puede completar codigo, explicarlo y resolver problemas de programacion, aunque no se han publicado benchmarks en la informacion disponible.
- Conversacion multi-turno: el modelo se etiqueta como `conversational`, con plantilla de chat compatible con la del modelo base.
- Contexto extenso: hasta 32K tokens documentados en Mac con 24 GB o mas (8K en equipos de 16 GB), adecuado para documentos largos y sesiones de razonamiento encadenado.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes autonomos, multimodalidad (vision/audio) o capacidades multilingues especificas en la model card de esta cuantizacion.

## Casos de uso

- **Asistencia de programacion local en portatiles Apple Silicon**: la cuantizacion 4-bit cabe en Mac de 16 GB de memoria unificada con contexto de 8K, permitiendo autocompletar codigo y resolver problemas en sin conexion sin enviar datos a la nube.
- **Razonamiento matematico y resolucion de problemas de varios pasos**: el modelo base esta especializado en cadenas de razonamiento; el modo de thinking y el contexto de 32K permiten plantear problemas complejos y verificarlos antes de dar la respuesta final.
- **Analisis de documentos largos en local**: con 32K tokens de contexto, se pueden introducir articulos, informes o transcripciones completas y pedir resumenes o razonamiento sobre ellos, manteniendo la privacidad en el dispositivo.
- **Prototipado rapido con mlx-lm**: el comando `mlx_lm.generate` y la libreria mlx-lm permiten arrancar el modelo en una linea para experimentos de investigacion o pruebas de prompts de razonamiento.
- **Aplicaciones de chat conversacional en apps de escritorio de macOS**: al ser un modelo conversacional cuantizado y bajo licencia MIT, puede integrarse en aplicaciones nativas Mac sin coste de licencia ni infraestructura en la nube.
- **Generacion de codigo y asistencia de programacion en el IDE**: para autocompletar y explicar codigo en un flujo de trabajo con agentes de programacion; la model card incluye un prompt listo para que un agente de codigo ejecute el modelo en mlx-lm, ademas del enlace a una guia en modelzoo.xylolabs.com.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y concordancia top-1 en WikiText-2 y en prosa retenida). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (mixed 4/6/8-bit affine g=64, BF16 norms/scales/biases) | 8.57 GB | 0.016709 | 93.70% | 0.009729 | 95.21% |
| Xylolabs MLX 8-bit | 15.58 GB | 0.000518 | 98.29% | 0.000409 | 98.58% |

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: 8.57 GB de pesos en 4-bit, con cabida documentada segun la tabla del autor: 16 GB (contexto 8K), 24/36/48/64/128/256 GB (contexto 32K).
- **GPU recomendadas**: no hay GPU dedicada; es un modelo MLX exclusivo para Apple Silicon (Apple M1/M2/M3/M4). No se publican recomendaciones para GPU NVIDIA u otras.
- **Si cabe en consumer GPU**: si, siempre que se disponga de Apple Silicon con al menos 16 GB de memoria unificada; no esta pensado para GPU NVIDIA/AMD.
- **Opciones de despliegue**: ml-explore/mlx-lm (comando `mlx_lm.generate`), guia de Xylolabs Model Zoo (modelzoo.xylolabs.com), y libreria MLX. No se documenta soporte directo con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.
- **Tamanos de repo**: 8.6 GB en total (pesos 4-bit) frente a los 15.58 GB de la variante 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-MLX-4bit | no disponible (recuento sin verificar) | 8K-32K segun memoria | KL 0.0167 / top-1 93.70% (WikiText-2) | MIT | Hugging Face, MLX |
| Xylolabs/Phi-4-reasoning-MLX-8bit | no disponible (recuento sin verificar) | 32K | KL 0.0005 / top-1 98.29% | MIT | Hugging Face, MLX |
| microsoft/Phi-4-reasoning | no disponible en la ficha | no disponible en la ficha | referencia BF16 | MIT (heredada) | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de precision: frente a la referencia BF16, la concordancia top-1 es del 93.70% en WikiText-2 y del 95.21% en prosa retenida; el 8-bit reduce la divergencia en mas de un orden de magnitud, por lo que en tareas sensibles a la precision es preferible la variante 8-bit.
- Sesgos conocidos: la model card no documenta sesgos evaluados; el modelo base puede reflejar sesgos del entrenamiento original.
- Riesgo de alucinacion: propio de los modelos de lenguaje generativos; el modo de razonamiento puede alargar las respuestas y en ocasiones puede producir cadenas de pensamiento plausibles con errores.
- Dependencia de hardware Apple Silicon: el formato MLX esta disenado para Apple Silicon; no se documenta ejecucion en GPU NVIDIA ni en CPU generica.
- Limitacion de contexto en equipos de 16 GB: el contexto se reduce a 8K tokens frente a los 32K documentados en equipos de 24 GB o mas.
- Idiomas: no se especifica el soporte multilingue en la informacion disponible; el comportamiento en idiomas distintos del ingles no esta garantizado por la tarjeta.
- Licencia MIT: sin restricciones de uso comercial documentadas, aunque deben cumplirse los terminos MIT (aviso de copyright y de permisos).
- El recuento de parametros no esta verificado en la ficha; no debe inferirse el tamano del modelo a partir de la etiqueta de parametros del repositorio.

## Enlaces

- [Hugging Face: Xylolabs/Phi-4-reasoning-MLX-4bit](https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit)
- [Modelo base: microsoft/Phi-4-reasoning](https://huggingface.co/microsoft/Phi-4-reasoning)
- [Variante 8-bit: Xylolabs/Phi-4-reasoning-MLX-8bit](https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit)
- [Guia de ejecucion en el Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/phi-4-reasoning-mlx-4bit/)
- [Repositorio ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio XylolabsInc/tensix-bfp-gptq (assets de marca)](https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg)
- [BENCHMARKS.md (referenciado en la model card)](https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit/blob/main/BENCHMARKS.md)
