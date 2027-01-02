# Waheed786dar/adaption_openfrontier_gpu_kernel_opt

## Resumen

`adaption_openfrontier_gpu_kernel_opt` es un adaptador LoRA publicado por el usuario Waheed786dar sobre el modelo base `openai/gpt-oss-120b` de OpenAI. El adaptador se ha entrenado con ajuste fino supervisado (SFT) mediante la plataforma Adaption AutoScientist de Adaption Labs, a partir de un conjunto de datos interno denominado `openfrontier_gpu_kernel_opt`, orientado al ambito de optimizacion de kernels GPU y tecnologia en general. El adaptador se distribuye como artefacto PEFT (`peft`, `safetensors`) de bajo rango (r=8) sobre las proyecciones de atencion del modelo base, con 0 descargas y 0 likes en el momento de la consulta.

Se trata de un artefacto muy pequeño (en torno a 0,1 GB de repositorio), por lo que para utilizarlo es imprescindible cargar el modelo base de 120.000 millones de parametros (`openai/gpt-oss-120b`) y aplicar despues el adaptador. Dado que el gpt-oss-120b es un modelo MoE con parametros activos reducidos y ventana larga, el adaptador hereda todas esas capacidades de razonamiento y generacion; la especializacion se limita al ajuste de comportamiento logrado con 1.900 filas de datos de entrenamiento.

Su relevancia practica es limitada: el informe del propio autor indica una tasa de victoria frente al modelo base del 45% en la evaluacion general, es decir, no se observa mejora respecto al modelo base en el test fuera de distribucion. Puede resultar interesante como referencia reproducible de un flujo de adaptacion LoRA en dominios tecnicos con AutoScientist, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `openai/gpt-oss-120b` (transformer MoE segun el modelo base) |
| Parametros totales | No disponible para el adaptador; 120B en el modelo base |
| Parametros activos | No disponible para el adaptador; MoE en el modelo base (valor exacto no disponible) |
| Longitud de contexto | No disponible en la informacion facilitada (heredada del modelo base) |
| Tipos de cuantizacion | No se aplica cuantizacion al adaptador; pesos entrenados en BF16 con maestros FP32 y guardados en FP32. El modelo base puede cuantizarse por separado (tipos concretos no disponibles) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (no se especifica detalle adicional en la model card) |
| Formato de pesos | `safetensors`, libreria PEFT (LoRA) |
| Configuracion LoRA | r=8, alpha=8, dropout=0.1, modulos `k_proj, o_proj, q_proj, v_proj` |
| Metodo de entrenamiento | SFT (supervised fine-tuning), 1 epoca, batch maximo, LR 4e-6, cosine, warmup 0.2 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo (rank 8, alpha 8, dropout 0.1) aplicado unicamente a las proyecciones de consulta, clave, valor y salida de la atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del modelo `openai/gpt-oss-120b`. El proceso de entrenamiento se ha gestionado con AutoScientist de Adaption Labs y consta de una epoca de SFT con formato `chat`, entrenando solo los tokens de salida (`train_on_inputs: "false"`), con tasa de aprendizaje 4e-6, programador coseno con 0,5 ciclos, ratio de warmup 0,2, weight decay 0,01, max_grad_norm 1 y batch size maximo.

Los pesos entrenables se han mantenido como maestros FP32 durante un entrenamiento en BF16 con precision mixta y se ha exportado el adaptador directamente en FP32 sin cuantizacion. El conjunto de datos consta de 1.900 filas etiquetadas con la siguiente distribucion: tecnologia 43%, codigo 17%, gobernanza 17%, ciencia 8%, ambito academico-educativo 6%, matematicas 3%, corporativo-negocios 3% y escritura-edicion-comunicacion 3%. No se han reportado tecnicas como RLHF, DPO, decodificacion especulativa ni innovaciones adicionales sobre la arquitectura de atencion por encima de las del modelo base.

## Capacidades

- Generacion de texto en ingles con las capacidades heredadas de `openai/gpt-oss-120b`.
- Razonamiento y generacion de codigo (el dataset de entrenamiento tiene un 17% de contenido de codigo y un 43% de tecnologia).
- Asistencia en contenido tecnico y de gobierno de modelos (gobernanza representa un 17% del dataset).
- Soporte de tool calling/function calling y de razonamiento multi-paso: heredados del modelo base, no verificados de forma especifica en el adaptador.
- Capacidades multilingues limitadas al ingles (segun la tarjeta: `language: en`).
- No se documentan capacidades especiales adicionales (vision, audio, modo de razonamiento explicito) en la model card del adaptador.

## Casos de uso

- Evaluacion comparativa de tecnicas LoRA: sirve como ejemplo reproducible de un flujo de SFT con AutoScientist sobre un modelo MoE de 120B para comparar el comportamiento del adaptador frente al base.
- Prototipado de asistentes tecnicos en ingles orientados a tecnologia: con 43% de datos de tecnologia en el dataset, el adaptador incorpora vocabulario y plantillas tipicas de ese dominio, utiles para experimentos con soporte tecnico en un entorno interno.
- Asistencia a tareas de revision y edicion de texto tecnico: el 3% de los datos corresponde a escritura y edicion y otro 3% a comunicacion corporativa, suficiente para probar ajustes estilisticos en pruebas pequenas.
- Ajuste de comportamiento en tareas de governance de modelos: el 17% de los datos cubre gobernanza, por lo que podria usarse como base para prototipos de revision de politicas o cumplimiento interno en pruebas.
- Generacion de codigo asistida en un pipeline de desarrollo: el 17% de contenido de codigo permite probar mejoras acotadas frente al modelo base en tareas de programacion dentro de entornos de pruebas.
- Investigacion academica sobre SFT de bajo rango en modelos de razonamiento: permite estudiar efectos de un adaptador pequeno (r=8) sobre el comportamiento del modelo base con una unica epoca de entrenamiento y un dataset pequeno.
- Benchmark interno de adaptadores PEFT en produccion: se puede integrar en un pipeline de evaluacion automatizada con `transformers` + `peft` y fusionar los pesos del adaptador para medir latencia y calidad frente al base.

## Benchmarks y rendimiento

La model card unicamente reporta la tasa de victoria frente al modelo base en el test fuera de distribucion:

| Dominio | Tasa de victoria vs. modelo base |
|---|---|
| General | 45% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Con un 45% de tasa de victoria en general, el adaptador no muestra una mejora estadisticamente relevante sobre el modelo base en esa evaluacion.

## Requisitos de hardware

- VRAM: el adaptador en si ocupa muy pocos parametros (en torno a 0,1 GB de repositorio), pero para inferencia es imprescindible cargar `openai/gpt-oss-120b` en memoria. La huella de VRAM del modelo base no esta especificada en la informacion disponible.
- GPUs recomendadas: no disponibles para el adaptador; dependen del modelo base (una arquitectura MoE de 120B, que tipicamente exige multiples GPUs de centro de datos como A100 o H100 en configuraciones multi-GPU).
- Consumer GPU: el adaptador por si solo no cabe de forma util en GPU de consumo porque requiere el modelo base de 120B en memoria; en GPU de consumo solo seria viable con despliegues cuantizados del modelo base, cuyos detalles no se documentan aqui.
- Despliegue: la model card proporciona un ejemplo con `transformers` + `peft`, fusionando los pesos del adaptador con `merge_and_unload()` para inferencia acelerada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `adaption_openfrontier_gpu_kernel_opt` (adaptador) | LoRA r=8 sobre base 120B | No disponible | 45% win rate vs base en dominio general | `other` | Hugging Face, 0 descargas |
| `openai/gpt-oss-120b` (modelo base) | 120B | No disponible en esta ficha | Referencia base | No disponible en esta ficha | Hugging Face |
| Otros adaptadores PEFT sobre gpt-oss-120b | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente en la busqueda para comparar con modelos de la misma categoria de forma cuantitativa.

## Limitaciones y advertencias

- El adaptador solo funciona cargando el modelo base `openai/gpt-oss-120b` de 120B; no es un modelo autonomo.
- La tasa de victoria frente al modelo base es del 45% en evaluacion general, por lo que no hay evidencia de mejora sobre el modelo base.
- Entrenado exclusivamente en ingles; no hay garantia de comportamiento adecuado en otros idiomas.
- El dataset de entrenamiento es pequeno (1.900 filas) y con distribucion muy sesgada hacia tecnologia (43%): puede haber sobreajuste a ese dominio.
- No se documentan sesgos especificos, pero el modelo hereda los sesgos del modelo base de OpenAI y del dataset de adaptacion.
- Riesgo de alucinacion: heredado del modelo base; no se han reportado mitigaciones especificas en la model card.
- Licencia `other` sin texto explicito en la model card: verificar las condiciones antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2027-01-02: no existe validacion por parte de la comunidad ni evidencia de uso en produccion.
- Al guardarse los pesos en FP32 sin cuantizacion, el adaptador es mas pesado que si se guardara en BF16, lo que conviene tener en cuenta al fusionarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Waheed786dar/adaption_openfrontier_gpu_kernel_opt
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Adaption Labs: https://adaptionlabs.ai
