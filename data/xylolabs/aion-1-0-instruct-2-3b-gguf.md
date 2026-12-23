# Xylolabs/Aion-1.0-Instruct-2.3B-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-GGUF es la version cuantizada en formato GGUF del modelo instructivo Aion-1.0-Instruct-2.3B de Microsoft, publicada por Xylolabs para su uso con llama.cpp. El modelo base tiene 2.288.831.488 parametros (aproximadamente 2,3B) y esta orientado a generacion de texto conversacional en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.

Su relevancia practica radica en que permite ejecutar un modelo instructivo multilingue de ~2,3B en hardware de consumo mediante cuantizacion, con una matriz de cuantizaciones que va desde Q8_0 (2,44 GB) hasta IQ1_S (0,68 GB), acompanada de metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16. La licencia es MIT tanto para el modelo base como para esta conversion.

Un caveat tecnico importante: llama.cpp estandar no reconoce la arquitectura `aion`, por lo que es obligatorio aplicar el parche `aion-llama.cpp.patch` incluido en el repositorio y usar el flag `--jinja` al lanzar el servidor o la CLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aion (arquitectura propia no reconocida por llama.cpp estandar; requiere parche) |
| Parametros totales | 2.288.831.488 (~2,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (calibradas con imatrix) |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo base en microsoft/Aion-1.0-Instruct-2.3B) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de una arquitectura denominada `aion`, que llama.cpp estandar no soporta y que requiere un parche especifico (`aion-llama.cpp.patch`). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineamiento.

Lo que si se documenta es el proceso de cuantizacion: Xylolabs convirtio los pesos del modelo base a GGUF y genero 18 variantes de cuantizacion calibradas con imatrix. La calidad de cada cuantizacion se mide con divergencia KL media y acuerdo top-1 frente a la referencia BF16 GGUF de `microsoft/Aion-1.0-Instruct-2.3B`, evaluadas a `-c 4096` sobre WikiText-2 y un conjunto held-out. La divergencia KL del chat no se reporta porque su texto de test comparte elementos con el texto de calibracion.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `chat`).
- Instrucciones y conversaciones multi-turno con plantilla Jinja (`--jinja` obligatorio).
- Soporte multilingue en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en espanol: el modelo cubre espanol entre sus ocho idiomas y, con cuantizaciones Q4_K_M (1,57 GB) o Q5_K_M (1,77 GB), puede ejecutarse en portatiles con GPU de consumo para chat multi-turno con hasta 32.768 tokens de contexto.
- Prototipado rapido de aplicaciones de chat: al ser un modelo de ~2,3B con licencia MIT, es adecuado para iterar sobre prompts y plantillas Jinja en entornos de desarrollo sin coste de API.
- Despliegue en dispositivos con recursos limitados: las variantes IQ3_M (1,18 GB) o Q3_K_M (1,25 GB) permiten inferencia en equipos con poca VRAM o incluso CPU, aceptando una perdida de calidad medible (acuerdo top-1 del 89,23% y 69,37% respectivamente).
- Traduccion y generacion multilingue ligera: la cobertura de en, de, es, pt, it, fr, zh y ja permite tareas de parafraseo, resumen o generacion en esos idiomas sin cambiar de modelo.
- Evaluacion de cuantizaciones en pipelines de investigacion: la tabla de KL y top-1 por cuantizacion facilita elegir el punto de equilibrio tamano/calidad para un presupuesto de memoria concreto.
- Servidor local compatible con API: el ejemplo con `llama-server` y `--jinja` permite exponer el modelo como endpoint HTTP para integrarlo en herramientas internas o clientes tipo OpenAI-compatible.
- Fine-tuning o destilacion sobre el modelo base: quien necesite pesos completos puede partir de `microsoft/Aion-1.0-Instruct-2.3B` en safetensors y usar la version GGUF solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Lo que si se publica es la fidelidad de cada cuantizacion frente a la referencia BF16, medida como divergencia KL media y acuerdo top-1 a `-c 4096`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 2,44 GB | 0,00230 | 97,73% | 0,00215 | 97,13% |
| Q6_K | 2,03 GB | 0,00329 | 96,95% | 0,00349 | 96,04% |
| Q5_K_M | 1,77 GB | 0,00475 | 96,52% | 0,00510 | 95,50% |
| Q4_K_M | 1,57 GB | 0,00787 | 95,11% | 0,00857 | 94,51% |
| Q4_K_S | 1,40 GB | 0,01511 | 93,54% | 0,01750 | 92,27% |
| IQ4_NL | 1,40 GB | 0,03093 | 91,12% | 0,04152 | 88,76% |
| IQ4_XS | 1,28 GB | 0,02214 | 92,07% | 0,02767 | 90,76% |
| Q3_K_M | 1,25 GB | 0,42541 | 69,37% | 0,51608 | 64,49% |
| IQ3_M | 1,18 GB | 0,04646 | 89,23% | 0,05629 | 86,33% |
| IQ3_S | 1,15 GB | 0,13329 | 81,85% | 0,23148 | 74,56% |
| Q2_K | 1,01 GB | 0,16777 | 80,13% | 0,20878 | 76,09% |
| IQ3_XXS | 1,00 GB | 0,17493 | 79,65% | 0,26975 | 73,08% |
| IQ2_M | 0,92 GB | 0,69327 | 60,66% | 0,74614 | 58,04% |
| IQ2_S | 0,87 GB | 0,31860 | 73,24% | 0,42828 | 66,97% |
| IQ2_XS | 0,84 GB | 0,44656 | 69,49% | 0,61953 | 62,01% |
| IQ2_XXS | 0,78 GB | 0,71532 | 62,87% | 0,98179 | 52,38% |
| IQ1_M | 0,72 GB | 1,33237 | 50,09% | 2,05861 | 33,91% |
| IQ1_S | 0,68 GB | 2,51074 | 33,04% | 3,41691 | 19,27% |

Observaciones derivadas de la tabla: Q4_K_M mantiene un 95,11% de acuerdo top-1 con un 64% del tamano de Q8_0, mientras que IQ3_M ofrece un 89,23% con 1,18 GB. Por debajo de IQ3 la degradacion es abrupta (Q3_K_M cae al 69,37% y las variantes IQ2/IQ1 quedan por debajo del 75%, con IQ1_S en el 33,04%).

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,7 GB (IQ1_S) y ~2,5 GB (Q8_0) solo para los pesos; hay que sumar el espacio de la KV cache para el contexto configurado (32.768 tokens en los ejemplos).
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM para Q8_0 con contexto moderado; para contexto completo de 32.768 tokens conviene disponer de 6-8 GB. GPU de datacenter (A100, H100) no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060, RTX 4090 o incluso iGPU con memoria unificada, usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con el parche `aion-llama.cpp.patch` aplicado sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333`; requiere `--jinja`. No se documenta soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en benchmarks del modelo base ni de sus cuantizaciones, por lo que no es posible una comparativa cuantitativa fiable. Como referencia estructural, se puede comparar con otros modelos instructivos de ~2-3B en GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-GGUF | ~2,3B | 32.768 | MIT | Si (requiere parche en llama.cpp) |
| Llama 3.2 3B Instruct | ~3,2B | 128.000 | Llama 3.2 Community License | Si (soporte nativo) |
| Qwen2.5 3B Instruct | ~3,1B | 32.768 | Apache 2.0 | Si (soporte nativo) |
| Gemma 2 2B Instruct | ~2,6B | 8.192 | Gemma Terms of Use | Si (soporte nativo) |

La ventaja diferencial de Aion-1.0-Instruct-2.3B-GGUF es la licencia MIT y la matriz de 18 cuantizaciones con metricas de fidelidad publicadas; la desventaja es la necesidad de aplicar un parche a llama.cpp, frente al soporte nativo de las alternativas.

## Limitaciones y advertencias

- Requiere aplicar el parche `aion-llama.cpp.patch` a llama.cpp en un commit concreto; sin el, el modelo no carga. El flag `--jinja` es obligatorio.
- No hay benchmarks de tareas publicados (MMLU, HumanEval, GSM8K), por lo que la calidad real en razonamiento, codigo o matematicas no esta verificada en la informacion disponible.
- Las cuantizaciones por debajo de IQ3 muestran una degradacion severa de fidelidad (acuerdo top-1 inferior al 75% en IQ2 y al 50% en IQ1_M); no son recomendables para uso en produccion.
- La divergencia KL del chat no se reporta porque el conjunto de test comparte elementos con el de calibracion, lo que impide validar la calidad conversacional con esas metricas.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; al ser un modelo de ~2,3B, es esperable una tasa de alucinacion mayor que en modelos de mayor tamano, pero no hay datos que lo cuantifiquen.
- Cobertura de idiomas declarada para ocho lenguas, pero sin evaluacion publicada de calidad por idioma.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene verificar el fichero `LICENSE` del repositorio y las condiciones del modelo base de Microsoft.
- El repositorio ocupa 22,3 GB, por lo que descargar todas las cuantizaciones no es practico; conviene bajar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Parche de arquitectura: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/aion-llama.cpp.patch
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
