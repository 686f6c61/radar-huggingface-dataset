# Xylolabs/phi-4-GGUF

## Resumen

Xylolabs/phi-4-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo microsoft/phi-4, un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) desarrollado originalmente por Microsoft y convertido a GGUF por Xylolabs. El objetivo de esta publicacion es facilitar la ejecucion local del modelo con llama.cpp en CPU, CUDA y Metal, reduciendo la huella de memoria respecto al checkpoint original en BF16.

El modelo resuelve el problema de desplegar un LLM de 14B en estaciones de trabajo y GPU de consumo mediante cuantizaciones de 4 y 5 bits, con metricas de fidelidad frente a la referencia BF16 (divergencia KL sobre WikiText-2 y conjunto held-out, y acuerdo top-1). Incluye ficheros sidecar de matriz de importancia (imatrix) y variantes IQ4_XS optimizadas con dicha matriz.

La relevancia actual radica en que Phi-4 mantiene un rendimiento competitivo en razonamiento y matematicas para su tamano, y esta conversion ofrece incrementos muy bajos de perplejidad: la variante Q5_K_M registra una KL de 0,005030 y un acuerdo top-1 del 96,270% frente a BF16. La ficha tambien debe advertir de la discrepancia de licencias: la model card de origen declara MIT para la conversion, pero el modelo base microsoft/phi-4 tiene condiciones propias que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/phi-4); pesos cuantizados en formato GGUF |
| Parametros totales | 14.659.507.200 (14,7 B) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea `-c 8192` y la model card indica que Q5_K_M cabe en 16 GB con 16K de contexto |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat (según tabla de la model card); puede haber mas variantes en el repo |
| Idiomas soportados | Ingles (en) y coreano (ko) segun metadatos del Hub; la model card solo declara en |
| Licencia | MIT (declarada en la conversion); revisar la licencia de microsoft/phi-4 para el modelo base |
| Formato de pesos | GGUF, cuantizado para llama.cpp; sidecar de imatrix (phi-4.imatrix, 10,70 MB) |

## Arquitectura y entrenamiento

El artefacto publicado es una conversion cuantizada, no un entrenamiento nuevo. La arquitectura corresponde a la del modelo base microsoft/phi-4: un transformer denso de 14,7 mil millones de parametros con atencion causal estandar y generacion autorregresiva. La model card no detalla la arquitectura interna, el numero de capas, las dimensiones de las cabezas ni innovaciones concretas del modelo base.

Respecto al proceso de conversion, Xylolabs indica que convirtio los pesos a GGUF y los cuantizo, y que la referencia de calidad es el checkpoint original en BF16. La model card publica metricas de fidelidad de las cuantizaciones (divergencia KL y acuerdo top-1 sobre WikiText-2 y held-out) y aporta una matriz de importancia (`phi-4.imatrix`) para las variantes IQ. El changelog registra que el 2026-12-07 se reemplazo el fichero Q4_K_M. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat Jinja (`--jinja`) soportada por llama.cpp.
- Razonamiento y resolucion de problemas matematicos, propios de la familia Phi-4 segun la documentacion del modelo base.
- Generacion de codigo y asistencia a tareas de programacion derivadas de la familia Phi-4.
- Inferencia local con llama.cpp en CPU, CUDA y Metal, incluido `llama-cli` y `llama-server`.
- Integracion compatible con endpoints (tag `endpoints_compatible`) y ecosistema GGUF/llama.cpp.
- Soporte de contexto largo configurable hasta 16K en Q5_K_M segun la model card.
- Multilingue limitado: metadatos declaran ingles y coreano; la model card solo cita ingles.
- No se documentan capacidades de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Asistente local de razonamiento matematico: ejecutar `llama-server` con Q5_K_M en una GPU de 16 GB y exponer una API compatible con OpenAI para resolver problemas de algebra y estadistica con razonamiento paso a paso.
- Generacion de codigo en una estacion de trabajo sin GPU dedicada: usar la variante Q4_K_M o IQ4_XS en CPU con llama.cpp para autocompletado y explicacion de codigo sin enviar datos a la nube.
- Chat privado sobre documentacion interna: desplegar el modelo con contexto de 8K-16K en local para consultas multi-turno sobre textos confidenciales, evitando la exposicion de datos a terceros.
- Educacion y tutoria automatica: integrar `llama-cli` en scripts de ejercicios con plantilla Jinja para generar explicaciones de matematicas y ciencia en ingles.
- Evaluacion de cuantizaciones en investigacion: usar las metricas KL y top-1 publicadas y las variantes Q4/Q5/IQ4 para estudiar el impacto de la cuantizacion en modelos de ~14B mediante `rocket` o pipelines de `llama.cpp`.
- Prototipado agente-offline en entornos aislados: servir el modelo con `llama-server` en redes sin salida a Internet para pruebas de generacion de texto y analisis de logs.
- Benchmark interno de hardware: medir throughput y latencia de llama.cpp en CUDA, Metal y CPU con los distintos ficheros GGUF para dimensionar infraestructura.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas en la model card (divergencia KL menor es mejor; acuerdo top-1 mayor es mejor):

| Quant | Tamano | WikiText-2 KL | Top-1 WikiText-2 | Held-out KL | Top-1 Held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q5_K_M | 10,500 GB | 0,005030 | 96,270% | 0,003265 | 97,118% |
| Xylolabs Q4_K_M | 9,059 GB | 0,015454 | 94,230% | 0,010314 | 95,324% |
| Xylolabs IQ4_XS | 8,253 GB | 0,017707 | 93,613% | 0,012055 | 94,549% |
| Xylolabs IQ4_XS-imat | 8,187 GB | 0,017889 | 93,598% | 0,012414 | 94,471% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a `BENCHMARKS.md` del repositorio para comparativas con otros ficheros y "rivals".

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,5 GB para Q5_K_M, 9,1 GB para Q4_K_M y 8,2 GB para IQ4_XS/IQ4_XS-imat, sin contar la cache KV ni el overhead de ejecucion.
- La model card indica que Q5_K_M cabe en una GPU de 16 GB con contexto de 16K.
- GPU recomendadas: cualquier GPU con 12-16 GB o mas (RTX 4080/4080 Super, RTX 4090, RTX 5080/5090, L4, L40S, A100, H100). En 8 GB conviene usar cuantizaciones IQ4_XS con contexto reducido.
- GPU de consumo: si; cabe en RTX 4070 Ti Super, RTX 4080, RTX 4090 y tarjetas con 12 GB o mas segun la cuantizacion.
- Solo CPU: posible con llama.cpp (CUDA, Metal o CPU segun la model card); el rendimiento dependera del numero de nucleos y del ancho de banda de memoria.
- Opciones de despliegue: `llama-cli`, `llama-server` (mismo conjunto de flags), y backends compatibles con GGUF; requiere llama.cpp `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior. Puede usarse tambien con `gpt-4o`-style APIs de llama.cpp, Ollama u otros frontends GGUF.
- Ejemplo de arranque: `llama-cli -hf Xylolabs/phi-4-GGUF:Q5_K_M --jinja -c 8192 -ngl 99`.
- Sidecar: `phi-4.imatrix` (10,70 MB) para cuantizacion con importancia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-GGUF (Q5_K_M) | 14,7 B | 16K segun model card (ejemplo 8K) | KL 0,005030 frente a BF16 en WikiText-2; top-1 96,270% | MIT en la conversion; base MIT (verificar microsoft/phi-4) | Hugging Face, GGUF para llama.cpp |
| microsoft/phi-4 (BF16) | 14,7 B | No disponible en la informacion proporcionada | Referencia BF16 | MIT (modelo base) | Hugging Face, formato original |
| Llama 3.1 8B Instruct | ~8 B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Licencia Llama 3.1 Community | Disponible en GGUF en el ecosistema |
| Qwen2.5 14B Instruct | ~14,7 B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 (segun sus propios terminos) | Disponible en GGUF en el ecosistema |

Solo se dispone de metricas internas de fidelidad de cuantizacion frente a BF16 para este modelo; no se han publicado comparativas de rendimiento frente a los modelos listados en la informacion disponible. Los datos de los modelos rivales deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Alucinaciones: como cualquier LLM de 14B, puede generar contenido plausible pero incorrecto; las cuantizaciones a 4 bits aumentan ligeramente la divergencia respecto a BF16 (KL de 0,015-0,018 frente a 0,005 en Q5_K_M).
- Idioma: la model card solo declara ingles y los metadatos anaden coreano; el rendimiento en castellano no esta verificado ni documentado.
- Contexto: el ejemplo de uso fija 8192 tokens y la model card cita 16K como ajuste de VRAM; no se documenta la ventana maxima efectiva del modelo base en la informacion proporcionada.
- Licencia: la conversion declara MIT, pero los pesos derivan de microsoft/phi-4; conviene revisar la ficha del modelo base antes de un despliegue comercial y cumplir sus condiciones.
- Cuantizacion: los ficheros GGUF degradan ligeramente la precision numerica; no se recomienda IQ4_XS para tareas sensibles a exactitud si se dispone de VRAM para Q5_K_M.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento explicito en la informacion proporcionada; no asumirlas en produccion.
- El fichero Q4_K_M fue reemplazado el 2026-12-07; cualquier resultado previo obtenido con la version anterior no es directamente comparable.
- Requiere una version concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones antiguas pueden fallar con archivos IQ y la plantilla Jinja.
- Repositorio de 36 GB con multiples cuantizaciones: descargar solo el fichero necesario para evitar consumos de disco y ancho de banda elevados.
- No hay informacion disponible sobre sesgos, composicion del dataset de entrenamiento ni tasas de toxicidad medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (contexto de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: `BENCHMARKS.md` en el repositorio de Hugging Face del modelo
