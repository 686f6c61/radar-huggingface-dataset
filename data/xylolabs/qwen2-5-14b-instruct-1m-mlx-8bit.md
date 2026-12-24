# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit

## Resumen

Qwen2.5-14B-Instruct-1M-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen2.5-14B-Instruct-1M, publicada por Xylolabs y orientada a inferencia en Apple Silicon mediante el framework MLX. El modelo base es un transformer denso de 14.000 millones de parametros de la familia Qwen2.5, ajustado para instrucciones y con una ventana de contexto extensa de hasta 1 millon de tokens en su version original.

Esta version concreta aplica una cuantizacion afina de 8 bits con grupo de 64 (g=64) y mantiene las normas, escalas y sesgos en BF16, lo que reduce el peso del repositorio a 15,69 GB frente a los aproximadamente 28 GB del modelo en BF16. El objetivo es ejecutar un modelo de 14B con contexto largo en equipos Apple con memoria unificada, sin depender de GPUs CUDA.

Su relevancia radica en que permite desplegar localmente un modelo de instrucciones con capacidad de contexto muy largo en portatiles y estaciones Mac, con una perdida de calidad medida (divergencia KL de 0,0016 sobre WikiText-2 frente a la referencia BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens en el modelo base; en esta cuantizacion MLX se documentan ventanas practicas de 8K a 32K segun memoria |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la ficha del autor (el modelo base Qwen2.5 soporta multitud de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer denso de 14.000 millones de parametros con atencion estandar y mecanismos de RoPE extendidos para alcanzar una ventana de contexto de 1 millon de tokens. El entrenamiento del base incluye preentrenamiento multilingue y posterior ajuste de instrucciones, aunque la model card de esta cuantizacion no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

La aportacion de Xylolabs es exclusivamente de cuantizacion: aplica cuantizacion affine de 8 bits con grupos de 64 elementos y conserva en BF16 las capas de normalizacion, las escalas y los sesgos para minimizar la degradacion. La model card reporta metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,001633 y acuerdo top-1 del 97,74% en WikiText-2, y KL de 0,000921 con top-1 del 98,21% en prosa reservada. Se ofrece tambien una variante de 4 bits con cuantizacion OBS (8,54 GB) con mayor degradacion (KL 0,0566 en WikiText-2).

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del ajuste Instruct del modelo base.
- Razonamiento multi-paso y resolucion de problemas, con soporte para cadenas de pensamiento.
- Generacion y comprension de codigo en multiples lenguajes, herencia de Qwen2.5.
- Matematicas y tareas de logica, con capacidad de contexto largo para documentos extensos.
- Soporte de tool calling y function calling en el modelo base Qwen2.5 (no verificado de forma especifica en esta cuantizacion).
- Capacidad de contexto muy largo: el modelo base admite hasta 1M tokens, aunque en MLX la ventana practica documentada es de 8K a 32K segun memoria disponible.
- Capacidades multilingues amplias en el modelo base (no detalladas en esta ficha).
- Sin capacidades de vision, audio ni modo thinking explicito documentadas en esta version.

## Casos de uso

- Analisis de documentos extensos en local: con ventanas de 32K tokens en Mac de 36 GB o mas, el modelo puede resumir contratos, informes tecnicos o libros completos sin enviar datos a la nube.
- Asistente de programacion en Apple Silicon: integrado con mlx-lm, permite autocompletado, revision de codigo y generacion de tests en un MacBook Pro sin GPU dedicada.
- Atencion al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno con historial extenso, util para soporte tecnico que requiera recordar interacciones previas.
- Procesamiento de corpus legales o medicos: la ventana de contexto permite analizar expedientes completos y extraer entidades o resumenes estructurados.
- Generacion de codigo en pipelines de desarrollo: con tool calling del modelo base, se puede integrar en flujos de CI/CD para revision automatica de pull requests.
- Investigacion academica en local: investigadores sin acceso a GPUs CUDA pueden reproducir experimentos de NLP con un modelo de 14B en hardware Apple.
- Chatbot personal con privacidad: despliegue en Mac mini o Mac Studio para asistentes que no pueden salir a servicios externos por requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card solo reporta metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---|---|
| Tamano | 15,69 GB | 8,54 GB |
| WikiText-2 KL | 0,001633 | 0,056638 |
| WikiText-2 top-1 | 97,74% | 90,77% |
| Held-out KL | 0,000921 | 0,019256 |
| Held-out top-1 | 98,21% | 93,36% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible. Para rendimiento del modelo base, consultar la model card de Qwen/Qwen2.5-14B-Instruct-1M.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,69 GB de pesos en 8 bits, mas overhead de KV cache; la model card recomienda 24 GB minimo para contexto de 8K.
- GPU recomendadas: Apple Silicon con memoria unificada (MacBook Pro, Mac mini, Mac Studio). No es compatible con CUDA; requiere MLX.
- Cabe en consumer GPU: si, en Mac con 24 GB o mas de memoria unificada. No aplica a GPUs NVIDIA/AMD convencionales sin conversion previa.
- Opciones de despliegue: mlx-lm (mlx_lm.generate), con soporte de servidor local de mlx-lm. No es directamente compatible con vLLM, llama.cpp, Ollama o TGI en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Configuraciones de contexto documentadas: 24 GB -> 8K; 36 GB -> 32K; 48 GB -> 32K; 64 GB -> 32K; 128 GB -> 32K; 256 GB -> 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 14B | 1M (base); 8K-32K practico en MLX | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 14B | 1M (base); practico segun memoria | MLX safetensors 4-bit OBS | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct-1M (BF16) | 14B | 1M | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct (sin 1M) | 14B | 128K | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes del mismo tamano (Llama 3.1 8B, Mistral 12B, etc.) no se incluye porque la informacion proporcionada no contiene datos de rendimiento comparativo. La ventaja diferencial de esta version es la ejecucion nativa en Apple Silicon con MLX y una perdida de calidad minima frente a BF16; la desventaja es que no es portable a CUDA sin reconversion.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base Qwen2.5, sin documentacion especifica en esta ficha.
- Riesgo de alucinacion: presente como en cualquier LLM de 14B; la cuantizacion 8-bit introduce una degradacion minima (KL 0,0016) pero no elimina alucinaciones.
- Limitacion de contexto: aunque el modelo base admite 1M tokens, en MLX la ventana practica documentada es de 8K a 32K segun memoria, por lo que no se aprovecha el contexto completo de 1M en la mayoria de configuraciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5 (tambien Apache 2.0).
- Portabilidad: los pesos estan en formato MLX y no son directamente utilizables en vLLM, llama.cpp, Ollama o TGI; requieren conversion o uso de mlx-lm.
- Idiomas: no se detalla la lista de idiomas soportados en esta ficha; el modelo base Qwen2.5 tiene soporte multilingue amplio pero no verificado aqui.
- Estado del repositorio: 0 likes y 277 descargas en el momento de la consulta; es una cuantizacion de terceros, no oficial de Qwen.
- Fecha de creacion y actualizacion: 2026-12-03 y 2026-12-23 respectivamente, segun los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
