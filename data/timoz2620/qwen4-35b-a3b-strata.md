# Timoz2620/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una distribución cuantizada del modelo Qwen4-35B-A3B (Qwen team, Alibaba), publicada por el usuario Timoz2620 en formato propietario Strata. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que permite ejecutarlo en hardware de consumo. Strata implementa una estrategia de descarga por capas: mantiene las partes activas en la GPU y el resto en RAM o disco, de modo que el modelo arranca en tarjetas gráficas con 6 GB de VRAM o en Mac con 16 GB de memoria unificada.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo que, según su model card, es capaz de correr en un PC gaming ordinario pese a sus 35B de parámetros. Por otro, advierte de que se trata de un formato cerrado y de un ecosistema joven (Strata 0.2.26 o superior), con tres packs de calidad diferenciada (Compact, Balanced, Ultra) y métricas de fidelidad respecto al original medidas sobre solo 36 prompts.

El repositorio ocupa 96,9 GB e incluye los tres packs, dos versiones de la tabla de búsqueda (PLE, en Q4 y Q8_0) y un archivo borrador opcional para decodificación especulativa (MTP). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 20.480.395.008 (dato de safetensors); el autor declara 35B en la model card |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Packs Strata Compact (11,49 GB), Balanced (22,64 GB), Ultra (28,08 GB); tabla PLE en Q4 y Q8_0; archivo MTP opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (formato propietario de Strata), GGUF para la tabla PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: de los 35B de parámetros totales, solo unos 3B se activan por token, lo que reduce el coste computacional por paso de decodificación. La model card menciona además un componente MTP (multi-token prediction) que se distribuye como archivo borrador opcional y que sirve para decodificación especulativa, acelerando la generación al proponer varios tokens candidatos que luego se validan.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible: no se especifican número de tokens, composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí documenta el autor es el proceso de cuantización: cada pack es una copia reducida del original en BF16, y la tabla PLE (probablemente una tabla de embeddings o de búsqueda léxica) se ofrece en dos precisiones (Q4 y Q8_0) y es obligatoria para todos los packs. La innovación técnica destacable es el esquema de offloading de Strata, que mantiene en VRAM solo las partes activas y lee el resto desde RAM o disco.

## Capacidades

- Generación de texto en modo conversacional, con modo "thinking" activado por defecto y recomendaciones de sampling distintas según se use o no.
- Razonamiento multi-paso gracias al modo thinking (etiquetas think gestionadas por el runtime).
- Decodificación especulativa mediante el archivo MTP opcional, que acelera la generación.
- Ejecución en hardware de consumo: arranca en GPU de 6 GB o Mac de 16 GB, con degradación de velocidad si falta memoria.
- Tres niveles de calidad/fidelidad seleccionables (Compact, Balanced, Ultra) para ajustar al hardware disponible.
- Soporte de tool calling, function calling y uso como agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodalidad: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en PC gaming: con una GPU de 12 GB y el pack Compact (11,49 GB) más la tabla PLE, el modelo corre íntegramente en local sin cuenta ni conexión, adecuado para usuarios que priorizan privacidad sobre calidad máxima.
- Estación de trabajo con GPU de 24 GB: el pack Balanced (22,64 GB) ofrece una fidelidad del 96,8% respecto al original y permite conversaciones largas y generación de código con una calidad muy cercana al modelo completo.
- Servidores con GPU de 32 GB: el pack Ultra (28,08 GB) alcanza el 97,6% de coincidencia con el original y es la opción para producción donde la fidelidad importa y el hardware lo permite.
- Mac con memoria unificada de 16 GB o más: el offloading de Strata permite ejecutar el modelo sin GPU dedicada, útil para desarrollo y pruebas en portátiles Apple.
- Prototipado de agentes y pipelines: el archivo MTP permite decodificación especulativa y acelera la iteración en flujos de generación larga, aunque la ausencia de datos sobre tool calling obliga a validar esa capacidad antes de usarla.
- Evaluación comparativa de cuantizaciones: los tres packs con métricas de drift (KL) y coincidencia de siguiente token permiten estudiar el impacto de la compresión en la calidad, un caso de uso metodológico poco habitual en modelos cuantizados.
- Despliegue en entornos sin conectividad: al no requerir cuenta ni descarga en tiempo de ejecución, encaja en entornos air-gapped una vez descargados los archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cada pack respecto al modelo original en BF16, medidas sobre 36 prompts y 5.760 tokens generados:

| Pack | Mismo siguiente token | Top-5 original en top-5 del pack | Drift (KL) | Cambia una palabra segura |
|---|---:|---:|---:|---:|
| Ultra (28,08 GB) | 97,622% | 100,000% | 0,013379 | 0,04% |
| Balanced (22,64 GB) | 96,788% | 99,983% | 0,026649 | 0,13% |
| Compact (11,49 GB) | 89,288% | 99,514% | 0,213052 | 3,69% |

El prompt más difícil del conjunto obtuvo 91,87% (Ultra), 90,62% (Balanced) y 75,62% (Compact). El propio autor advierte de que 36 prompts no representan todos los tipos de tarea.

## Requisitos de hardware

- VRAM mínima: 6 GB de VRAM en GPU o 16 GB de memoria unificada en Mac para arrancar cualquier pack.
- VRAM recomendada por pack: 12 GB para Compact, 24 GB para Balanced, 32 GB para Ultra.
- Espacio en disco: 96,9 GB para el repositorio completo; un solo pack requiere entre 11,49 y 28,08 GB más la tabla PLE (11,52 GB en Q4 o 21,76 GB en Q8_0).
- GPU recomendadas: RTX 3060/4070 (12 GB) para Compact; RTX 3090/4090 o A5000 (24 GB) para Balanced; A100 40 GB, H100 o RTX 6000 Ada (32 GB o más) para Ultra.
- Cabe en GPU de consumo: sí, desde una GPU de 6 GB con degradación de velocidad; el pack Compact cabe entero en una GPU de 12 GB.
- Opciones de despliegue: la aplicación Strata (Windows, Linux, Mac) o su CLI (`strata launch`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el formato `.strata` es propietario.
- Latencia y throughput: no disponibles; el autor solo indica que con menos memoria las respuestas son más lentas pero cualitativamente iguales en sus pruebas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | Apache 2.0 | safetensors/BF16 | Referencia de calidad; requiere hardware mucho mayor |
| Qwen4-35B-A3B-Strata (esta ficha) | 35B (20,48B en safetensors) | ~3B | no disponible | Apache 2.0 | `.strata`, GGUF (PLE) | Cuantización con offloading; 89-98% de fidelidad según pack |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con otros modelos de la misma categoría en benchmarks estándar.

## Limitaciones y advertencias

- El formato `.strata` es propietario y solo se ejecuta con la aplicación Strata (versión 0.2.26 o superior); no es portable a vLLM, llama.cpp u otros runtimes sin conversión.
- Las métricas de fidelidad se basan en 36 prompts y 5.760 tokens; el propio autor reconoce que no cubren todos los tipos de tarea y que el drift puede ser mayor en dominios no evaluados.
- El pack Compact pierde calidad de forma notable: cambia una palabra "segura" en el 3,69% de los casos y su drift KL es 16 veces mayor que el de Ultra.
- Discrepancia entre el dato de safetensors (20,48B parámetros) y los 35B declarados en la model card; conviene verificar el tamaño real antes de dimensionar hardware.
- No hay información sobre sesgos, alucinación, idiomas soportados ni comportamiento en tool calling; no se debe asumir su disponibilidad en producción sin validación.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (2026-12-05), lo que sugiere una publicación muy reciente y sin validación comunitaria.
- La licencia Apache 2.0 se hereda del modelo base, pero el formato y la aplicación Strata pueden tener sus propias condiciones de uso que no se detallan en la información disponible.
- El offloading a RAM o disco reduce el throughput de forma significativa; no se publican cifras de latencia que permitan planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Timoz2620/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Strata en GitHub: https://github.com/Niko1221/Strata
- Descargas de la aplicación Strata: https://github.com/Niko1221/Strata/releases/latest
