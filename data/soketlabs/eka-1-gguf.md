# soketlabs/EKA-1-GGUF

## Resumen

EKA-1 es un modelo de lenguaje orientado a matematicas, codigo y razonamiento (MCR, por sus siglas en ingles) desarrollado en el marco del Project EKA y financiado por la IndiaAI Mission. Se trata de un modelo hibrido que combina bloques Mamba-2, Latent Mixture-of-Experts (MoE latente) y Multi-Latent Attention, con 26.300 millones de parametros totales y 3.600 millones activos por token, lo que le permite mantener un coste computacional de inferencia propio de un modelo mucho mas pequeno.

El repositorio `soketlabs/EKA-1-GGUF` contiene las conversiones a formato GGUF del modelo base `soketlabs/EKA-1`, pensadas para su uso con llama.cpp. Incluye tres cuantizaciones (BF16, Q8_0 y Q5_K_M), lo que facilita el despliegue en entornos locales y en hardware con recursos limitados sin necesidad de GPUs de centro de datos.

La relevancia de esta ficha radica en que EKA-1 introduce una arquitectura hibrida poco habitual (Mamba-2 + MoE latente + MLA) con una ventana de contexto de 65.536 tokens, y su version GGUF permite evaluar el modelo en infraestructura convencional. Es importante senalar que la arquitectura `eka` aun no esta soportada por el llama.cpp upstream, por lo que requiere una compilacion especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + Latent Mixture-of-Experts + Multi-Latent Attention |
| Parametros totales | 26,3 B (25.272.149.184 segun safetensors del modelo base) |
| Parametros activos | 3,6 B por token |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

EKA-1 emplea una arquitectura hibrida que combina tres componentes: bloques Mamba-2 (modelo de espacio de estados) para el procesamiento secuencial eficiente, capas de Latent Mixture-of-Experts que activan solo 3.600 millones de parametros por token de los 26.300 millones totales, y Multi-Latent Attention (MLA), una variante de atencion con compresion de las claves y valores que reduce el uso de memoria en contexto largo. Esta combinacion busca equilibrar la eficiencia de los SSM con la capacidad expresiva de la atencion y la escalabilidad del enrutamiento MoE.

La model card del repositorio GGUF no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Toda esa informacion se remite a la model card del modelo base y al informe tecnico enlazado. La plantilla de chat esta embebida en cada archivo GGUF, y los ajustes de muestreo recomendados son temperatura 0,7 y top-p 1,0.

## Capacidades

- Generacion de texto orientada a matematicas, programacion y razonamiento logico (perfil MCR).
- Razonamiento multi-paso, segun la orientacion declarada del modelo hacia tareas de razonamiento.
- Conversacion multi-turno mediante plantilla de chat embebida y soporte de `--jinja` en llama.cpp.
- Ventana de contexto de 65.536 tokens para documentos largos y conversaciones extensas.
- Inferencia eficiente gracias a los 3,6 B de parametros activos por token.
- Compatibilidad con API compatible con OpenAI a traves de `llama-server`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistencia en programacion: el modelo puede generar y revisar codigo en tareas de desarrollo, aprovechando su especializacion en codigo y su contexto de 64K para analizar repositorios o archivos extensos.
- Resolucion de problemas matematicos: adecuado para tutoria automatica, verificacion de demostraciones o generacion de ejercicios resueltos paso a paso, dado su enfoque MCR.
- Razonamiento sobre documentos largos: con 65.536 tokens de contexto puede procesar informes tecnicos, articulos cientificos o expedientes completos en una sola pasada.
- Despliegue local en estaciones de trabajo: la cuantizacion Q5_K_M (20,3 GB) permite ejecutar el modelo en una GPU de consumo de gama alta con 24 GB de VRAM.
- Servicio de API interna: mediante `llama-server` se puede exponer un endpoint compatible con OpenAI para integrarlo en aplicaciones existentes sin reescribir el cliente.
- Prototipado e investigacion de arquitecturas hibridas: util para estudiar el comportamiento de Mamba-2 combinado con MoE latente y MLA en tareas de razonamiento.
- Evaluacion comparativa de cuantizaciones: los tres archivos (BF16, Q8_0, Q5_K_M) permiten medir la degradacion de calidad frente al coste de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21-22 GB para Q5_K_M (20,3 GB de pesos), 28-30 GB para Q8_0 (26,9 GB) y 52-55 GB para BF16 (50,6 GB), considerando margen para cache KV y contexto.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 y Q8_0 con contexto completo; RTX 4090 (24 GB) o RTX A6000 (48 GB) para Q5_K_M.
- Cabe en GPU de consumo: si, Q5_K_M en RTX 4090 / RTX 3090 (24 GB) con contexto reducido; Q8_0 requiere 40 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con una compilacion que incluya soporte para la arquitectura `eka`. No se menciona soporte en vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados que permitan una comparacion cuantitativa fiable. A continuacion se comparan caracteristicas estructurales con alternativas de tamano y perfil similares.

| Modelo | Parametros totales / activos | Contexto | Arquitectura | Licencia |
|---|---|---|---|---|
| EKA-1 (este modelo) | 26,3 B / 3,6 B | 64K | Hibrida Mamba-2 + MoE latente + MLA | Apache 2.0 |
| Qwen2.5-32B | 32,5 B densos | 128K | Transformer denso | Apache 2.0 |
| Mixtral 8x7B | 46,7 B / 12,9 B | 32K | MoE transformer | Apache 2.0 |
| DeepSeek-Coder-V2-Lite | 15,7 B / 2,4 B | 128K | MoE transformer | DeepSeek License |

La comparacion de rendimiento en benchmarks no esta disponible.

## Limitaciones y advertencias

- No se han documentado sesgos conocidos en la informacion proporcionada; se recomienda consultar el informe tecnico del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de tasa de alucinacion.
- Idiomas soportados no especificados: no se garantiza un rendimiento adecuado fuera del ingles o de los idiomas con los que se entreno.
- La arquitectura `eka` no esta soportada por llama.cpp upstream; es necesario compilar una version con soporte especifico, lo que anade complejidad operativa y riesgo de desactualizacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del informe tecnico.
- El repositorio registra 0 descargas en el momento de la consulta, lo que sugiere una adopcion muy limitada y escasa validacion por parte de la comunidad.
- El contexto de 64K puede degradarse en calidad en los extremos de la ventana; no hay datos publicados sobre rendimiento por longitud.
- No se dispone de informacion sobre soporte de tool calling, vision o audio, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/soketlabs/EKA-1-GGUF
- Modelo base: https://huggingface.co/soketlabs/EKA-1
- Informe tecnico: https://soket.ai/reports/eka-1-technical-report.pdf
- Formulario de feedback: https://docs.google.com/forms/d/e/1FAIpQLSfeNsJGX1kG6PrqPd7awkBhZD5NfuqUA3av7Fp4c6xIRvXeAw/viewform
