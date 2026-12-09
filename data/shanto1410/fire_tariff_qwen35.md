# shanto1410/fire_tariff_qwen35

## Resumen

`shanto1410/fire_tariff_qwen35` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario shanto1410, entrenado sobre el modelo base `unsloth/Qwen3.5-2B`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de aproximadamente 0,2 GB que debe cargarse junto al checkpoint base para funcionar. El nombre sugiere un ajuste orientado a un dominio concreto (tarifas de extincion de incendios o, mas probablemente, normativa tarifaria), aunque la model card no documenta el proposito real del entrenamiento.

El modelo base es un transformer de la familia Qwen 3.5 con 2.000 millones de parametros, optimizado por Unsloth para entrenamiento e inferencia eficientes. El adaptador se ha entrenado con la libreria PEFT 0.22.0 y se distribuye en formato safetensors, lo que permite fusionarlo con el modelo base o cargarlo dinamicamente mediante `PeftModel`.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: la model card es una plantilla sin rellenar, no se declaran licencia, idiomas, datos de entrenamiento ni evaluaciones. Cualquier evaluacion rigurosa debe hacerse contra el modelo base y asumiendo que el adaptador puede degradar capacidades generales si el ajuste fue agresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen 3.5, 2B) con adaptador LoRA |
| Parametros totales | 2.000 millones en el modelo base (aproximado, segun el identificador); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; depende del modelo base Qwen 3.5-2B |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizaciones estandar (GGUF, AWQ, GPTQ) por su ecosistema, pero no se documenta en esta publicacion |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye por separado |
| Libreria | PEFT 0.22.0, transformers, unsloth |
| Tamano del repositorio | 0,2 GB |
| Fecha de publicacion | 2026-12-06 |
| Ultima actualizacion | 2026-12-07 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3.5-2B`, un transformer decoder-only de 2B parametros de la familia Qwen 3.5. El entrenamiento se realizo con Unsloth, una libreria que optimiza el fine-tuning de LoRA mediante kernels personalizados y gestion de memoria reducida, lo que permite entrenar adaptadores en GPUs de consumo. La libreria declarada es PEFT 0.22.0, y los pesos se guardan en safetensors.

No se especifica en la model card el dataset de entrenamiento, el numero de tokens, la composicion de los datos, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan hiperparametros (rango del LoRA, alpha, dropout, learning rate, epochs) ni la precision usada (fp16, bf16, fp8). La unica referencia tecnica es el paper de Lacoste et al. (2019) sobre impacto ambiental, incluido por defecto en la plantilla, que no aporta informacion sobre el entrenamiento real.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen 3.5-2B.
- Razonamiento basico y respuesta a instrucciones, en la medida en que el ajuste LoRA no las haya degradado.
- Capacidad de codigo y matematicas limitada por el tamano del modelo base (2B), no verificada tras el ajuste.
- Soporte de tool calling y function calling: no documentado en esta publicacion; depende de si el modelo base lo soporta y de si el adaptador lo preserva.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base Qwen 3.5 tiene soporte multilingue, pero el adaptador puede haberlo sesgado hacia un dominio o idioma concreto.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- El nombre del repositorio sugiere especializacion en un dominio tarifario o regulatorio, pero no se confirma en la model card.

## Casos de uso

- Prototipado rapido de asistentes de dominio: cargar el adaptador sobre Qwen 3.5-2B con `PeftModel.from_pretrained` para probar respuestas especializadas en el dominio de entrenamiento (presumiblemente tarifas o normativa) sin reentrenar.
- Experimentacion academica con LoRA: usar el repositorio como ejemplo de adaptador entrenado con Unsloth y PEFT 0.22.0 para estudiar el efecto del ajuste sobre un modelo de 2B.
- Despliegue en entornos con recursos limitados: al tratarse de un adaptador de 0,2 GB sobre un modelo de 2B, puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB) si se cuantiza el modelo base.
- Evaluacion comparativa de adaptadores: comparar el comportamiento del modelo base frente al adaptador en tareas de dominio para medir la especializacion y la perdida de capacidades generales.
- Filtrado o clasificacion de texto especializado: si el ajuste se realizo sobre datos de un dominio concreto, puede emplearse para etiquetar o resumir documentos de ese dominio, siempre con validacion humana.
- Base para un segundo ajuste: usar el adaptador como punto de partida para un fine-tuning adicional con datos propios, aprovechando que el repositorio es pequeno y facil de integrar en pipelines de PEFT.
- Demostraciones y pruebas de concepto: integrar el adaptador en un notebook con transformers y PEFT para mostrar el flujo completo de carga y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en fp16 requiere aproximadamente 4-5 GB de VRAM; en cuantizacion de 4 bits (por ejemplo, GGUF Q4_K_M) baja a unos 1,5-2 GB. El adaptador anade un consumo marginal (0,2 GB en disco).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia. Cualquier GPU con al menos 6 GB puede ejecutar el modelo base en fp16.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 6 GB o mas en fp16, y en GPUs con 4 GB si se cuantiza.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertirlo a GGUF, vLLM o TGI si se fusiona previamente con `merge_and_unload()`.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion. En una RTX 4090, un modelo de 2B suele generar decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| shanto1410/fire_tariff_qwen35 | 2B (base) + LoRA | no disponible | no disponible | safetensors (PEFT) | Adaptador sin documentacion ni benchmarks |
| unsloth/Qwen3.5-2B (base) | 2B | no disponible en esta ficha | no disponible | safetensors | Modelo base sin ajuste; referencia directa |
| Qwen 2.5-1.5B Instruct | 1,5B | 32k (segun version) | Apache 2.0 (segun publicacion original) | safetensors, GGUF | Alternativa de tamano similar con licencia clara |
| Llama 3.2 1B Instruct | 1,2B | 128k | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con licencia conocida |

La comparativa es orientativa: no se dispone de datos de rendimiento del adaptador, y las caracteristicas de Qwen 3.5-2B no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no se documentan proposito, datos, licencia, idiomas ni evaluaciones.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor o al modelo base.
- Riesgo de alucinacion: el modelo base es de 2B parametros, con capacidad limitada de razonamiento y factualidad; el ajuste LoRA puede incrementar la confianza en dominios especificos sin garantizar precision.
- Posible degradacion de capacidades generales: el ajuste puede haber reducido el rendimiento en tareas fuera del dominio de entrenamiento (olvido catastrofico).
- Idiomas no declarados: no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del usado en el entrenamiento.
- Sin benchmarks ni evaluaciones: no hay evidencia publica de calidad, seguridad ni sesgos.
- Dependencia del modelo base: cualquier cambio o retirada de `unsloth/Qwen3.5-2B` rompe la reproducibilidad.
- Sin informacion sobre sesgos: no se puede evaluar el impacto etico o social del adaptador.
- El nombre del repositorio sugiere un dominio muy especifico; usarlo fuera de ese dominio no esta justificado por la documentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shanto1410/fire_tariff_qwen35
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Libreria PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- Paper de impacto ambiental citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
