# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen2.5-7B-Instruct-1M, publicada por Xylolabs el 3 de diciembre de 2026. El modelo base es un transformer decoder-only de Qwen2.5 con 7.000 millones de parametros (cifra nominal de la familia Qwen2.5-7B; el recuento de parametros de este repo no esta verificado) y una ventana de contexto nominal de 1M de tokens que, en esta cuantizacion, se documenta como utilizable hasta 32K tokens segun la tabla de hardware de la model card.

La relevancia de esta version es doble: por un lado, permite ejecutar un modelo conversacional de 7B en Apple Silicon con memoria unificada de solo 16 GB gracias a la cuantizacion de 8 bits (8,09 GB de repo) con decodificacion adicional de tokens limitada hasta 8K en ese minimo; por otro, la model card reporta una divergencia KL muy baja frente a la referencia BF16 (0,001335 en WikiText-2 y 0,001089 en prosa reservada), con una coincidencia top-1 del 97,58 % y 98,08 % respectivamente, lo que la convierte en una alternativa de calidad casi identica al modelo original pero optimizada para hardware de Apple.

La cuantizacion se presenta como companion de una version de 4 bits (OBS) del mismo autor, lo que permite elegir entre memoria (4,39 GB) y fidelidad (0,0013 de KL frente a 0,028 de KL). El modelo hereda las capacidades de Qwen2.5-Instruct: instrucciones, codigo, matematicas, tool calling y conversacion multilingue, aunque la model card no detalla los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion 8-bit affine con grupo de 64 y normas/scales/biases en BF16 |
| Parametros totales | No disponible (no verificado el recuento; modelo base nominal Qwen2.5-7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens nominales; 8K en 16 GB y 32K documentados en el resto de configuraciones |
| Tipos de cuantizacion | 8-bit affine (g=64) y 4-bit OBS en la variante companion |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 8,1 GB; 8,09 GB segun la tabla de accuracy) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only de la familia Qwen2 con atencion causal estandar y ventana de contexto extendida a 1M de tokens. Esta publicacion de Xylolabs no reentrena el modelo: aplica cuantizacion de 8 bits con cuantizacion affine por grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16 para preservar la precision numerica en las operaciones criticas. El resultado son 8,09 GB de pesos frente a los cerca de 15 GB del checkpoint BF16 original.

La model card no detalla el dataset de entrenamiento del modelo base, ni si hubo RLHF o DPO en su etapa de alineamiento; esa informacion corresponde al card de Qwen y no se reproduce aqui. La innovacion principal de esta publicacion es la fidelidad de la cuantizacion, evaluada mediante divergencia KL media y coincidencia top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada, con dos graficos asociados. No se reporta decodificacion especulativa, atencion linear ni otras tecnicas de aceleracion adicionales.

## Capacidades

- Generacion de texto conversacional e instruccional, con soporte de chat multi-turno.
- Razonamiento, resolucion de problemas matematicos y generacion de codigo (capacidades heredadas del Qwen2.5-7B-Instruct-1M, no evaluadas especificamente en la model card de esta cuantizacion).
- Soporte de tool calling y function calling, propio de la familia Qwen2.5-Instruct.
- Ventana de contexto extendida nominal de 1M tokens, utilizada hasta 32K segun la configuracion de memoria (8K en 16 GB).
- Capacidades multilingues heredadas del modelo base; la lista de idiomas no esta disponible en la model card.
- Integracion nativa con el ecosistema mlx-lm y Apple Silicon.
- Uso rapido con agentes de codigo mediante prompts de quickstart proporcionados en la card.

## Casos de uso

- Asistentes conversacionales en local en Mac: el modelo se ejecuta via mlx-lm con 8,09 GB de pesos, lo que permite sesiones multi-turno en MacBook Air de 16 GB con contextos de hasta 8K tokens sin conexion a la nube.
- Procesamiento de documentos largos en Mac Studio: con 64-256 GB de memoria unificada y contexto documentado de 32K, puede resumir o analizar contratos, documentacion tecnica o libros completos en un solo pase.
- Generacion de codigo asistida en entornos Apple: los modelos Qwen2.5-Instruct soportan completado de codigo, explicacion de funciones y generacion de tests; al ser cuantizado en 8 bits la perdida de calidad es minima (97,58 % top-1 en WikiText-2), lo que lo hace adecuado para autocompletado en IDE con latencia local.
- Automatizacion de tool calling en pipelines locales: el modelo puede recibir descripciones de herramientas en JSON y decidir invocaciones, integrándose en agentes de escritorio o scripts automatizados en Python/Node sin depender de APIs.
- Prototipado rapido de funcionalidades conversacionales: al pesar 8 GB y ejecutarse con mlx-lm en un solo comando, permite iterar sobre prompts y evaluar casos antes de decidir si escalar a un modelo mayor en servidor.
- Alternativa fiel al BF16 para investigacion: los datos de KL (0,0013) y top-1 (98 %) permiten usar esta cuantizacion como sustituto del checkpoint original en experimentos donde la memoria de la GPU/CPU es limitada y la precision numerica debe mantenerse cercana a la del modelo de referencia.
- Distribucion offline en dispositivos de desarrollador: los 309 descargas y el formato MLX hacen del modelo una opcion viable para demos y notebooks locales con poco ancho de banda.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,09 GB | 0,001335 | 97,58 % | 0,001089 | 98,08 % |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,028371 | 91,71 % | 0,021682 | 93,14 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 8,09 GB de pesos (repo de 8,1 GB). En 16 GB el contexto documentado es 8K; en 24, 36, 48, 64, 128 y 256 GB el contexto documentado es 32K.
- Hardware objetivo: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). No hay datos de despliegue en NVIDIA, AMD o CPU x86.
- Cabe en GPU/SoC consumer de gama alta: si, en cualquier Mac con 16 GB o mas de memoria unificada, segun la tabla de la card.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit --prompt "Hello"`), mas el ecosistema MLX de Apple. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Libreria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | No verificado (base 7B nominal) | 1M nominal / 32K documentado | MLX safetensors 8-bit, 8,09 GB | Apache-2.0 | HF, 309 descargas |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | No verificado (base 7B nominal) | 1M nominal / 32K documentado | MLX safetensors 4-bit, 4,39 GB | Apache-2.0 | HF, companion en la card |
| Qwen/Qwen2.5-7B-Instruct-1M (BF16) | 7B nominal | 1M | Safetensors BF16 (~15 GB) | Apache-2.0 | HF, referencia oficial |

La comparativa con modelos de otros proveedores (Llama 3.1 8B, Mistral, Gemma 2) no esta cubierta por la informacion disponible; la card no ofrece datos cruzados.

## Limitaciones y advertencias

- No hay evaluacion de sesgos, toxicidad ni alucinacion en la model card; hereda las limitaciones del modelo base Qwen2.5-7B-Instruct-1M sin analisis adicional.
- La ventana de 1M tokens es nominal; en la practica esta cuantizacion se documenta hasta 32K (32K en 24 GB o mas, 8K en 16 GB), por lo que contextos superiores no estan soportados en la tabla oficial de hardware.
- El recuento de parametros no esta verificado por Hugging Face, y la card advierte de no inferir tamano de pesos ni VRAM a partir de el; el numero relevante es el repo de 8,1 GB.
- Compatibilidad restringida a Apple Silicon y libreria MLX; no se documenta despliegue en vLLM, Ollama, llama.cpp o inferencia en GPU NVIDIA, lo que limita el uso en servidores convencionales.
- La cuantizacion de 4 bits del mismo autor tiene una KL 21 veces mayor (0,0284 frente a 0,0013); si el caso de uso es critico en precision numerica, la variante de 8 bits es la recomendada.
- La licencia Apache-2.0 permite uso comercial, pero no hay evaluacion legal de los datos de entrenamiento del modelo base en la card.
- No hay informe de latencias ni throughput; no sirve una estimacion de produccion a partir de la card.
- La lista de idiomas no esta publicada, por lo que no se puede garantizar calidad multilingue fuera de lo que indique la documentacion de Qwen2.5.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Variante 4-bit companion: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Run guide del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
