# Xylolabs/Llama-3.1-8B-GGUF

## Resumen
Xylolabs/Llama-3.1-8B-GGUF es una cuantización en formato GGUF Q4_K_M de 4,92 GB del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs para su uso con llama.cpp. El modelo conserva los 8.030.261.312 parámetros del original y la arquitectura transformer decoder-only de Llama 3.1, con una ventana de contexto de 128K tokens en el modelo original; la model card indica que con Q4_K_M cabe en una GPU de 12 GB con contexto de 32K y en GPUs de 12 GB o superiores con 64K.

El interés práctico de esta publicación es la cuantización: Xylolabs reporta que su fichero Q4_K_M coincide con el modelo BF16 en el siguiente token el 92,2 % de las veces en WikiText-2 (divergencia KL de 0,0298), y el 91,7 % en texto reservado (KL de 0,0269), lo que permite desplegar un modelo de 8B en hardware de consumo con una pérdida de fidelidad medible y pequeña.

El modelo se distribuye con la Licencia Comunitaria de Llama 3.1 y está etiquetado para inglés y coreano, aunque el modelo base soporta oficialmente ocho idiomas. Es relevante para desarrolladores que necesitan inferencia local de un 8B con llama.cpp sin descargar los pesos completos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, con GQA) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 128K tokens en el modelo base; la model card indica uso práctico de 32K en 12 GB y 64K en 12 GB+ |
| Tipos de cuantizacion | Q4_K_M (4,92 GB) publicado; el repositorio ocupa 4,9 GB |
| Idiomas soportados | en, ko (según metadatos); el modelo base cubre en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo es una cuantización GGUF del checkpoint base meta-llama/Llama-3.1-8B. La arquitectura subyacente es un transformer decoder-only denso de 8.030.261.312 parámetros con atención agrupada por consultas (GQA), RoPE y ventana de contexto de hasta 128K tokens en el modelo original; se trata de un modelo base, sin ajuste por instrucciones ni por preferencias (sin RLHF/DPO propio de este checkpoint), por lo que no está optimizado para seguir instrucciones conversacionales.

La aportación de Xylolabs es el proceso de conversión a GGUF y cuantización Q4_K_M, con una validación cuantitativa frente al GGUF en BF16: KL media de 0,0298 y acuerdo Top-1 del 92,2 % en WikiText-2, y KL de 0,0269 y Top-1 del 91,7 % en texto reservado. La model card remite a su fichero BENCHMARKS.md para la comparación con ficheros de otros publicadores y detalla el método.

## Capacidades
- Generación de texto autoregresiva en modo completado (el ejemplo de la model card usa `llama-completion` con `-no-cnv`, es decir, sin modo conversacional).
- Modelo base: no incorpora plantilla de chat ni ajuste de instrucciones; puede usarse como punto de partida para fine-tuning o para completado de texto.
- Capacidad multilingüe limitada por la cuantización y las etiquetas del repositorio (inglés y coreano); el modelo base declara ocho idiomas.
- Ejecución local con llama.cpp (se recomienda la versión cd959ba o posterior).
- Compatible con endpoints (etiqueta endpoints_compatible en el Hub).
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso
- Completado de texto local en portátiles con GPU de 12 GB: el fichero Q4_K_M de 4,92 GB entra en una GPU de 12 GB con 32K de contexto, lo que permite ejecutar un 8B sin depender de la nube.
- Fine-tuning o adaptación de dominio previa: al ser un modelo base, es adecuado como punto de partida para ajuste supervisado sobre corpus propios antes de cuantizar o re-cuantizar.
- Prototipado de pipelines de generación con llama.cpp: el tamaño reducido y el formato GGUF simplifican la integración en scripts de línea de comandos (`llama-completion -hf ... -no-cnv`) y en servicios embebidos.
- Evaluación comparativa de cuantizaciones: los datos de KL y acuerdo Top-1 publicados permiten usar este fichero como referencia al medir el impacto de otras cuantizaciones Q4/Q5/Q8 sobre el mismo modelo.
- Inferencia en Apple Silicon: la model card indica que con contexto de 64K cabe en GPUs de 12 GB o superiores y en Macs con Apple Silicon.
- Generación de texto en inglés y coreano en entornos con restricciones de memoria: útil para tareas de completado o clasificación ligera en esos idiomas.
- Servicio de texto con endpoints compatibles: la etiqueta endpoints_compatible permite desplegarlo en infraestructura que acepte ese formato.

## Benchmarks y rendimiento

| Metrica | Xylolabs Q4_K_M (4,92 GB) |
|---|---:|
| WikiText-2 KL | 0,0298 |
| WikiText-2 Top-1 | 92,2 % |
| Held-out KL | 0,0269 |
| Held-out Top-1 | 91,7 % |

Las métricas miden la divergencia frente al GGUF en BF16 del mismo modelo base (menor KL y mayor Top-1 indican mayor fidelidad). La model card indica que la comparación con ficheros de otros publicadores está en BENCHMARKS.md. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 4,92 GB de pesos en Q4_K_M; la model card indica que cabe en una GPU de 12 GB con contexto de 32K y en GPUs de 12 GB o superiores con contexto de 64K.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el requisito declarado es de 12 GB o más de VRAM.
- GPU de consumo: sí cabe en tarjetas de 12 GB o más (por ejemplo, gamas con 12 GB o 16 GB de VRAM); no se confirma compatibilidad con GPUs de 8 GB.
- Apple Silicon: la model card indica que cabe en Macs con Apple Silicon a 64K de contexto.
- Opciones de despliegue: llama.cpp (versión cd959ba o posterior), mediante `llama-completion`; el formato GGUF también es compatible con otros runners de llama.cpp, aunque no se detallan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-GGUF (Q4_K_M) | 8,03B | 128K en base; 32K en 12 GB | GGUF 4,92 GB | llama3.1 | KL 0,0298 / Top-1 92,2 % en WikiText-2 frente a BF16 |
| meta-llama/Llama-3.1-8B (original) | 8,03B | 128K | safetensors BF16 | llama3.1 | Pesos de referencia sin cuantizar; requiere más VRAM |
| Otras cuantizaciones GGUF de Llama-3.1-8B de terceros | 8,03B | 128K en base | GGUF | llama3.1 | La model card remite a BENCHMARKS.md para la comparación, no disponible aquí |

No se dispone de datos suficientes para comparar con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias
- Es un modelo base, no ajustado por instrucciones: puede producir continuaciones incoherentes si se usa como asistente conversacional sin plantilla de chat adecuada.
- Riesgo de alucinación inherente a un modelo base de 8B; no se han publicado evaluaciones de factualidad en la información disponible.
- La cuantización introduce pérdida: el 7,8 % de los tokens siguientes no coinciden con el BF16 en WikiText-2.
- Idiomas etiquetados limitados a inglés y coreano en este repositorio, aunque el modelo base declare ocho idiomas.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: hay restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); conviene revisar los términos antes de desplegar en producción.
- La longitud de contexto práctica queda limitada por la VRAM: la model card solo garantiza 32K en 12 GB y 64K en 12 GB o más, por debajo de los 128K del modelo base.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- Requiere llama.cpp en la versión cd959ba o posterior para el flujo de ejecución indicado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-gguf/
- llama.cpp (versión recomendada cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq/main
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF/blob/main/USE_POLICY.md
