# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step663

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step663 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario thkim0305-SNU. El entrenamiento aplica SFT de parametros completos sobre trayectorias destiladas del profesor Qwen/Qwen3.8-27B, con el objetivo de mejorar el comportamiento de seguridad del modelo (respuestas benignas utiles y rechazo de peticiones daninas) sin perder capacidades generales.

El checkpoint corresponde a la actualizacion 663 de 964 previstas (1,38 de 2 epocas), por lo que es una instantanea de un entrenamiento en curso y no un modelo final. Los pesos se exportan en bf16 con el formato nativo de Hugging Face `Qwen3_5ForConditionalGeneration`; la torre de vision y la cabeza MTP conservan los pesos originales del modelo base, de modo que el checkpoint se carga exactamente igual que el base.

Con 4.659.865.088 parametros y una ventana de contexto de entrenamiento de 32.768 tokens, el modelo se posiciona como una alternativa compacta para experimentacion en alineamiento de seguridad y despliegue en entornos con recursos limitados. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque su naturaleza de snapshot intermedio exige cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). El ajuste se realiza con SFT de parametros completos sobre trayectorias generadas por el profesor Qwen/Qwen3.8-27B (snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las respuestas validas. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas.

El conjunto de datos "mixture-8" contiene 61.625 trayectorias procedentes de 15.454 prompts, con fuentes como star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El entrenamiento usa Slime + Megatron-LM en bf16 con estado del optimizador en fp32, learning rate pico de 1e-5 con warmup lineal del 10% y decaimiento coseno hasta 2e-6, Adam con betas [0,9; 0,95], weight decay 0,1 y grad clip 1,0. Se ejecuto en 4x H100 80GB y las trayectorias mas largas que 32.768 tokens se excluyeron completas, nunca se truncaron. El prompt del estudiante usa la plantilla nativa Base con system "You are a helpful assistant." y thinking activado.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat nativa.
- Razonamiento con modo thinking activable mediante `enable_thinking=True`.
- Generacion de codigo, incluyendo datos de entrenamiento especificos de seguridad de codigo (codesafetybench, magicoder).
- Llamadas a herramientas (tool calling), ya que la perdida cubre las llamadas a herramientas de las trayectorias del profesor.
- Comportamiento de seguridad alineado: rechazo de peticiones daninas y respuestas utiles ante peticiones benignas, incluyendo escenarios de jailbreak benigno (wildjailbreak_benign) y consejo dificil (difficult_advice).
- Capacidades multimodales heredadas del modelo base (torre de vision intacta), aunque no fueron entrenadas en este checkpoint.
- Capacidades multilingues: no disponible (no se documentan idiomas).

## Casos de uso

- Investigacion en alineamiento de seguridad: el checkpoint permite estudiar la evolucion del comportamiento de rechazo y utilidad a lo largo de las actualizaciones (hay checkpoints en los pasos 60, 121, 181, 241, 301, 362, 422, 482, 542, 603, 663, 723, 783, 844, 904 y 964), comparando curvas de seguridad frente a capacidad.
- Filtrado y moderacion de contenido en pipelines: con 32.768 tokens de contexto puede clasificar conversaciones largas y decidir si una peticion es danina, usando el modo thinking para justificar la decision.
- Generacion de codigo seguro: los datos de codesafetybench y magicoder permiten usar el modelo para revisar o generar codigo con conciencia de practicas inseguras en entornos de CI/CD.
- Evaluacion de robustez frente a jailbreaks: su entrenamiento con wildjailbreak_benign y gapfill_harmful lo hace adecuado como sujeto de pruebas en campañas de red teaming automatizadas.
- Asistente conversacional de bajo coste: con 4,66B parametros y licencia Apache 2.0 puede desplegarse en infraestructura modesta para prototipos de atencion al cliente con contexto largo.
- Destilacion y generacion de datos sinteticos: al estar entrenado sobre trayectorias de un profesor de 27B, sirve como generador de datos de seguridad para ajustar modelos menores.
- Base para experimentos de SFT adicional: su formato de pesos estandar y su licencia permisiva facilitan continuar el ajuste con RLHF/DPO u otras tecnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB para contexto largo.
- En cuantizacion de 8 bits: alrededor de 5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: H100 80GB o A100 80GB para entrenamiento o inferencia con contexto completo; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16, y en tarjetas de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (metodo documentado por el autor), vLLM y TGI para servir en produccion; llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Hugging Face, snapshot intermedio |
| Qwen/Qwen3.5-4B-Base | aproximadamente 4B | no disponible en la informacion | Apache 2.0 | Hugging Face, modelo base oficial |
| Qwen/Qwen3.8-27B (profesor) | 27B (aproximado por nombre) | no disponible en la informacion | no disponible | Hugging Face, usado como profesor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (663 de 964 actualizaciones, 1,38 de 2 epocas): el autor indica explicitamente que el entrenamiento sigue en curso y que no es un modelo final.
- No se han publicado evaluaciones de seguridad ni de capacidad; no hay garantia de que el alineamiento de seguridad sea robusto.
- La torre de vision y la cabeza MTP no fueron entrenadas, por lo que las capacidades multimodales no estan alineadas con el ajuste de seguridad y pueden comportarse de forma inconsistente.
- Riesgo de alucinacion inherente a los modelos de 4B y agravado por el modo thinking activado por defecto en el ejemplo de uso.
- No se documentan idiomas soportados ni sesgos conocidos; se desconoce el comportamiento fuera del ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base tiene su propia licencia enlazada que conviene revisar antes de desplegar.
- El nombre del repositorio incluye parametros de ejecucion (lr, step, mixture) que no deben interpretarse como garantia de calidad; es un artefacto de investigacion.
- No se incluyen pesos cuantizados ni GGUF en el repositorio; habria que generarlos.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step663
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referenciado en la model card): https://huggingface.co/Qwen/Qwen3.8-27B
