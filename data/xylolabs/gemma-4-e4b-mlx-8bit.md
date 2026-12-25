# Xylolabs/gemma-4-E4B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E4B-MLX-8bit` es una cuantizacion a 8 bits en formato MLX del modelo base `google/gemma-4-E4B`, la variante pequena de la familia Gemma 4 de Google DeepMind. La convierte Xylolabs para su ejecucion con la libreria `mlx-lm` en hardware Apple Silicon, lo que traslada un modelo de 4,5B parametros efectivos a un formato de pesos optimizado para memoria unificada y ejecucion local en Mac.

El modelo original pertenece a la generacion Gemma 4, que combina arquitecturas densas y Mixture-of-Experts, atencion hibrida con ventana deslizante y atencion global, y una ventana de contexto de 128K tokens en las variantes pequenas (hasta 256K en las medianas). Gemma 4 anade razonamiento con modos de pensamiento configurables, soporte multimodal nativo (texto, imagen, video y audio en E2B, E4B y 12B) y funciones de tool calling y agentes.

La relevancia de esta publicacion concreta es practica: permite ejecutar un modelo capaz de razonamiento, codigo y llamadas a funciones en un portatil Apple con un coste de fidelidad minimo frente a los pesos BF16 originales (KL de 0,007654 y 96,1% de coincidencia top-1 en WikiText-2 segun datos del autor). Es una cuantizacion orientada a produccion local, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (ventana deslizante local + atencion global, capa final siempre global); segun la informacion disponible no se confirma si E4B es denso o MoE |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings) |
| Parametros activos | No disponible (la model card del upstream no confirma si E4B es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 8-bit (esta publicacion); 4-bit disponible en `Xylolabs/gemma-4-E4B-MLX-4bit` |
| Idiomas soportados | Mas de 140 idiomas segun la familia Gemma 4; la ficha individual del repo no detalla lista |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx-lm`, tamano de repo 8,0 GB |

## Arquitectura y entrenamiento

Gemma 4 emplea una arquitectura de atencion hibrida que intercala capas de atencion de ventana deslizante local con capas de atencion global completa, garantizando que la ultima capa seja global. En las capas globales se unifican Keys y Values y se aplica Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. Las variantes E2B y E4B estan disenadas para ejecucion en dispositivo, con 4,5B parametros efectivos (8B contando embeddings) en el caso de E4B.

La model card del upstream indica que Gemma 4 se distribuye en variantes pre-entrenadas e instruction-tuned, con modos de pensamiento configurables y soporte nativo del rol `system`. No detalla en el texto disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas especificas como RLHF o DPO. Las etiquetas think que menciona la model card no aparecen con detalle en la informacion proporcionada. El proceso de Xylolabs consiste en convertir los pesos BF16 a MLX y cuantizarlos a 8 bits, manteniendo un KL de 0,007654 frente a BF16 original.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables.
- Programacion y tareas de codigo con mejoras destacadas en la familia Gemma 4.
- Function calling nativo y soporte de agentes autonomos multi-paso.
- Capacidades multimodales del modelo base: texto, imagen con aspect ratio y resolucion variables, video y audio nativo en E2B, E4B y 12B. La model card del repo de cuantizacion indica que estos pesos son text-only en MLX.
- Soporte multilingue de mas de 140 idiomas segun la familia.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Contexto extendido de 128K tokens, adecuado para tareas de contexto largo en dispositivo.

## Casos de uso

- Asistente local en Mac con privacidad total: ejecucion en Apple Silicon con MLX y 8-bit conserva alta fidelidad (96,1% top-1 en WikiText-2) y permite mostrar el modelo en portatil sin enviar datos a la nube.
- Generacion de codigo con tool calling en flujos locales: el modelo soporta function calling nativo y agentes, de modo que puede invocarse desde scripts de autocompletado o revision de codigo en repositorios personales.
- Prototipado de agentes multi-paso en portatil: con 128K de contexto y soporte de rol `system`, permite disenar y depurar agentes con herramientas antes de llevarlos a servidor.
- Analisis de documentos largos: 128K tokens admiten resumen y busqueda sobre informes, contratos o expedientes completos sin trocear en exceso.
- Chatbot multilingue offline: la cobertura de mas de 140 idiomas de la familia facilita asistencia en varias lenguas sin servicio externo.
- Investigacion sobre cuantizacion: el repo publica metricas de KL y agreement top-1, lo que permite comparar el impacto de 8-bit frente a 4-bit y BF16 para decidir el compromiso calidad/tamano.

## Benchmarks y rendimiento

| Metrica | Xylolabs MLX 8-bit (7,930 GB) | Xylolabs MLX 4-bit (5,282 GB) |
|---|---:|---:|
| WikiText-2 KL vs BF16 | 0,007654 | 0,026612 |
| WikiText-2 top-1 | 96,127% | 93,049% |
| Held-out KL | 0,007133 | 0,022053 |
| Held-out top-1 | 96,196% | 93,833% |
| Answer check | 6/7 | 6/7 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 8,0 GB; en Apple Silicon con memoria unificada se recomienda al menos 10-12 GB libres para cargar los pesos y mantener el contexto, mas adicional para KV cache en contextos largos.
- GPU recomendadas: Apple Silicon con 16 GB o mas (M1 Pro en adelante, M2/M3/M4 Max). La cuantizacion MLX esta pensada para Metal en chips Apple.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada de 16 GB o superior; en GPU NVIDIA no aplica directamente sin reconvertir los pesos.
- Despliegue: `mlx-lm==0.32.2` segun quickstart del autor. No hay indicacion de soporte para vLLM, llama.cpp u Ollama en esta publicacion concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B MLX 8-bit | 4,5B efectivos (8B con embeddings) | 128K | 8-bit | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs gemma-4-E4B MLX 4-bit | 4,5B efectivos (8B con embeddings) | 128K | 4-bit | Apache 2.0 | Hugging Face (MLX) |
| google/gemma-4-E4B (BF16) | 4,5B efectivos (8B con embeddings) | 128K | BF16 | Apache 2.0 | Hugging Face (original) |

No se han identificado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce desviacion frente a BF16: KL 0,007654 en WikiText-2 y 96,13% de coincidencia top-1, aceptable pero no identica.
- Dice la model card del repo que estos pesos MLX son text-only, aunque el modelo base sea multimodal; no deben usarse para imagen, audio o video.
- El tamano declarado de parametros es sin verificar segun la ficha de Hugging Face; no conviene inferir VRAM solo del contador de descargas.
- Riesgo de alucinacion y sesgos no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el `NOTICE` y la licencia del modelo upstream.
- No hay benchmarks estandar publicados para esta cuantizacion; su calidad en razonamiento, codigo o matematica hereda la del modelo base pero no esta verificada aqui.
- Restriccion de despliegue: los pesos estan en formato MLX, por lo que no se puede ejecutar en NVIDIA, vLLM o llama.cpp sin reconvertir.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model card upstream fijada: https://huggingface.co/google/gemma-4-E4B/blob/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd/README.md
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
