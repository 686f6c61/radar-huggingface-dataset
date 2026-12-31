# PavelH-cz/TinyCPM5-15B-a2.5B-i1-GGUF-Dynamic-1bit

## Resumen

TinyCPM5 15B A2.5B Dynamic 1 Bit 2.0 es una cuantizacion agresiva y dinamica del modelo MiniCPM5-15B-A2.5B de OpenBMB, un transformer de arquitectura Mixture of Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones activos por token. Lo publica PavelH-cz en Hugging Face bajo el identificador `PavelH-cz/TinyCPM5-15B-a2.5B-i1-GGUF-Dynamic-1bit`.

El objetivo declarado es ejecutar modelos de gran tamano en telefonos y dispositivos edge. Para lograrlo aplica cuantizacion mixta dependiente de la importancia de cada tensor (matriz de importancia, imatrix), asignando Q4_K a embeddings, atencion, pesos de salida y expertos compartidos, mientras comprime los expertos enrutados a IQ1_M e IQ2_XS. El resultado ocupa unos 4,26 GiB (5,0 GB de repo) frente a los ~28 GiB del BF16 original, una reduccion del 84,8 %, con una media de 2,44 bits por peso (BPW).

Es relevante ahora porque demuestra que un MoE de 15B puede caber en memoria de un movil o de un portatil modesto con llama.cpp, a cambio de una perdida medible de fidelidad frente a una cuantizacion Q4_K_M convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, derivado de OpenBMB MiniCPM5-15B-A2.5B |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.500 millones (~2.5B) |
| Longitud de contexto | 32.768 tokens recomendados por el autor; contexto nativo del base model: no disponible |
| Tipos de cuantizacion | Dinamica mixta: Q4_K (embeddings de token, atencion, salida Q6_K, expertos compartidos), Q6_K (pesos de salida), IQ2_XS (expert down), IQ1_M (expert gate y up); media 2,44 BPW |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es un Mixture of Experts derivado de MiniCPM5-15B-A2.5B de OpenBMB: de los ~15B parametros totales solo ~2,5B se activan por token, lo que reduce el coste de inferencia por paso aunque el modelo completo deba residir en memoria. Los pesos se almacenan en GGUF y el autor recomienda llama.cpp con backend Metal en Apple Silicon y plantilla de chat Jinja.

No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo base recibio RLHF o DPO. La contribucion de esta ficha no es el entrenamiento sino la cuantizacion: el autor aplica cuantizacion basada en matriz de importancia (imatrix) con asignacion diferenciada por tipo de tensor. Los expertos enrutados, mayoritarios en peso, se comprimen a IQ1_M (gate y up) e IQ2_XS (down), mientras los tensores mas sensibles (embeddings, atencion, expertos compartidos) se mantienen en Q4_K y la proyeccion de salida en Q6_K. La evaluacion comparativa frente a Q4_K_M se hizo con la metrica de divergencia KL de llama.cpp sobre un dataset ingles propio de 4 fragmentos y 512 tokens de contexto.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Inferencia de arquitectura MoE con activacion dispersa: ~2,5B parametros activos por token.
- Ejecucion en dispositivos edge y moviles mediante GGUF y llama.cpp, incluidas apps como Pocketpal en Android e iOS.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Multilingue: no; el modelo declara unicamente ingles.

## Casos de uso

- Asistente conversacional en movil sin conexion: con ~4,26 GiB de pesos en GGUF el modelo cabe en telefonos de gama alta recientes y en apps como Pocketpal, permitiendo chat privado y sin telemetria en local.
- Prototipado de bajo coste en portatiles con poca VRAM: en un portatil con 8 GB de memoria unificada o una GPU consumer de 8 GB se puede cargar el modelo completo y mantener contexto de hasta 32.768 tokens, util para iterar prompts sin alquilar GPU.
- Generacion de texto en dispositivos con CPU y Metal: la combinacion de llama.cpp con backend Metal y cuantizacion a 2,44 BPW reduce el ancho de banda de memoria exigido, clave en Apple Silicon y SoC moviles.
- Aplicaciones de privacidad por diseno: al ejecutarse integramente en local en ingles, admite casos de resumen y clasificacion de texto sensible que no pueden salir hacia una API externa.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para estudiar el equilibrio entre BPW y perplejidad, comparando sus 2,44 BPW con versiones Q4_K_M del mismo modelo base.
- Demos y pruebas de concepto en entornos de recursos limitados: al ser compatible con endpoints y con Ollama, permite levantar un servidor de chat de demo en hardware modesto para validar productos antes de escalar a una version mayor.

## Benchmarks y rendimiento

Evaluacion del autor con divergencia KL de llama.cpp frente a la version Q4_K_M del mismo modelo, sobre un dataset ingles propio de 4 fragmentos y 512 tokens de contexto (resultados preliminares):

| Metrica | Q4_K_M | TinyCPM5 (dinamica 1 bit) |
|---|---|---|
| Perplejidad | 4,07 | 6,14 |
| Coincidencia con el token top-1 | — | 65,10 % |
| Diferencia RMS de probabilidad | — | 23,89 % |
| Divergencia KL media | — | 0,5988 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~4,26 GiB de pesos en el fichero GGUF (5,0 GB de repositorio); con contexto de 32.768 tokens hay que sumar la cache KV, no cuantificada en los datos disponibles.
- Reduccion respecto al BF16 original: de ~28 GiB a ~4,26 GiB (84,8 % menor).
- GPU recomendadas: Apple Silicon con backend Metal (configuracion recomendada por el autor); en el resto de plataformas se usa llama.cpp. No se han publicado cifras por GPU concreta (A100, H100, RTX 4090, etc.): no disponible.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM, y en telefonos y portatiles con ese margen de memoria; el peso de los tensores es menor que en cuantizaciones Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server, con la linea de comandos recomendada incluida en el repositorio), Ollama (mediante "Use as..." en Hugging Face) y apps moviles como Pocketpal en Android e iOS.
- Ajustes recomendados: contexto de 32.768 tokens, plantilla de chat Jinja, repeat penalty 1.1.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| TinyCPM5 15B A2.5B Dynamic 1 Bit 2.0 (esta ficha) | 15B totales, ~2,5B activos | 32.768 recomendado | GGUF, media 2,44 BPW, ~4,26 GiB | Apache 2.0 | Perplejidad 6,14 frente a 4,07 de Q4_K_M |
| MiniCPM5-15B-A2.5B-GGUF (base de OpenBMB) | 15B totales, ~2,5B activos | no disponible | GGUF (incluye Q4_K_M) | Apache 2.0 (heredada) | Referencia de calidad; Q4_K_M ocupa bastante mas que 4,26 GiB |
| MiniCPM5-15B-A2.5B en BF16 | 15B totales, ~2,5B activos | no disponible | BF16, ~28 GiB | Apache 2.0 | Maxima fidelidad, no apto para edge |
| Otras cuantizaciones GGUF de 15B MoE | ~15B | no disponible | GGUF Q4/Q5/Q8 | segun autor | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Perdida de calidad medible: la perplejidad sube de 4,07 a 6,14 y la coincidencia con el token top-1 baja al 65,10 %; el autor califica la evaluacion como preliminar, con solo 4 fragmentos y 512 tokens de contexto, por lo que las cifras pueden variar con conjuntos mayores.
- La cuantizacion de expertos a IQ1_M e IQ2_XS puede degradar tareas sensibles a precision (codigo, matematicas, hechos raros) mas que una Q4_K_M; no hay benchmarks de tarea en la informacion disponible.
- Solo ingles: no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion: inherente a un modelo conversacional de 15B y acentuado por la compresion agresiva a 2,44 BPW; conviene validar salidas en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente en ingles hereda los sesgos del corpus del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de OpenBMB antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes y se creo el 31 de diciembre de 2026; es una publicacion muy reciente sin validacion externa de la comunidad.
- No se especifica cuantizacion de la cache KV ni si el contexto de 32.768 tokens es viable en telefonos con 4,26 GiB de pesos; medir memoria real antes de desplegar.
- El autor publica la linea de comandos recomendada de llama-server en el repositorio, pero el mapeo completo de plantilla de chat y parametros no se detalla en la informacion disponible.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/PavelH-cz/TinyCPM5-15B-a2.5B-i1-GGUF-Dynamic-1bit
- Modelo base en GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Perfil del autor: https://huggingface.co/PavelH-cz
- App movil recomendada por el autor (Pocketpal): no disponible en la informacion proporcionada
- Paper, blog o repositorio adicionales: no disponible en la informacion proporcionada
