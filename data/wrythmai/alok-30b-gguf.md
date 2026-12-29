# WrythmAI/Alok-30B-GGUF

## Resumen

Alok-30B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal WrythmAI/Alok-30B, desarrollado por Wrythm AI (fundada por Shivraj Gurjar). El modelo combina comprension de imagen y texto (pipeline image-text-to-text) con una ventana de contexto de 1 millon de tokens, y anade un cabezal de vision ViT-G/14 de 1,8 mil millones de parametros mediante el proyector `mmproj`.

El repositorio publica cuantizaciones calibradas con una matriz de importancia (`imatrix`) de 64 fragmentos y multiples dominios: ingenieria de software en Python y C++, matematicas de olimpiada, computacion cientifica, auditoria financiera e hindi en escritura devanagari. Los pesos completos del modelo base contienen 27.854.794.240 parametros (aproximadamente 27,85 mil millones), por lo que la denominacion comercial "30B" no coincide exactamente con el recuento de parametros del tensor de pesos.

Su relevancia practica reside en que ofrece tres niveles de cuantizacion certificados (Q8_0, Q6_K y UD-Q4_K_XL) con metricas de fidelidad publicadas (KLD medio y paridad Top-1 frente al modelo BF16), lo que permite desplegar un modelo multimodal de casi 28 mil millones de parametros en GPU de consumo de 24 GB con `llama.cpp`, Ollama, LM Studio, Jan o Docker Model Runner. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no detalla la arquitectura del transformer; incluye torre de vision ViT-G/14 de 1,8B y proyector multimodal `mmproj`) |
| Parametros totales | 27.854.794.240 (pesos completos segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | GGUF: Q8_0 (29,61 GB), Q6_K con cabeza Q8_0 (23,19 GB), UD-Q4_K_XL dinamico (18,24 GB); `mmproj` en Q8_0 (2,06 GB) y BF16 (3,85 GB) |
| Idiomas soportados | Ingles, hindi y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 disponible en el repositorio WrythmAI/Alok-30B) |

## Arquitectura y entrenamiento

El repositorio es una reedicion cuantizada del modelo base WrythmAI/Alok-30B y no documenta la arquitectura interna del transformer ni los datos de entrenamiento. La informacion disponible indica que el modelo es multimodal de tipo image-text-to-text, con una torre de vision ViT-G/14 de 1,8 mil millones de parametros que se carga como archivo `mmproj` independiente junto a cualquier cuantizacion del lenguaje.

La innovacion tecnica mas destacada es el proceso de cuantizacion: se uso una matriz de importancia (`imatrix`, archivo `alok_imatrix.gguf` de 26,8 MB) construida con 64 fragmentos y dominios calibrados (ingenieria de software, matematicas olimpiadas, computacion cientifica, auditoria financiera, hindi devanagari). Ademas, la cuantizacion UD-Q4_K_XL aplica proteccion por sensibilidad: `output.weight` se conserva en Q8_0, y `token_embd`, `attn_v`, `attn_output` y bloque `ffn_down` de alta sensibilidad se conservan en Q6_K. El autor declara una reduccion del 38,2% en KLD respecto a Q4_K_M estandar.

La plantilla de razonamiento de cuatro modos de Wrythm AI (`off` Instant, `low` Least, `medium` Middle, `high` Max) va incrustada en la cabecera de cada GGUF. Tambien existe un drafter de decodificacion especulativa asociado, Alok-30B-assistant (etiquetado como DFlash-2). No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Comprension de imagen y texto (image-text-to-text) mediante el proyector ViT-G/14.
- Razonsamiento en cuatro modos ajustables (Instant, Least, Middle, Max) integrados en la plantilla del modelo.
- Fortaleza declarada en ingenieria de software (Python, C++), matematicas de olimpiada, computacion cientifica y auditoria financiera gracias a la calibracion del imatrix.
- Soporte nativo de hindi en devanagari, ademas de ingles y uso multilingue.
- Decodificacion especulativa mediante el modelo drafter Alok-30B-assistant.
- Compatibilidad con ecosistemas `llama.cpp`, Ollama, LM Studio, Jan y Docker Model Runner.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos escaneados y PDF: el modelo acepta imagen y texto y puede extraer informacion estructurada de facturas, informes o formularios usando el `mmproj` y el contexto largo para concatenar paginas.
- Automatizacion de GUI y agentes de vision: con el proyector de vision puede interpretar capturas de pantalla e interactuar con interfaces, combinando con la plantilla de razonamiento ajustable para reducir coste en pasos simples.
- Asistente de programacion local en GPU de 24 GB: la cuantizacion UD-Q4_K_XL (18,24 GB) cabe en una RTX 4090 o 3090 y esta calibrada en Python y C++, lo que permite desplegar un asistente de codigo sin depender de la nube.
- Auditoria y revision financiera automatizada: la calibracion en auditoria financiera hace que el modelo sea adecuado para revisiones documentales asistidas, con trazabilidad de contexto largo en contratos o libros contables.
- Atencion al cliente multilingue en ingles e hindi: la ventana de 1M tokens permite mantener historiales largos de conversacion y documentos de referencia en un solo prompt.
- Investigacion cientifica asistida: uso como base para tareas de computacion cientifica local con integracion en notebooks y pipelines reproducibles mediante Ollama o `llama.cpp`.
- Analisis de documentos legales largos: la ventana de 1M tokens permite pasar un contrato completo o un expediente extenso sin trocear, reduciendo perdida de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion y velocidad de inferencia sobre AMD MI300X:

| Archivo | Precision | Tamano | KLD medio | Paridad Top-1 | MI300X tg128 | MI300X pp512 |
|---|---|---:|---:|---:|---:|---:|
| Alok-30B-Q8_0.gguf | 8 bits | 29,61 GB | 0,000866 | 98,92% | 73,6 tok/s | 3.131 tok/s |
| Alok-30B-Q6_K.gguf | 6 bits | 23,19 GB | 0,002096 | 98,63% | 76,2 tok/s | 2.116 tok/s |
| Alok-30B-UD-Q4_K_XL.gguf | 4 bits dinamico | 18,24 GB | 0,009214 | 96,42% | 86,8 tok/s | 2.911 tok/s |
| mmproj-Alok-30B-Q8_0.gguf | Vision projector | 2,06 GB | no disponible | Casi sin perdida | no disponible | no disponible |
| mmproj-Alok-30B-BF16.gguf | Vision projector BF16 | 3,85 GB | 0,000000 | 100,00% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,24 GB en 4 bits (UD-Q4_K_XL), 23,19 GB en 6 bits (Q6_K) y 29,61 GB en 8 bits (Q8_0), sumando el proyector de vision (2,06 GB en Q8_0 o 3,85 GB en BF16) si se usa multimodalidad.
- GPU recomendadas: RTX 4090 o 3090 de 24 GB con UD-Q4_K_XL; RTX 5090 de 32 GB o dos T4 con Q6_K; A100 40-80 GB o MI300X con Q8_0; Apple Silicon de 32 GB para 4 bits y de 48-64 GB para 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 de 24 GB con UD-Q4_K_XL y en Mac de 32 GB; con multimodalidad concretamente 18,24 GB + 2,06 GB = 20,3 GB de pesos, dejando poco margen para el KV cache si se usan contextos muy largos.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, Jan y Docker Model Runner.
- Latencia y throughput: en MI300X, 73,6 tok/s (Q8_0), 76,2 tok/s (Q6_K) y 86,8 tok/s (UD-Q4_K_XL) con `tg128`; 2.116 a 3.131 tok/s en `pp512`. No sea publicado rendimiento en GPU de consumo ni con la torre de vision activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alok-30B-GGUF | 27,85B | 1M | Texto + imagen | Apache 2.0 | GGUF y BF16 en Hugging Face |
| Qwen2.5-VL-7B / 32B (referencia) | 7B / 32B | 32K-128K | Texto + imagen | Apache 2.0 en la mayoria de variantes | GGUF, safetensors, vLLM, Ollama |
| Gemma 3 27B (referencia) | 27B | 128K | Texto + imagen | Gemma license | GGUF, safetensors, Ollama |
| Llama 3.2 Vision 11B / 90B (referencia) | 11B / 90B | 128K | Texto + imagen | Llama community license | GGUF, safetensors, Ollama |

La ventana de 1M tokens de Alok-30B supera a la de los modelos comparables citados, aunque estos tienen documentacion de benchmarks y ecosistema mas amplios que no estan disponibles para Alok-30B en esta ficha.

## Limitaciones y advertencias

- No hay benchmarks publicados de tareas (MMLU, HumanEval, GSM8K, etc.), por lo que el rendimiento real en tareas no puede validarse a partir de datos del autor.
- La model card no detalla la arquitectura del transformer, los datos de entrenamiento ni los procesos de alineacion (RLHF, DPO).
- La paridad Top-1 del 96,42% en la cuantizacion de 4 bits implica una perdida no despreciable de fidelidad respecto al BF16; para tareas sensibles se recomienda Q6_K o Q8_0.
- El contexto de 1M tokens es una capacidad declarada, pero no hay mediciones de degradacion de calidad a contextos muy largos ni de requisitos de memoria del KV cache en esos niveles.
- Los idiomas documentados se limitan a ingles, hindi y uso multilingue generico; no se indica una calidad concreta en castellano.
- El repositorio ocupa 317,9 GB y contiene multiples cuantizaciones; descargar el repositorio completo no es necesario, conviene bajar unicamente el archivo elegido.
- Aunque la licencia Apache 2.0 permite uso comercial, no se detallan condiciones sobre la distribucion del drafter o del modelo base.
- Riesgo de alucinacion: no se ofrece ninguna evaluacion de alucinacion ni tasa de errores.
- El modelo lleva pocos dias publicado (creado el 26 de diciembre de 2026) y cuenta con 1 like y 2.849 descargas, por lo que la validacion comunitaria es minima.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/WrythmAI/Alok-30B-GGUF
- Modelo base BF16: https://huggingface.co/WrythmAI/Alok-30B
- Drafter de decodificacion especulativa: https://huggingface.co/WrythmAI/Alok-30B-assistant
- Coleccion oficial: https://huggingface.co/collections/WrythmAI/alok-30b-6b2f8e1718d2a81a94884c5a
- Repositorio de codigo: https://github.com/wrythmai/Alok-30B
- Sitio web de Wrythm AI: https://wrythm.tech
- Perfil en X: https://x.com/wrythmai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
