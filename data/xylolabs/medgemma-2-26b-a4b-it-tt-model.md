# Xylolabs/medgemma-2-26B-A4B-it-tt-model

## Resumen

Xylolabs/medgemma-2-26B-A4B-it-tt-model es un bundle de inferencia que permite ejecutar el modelo médico google/medgemma-2-26B-A4B-it sobre hardware Tenstorrent Blackhole (chip P150 de 32 GB GDDR6), empaquetado por Xylolabs para su uso desde el ecosistema tt-model-manager. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 26 000 millones de parámetros totales y aproximadamente 4 000 millones activos, afinado para instrucciones y orientado al dominio médico, con licencia restringida de Google (Health AI Developer Foundations).

La relevancia de este artefacto radica en que traslada un modelo médico de gran tamaño a aceleradores no-NVIDIA mediante cuantización bfp4 empaquetada y kernels Tensix propios (tensix-runner y tensix-kernels sobre ttnn 0.83.0), exponiendo un servidor HTTP compatible con la API de OpenAI. Los pesos cuantizados se cargan desde el repositorio hermano Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix. No obstante, el bundle está fuertemente limitado: solo texto, un único usuario simultáneo (`max_num_seqs: 1`), contexto por defecto de 4 352 tokens y requisitos estrictos de plataforma (Linux x86_64, Blackhole P150, TT-KMD >= 2.11).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: Gemma 4 / medgemma-2-26B-A4B-it) |
| Parametros totales | 26 000 millones (según nombre del modelo; dato exacto de la model card base no disponible) |
| Parametros activos | ~4 000 millones (A4B, según nombre del modelo) |
| Longitud de contexto | 4 352 tokens por defecto en este bundle (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | bfp4 empaquetado (bfp4-packed) |
| Idiomas soportados | No disponibles |
| Licencia | Health AI Developer Foundations Terms of Use (restringida); scripts del bundle: Apache-2.0 |
| Formato de pesos | Pesos BFP4 empaquetados cargados desde repo auxiliar Tenstorrent-Tensix (formato GGUF/safetensors: no disponible) |

## Arquitectura y entrenamiento

El modelo subyacente, google/medgemma-2-26B-A4B-it, es un transformer con arquitectura mixture-of-experts y destino instructivo (sufijo `-it`), derivado de la familia Gemma 4 y especializado en dominio médico. Según la denominación A4B, activa alrededor de 4 000 millones de parámetros por token sobre 26 000 millones totales, lo que le confiere el coste de cómputo de un modelo denso de ~4B con la capacidad representacional de uno de 26B. Este repositorio no reproduce detalles de datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) ni innovaciones técnicas del entrenamiento: esa información no está disponible en la model card del bundle.

En cuanto a la adaptación a hardware, Xylolabs aplica cuantización bfp4 empaquetada (bloques de 4 bits orientados a los Tensor Cores Tensix) y ejecuta el modelo mediante tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre ttnn 0.83.0. La inferencia expone un servidor HTTP compatible con OpenAI, con pack de cachés MoE en el primer arranque y compilación de kernels TT-NN por longitud de prompt. En el perfil p300 se usa paralelismo tensorial de 2 vías (TP2) sobre dos chips Blackhole.

## Capacidades

- Generación de texto en dominio médico (clínica, diagnóstico asistido, información sanitaria), con control de instrucciones.
- Modo de razonamiento y tool calling: el servidor soporta herramientas (`tt-model check --tools`).
- Uso agéntico de un solo paso por petición: compatible con agentes de código para arranque automatizado mediante prompt de quickstart.
- Capacidad multilingüe: no disponible en la información del bundle (el modelo base declara idiomas no disponibles en esta ficha).
- Visión: el modelo base es multimodal, pero **no** está soportada en este bundle (las entradas de imagen no se enrutan por el endpoint HTTP).
- Compatibilidad con stacks OpenAI: al exponer API compatible, se integra en clientes existentes.

## Casos de uso

- **Servicio asistencial interno de consulta clínica:** un hospital o clínica con hardware Blackhole en local puede servir respuestas médicas en dominio sanitario sin salida de datos a la nube, gracias a la ejecución íntegra en chip con 32 GB de memoria.
- **Validación de modelos médicos en Investigación:** investigadores que trabajan con Tenstorrent pueden reproducir las métricas del perfil P150 (TTFT 205,5 ms, pp 2 491 tok/s, tg 83,82 tok/s, 55,4 W) y comparar costes energéticos (0,642 J/token) frente a GPUs.
- **Pipelines de agentes de código con dominio médico:** mediante tool calling, un agente puede redactar informes clínicos estructurados consultando APIs de terminología médica (SNOMED, ICD-10) expuestas como herramientas.
- **Evaluación de cuantización bfp4 en hardware no-NVIDIA:** el bundle sirve como banco de pruebas para medir la degradación de calidad de cuantización de 4 bits sobre un MoE médico y comparar contra la versión en BF16/FP8.
- **Prototipado de triaje en entornos aislados:** con un contexto de 4 352 tokens y single-user, resulta viable para consultas cortas de triaje o clasificación de notas clínicas en despliegues de bajo volumen.
- **Desarrollo de RAG sanitario:** combinando el endpoint OpenAI con una base vectorial de guías clínicas, se pueden construir prototipos de respuesta documentada (contexto limitado, por lo que se requiere chunking agresivo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se reportan métricas de rendimiento de inferencia de Xylolabs:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 205,5 | 2 491 | 83,82 | 55,4 | 0,642 |
| p300 (TP2) | 512 | 128 | 1 | 156,6 | 3 269 | 112,92 | 113,9 | 0,903 |

Medidas en Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificación trazada sin MTP, ttnn 0.83.0). Se añaden latencias específicas con d4096: 76,93 en p150 y 105,30 en p300 (unidad no especificada en la card).

## Requisitos de hardware

- **Acelerador obligatorio:** 1 Tenstorrent Blackhole P150 (32 GB GDDR6) o 2 chips en paralelo (perfil p300, TP2, QuietBox 2).
- **Sistema:** Linux x86_64, TT-KMD >= 2.11; provisionado de SFPI 7.96.0 en el venv del bundle.
- **VRAM:** no aplica al ser chip dedicado; 32 GB de GDDR6 por chip disponibles, suficiente para el MoE en bfp4.
- **Despliegue:** tt-model-manager (`tt-model pull/serve/check/stop`), servidor HTTP compatible OpenAI; no hay soporte documentado para vLLM/llama.cpp/Ollama en este bundle.
- **Capacidad de usuario:** `max_num_seqs: 1`, contexto por defecto 4 352 tokens. No hay datos de concurrencia.
- **Latencia/throughput estimados:** ver tabla de benchmarks (83,82 tok/s en p150; 112,92 tok/s en p300).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it-tt-model (este) | MoE, bfp4, Tenstorrent | 26B totales / ~4B activos | 4 352 tokens (bundle) | 83,82 tok/s (p150) | HAI-DEF (restringida) | HF + tt-model-manager |
| google/medgemma-2-26B-A4B-it | MoE (modelo base) | 26B / ~4B activos | nativo: no disponible | no disponible | HAI-DEF (restringida) | HF |
| google/medgemma (otros tamaños de la familia) | Denso/MoE variantes | no disponible | no disponible | no disponible | HAI-DEF (restringida) | HF |
| Alternativas médicas abiertas (p. ej. Meditron, BioMistral) | Denso | 7B–70B (no detallado) | no disponible | no disponible | variable (MIT, Apache, otras) | HF |

Datos comparativos concretos de modelos alternativos no disponibles en la información de la búsqueda; la comparativa anterior se limita a la familia indicada.

## Limitaciones y advertencias

- **Solo texto en este bundle:** aunque el modelo base es multimodal, las entradas de imagen no se enrutan por el endpoint HTTP.
- **Un único usuario:** `max_num_seqs: 1`; no apto para producción con concurrencia.
- **Contexto corto de fábrica:** 4 352 tokens, muy por debajo del contexto nativo del modelo base (no disponible); se requiere chunking en casos largos.
- **Arranque costoso:** el primer lanzamiento empaqueta cachés MoE y compila kernels TT-NN por longitud de prompt.
- **Plataforma cerrada:** requiere Linux x86_64, chip Blackhole y TT-KMD >= 2.11; no hay soporte documentado para otras GPU/CPU.
- **Licencia restrictiva:** Health AI Developer Foundations Terms of Use con sección 3.2 de usos prohibidos; revisar el Prohibited Use Policy antes de uso comercial. Los scripts del bundle son Apache-2.0.
- **Riesgo de alucinación clínica inherente al dominio médico:** cualquier salida debe ser validada por profesionales; no se han publicado benchmarks de calidad que respalden seguridad clínica.
- **Sesgos y multilingüismo:** no hay información de evaluación de sesgos ni de idiomas soportados en el bundle.
- **Marca:** proyecto comunitario no afiliado ni patrocinado por Tenstorrent Inc.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model)
- [Modelo base: google/medgemma-2-26B-A4B-it](https://huggingface.co/google/medgemma-2-26B-A4B-it)
- [Pesos cuantizados: Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-tt-model/)
- [tenstorrent/tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
- [XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [XylolabsInc/tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [Health AI Developer Foundations Terms of Use](https://developers.google.com/health-ai-developer-foundations/terms)
