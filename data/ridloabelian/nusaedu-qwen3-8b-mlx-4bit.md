# ridloabelian/nusaedu-qwen3-8b-mlx-4bit

## Resumen

NusaEdu-8B v1.0 (MLX 4-bit) es una version cuantizada en 4 bits para Apple Silicon del modelo NusaEdu-8B v1.0, desarrollado por el usuario ridloabelian. Se construye fusionando el modelo base Qwen/Qwen3-8B (licencia Apache-2.0) con el adaptador PEFT LoRA ridloabelian/nusaedu-qwen3-8b-lora mediante `merge_and_unload`, y posteriormente convirtiendo el resultado a formato MLX 4-bit con `mlx_lm.convert` (q-bits=4, q-group-size=64).

El modelo esta orientado a tareas educativas en indonesio, especificamente tutoria STEM verificada con SymPy para examenes UTBK-SNBT, CPNS/PPPK y el curriculo Kurikulum Merdeka. Su relevancia radica en que ofrece una version optimizada para memoria unificada de Apple Silicon (aproximadamente 6 GB minimos), lo que permite ejecutar un modelo de 8 mil millones de parametros en equipos Mac con 16 GB o mas de RAM unificada, sin necesidad de GPU dedicada.

Al estar basado en Qwen3-8B, hereda las capacidades multilingues (indonesio e ingles declarados explicitamente) y las caracteristicas arquitectonicas del modelo original, aunque la model card no detalla innovaciones adicionales introducidas por el ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B); detalles especificos no disponibles |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no inferir del tamano del repo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine MLX (q-bits=4, q-group-size=64) |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX 4-bit |

Datos adicionales: tamano del repositorio 4.6 GB; libreria MLX; pipeline text-generation; modelo base Qwen/Qwen3-8B y adaptador ridloabelian/nusaedu-qwen3-8b-lora; dataset asociado ridloabelian/nusaedu-bench.

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-8B, un transformer de 8 mil millones de parametros. Sobre ese modelo base se aplico un ajuste fino mediante un adaptador PEFT LoRA (ridloabelian/nusaedu-qwen3-8b-lora), que posteriormente se fusiono con los pesos base usando `merge_and_unload`. El resultado se convirtio a formato MLX 4-bit con cuantizacion affine de 4 bits y tamano de grupo 64 mediante `mlx_lm.convert`.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla de la cuantizacion MLX. El enfasis del ajuste esta en tutoria STEM verificada con SymPy para examenes indonesios (UTBK-SNBT, CPNS/PPPK y Kurikulum Merdeka), segun la descripcion del autor.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Razonamiento matematico paso a paso, con enfasis en problemas STEM verificados mediante SymPy (segun la model card).
- Tutoria educativa orientada a examenes indonesios: UTBK-SNBT, CPNS/PPPK y Kurikulum Merdeka.
- Capacidades heredadas de Qwen3-8B (razonamiento, codigo, matematicas generales), aunque no se detallan explicitamente en la model card.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (modos `generate` y `chat`).
- Soporte de tool calling, agentes, modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria de matematicas para examenes indonesios: el modelo esta ajustado para resolver problemas STEM paso a paso con verificacion simbolica (SymPy), adecuado para preparacion de UTBK-SNBT y CPNS/PPPK en indonesio.
- Asistente educativo local en Mac: al requerir aproximadamente 6 GB de memoria unificada, puede ejecutarse en un Mac con 16 GB o mas para sesiones de estudio sin conexion a la nube.
- Generacion de explicaciones de curriculo STEM (Kurikulum Merdeka): util para docentes que necesitan material de apoyo en indonesio sobre temas cientificos y matematicos.
- Prototipado de aplicaciones conversacionales en indonesio: la cuantizacion 4-bit MLX permite iterar rapidamente en desarrollo local con `mlx_lm.chat` antes de desplegar en produccion.
- Evaluacion comparativa con el dataset nusaedu-bench: el modelo puede usarse como referencia para medir el impacto de la cuantizacion 4-bit frente al modelo fusionado en precision completa.
- Integracion en pipelines de inferencia en Apple Silicon: mediante `mlx-lm` se puede invocar el modelo desde scripts Python para tareas de generacion de texto en lote con bajo consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un archivo de prueba de humo (`mlx_smoke_test.txt`) y checksums de integridad (`checksums.sha256`), pero no incluye metricas numericas de rendimiento ni comparaciones cuantitativas.

## Requisitos de hardware

- Memoria unificada minima: aproximadamente 6 GB (segun la model card).
- Recomendacion del autor: Mac con 16 GB o mas de memoria unificada para contextos largos.
- Hardware objetivo: Apple Silicon (chips M-series); no es compatible con GPU NVIDIA/AMD en este formato.
- Despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`); existe una version alternativa en GGUF + Ollama (Q4_K_M) en ridloabelian/nusaedu-qwen3-8b-gguf para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 4.6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaEdu-8B MLX 4-bit (este) | No disponible (base 8B) | No disponible | MLX 4-bit safetensors | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Safetensors | Apache-2.0 | Hugging Face |
| NusaEdu-8B GGUF Q4_K_M | No disponible (base 8B) | No disponible | GGUF | Apache-2.0 | Hugging Face (ridloabelian/nusaedu-qwen3-8b-gguf) |
| NusaEdu-8B LoRA adapter | No aplica (adapter) | No disponible | PEFT LoRA | Apache-2.0 | Hugging Face (ridloabelian/nusaedu-qwen3-8b-lora) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no debe inferirse el tamano real de los pesos ni la VRAM a partir del tamano del repositorio.
- La cuantizacion 4-bit puede degradar la precision en tareas de razonamiento matematico complejo frente al modelo en precision completa; no se han publicado metricas que cuantifiquen esta perdida.
- El modelo esta orientado principalmente al dominio educativo indonesio; su rendimiento fuera de ese ambito (otros idiomas, dominios no STEM) no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni tasas de error.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo deriva de Qwen3-8B y de un adaptador LoRA del mismo autor; conviene revisar las condiciones de ambos componentes antes de produccion.
- El modelo esta empaquetado exclusivamente para Apple Silicon (MLX); para otros entornos debe usarse la variante GGUF o el modelo base.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-mlx-4bit
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Version GGUF + Ollama: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusaedu-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusaedu-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Archivos de verificacion en el repo: `mlx_smoke_test.txt` y `checksums.sha256`
