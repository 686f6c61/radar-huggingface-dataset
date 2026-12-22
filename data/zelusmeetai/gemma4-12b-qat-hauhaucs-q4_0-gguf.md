# zelusmeetai/Gemma4-12B-QAT-HauhauCS-Q4_0-GGUF

## Resumen

`zelusmeetai/Gemma4-12B-QAT-HauhauCS-Q4_0-GGUF` es una cuantizacion GGUF en formato Q4_0 puro de un modelo derivado de la familia Gemma 4, publicado por el usuario zelusmeetai. El modelo base inmediato es `HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced`, una variante ajustada (fine-tuning) sin censura y cuantizada con QAT (Quantization-Aware Training) sobre `google/gemma-4-12B-it`. El repositorio contiene un unico archivo de 6,7 GB con 11.907.350.576 parametros en pesos completos.

La relevancia de esta publicacion es de nicho pero tecnica: llama.cpp necesita bloques Q4_0 puros para su backend Qualcomm Hexagon (NPU), y los GGUF publicados por el autor del modelo base mezclan tipos de cuantizacion (Q4_K_M). Este repo reempaqueta todos los pesos en Q4_0 mediante `llama-quantize --allow-requantize --pure`, de modo que el modelo pueda ejecutarse en hardware con aceleracion NPU de Qualcomm o en pruebas de GPU que exigen ese layout de bloques.

Se trata, por tanto, de un artefacto de despliegue on-device mas que de un modelo nuevo: no aporta entrenamiento adicional, sino una conversion de formato orientada a inferencia en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 puro (bloques Q4_0 en todos los pesos) |
| Idiomas soportados | No disponibles |
| Licencia | `gemma` declarada en el modelo base; el repo incluye texto Apache-2.0 (ver advertencias) |
| Formato de pesos | GGUF (un unico archivo `Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-Q4_0.gguf`) |
| Tamano del archivo | 6.716.368.576 bytes (6,7 GB) |
| SHA-256 | `4f133c8ec9cc04334c44e62198164febf068ffe7e0b8aa6b0eca66a40ea82183` |
| Libreria | gguf / llama.cpp |
| Pipeline | No disponible |
| Descargas | 569 |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Gemma 4 de Google, un transformer decoder-only de aproximadamente 12.000 millones de parametros. No se dispone de informacion sobre numero de capas, dimensiones de atencion, uso de atencion deslizante o ventana de contexto en la model card proporcionada.

El entrenamiento del modelo base `google/gemma-4-12B-it` no esta documentado en la informacion disponible. Sobre el se aplico un ajuste posterior por parte de HauhauCS que produce la variante "Uncensored-Balanced", presumiblemente con tecnicas de alineacion relajadas o abliteration, aunque no se detallan datos de entrenamiento, tokens ni metodos (RLHF, DPO, etc.). El modelo base de HauhauCS se cuantizo con QAT (Quantization-Aware Training), lo que sugiere que la cuantizacion se integro durante el proceso de ajuste para reducir perdida de calidad respecto a una cuantizacion post-entrenamiento pura.

La innovacion tecnica de este repositorio concreto es la requantizacion a Q4_0 puro con `llama-quantize --allow-requantize --pure` (llama.cpp release b13368) a partir del `Q4_K_M` de HauhauCS (commit `ae8045ac2bd216293ca49a3065da2c942dde4b68`). Esto implica una segunda cuantizacion (Q4_K_M a Q4_0), con la consiguiente perdida acumulada de precision respecto al modelo original.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Inferencia on-device mediante llama.cpp.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecucion en backend Qualcomm Hexagon (NPU) de llama.cpp, al mantener bloques Q4_0 puros.
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm Hexagon: el layout Q4_0 puro permite cargar el modelo en el backend Hexagon de llama.cpp, algo que los GGUF con bloques mixtos (Q4_K_M) no permiten directamente. Adecuado para portatiles o moviles con Snapdragon X Elite o similar.
- Pruebas de auto-verificacion en GPU: el autor indica que su test de GPU exige pesos Q4_0; util para validar kernels de cuantizacion Q4_0 en desarrollos propios de llama.cpp.
- Asistentes conversacionales locales sin conexion: con 6,7 GB de archivo, el modelo cabe en memoria de un equipo de consumo con 8-16 GB de RAM/VRAM y puede servir como chatbot offline.
- Generacion de texto creativo sin restricciones de contenido: al derivar de una variante "Uncensored", es util para escritura creativa, roleplay o generacion de ficcion donde las politicas de seguridad estandar resultan limitantes.
- Prototipado rapido de aplicaciones con llama.cpp: el formato GGUF Q4_0 es ampliamente soportado por `llama-cli`, `llama-server` y bindings de Python, lo que facilita integrar el modelo en demos y pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: util como punto de referencia para medir la perdida de calidad de Q4_0 frente a Q4_K_M o Q8_0 en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 7-8 GB para cargar el archivo de 6,7 GB mas overhead de contexto KV.
- GPU recomendadas: no hay datos especificos del autor. Por tamano, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100; tambien en GPUs de 8 GB con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (con ventana de contexto moderada) o en equipos con 12-16 GB de RAM para ejecucion en CPU.
- Opciones de despliegue: llama.cpp (principal, dado el formato Q4_0), `llama-server` con API compatible con OpenAI, Ollama (importando el GGUF), y backends de llama.cpp con soporte Hexagon NPU. vLLM y TGI no soportan GGUF Q4_0 de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/Gemma4-12B-QAT-HauhauCS-Q4_0-GGUF | 11,9 B | No disponible | GGUF Q4_0 puro | gemma / Apache-2.0 (discrepancia) | Requantizado desde Q4_K_M; orientado a NPU Qualcomm |
| HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced | 11,9 B | No disponible | GGUF Q4_K_M (y otros) | gemma | Modelo base directo; bloques mixtos |
| google/gemma-4-12B-it | 11,9 B | No disponible | safetensors | Apache-2.0 | Modelo original de Google, alineado |
| Gemma 3 12B IT (referencia generacion anterior) | 12 B | 128 K (segun documentacion publica de Gemma 3) | safetensors, GGUF | Gemma Terms | Alternativa de la generacion previa |

## Limitaciones y advertencias

- Discrepancia de licencia: la model card declara `gemma` en el modelo base, pero el archivo `LICENSE` del repo es Apache-2.0. El uso comercial debe verificarse contra los terminos reales de Gemma, no contra el texto incluido en el repo.
- Doble cuantizacion: el modelo se cuantizo con QAT a Q4_K_M y luego se requantizo a Q4_0, lo que puede degradar la calidad respecto al modelo original en mayor medida que una cuantizacion unica.
- Variante "Uncensored": el ajuste relaja las salvaguardas de contenido; no es adecuado para aplicaciones en produccion orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Longitud de contexto e idiomas no documentados: no se puede garantizar el comportamiento multilingue ni el rendimiento con contextos largos.
- Repositorio con 0 likes y 569 descargas: baja validacion comunitaria; no hay evidencia de pruebas extensas por terceros.
- Orientado a un caso de uso muy especifico (backend Hexagon de llama.cpp); en otras plataformas puede ser preferible usar el Q4_K_M original de HauhauCS.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Gemma4-12B-QAT-HauhauCS-Q4_0-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced
- Modelo original de Google (referenciado en la model card): google/gemma-4-12B-it (no se proporciona URL directa en la informacion disponible)
- llama.cpp: https://github.com/ggml-org/llama.cpp
