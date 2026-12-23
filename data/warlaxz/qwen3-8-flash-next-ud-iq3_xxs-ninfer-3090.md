# WarlaxZ/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-3090

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por el equipo Qwen (Alibaba). La ficha que nos ocupa no es el modelo original, sino una cuantización de terceros publicada por el usuario WarlaxZ: una build de 3 bits (UD-IQ3_XXS de Unsloth) convertida al formato `.ninfer` del motor NInfer, en su fork para RTX 3090 (`ashalliants/ninfer-3090`). El modelo base tiene 48 capas y 512 expertos enrutados por capa.

El artefacto está diseñado específicamente para ejecutarse en una GPU consumer RTX 3090 con 24 GB de VRAM, apoyándose en un volumen de n-gramas externo de 29 GB que se descarga una sola vez y se comparte con la build IQ2_XS del mismo modelo. Incluye además un drafter MTP (multi-token prediction) para decodificación especulativa y una torre de visión que, en esta build concreta, no es cargable.

Es relevante porque muestra el ecosistema de cuantizaciones agresivas de modelos MoE grandes para hardware consumer, con métricas publicadas de perplejidad y throughput (61-64 tok/s con MTP en esta build, 5.859 de perplejidad en 5.114 posiciones fijas) que permiten comparar directamente calidad frente a velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 512 expertos enrutados por capa), con GDN y hyper-connections; drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan prompts de hasta 30K en las pruebas) |
| Tipos de cuantizacion | UD-IQ3_XXS (Unsloth Dynamic v3.1): expertos enrutados IQ2_S/IQ3_XXS/IQ4_XS (gate/up) y Q2_0/IQ4_NL (down); proyecciones densas, embedding y output head en Q6_K; ciertas capas en Q8_0; router y proyecciones GDN en F32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.ninfer` (contenedor propietario de NInfer, derivado de GGUF); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con 48 capas y 512 expertos enrutados por capa, combinada con mecanismos GDN (gated delta network, un tipo de attention lineal) y hyper-connections. Esta build concreta es una conversión de la cuantización Unsloth Dynamic v3.1 `UD-IQ3_XXS` al contenedor `.ninfer`: los bloques GGML de los tensores de texto se conservan byte a byte, y cada capa agrupa sus 512 expertos en un banco `ggml_expert_record_v1` para que un experto se mueva entre RAM del host y GPU como un único rango de bytes.

La conversión introduce una única ronda de redondeo: 196 tensores (642.735.924 valores) almacenados como Q8_0 se decodifican a FP32 y se redondean a BF16 con error relativo máximo de 2^-8. El resto de tensores se conserva exacto. Se incluye un drafter MTP (componente `mtp`, procedente de `mtp-q2_0.gguf` de Strata) y una torre de visión (componente `vision`, de `mmproj-BF16.gguf` de Unsloth) que esta build no puede cargar. La verificación independiente del autor (`tests/convert/qwen4_exp_verify.py`) reporta 1.356 objetos tensoriales exactos y 320.001.536 filas del volumen de n-gramas idénticas al GGUF fuente. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: capacidad esperable del modelo base Qwen3.8, sin datos específicos en la información disponible.
- Generación de código: no verificable con los datos de esta ficha.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está poblado).
- Decodificación especulativa mediante drafter MTP incluido en el artefacto.
- Visión: la torre está presente en el fichero pero esta build no puede cargarla; la build IQ2_XS sí la soporta.
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local en una RTX 3090: el modelo cabe en 24 GB de VRAM con unos 42 GiB de RAM disponible y ofrece 61-64 tok/s con MTP, suficiente para interacción en tiempo real de un usuario.
- Evaluación de cuantizaciones agresivas en MoE: la build publica perplejidad (5.859) y throughput comparables con la IQ2_XS, lo que permite medir el coste de calidad de pasar de 2,35 a 3,01 bits por peso en expertos enrutados.
- Procesamiento de prompts largos (hasta 30K tokens): el prefill se mantiene en 894-905 tok/s a 8K y 30K, útil para resumen o análisis de documentos extensos en una sola máquina.
- Servicio de inferencia de un solo hilo con hasta ocho peticiones opt-in: el launcher de Windows y el servidor NInfer permiten montar un endpoint local para prototipos o uso personal.
- Investigación sobre decodificación especulativa: el drafter MTP incluido permite comparar 61-64 tok/s con MTP frente a 46-56 tok/s sin MTP en el mismo hardware.
- Reproducción y auditoría de conversiones GGUF a `.ninfer`: el informe `conversion.json` y el verificador independiente permiten validar tensor a tensor una conversión de cuantización.
- Benchmarking de atención lineal (GDN) y hyper-connections en hardware consumer: el modelo base incorpora estos mecanismos y esta build los ejecuta en una 3090.

## Benchmarks y rendimiento

| Metrica | IQ2_XS (referencia) | UD-IQ3_XXS (esta build) |
|---|---|---|
| Bits por peso (expertos enrutados, media) | 2,35 | 3,01 |
| Perplejidad (5.114 posiciones fijas, menor es mejor) | 6,315 | 5,859 (7,2% menor) |
| Decode con MTP, prompt 1K / 8K / 30K (tok/s) | 115 / 111 / 106 | 61 / 62 / 64 |
| Decode sin MTP (tok/s) | 84 / 86 / 83 | 46 / 55 / 56 |
| Prefill, prompt 8K / 30K (tok/s) | 2.225 / 2.293 | 894 / 905 |
| Imagenes | si | no |
| RAM para arrancar | ~40 GiB disponibles | ~42 GiB disponibles |
| Disco | 41 GB modelo + 29 GB volumen | 57 GB modelo + 29 GB volumen |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: diseñado para una RTX 3090 (24 GB); el modelo ocupa 57 GB en disco y requiere unos 42 GiB de RAM del sistema disponibles para arrancar, con movimiento de expertos entre RAM y GPU.
- GPU recomendadas: RTX 3090 (objetivo declarado del fork `ninfer-3090`). No se mencionan otras GPU compatibles.
- GPU consumer: sí, específicamente RTX 3090; no hay datos para otras consumer.
- Despliegue: exclusivamente mediante el motor NInfer en su fork `ashalliants/ninfer-3090` (launcher de Windows). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un checkpoint de Transformers, safetensors ni GGUF.
- Volumen adicional: requiere el volumen de n-gramas `qwen4exp-iq2xs-mtp-vision.ninfer.ngram` (29 GB, id `1604acb23af5cb05f001e2ce3a8c0f12`), descargado del repositorio de la build IQ2_XS.
- Latencia y throughput: 61-64 tok/s de decode con MTP y 894-905 tok/s de prefill a 8K-30K en la configuración probada.
- Concurrencia: una petición simultánea por defecto, hasta ocho con opción explícita.

## Comparativa con modelos similares

| Modelo | Bits/peso (expertos) | Perplejidad | Decode con MTP (tok/s) | Vision | Disco | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next UD-IQ3_XXS NInfer (esta build) | 3,01 | 5,859 | 61-64 | no | 57 GB + 29 GB | qwen-community-1.0 |
| Qwen3.8-Flash-Next IQ2_XS NInfer | 2,35 | 6,315 | 106-115 | si | 41 GB + 29 GB | qwen-community-1.0 |
| Qwen3.8-Flash-Next GGUF (Unsloth Dynamic v3.1) | no disponible | no disponible | no disponible | si (mmproj) | no disponible | qwen-community-1.0 |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una build preview: launcher de Windows, una petición simultánea por defecto (hasta ocho opt-in) y requisito de 64 GB de RAM del sistema.
- No es un checkpoint de Transformers, ni safetensors, ni GGUF: requiere los ejecutables del fork `ashalliants/ninfer-3090`.
- La torre de visión está en el fichero pero no se puede cargar en esta build; para visión hay que usar la build IQ2_XS.
- El volumen de n-gramas no está en este repositorio: el servidor rechaza cualquier volumen distinto al id `1604acb23af5cb05f001e2ce3a8c0f12`.
- La cuantización a 3 bits introduce pérdida de calidad medible (perplejidad 5,859 frente a valores no publicados del modelo original); el redondeo afecta a 196 tensores con error relativo máximo de 2^-8.
- Riesgo de alucinación: no hay datos específicos publicados para esta build.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia `qwen-community-1.0`: es una licencia comunitaria con condiciones propias; hay que revisar el fichero `LICENSE` antes de uso comercial.
- Throughput aproximadamente la mitad que la build IQ2_XS (61-64 frente a 106-115 tok/s con MTP) a cambio de un 7,2% menos de perplejidad.
- Solo se ha validado en RTX 3090; no hay datos de compatibilidad con otras GPU.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/WarlaxZ/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-3090
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build IQ2_XS del mismo modelo: https://huggingface.co/WarlaxZ/Qwen3.8-Flash-Next-NInfer-3090
- GGUF de Unsloth Dynamic v3.1: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Motor NInfer para RTX 3090: https://github.com/ashalliants/ninfer-3090
