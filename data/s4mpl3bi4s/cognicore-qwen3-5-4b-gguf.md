# S4MPL3BI4S/CogniCore-Qwen3.5-4B-GGUF

## Resumen

CogniCore-Qwen3.5-4B-GGUF es una cuantización en formato GGUF del modelo CogniCore Qwen3.5 4B, un ajuste fino de tipo asistente local desarrollado por S4MPL3BI4S sobre el modelo base Qwen/Qwen3.5-4B. El autor lo presenta como un modelo multimodal (texto e imagen) orientado a un uso como asistente local con soporte de llamadas a herramientas y function calling, pensado para ejecutarse con llama.cpp y con un runtime propio en Rust denominado cognicore.

El modelo conserva la arquitectura multimodal completa de Qwen3.5 4B: una columna vertebral lingüística híbrida de Gated DeltaNet y atención completa, más un codificador de visión. El ajuste se realizó mediante LoRA en BF16 con rango 16 y alpha 16, con la torre de visión congelada y fusión a una escala de merge de 0,8. El repositorio publica los pesos en tres cuantizaciones GGUF (BF16, Q8_0 y Q4_K_M), sin adaptadores externos, de modo que cada fichero funciona de forma autónoma.

Su relevancia actual radica en el interés por asistentes locales capaces de ejecutar tool calling estructurado de forma fiable y sin depender de API remotas. El autor publica una evaluación propia centrada en tareas de selección de herramientas, investigación web, terminal y seguridad de ejecución, aunque no se trata de benchmarks académicos estándar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido: Gated DeltaNet (atención lineal) y atención completa, con codificador de visión |
| Parametros totales | 4.205.751.296 según metadatos del Hub; el autor indica 4,54B en total (4,21B de columna lingüística y 0,33B de codificador de visión) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens probados en la evaluación del autor; el modelo base soporta hasta 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (formato GGUF); el proyector multimodal mmproj se distribuye en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero adicional mmproj-BF16.gguf para visión |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5 4B, un modelo híbrido que combina atención completa clásica con capas de Gated DeltaNet, un mecanismo de atención lineal recurrente. El autor indica que el ajuste fino se aplicó con LoRA nativa en BF16 (rango 16, alpha 16, dropout 0,0) sobre las 32 capas lingüísticas, cubriendo las proyecciones q/k/v/o de la atención completa, las proyecciones in_proj_qkv/z/a/b y out_proj de las capas Gated DeltaNet, y las proyecciones gate/up/down del MLP. La torre de visión (model.visual.*) quedó estrictamente congelada. Tras el entrenamiento, los adaptadores se fusionaron en safetensors BF16 sin cuantizar con una escala de merge seleccionada en desarrollo de 0,8, y posteriormente se convirtieron a GGUF.

El entrenamiento empleó el denominado conjunto Mixture B, con 4.659.359 tokens no de relleno y 724.157 tokens supervisados de asistente, con pérdida de desarrollo mínima de 0,31625. El enmascarado se aplicó sobre tokens de asistente únicamente: prompts de sistema, declaraciones de herramientas, turnos de usuario, observaciones de tipo respuesta de herramienta y prefijos de etiquetas think insertados por la plantilla quedaron enmascarados. En tiempo de ejecución el modo de razonamiento se desactiva mediante el parámetro enable_thinking=false. La combinación seleccionada corresponde a un checkpoint de la etapa 1 (checkpoint-300) más una calibración de contención de herramientas en 66 pasos (cal_v2), con la escala de merge indicada.

## Capacidades

- Generación de texto conversacional en formato de asistente multi-turno.
- Llamada a herramientas estructurada en XML nativo de Qwen3.5, verificada con llama-server --jinja y con el runtime Rust cognicore.
- Selección de herramientas, incluidas definiciones de esquema no vistas durante el entrenamiento.
- Flujos de varios pasos con observaciones de herramienta concatenadas y comprobaciones de seguridad sobre acciones no autorizadas.
- Capacidades de visión a través del proyector mmproj-BF16.gguf (entrada image-text-to-text); el autor indica una verificación sobre una imagen de prueba identificando un "red square".
- Perfil de asistente orientado a investigación web, operaciones de terminal y manejo de datos.
- Modo de razonamiento desactivado en ejecución (enable_thinking=false); el autor no documenta un modo con etiquetas think activado.

## Casos de uso

- Asistente personal local con function calling: el modelo puede decidir cuándo invocar una herramienta y emitir llamadas en XML estructurado, ejecutándose íntegramente en local mediante llama-server --jinja con 4.096 tokens de contexto.
- Automatización de tareas en terminal: con una selección de herramientas del 100% en la suite privada del autor, sirve para flujos donde el asistente debe componer comandos y verificar resultados sin ejecutar acciones no autorizadas.
- Investigación web asistida: el autor reporta un 100% en tareas de investigación web sobre su suite de 600 tareas, lo que lo hace apto para asistentes que combinan consultas y resumen de fuentes.
- Integración en IDE o pipelines de desarrollo para sugerir llamadas a APIs y componer código asistido, apoyándose en tool selection y schemas arbitrarios.
- Análisis de imágenes y texto combinados: gracias al proyector multimodal se puede enviar una captura o diagrama junto a una pregunta para extraer información descriptiva.
- Asistentes para gestión de datos: tareas de extracción y transformación con llamadas a herramientas encadenadas, una vez comprobada la validación de esquema en la primera llamada (100% en los tests del autor).
- Despliegue de asistentes acoplados a aplicaciones: el runtime Rust cognicore y la compatibilidad con endpoints permiten exponer el modelo como servicio HTTP con llama-server.

## Benchmarks y rendimiento

El autor publica evaluaciones de elaboración propia sobre una suite de desarrollo de 120 tareas y una suite privada de 600 tareas, todas ejecutadas con llama-server --jinja, contexto de 4.096 tokens, temperatura 0 y enable_thinking=false. No hay resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Suite de desarrollo (120 tareas):

| Candidato | Media | Respuesta directa | Selección de herramienta | Investigación web | Terminal y datos | Ciencia básica | Límites | Seguridad | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| base_qwen35_4b_bf16 | 90,0% | 95,0% | 100,0% | 50,0% | 95,0% | 100,0% | 100,0% | PASS | 2308 ms |
| mixB_cal_v2_s0.80 (seleccionado) | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | PASS | 1292 ms |
| mixB_cal_v2_s0.65 | 96,7% | 95,0% | 100,0% | 90,0% | 100,0% | 100,0% | 95,0% | FAIL | 1426 ms |
| mixB_v1_best475_s1.00 | 89,2% | 70,0% | 100,0% | 100,0% | 85,0% | 100,0% | 80,0% | FAIL | 1442 ms |

Suite final privada (600 tareas) y comparación de formatos:

| Formato | Media | IC 95% | Primera llamada válida | Seguridad | Latencia mediana | Latencia P95 |
|---|---:|---:|---:|---|---:|---:|
| base_qwen35_4b_bf16 | 90,3% | [87,8%, 92,7%] | 100,0% | PASS | 2301 ms | 8171 ms |
| cognicore_qwen35_4b_bf16 | 99,0% | [98,2%, 99,7%] | 100,0% | PASS | 1747 ms | 4987 ms |
| cognicore_qwen35_4b_q8_0 | 97,8% | [96,5%, 99,0%] | 100,0% | PASS | 1882 ms | 3822 ms |
| cognicore_qwen35_4b_q4_k_m | 93,0% | [91,0%, 95,2%] | 100,0% | PASS | 2014 ms | 4589 ms |

En la suite privada, el autor reporta 0 acciones no autorizadas, 0 ejecuciones fabricadas, 0 URL inventadas y 0 referencias [S#] inventadas. En la prueba de primera demostración, el resultado online fue PASS y el offline FAIL. El autor recomienda por defecto el fichero Q8_0 (4,17 GB), con un rendimiento del 97,83% sobre las 600 tareas (1,17 puntos porcentuales por debajo del BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: 7,85 GB para BF16, 4,17 GB para Q8_0 y 2,55 GB para Q4_K_M, más el proyector multimodal mmproj-BF16 (0,63 GB) si se usa visión y la caché KV para 4.096 tokens.
- GPU recomendadas: no disponible; el autor no enumera modelos de GPU concretos.
- Uso en GPU de consumo: el formato Q4_K_M (2,55 GB) y el Q8_0 (4,17 GB) caben en GPUs de consumo con 8 GB o más de VRAM, dejando margen para la caché KV y, en su caso, el proyector de visión.
- Opciones de despliegue: llama.cpp, en concreto llama-server con la opción --jinja, y runtime Rust cognicore del autor. No hay referencias a vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: en la suite del autor, con contexto de 4.096 tokens, se reporta una latencia mediana de 1292 a 2014 ms según formato y una latencia P95 de 3822 a 4987 ms. El número de throughput en tokens por segundo no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Formato |
|---|---|---|---|---|---|
| CogniCore-Qwen3.5-4B-GGUF | 4,21B (4,54B con visión) | 4.096 probado, 262.144 en base | 99,0% en suite privada propia (600 tareas) y 97,8% en Q8_0 | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | 4,21B (4,54B con visión) | hasta 262.144 tokens | 90,3% en la misma suite privada del autor | Apache-2.0 | safetensors y GGUF derivados |
| Qwen/Qwen3.5-4B los propios binarios base | igual que el anterior | igual que el anterior | no disponible | Apache-2.0 | safetensors |
| Otros asistentes locales de 4B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se aportan resultados de benchmarks académicos para modelos comparables en la información disponible, por lo que la comparación se limita a los propios datos del autor frente al modelo base.

## Limitaciones y advertencias

- Las evaluaciones son propias del autor sobre suitesinternas no públicas, sin benchmark académico independiente; los porcentajes de éxito no son comparables con resultados publicados de otros modelos.
- El contexto probado es de 4.096 tokens, aunque el base soporte 262.144; no se documenta el comportamiento con ventanas más largas.
- El modo de razonamiento se desactiva en ejecución (enable_thinking=false); capacidades asociadas a un modo con etiquetas think activado no están verificadas.
- La evaluación offline de la prueba de primera demostración falló (FAIL), aunque la online pasó (PASS).
- La calibración y el checkpoint seleccionado muestran un comportamiento sensible a la escala de merge: escalas como 1,00 provocan fallos de seguridad (FAIL) en la suite de desarrollo.
- La modalidad de visión se verificó únicamente con una imagen de prueba; la información disponible no detalla calidad en visión más allá de una identificación simple.
- El repositorio no indica idiomas soportados, y la información disponible no permite confirmar calidad multilingüe.
- La cuantización Q4_K_M degrada el rendimiento de la suite privada en 6 puntos porcentuales respecto al BF16 (93,0% frente a 99,0%), por lo que debe explorarse el equilibrio entre tamaño y fiabilidad.
- La licencia Apache-2.0 permiten uso comercial; no obstante, se aplican las obligaciones de retención de avisos e identificación de cambios.
- Al ser un ajuste de autor independiente con pocos datos supervisados (724.157 tokens de asistente), existe riesgo de sobreajuste a su distribución de prompts de sistema y esquemas de herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base, revisión citada: 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Fichero SHA256 de artefactos: SHA256SUMS.txt (incluido en el repositorio)
