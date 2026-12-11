# Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit

## Resumen

Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit es una cuantizacion de 4 bits del modelo meta-llama/Llama-3.2-3B-Instruct de Meta, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. La desarrolla Xylolabs, un tercero independiente que aplica una calibracion basada en el metodo Hessian OBS (Optimal Brain Surgeon) con asignacion mixta de precision (4/6/8 bits) y grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16. El resultado ocupa 1,85 GB y esta disenado para ejecutarse en equipos Mac con memoria unificada a partir de 16 GB.

El modelo base es un transformer denso de 3.212.749.824 parametros (aproximadamente 3,2 mil millones) con una ventana de contexto de 128.000 tokens en su version original, aunque la model card de esta cuantizacion documenta soporte de 32K en los perfiles de hardware listados. Es un modelo instruido (ajustado para seguir instrucciones y mantener conversacion) que resuelve tareas de generacion de texto, razonamiento ligero y asistencia conversacional en entornos locales sin GPU dedicada.

Su relevancia actual radica en que permite desplegar un modelo de la familia Llama 3.2 en portatiles y mini-PC de Apple sin conexion a la nube, con una perdida de fidelidad medida y documentada (KL de 0,0347 frente a BF16 en WikiText-2, con 90,04% de acuerdo top-1). Es una opcion practica para desarrollo local, prototipado y aplicaciones de privacidad estricta en el ecosistema macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), decodificador autorregresivo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K en el modelo base; 32K documentado en los perfiles de hardware de esta cuantizacion |
| Tipos de cuantizacion | 4 bits con asignacion mixta 4/6/8 bits, grupos de 64, calibracion Hessian OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer denso con atencion por cabezas agrupadas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo original fue entrenado por Meta sobre un corpus multilingue de gran escala y posteriormente sometido a ajuste supervisado y optimizacion por preferencias (RLHF/DPO) para alinearlo con instrucciones y conversacion. Esta ficha no dispone del detalle exacto de tokens de entrenamiento ni de la composicion del dataset.

La innovacion de esta version concreta no esta en el entrenamiento sino en la cuantizacion post-entrenamiento: Xylolabs aplica una calibracion Hessian OBS que decide la precision por capa y por grupo (mezclando 4, 6 y 8 bits segun sensibilidad), manteniendo en BF16 los parametros criticos (normas, escalas y sesgos). La evaluacion se realiza midiendo divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite cuantificar la degradacion de forma objetiva. No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruido.
- Razonamiento basico y respuesta a preguntas sobre contexto proporcionado.
- Generacion y explicacion de codigo en lenguajes populares (heredado del modelo base).
- Matematicas de nivel escolar y aritmetica moderada.
- Soporte de tool calling y function calling segun las capacidades del modelo base Llama 3.2 Instruct.
- Capacidad multilingue limitada al conjunto de idiomas del modelo base (ocho idiomas oficiales).
- No incluye vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.generate` en un MacBook Air de 16 GB, permitiendo un chatbot privado sin conexion a internet y sin enviar datos a terceros.
- Prototipado rapido de aplicaciones LLM: desarrolladores que trabajan en Xcode o entornos Python en Apple Silicon pueden integrar el modelo via la libreria MLX para validar prompts y flujos antes de pasar a produccion en servidor.
- Generacion de codigo en el editor: con 32K de contexto documentado, puede mantener el contexto de varios ficheros y sugerir fragmentos o explicar funciones en un plugin de IDE local.
- Procesamiento de documentos confidenciales: resumen y extraccion de informacion de contratos o informes que no pueden salir del dispositivo, aprovechando la ventana de contexto amplia.
- Educacion y tutoria offline: despliegue en aulas o entornos sin red para asistencia en ejercicios de matematicas y explicaciones paso a paso.
- Automatizacion de tareas con tool calling: integracion en scripts de macOS que invocan funciones del sistema (calendario, ficheros) mediante function calling del modelo base.
- Evaluacion comparativa de cuantizaciones: sirve como referencia practica para medir el impacto de la cuantizacion 4-bit frente a la version 8-bit del mismo autor en tareas reales.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (no benchmarks de tareas estandar como MMLU o HumanEval):

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---|---|
| Tamano | 1,85 GB | 3,41 GB |
| WikiText-2 KL | 0,034749 | 0,000925 |
| WikiText-2 top-1 | 90,04% | 98,02% |
| Held-out KL | 0,042642 | 0,001348 |
| Held-out top-1 | 89,80% | 97,90% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 1,85 GB de pesos; con overhead de contexto y runtime, encaja holgadamente en 16 GB de memoria unificada.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer hardware: si, en MacBook Air, Mac mini, MacBook Pro y Mac Studio desde 16 GB de memoria unificada.
- Opciones de despliegue: libreria MLX (`mlx_lm`), con comando `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit | 3,2B | 32K documentado | MLX safetensors | Llama 3.2 Community | Hugging Face |
| Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit | 3,2B | 32K documentado | MLX safetensors | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,2B | 128K | safetensors | Llama 3.2 Community | Hugging Face |

La version 4-bit reduce el tamano a aproximadamente la mitad respecto a la 8-bit (1,85 GB frente a 3,41 GB) a costa de una perdida medible de fidelidad (KL 0,0347 frente a 0,0009). Frente al modelo BF16 original, ofrece menor huella de memoria y velocidad en Apple Silicon, con la contrapartida de la degradacion de cuantizacion y un contexto documentado menor (32K frente a 128K).

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: 90,04% de acuerdo top-1 en WikiText-2 implica que aproximadamente 1 de cada 10 predicciones difiere del modelo BF16.
- Riesgo de alucinacion inherente a un modelo de 3B parametros; no es adecuado para tareas que exijan alta precision factual sin verificacion.
- El contexto documentado en esta cuantizacion es de 32K, inferior a los 128K del modelo base; no se garantiza el rendimiento completo en ventanas mayores.
- Idiomas: la model card no declara idiomas para esta version; el modelo base esta optimizado para ocho idiomas y su rendimiento en otros es limitado.
- Licencia Llama 3.2 Community: permite uso comercial con restricciones (umbral de 700 millones de usuarios mensuales, obligacion de atribucion "Built with Llama" y cumplimiento de la politica de uso aceptable).
- Solo funciona en Apple Silicon mediante MLX; no es portable a otras plataformas sin reconversion.
- Es una cuantizacion de terceros no oficial de Meta; la responsabilidad sobre la fidelidad recae en Xylolabs.
- Autor con pocas descargas (99) y sin likes: menor validacion comunitaria que otras cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
