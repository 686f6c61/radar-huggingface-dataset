# Xylolabs/Phi-4-reasoning-plus-GGUF

## Resumen

Phi-4-reasoning-plus-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-reasoning-plus, publicadas por Xylolabs para su uso con llama.cpp y otros motores compatibles con GGUF. El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) orientado a razonamiento de contexto largo y a la generacion de cadenas de razonamiento extensas antes de emitir la respuesta final.

El repositorio ofrece cuantizaciones calibradas con imatrix desde Q2_K hasta Q8_0, lo que permite desplegar el modelo en hardware de consumo: la variante IQ4_XS ocupa 8,2 GB y cabe en una GPU de 16 GB con 32K de contexto, mientras que Q8_0 ocupa 15,6 GB y esta pensada para GPU de 24 GB o superiores. La publicacion es relevante porque facilita ejecutar localmente un modelo de razonamiento de casi 15.000 millones de parametros con una perdida de fidelidad medible y documentada frente a la referencia BF16.

El repositorio incluye metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite elegir la cuantizacion en funcion del presupuesto de memoria y la tolerancia a la degradacion de calidad. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: microsoft/Phi-4-reasoning-plus) |
| Parametros totales | 14.659.507.200 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K en los tamanos de fichero recomendados por el autor |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del modelo base microsoft/Phi-4-reasoning-plus (revision 69baf852 citada en la model card). La arquitectura subyacente es un transformer denso de 14.659.507.200 parametros, disenado por Microsoft para tareas de razonamiento con cadenas de pensamiento extensas. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO, por lo que esos datos no estan disponibles en la informacion proporcionada.

La aportacion tecnica de este repositorio es el proceso de cuantizacion: las variantes estan calibradas con imatrix y evaluadas frente a una referencia BF16 en GGUF mediante divergencia KL media y acuerdo top-1, sobre WikiText-2 y sobre prosa reservada. Segun la tabla publicada, Q8_0 alcanza 0,000406 de KL media y un 99,05 % de acuerdo top-1 en WikiText-2, mientras que Q2_K baja a 0,143677 de KL y un 83,69 % de acuerdo top-1, lo que cuantifica la perdida de fidelidad en cada nivel de compresion.

## Capacidades

- Generacion de texto conversacional y de tipo instructivo.
- Razonamiento explicito con cadenas de pensamiento extensas antes de la respuesta final; la model card del modelo base menciona etiquetas think para delimitar el razonamiento.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y comprension de codigo, incluida la resolucion de tareas de programacion.
- Soporte de conversaciones multiturno con hasta 32K de contexto en las configuraciones recomendadas por el autor.
- Ejecucion local en llama.cpp mediante los ficheros GGUF publicados, incluida la descarga directa con `llama-cli -hf`.
- Compatibilidad anunciada con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se detallan en la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de varios pasos generando una cadena de razonamiento larga y emitiendo despues la solucion, lo que resulta util en entornos sin acceso a APIs externas por requisitos de privacidad.
- Asistencia a la programacion en estaciones de trabajo: con la variante Q4_K_M (9,06 GB) o IQ4_XS (8,19 GB) el modelo cabe en una GPU de 16-24 GB y permite refactorizar codigo, explicar fragmentos y depurar errores en un IDE con llama.cpp como backend.
- Analisis de documentos tecnicos extensos: la ventana de contexto de hasta 32K permite cargar contratos, informes o especificaciones y hacer preguntas de seguimiento multiturno sobre su contenido.
- Prototipado de agentes de razonamiento en local: los ficheros GGUF se integran en llama.cpp y en servidores compatibles con la API de OpenAI, de modo que se puede probar un flujo de razonamiento multi-paso sin coste de inferencia en la nube.
- Docencia e investigacion en entornos con recursos limitados: la tabla de divergencia KL permite ensenar el efecto de la cuantizacion comparando Q2_K (5,92 GB) frente a Q8_0 (15,58 GB) en la misma tarea.
- Evaluacion de calidad de cuantizaciones: el repositorio sirve como referencia para medir el impacto de cada nivel de cuantizacion con metricas reproducibles sobre WikiText-2 y prosa reservada.
- Generacion de borradores tecnicos y resumenes: el modelo produce texto conversacional en ingles principalmente; debe verificarse el comportamiento en castellano antes de usarlo en produccion, dado que los idiomas soportados no estan documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GGUF:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,143677 | 83,69 % | 0,130583 | 84,62 % |
| Q3_K_M | 7,37 GB | 0,039850 | 90,81 % | 0,034512 | 91,94 % |
| IQ4_XS | 8,19 GB | 0,016618 | 93,95 % | 0,013888 | 94,66 % |
| Q4_K_S | 8,46 GB | 0,017551 | 93,71 % | 0,012843 | 94,75 % |
| Q4_K_M | 9,06 GB | 0,014306 | 94,41 % | 0,010237 | 95,28 % |
| Q5_K_M | 10,50 GB | 0,004569 | 96,86 % | 0,003716 | 97,20 % |
| Q6_K | 12,03 GB | 0,001739 | 97,81 % | 0,002206 | 98,25 % |
| Q8_0 | 15,58 GB | 0,000406 | 99,05 % | 0,000282 | 99,28 % |

## Requisitos de hardware

- VRAM estimada segun el fichero GGUF: entre 5,92 GB (Q2_K) y 15,58 GB (Q8_0) solo para los pesos; hay que anadir la cache KV y aproximadamente 1 GB de buffers.
- Recomendacion del autor para 16 GB: IQ4_XS (8,2 GB) con 32K de contexto.
- Recomendacion del autor para 24 GB o mas: Q8_0 (15,6 GB) con 32K de contexto.
- GPU de consumo: IQ4_XS (8,2 GB) y Q4_K_M (9,06 GB) caben en GPU de 12-16 GB como la RTX 4080 o la RTX 4090; Q8_0 requiere 24 GB (RTX 4090, RTX 3090 o superiores).
- GPU de centro de datos: A100, H100, L40S y similares admiten Q8_0 con contexto de 32K y margen amplio.
- Opciones de despliegue: llama.cpp (incluido `llama-cli -hf`), servidores compatibles con la API de OpenAI y cualquier runtime que consuma GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican mediciones en la model card.
- Tamano total del repositorio: 77,1 GB, que incluye todas las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-GGUF | 14,66 B | Hasta 32K (segun fichero) | GGUF (Q2_K a Q8_0) | MIT | Hugging Face, llama.cpp |
| microsoft/Phi-4-reasoning-plus (base) | 14,66 B | No disponible en la informacion proporcionada | Safetensors | No disponible en la informacion proporcionada | Hugging Face |
| Otras cuantizaciones GGUF de Phi-4-reasoning-plus | 14,66 B | Depende del fichero | GGUF | Segun el publicador | No disponible en la informacion proporcionada |

La model card menciona que el repositorio incluye un fichero BENCHMARKS.md con comparaciones frente a cuantizaciones rivales ("rivals"), pero esos datos no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card del repositorio cuantizado no documenta los idiomas soportados; el modelo base se asocia habitualmente al ingles, por lo que el rendimiento en castellano debe validarse antes de usarlo en produccion.
- La cuantizacion introduce degradacion medible: Q2_K pierde aproximadamente 15 puntos porcentuales de acuerdo top-1 frente a Q8_0 en WikiText-2 (83,69 % frente a 99,05 %), lo que puede afectar tareas de razonamiento sensibles a la precision.
- Los modelos de razonamiento con cadenas de pensamiento largas generan muchos tokens antes de responder, lo que incrementa la latencia y el consumo de contexto; la ventana de 32K recomendada limita la longitud de esas cadenas.
- Riesgo de alucinacion en contenidos factuales y en calculos, como en cualquier modelo de lenguaje; se recomienda verificacion externa en usos criticos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia MIT declarada en el repositorio debe comprobarse frente a los terminos del modelo base microsoft/Phi-4-reasoning-plus antes de un despliegue comercial, ya que la model card no detalla restricciones adicionales.
- Las metricas publicadas son de fidelidad de cuantizacion (KL y top-1), no de calidad de tareas; no deben interpretarse como resultados de benchmarks de razonamiento o codigo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
