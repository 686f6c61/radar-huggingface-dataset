# shiva123782/KaveriMed-QLoRA-CUA

## Resumen

KaveriMed-QLoRA-CUA es un adaptador PEFT LoRA/QLoRA publicado por el usuario `shiva123782` sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador se ha entrenado para una tarea muy concreta: el triaje clinico de pacientes, con enfasis en patologias frecuentes en la India (el ejemplo de la model card describe un caso de sospecha de dengue en Bengaluru durante la temporada de monzones). El artefacto publicado es unicamente el adaptador (`adapter_model.safetensors`, 8,27 MB), no los pesos completos del modelo, por lo que para usarlo hay que cargar primero Qwen2.5-0.5B-Instruct y aplicar el adaptador con PEFT.

El modelo base es un transformer decoder-only de 0,5 mil millones de parametros de la familia Qwen2.5, con contexto nativo de 32 768 tokens y entrenamiento de instrucciones. Sobre esa base se ha aplicado un LoRA con rango 16, alpha 32 y modulos objetivo q_proj, k_proj, v_proj y o_proj. El entrenamiento declara 5 epocas con AdamW real, learning rate 0,0005 y una duracion total de 338,4 segundos, con una perdida media que baja de 3,1399 a 0,3550.

La relevancia de esta ficha es acotada: no es un modelo de proposito general ni un modelo medico validado, sino un adaptador de demostracion (etiquetas `byoc` y `custom-dataset`) entrenado sobre un conjunto de datos diminuto (12 pares de triaje) y con limpieza de PII segun el marco indio DPDP. Sirve como ejemplo de flujo QLoRA de extremo a extremo con telemetria de entrenamiento publicada, pero sus garantias de calidad clinica son practicamente nulas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador PEFT LoRA/QLoRA |
| Parametros totales | No disponible (modelo base Qwen2.5-0.5B-Instruct: 0,5 mil millones; adaptador: 8,27 MB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena con QLoRA, lo que implica cuantizacion 4-bit durante el entrenamiento, pero no se detallan los formatos de despliegue) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso. La configuracion LoRA declarada es `r=16`, `lora_alpha=32` y modulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`, es decir, solo las proyecciones de atencion, sin tocar las capas MLP. El entrenamiento se describe como QLoRA con retropropagacion AdamW real (no simulado), learning rate 0,0005 y 5 epocas sobre un dataset de 12 pares de triaje clinico (`data/custom_dataset.jsonl`). La telemetria publicada muestra una perdida media por epoca de 3,1399, 2,0911, 1,2120, 0,6612 y 0,3550, con un tiempo total de 338,4 segundos.

El dataset declara limpieza de PII conforme al marco DPDP indio: se redactaron 2 tokens (un Aadhaar y un telefono) y se preservo un identificador de laboratorio (`234567890121`). Con solo 12 ejemplos, el adaptador esta fuertemente sobreajustado al estilo y vocabulario de esas muestras; la caida de perdida es consistente con memorizacion mas que con generalizacion. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional sobre el modelo base Qwen2.5-0.5B-Instruct.
- Triaje clinico basado en sintomas descritos en lenguaje natural (fiebre, dolor retro-orbitario, mialgias, contexto estacional).
- Sugerencia de pruebas diagnosticas (por ejemplo, antigeno NS1 y recuento de plaquetas para sospecha de dengue).
- Recomendaciones de manejo inicial (hidratacion oral, paracetamol, evitar AINEs) y criterios de escalado a urgencias.
- Preservacion de identificadores de muestra de laboratorio en la respuesta.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Demostracion de flujo QLoRA de extremo a extremo: el adaptador sirve como ejemplo reproducible de entrenamiento PEFT con telemetria publicada, util para formacion o validacion de pipelines internos de fine-tuning.
- Prototipo de triaje asistido en entornos de baja recursos: dado un texto de sintomas, el modelo produce una recomendacion estructurada de pruebas y escalado, adecuado solo como maqueta de interfaz, no como sistema clinico.
- Pruebas de integracion PEFT en produccion: permite validar la carga de adaptadores sobre Qwen2.5-0.5B-Instruct con `PeftModel.from_pretrained` en pipelines de inferencia antes de sustituir el adaptador por uno entrenado con datos reales.
- Evaluacion de estrategias de anonimizacion DPDP: el dataset documenta redaccion de Aadhaar y telefono, por lo que el adaptador puede usarse para probar flujos de scrubbing de PII en textos clinicos.
- Generacion de respuestas de triaje con identificadores de muestra: el modelo conserva el Lab ID en la respuesta, lo que permite probar plantillas de respuesta que enlazan recomendacion clinica y muestra de laboratorio.
- Base para experimentos de destilacion o evaluacion comparativa: al ser un adaptador pequeno (8,27 MB) sobre un modelo de 0,5B, es barato de desplegar en CPU o GPU consumer para comparar variantes de fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida media de entrenamiento por epoca:

| Epoca | Perdida media |
|---|---|
| 1 | 3,1399 |
| 2 | 2,0911 |
| 3 | 1,2120 |
| 4 | 0,6612 |
| 5 | 0,3550 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B-Instruct en fp16 ocupa aproximadamente 1 GB de pesos; con el adaptador (8,27 MB) el total es marginalmente superior. En 4-bit cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia en tiempo casi interactivo.
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM o TGI tras fusionar y exportar los pesos completos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KaveriMed-QLoRA-CUA | 0,5B (base) + adaptador LoRA | No disponible | Apache-2.0 | Hugging Face | Adaptador de triaje clinico sobre Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo base; proposito general, sin especializacion clinica |
| Meditron-7B | 7B | No disponible en esta ficha | Llama 2 (uso restringido) | Hugging Face | Modelo medico de mayor tamano; requiere mas VRAM y tiene licencia mas restrictiva |
| BioMistral-7B | 7B | No disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo medico basado en Mistral; mayor capacidad pero mucho mayor coste de despliegue |

## Limitaciones y advertencias

- Dataset de entrenamiento de solo 12 pares: el adaptador esta severamente sobreajustado y no generaliza a casos fuera de la distribucion de esas muestras.
- No es un dispositivo medico ni ha pasado validacion clinica; no debe usarse para decisiones de atencion a pacientes.
- Riesgo alto de alucinacion clinica: el modelo puede generar recomendaciones plausibles pero incorrectas, especialmente fuera del caso de dengue descrito.
- La model card no documenta sesgos demograficos, pero el dataset esta centrado en un contexto indio (Bengaluru, temporada de monzones) y no se declaran idiomas soportados.
- Aunque la licencia es Apache-2.0, el uso comercial en ambito sanitario exigiria validacion regulatoria independiente y auditoria de sesgos.
- El adaptador solo modifica las proyecciones de atencion; las capas MLP no se ajustan, lo que limita la capacidad de especializacion.
- La respuesta de ejemplo incluye una afirmacion clinica dudosa ("asNS1 antibody titer is low" con un error tipografico), lo que sugiere ruido en los datos de entrenamiento.
- No hay informacion sobre cuantizacion, latencia, throughput ni benchmarks, por lo que no es posible evaluar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiva123782/KaveriMed-QLoRA-CUA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
- Documentacion de Qwen2.5: https://qwen.readthedocs.io/
- Marco DPDP (India): https://www.meity.gov.in/data-protection-framework
