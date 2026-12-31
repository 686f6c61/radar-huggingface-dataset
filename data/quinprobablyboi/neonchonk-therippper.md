# quinprobablyboi/NeonChonk-TheRippper

## Resumen

NeonChonk v1 es un adaptador de investigación de 48,4 MiB publicado por el usuario quinprobablyboi que adapta el modelo base NemoChonk Nano 95B-A7B (en su versión cuantizada FITQ 2.0 a 1,9 bpw y con el adaptador BreadChonk v4) para completar cuerpos de función del lenguaje Blood a partir de una especificación y una firma. No es un generador de texto autónomo, ni un LoRA PEFT, ni un GGUF: requiere un motor personalizado que exponga el router, la salida del experto compartido y el estado oculto final.

El adaptador está entrenado con presupuesto cero de cómputo en nube: una NVIDIA Tesla K80 de doble die ejecutó el backbone congelado y una Intel Arc A580 entrenó la cabeza posterior al backbone. Se trata de un ajuste parcial muy acotado (cabeza, sesgos de router y vectores de direccionamiento), no de un fine-tune completo del modelo. Su relevancia es metodológica: demuestra cómo adaptar un MoE cuantizado a un lenguaje de dominio específico con hardware de consumo y sin infraestructura de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE sobre backbone transformer (NemoChonk Nano 95B-A7B) con cabeza LexMoE adicional y adaptador Blood |
| Parámetros totales | 95B en el modelo base (no disponible para el adaptador) |
| Parámetros activos | 7B en el modelo base (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Backbone FITQ 2.0 a 1,9 bpw; adaptador en FP32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Binario propio con cabecera mágica, JSON y valores FP32 little-endian; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un backbone MoE cuantizado a 1,9 bpw (FITQ 2.0) cuya selección de expertos usa diez expertos con puntuaciones sigmoideas más sesgo, ponderadas con las puntuaciones sin sesgo. El adaptador añade tres componentes: deltas de sesgo de router para diez capas MoE (`router_bias.bin`), vectores de direccionamiento para cuatro capas (`steer_vec.bin`) y una cabeza `lex_moe.bmoe` con un tronco residual de dos pasos y 1.024 de ancho, seguido de dos de ocho expertos de 128 de ancho seleccionados a partir del estado oculto y los últimos cuatro identificadores de token. La cabeza devuelve un vector de 3.072 elementos antes de la rotación de entrada del LM head.

El entrenamiento mantuvo congelados tanto el backbone como los pesos de BreadChonk v4 (rsLoRA de rango 48, aplicado con escala 96 / sqrt(48) sobre 88 pares de proyección). Solo se estimaron la cabeza posterior y dos controles pequeños a partir de activaciones emparejadas de Blood y Rust. El currículo de datos incluyó ejercicios generados, ejemplos de proyectos locales y públicos, retroalimentación de compilador, código general y prosa técnica, con una pasada final de 80 tareas adicionales; parte de las ideas de tarea provienen de OpenFrontier-10K y BigCodeBench. No se distribuyen ejemplos de entrenamiento, prompts de evaluación, logs ni pesos upstream.

## Capacidades

- Completar cuerpos de función en el lenguaje Blood a partir de una especificación y una firma.
- Integración con un motor personalizado que exponga router, salida del experto compartido y estado oculto final.
- Verificación en CPU de la integridad de los pesos y comparación de una entrada sintética contra la referencia en C++ de la cabeza.
- No es un generador de texto general: no produce código de forma autónoma sin el backbone, el adaptador BreadChonk v4 y el motor de inferencia.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Completado de funciones Blood en un IDE o pipeline de desarrollo: el adaptador recibe la firma y la especificación y propone el cuerpo de la función, que después se compila y se somete a pruebas en aislamiento.
- Reparación de código Blood existente: el entrenamiento previo de la cabeza incluyó tareas de reparación con retroalimentación de compilador, por lo que puede usarse para proponer correcciones sobre funciones que no compilan.
- Investigación sobre adaptación de MoE cuantizados: sirve como referencia reproducible de cómo añadir una cabeza y controles de router a un backbone congelado de 1,9 bpw sin reentrenar el modelo completo.
- Evaluación de técnicas de direccionamiento de activaciones: los vectores de direccionamiento en cuatro capas permiten estudiar el efecto de intervenir la salida del experto compartido antes de combinar con los expertos enrutados.
- Docencia y experimentación con hardware de consumo: el flujo completo se entrenó con una Tesla K80 y una Intel Arc A580, lo que lo hace replicable en laboratorios con presupuesto reducido.
- Generación de borradores con guardas de decodificación: en las pruebas archivadas se usó junto a un primer de sintaxis Blood de 276 tokens y una guarda de decodificación de 23 reglas (fuerza 12), temperatura 0,7, top-p 0,95 y límite de 256 tokens.
- Validación de infraestructura de inferencia: el script `neonchonk.py` permite comprobar en CPU que los tres ficheros de pesos son íntegros y que la cabeza coincide con la referencia C++, útil en pipelines de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El autor solo reporta observaciones de desarrollo en cuatro tareas reutilizadas, con cuatro muestras cada una:

| Métrica | Resultado |
|---|---|
| Borradores sin corregir que compilan | 11/16 |
| Borradores que pasan las pruebas ordinarias | 6/16 |
| Tareas donde el primer borrador que compila pasa | 2/4 |
| Tareas donde al menos un borrador pasa | 3/4 |
| Otra ejecución con un primer de 270 tokens | 1/16 borradores aprobados |

El autor advierte explícitamente de que estas cifras miden el conjunto completo (primer de sintaxis, guarda de decodificación y parámetros de muestreo), no el adaptador por sí solo, y que no constituyen un benchmark held-out ni evidencia de mejora sobre el modelo base. La recomprobación con Blood 0.0.28 dio los mismos recuentos, no una segunda muestra independiente.

## Requisitos de hardware

- El adaptador ocupa 48,4 MiB y se ejecuta en FP32; el requisito real de VRAM lo determina el backbone NemoChonk Nano 95B-A7B cuantizado a 1,9 bpw, que debe cargarse por separado.
- No se dispone de cifras de VRAM para el backbone en la información proporcionada; con 95B de parámetros a 1,9 bpw el orden de magnitud sería de decenas de GB, pero no está confirmado.
- No cabe en GPU de consumo como unidad autónoma; el adaptador sí, pero el backbone no.
- Entrenamiento realizado con una NVIDIA Tesla K80 y una Intel Arc A580.
- Despliegue: requiere un motor personalizado. No funciona con vLLM, llama.cpp, Ollama ni TGI de serie, ni con `AutoModel.from_pretrained` sobre este repositorio, ni con APIs que solo devuelvan logits.
- Dependencias obligatorias: backbone FITQ 2.0 en la revisión `c5c571402b36b00e03869c1131228c2e68eea5f8` y BreadChonk v4 rsLoRA en la revisión `367f93f67e5867a9b823060dccb628ce88302d72` (no `main`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeonChonk v1 (adaptador) | 48,4 MiB (sobre base 95B-A7B) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| NemoChonk Nano 95B-A7B Preview (Mistral) | 95B totales, 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw (abliter8-ai) | 95B totales, 7B activos (cuantizado 1,9 bpw) | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| BreadChonk v4 rsLoRA (chleba) | rango 48 sobre 88 pares de proyección | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

La comparación directa de rendimiento no está disponible: no hay benchmarks publicados para ninguno de estos artefactos en la información proporcionada. NeonChonk se diferencia de los demás por ser un adaptador de dominio específico (lenguaje Blood) y no un modelo o LoRA de propósito general.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el backbone FITQ y BreadChonk v4 en las revisiones exactas indicadas, no puede ejecutarse.
- No es compatible con `AutoModel.from_pretrained` ni con APIs que solo expongan logits; requiere acceso al router, al experto compartido y al estado oculto final.
- Las cifras de rendimiento son observaciones de desarrollo sobre cuatro tareas reutilizadas, no un benchmark held-out ni una medida aislada del adaptador.
- El autor recomienda compilar y probar el código generado en aislamiento; no hay garantía de corrección.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones comerciales para negocios de Model as a Service y para empresas con ingresos agregados superiores a 1.000 millones de dólares en cualquier período consecutivo de doce meses.
- Los datasets de referencia (OpenFrontier-10K, BigCodeBench) no deben tratarse como benchmarks no expuestos.
- Idiomas soportados y longitud de contexto: no disponibles.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un adaptador de dominio muy estrecho, la generación fuera de Blood no está caracterizada.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creación registrada es 2026-12-31; se trata de un artefacto de investigación sin validación comunitaria.

## Enlaces

- Repositorio del modelo: https://huggingface.co/quinprobablyboi/NeonChonk-TheRippper
- Backbone FITQ 2.0: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw/tree/c5c571402b36b00e03869c1131228c2e68eea5f8
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- BreadChonk v4 rsLoRA: https://huggingface.co/chleba/breadchonk-nano-95b-lora/tree/367f93f67e5867a9b823060dccb628ce88302d72
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K/tree/a130bc6298412a468154910823a5adf918837b6a
- Dataset BigCodeBench: https://huggingface.co/datasets/bigcode/bigcodebench
