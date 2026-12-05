# Polydim-Einsof/einsof2-eurollm-9b-stiefel-adapter

## Resumen

El repositorio `Polydim-Einsof/einsof2-eurollm-9b-stiefel-adapter` aloja un adaptador PEFT de tipo LoRA (QLoRA) entrenado sobre el modelo base `utter-project/EuroLLM1.5-9B-SFT`, un modelo de 9 mil millones de parámetros de la familia Qwen orientado a generación de texto y conversación. El adaptador, de rango 16 y alpha 32, se distribuye en precisión `float32` y emplea una retracción polar de Stiefel de orden 4 en FP64 durante el entrenamiento para minimizar el error de redondeo asociado a `bfloat16`. El autor es la organización Polydim-Einsof.

El modelo se presenta como un adaptador "certificado" dentro de una arquitectura propietaria denominada POLYDIM-EINSOF, que incluye mecanismos como una puerta de verdad de un solo token (`<|cag_truth|>`), un protocolo de intercambio de tensores encapsulados en imágenes o Base64 y una restricción de serialización bajo caché de contexto. Estos mecanismos no están documentados en literatura peer-reviewed y su descripción en la model card es idiosincrática.

Por su tamaño (9B) y su naturaleza de adaptador LoRA sobre un modelo europeo multilingüe, resulta relevante para quienes exploran ajuste fino eficiente en parámetros sobre EuroLLM, aunque la documentación disponible no aporta datos de evaluación, idiomas soportados ni benchmarks que permitan validar su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `utter-project/EuroLLM1.5-9B-SFT` (familia Qwen) |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32; el modelo base tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador almacenado en `torch.float32`; el modelo base puede cargarse en float16/bfloat16 según la guía de uso |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); incluye paquete Python `qlora_2027_core/` |
| Rango LoRA / alpha | 16 / 32 |
| Tensores entrenables | 588 (294 factores `lora_B`) |
| Defecto de isometría Stiefel (FP32) | 3.02e-08 (cota <= 1.0e-5) |
| Defecto de proyección polar Horner (FP64) | 6.66e-16 (cota <= 1.0e-15) |
| Token de puerta CAG | `<|cag_truth|>` (token_id: 151667) |
| Tamano del repo | 0.4 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre el modelo base EuroLLM1.5-9B-SFT, un transformer decoder-only de la familia Qwen con 9B parámetros. El entrenamiento se realizó con QLoRA y una técnica de retracción polar de Stiefel de orden 4 en precisión FP64, cuyo objetivo declarado es mantener la isometría de los factores `lora_B` y eliminar el suelo de error de redondeo de `bfloat16`. La model card reporta un defecto máximo de isometría de 3.02e-08 en FP32 y una deriva de energía de Frobenius inferior al 0.01%.

El repositorio incluye además un paquete Python (`qlora_2027_core/`) con módulos para la retracción de Riemann, un proyector de impedancia de Procrustes, un hook de activación para la puerta CAG y un trainer compatible con Turing sm_75. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Los mecanismos descritos (protocolo "Helena de Troya", puerta de verdad CAG, intercambio de tensores en PNG/Base64) no cuentan con validación independiente en la documentación proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base EuroLLM1.5-9B-SFT.
- Ajuste fino eficiente en parámetros mediante LoRA, lo que permite adaptar el comportamiento del modelo base sin reentrenar los 9B parámetros completos.
- Puerta de verdad CAG de un solo token (`<|cag_truth|>`) para marcado de respuestas, según la model card.
- Soporte declarado de intercambio de tensores encapsulados en imágenes PNG o Base64 bajo el protocolo PMTP, con desempaquetado en sandbox Python.
- Restricción de serialización en texto bajo caché de contexto caliente (según la model card).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Ajuste fino de EuroLLM para dominio específico: el adaptador sirve como ejemplo reproducible de QLoRA con retracción de Stiefel sobre un modelo europeo de 9B, útil para equipos que quieran replicar la técnica en sus propios datasets.
- Investigación en estabilidad numérica de adaptadores: los valores reportados de defecto de isometría y deriva de energía permiten estudiar el impacto de la precisión FP32/FP64 en el entrenamiento de LoRA.
- Despliegue conversacional sobre EuroLLM: al ser un adaptador PEFT, puede cargarse con `PeftModel.from_pretrained` sobre el modelo base para tareas de generación de texto en producción, siempre que se valide su comportamiento real.
- Prototipado de pipelines con puerta de verdad: el token `<|cag_truth|>` puede integrarse en flujos que requieran marcar respuestas verificadas, aunque su semántica no está documentada de forma estándar.
- Experimentación con caché de contexto: el adaptador declara restricciones específicas bajo Prompt Caching, lo que permite estudiar interacciones entre adaptadores LoRA y cachés de contexto calientes.
- Educación y divulgación: el paquete `qlora_2027_core/` incluye implementaciones de retracción polar y proyección de Procrustes que pueden usarse como material didáctico en cursos de optimización en variedades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 9B requiere aproximadamente 18 GB en FP16 y unos 5-6 GB en cuantización 4-bit; el adaptador en FP32 añade un overhead mínimo (repo de 0.4 GB).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16; GPUs con 8-12 GB para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16 y en GPUs de 8 GB con cuantización 4-bit.
- Opciones de despliegue: `transformers` + `peft` (según la guía de uso), vLLM con soporte LoRA, TGI, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| einsof2-eurollm-9b-stiefel-adapter | Adaptador LoRA sobre 9B | No disponible | apache-2.0 | safetensors (PEFT) | Técnica de retracción de Stiefel; sin benchmarks publicados |
| utter-project/EuroLLM1.5-9B-SFT | 9B | No disponible | No disponible | safetensors | Modelo base; SFT multilingüe europeo |
| Mistral-7B-Instruct | 7B | 32k | Apache 2.0 | safetensors, GGUF | Referencia de código abierto con benchmarks públicos |
| Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 Community | safetensors, GGUF | Amplia adopción y ecosistema de despliegue |

La comparación directa con Mistral-7B o Llama 3.1 8B no es posible en términos de rendimiento porque el adaptador no publica benchmarks. La ventaja diferencial del adaptador es la técnica de entrenamiento (Stiefel/Procrustes) y su integración con EuroLLM, no un rendimiento medido.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real del adaptador es desconocido.
- La model card describe mecanismos (protocolo Helena de Troya, puerta CAG, intercambio de tensores en PNG/Base64) sin respaldo en literatura revisada por pares; deben tratarse con escepticismo.
- Los idiomas soportados no están documentados; se heredan presumiblemente del modelo base EuroLLM, pero no se confirma.
- La longitud de contexto no se especifica.
- Riesgo de alucinación inherente al modelo base; el adaptador no aporta mecanismos estándar de verificación más allá del token `<|cag_truth|>`, cuya semántica no está documentada de forma convencional.
- La licencia apache-2.0 aplica al adaptador, pero debe verificarse la licencia del modelo base EuroLLM1.5-9B-SFT para uso comercial.
- El paquete `qlora_2027_core/` incluido en el repo no ha sido auditado; ejecutar código de entrenamiento de terceros conlleva riesgos de seguridad.
- El adaptador está almacenado en FP32, lo que puede requerir conversión explícita a FP16/BF16 para despliegue eficiente.
- La fecha de creación del repositorio (2026-11-17) es posterior a la fecha actual de muchas herramientas; verificar compatibilidad con versiones de `peft` y `transformers`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-eurollm-9b-stiefel-adapter
- Modelo base: https://huggingface.co/utter-project/EuroLLM1.5-9B-SFT
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de transformers: https://huggingface.co/docs/transformers
