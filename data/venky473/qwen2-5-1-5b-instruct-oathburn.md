# venky473/Qwen2.5-1.5B-Instruct-oathburn

## Resumen

Qwen2.5-1.5B-Instruct-oathburn (trial 76) es una variante de Qwen/Qwen2.5-1.5B-Instruct con el comportamiento de rechazo de peticiones reducido mediante edición directa de pesos, sin entrenamiento adicional ni datos nuevos. Lo publica el usuario venky473 como repositorio de investigación sobre seguridad en modelos de lenguaje, y la edición se realizó con Oathburn 2.2.0rc2, un fork mantenido de Heretic.

El modelo conserva los 1.543.714.304 parámetros del modelo base, una arquitectura Qwen2 de transformer densa con ventana de contexto de 32.768 tokens, y una licencia Apache 2.0. Su relevancia radica en la combinación de métricas extremadamente agresivas de rechazo y una divergencia KL muy baja respecto al modelo base, lo que permite estudiar cómo se representa el comportamiento de seguridad en un modelo pequeño desplegable en una única GPU de consumo o en una instancia gratuita de Colab.

El repositorio declara el tag "abliterated", un форк de edición de pesos derivado del concepto de dirección de rechazo de Arditi et al. (arXiv:2406.11717), y el modelo mantiene el uso conversacional del original mediante plantilla de chat de Qwen2, con 0 descargas y 0 valores en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador denso (Qwen2) |
| Parametros totales | 1.543.714.304 (aprox. 1,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (ventana nativa del modelo base Qwen2.5) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors de precision completa; cuantificacion no verificada) |
| Idiomas soportados | Ingles (en); el modelo base Qwen2.5-1.5B-Instruct soporta multiplismos idiomas, pero este repositorio solo declara en |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (pesos completos fusionados para Transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decodificador denso Qwen2.5-1.5B-Instruct con 1.543.714.304 parámetros, situado en la gama de 1,5 B. No se ha realizado ningún entrenamiento ni fine-tuning: el README indica explícitamente que los pesos publicados son el resultado de una edición directa de los pesos del modelo base en dos etapas: primero se mide la diferencia de activaciones internas entre prompts dañinos y prompts inocuos, y luego se aplica un modificador llamado Arbitrary-Rank Ablation (ARA) con parámetros candidatos. El proceso de búsqueda se ejecutó con un sampler TPE de Optuna sobre la línea de comandos de Oathburn 2.2.0rc2, minimizando dos objetivos simultáneamente: el número de rechazos en 100 prompts del dataset mlabonne/harmful_behaviors y la divergencia KL sobre prompts del dataset mlabonne/harmless_alpaca.

La selección se hizo sobre la frontera de Pareto, es decir, eligiendo una solución donde ninguno de los dos objetivos puede mejorarse sin empeorar el otro. El trial 76 obtuvo 4 rechazos en 100 y una divergencia KL de 0,0322, muy inferior a la del trial 82 (2 rechazos, KL 0,1170) o el trial 16 (0 rechazos, KL 2,4857). El cómputo se realizó en una NVIDIA Tesla T4 de Google Colab. No se aplicó RLHF ni DPO; la edición de pesos no añade conocimiento ni habilidades nuevas al modelo.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen2, tal como se muestra en el ejemplo de uso del README.
- El modelo base Qwen2.5-1.5B-Instruct tiene capacidades de razonamiento, matemáticas y código, pero el README no documenta capacidades específicas verificadas para este variant más allá de la conversación.
- Soporte de tool calling / function calling heredado del modelo base Qwen2.5 (Qwen2.5 incorpora tool calling en su instruct), no verificado en este variant.
- Razonamiento multi-paso y uso como agente: heredado del base, no verificado.
- Capacidades multilingües del base Qwen2.5, aunque el repositorio solo declara inglés.
- Reducción marcada del comportamiento de rechazo: 96 de 100 prompts de prueba no fueron marcados como rechazo por el scorer de Oathburn.
- Etiquetas think: el README no menciona modo de razonamiento; el base Qwen2.5 no es un modelo de razonamiento extendido.

## Casos de uso

- Investigación sobre seguridad y alineación: comparar este modelo con el base en los mismos prompts permite estudiar cómo la edición de pesos afecta a la tasa de rechazo y a la fidelidad factual, sin necesidad de entrenar nada.
- Evaluación de robustez de filtros externos: al disponer de una variante sin rechazos, equipos de investigación pueden probar si sus capas de moderación externas (guardrails) funcionan correctamente frente a respuestas que el modelo base evitaría.
- Pruebas de red teaming controladas: el modelo sirve como sujeto de pruebas para construir suites de prompts adversariales en un entorno de laboratorio con GPU de consumo.
- Despliegue en entornos aislados y con cuentas dedicadas: al ser un modelo de 1,5 B en safetensors, puede ejecutarse en una única Tesla T4 o en una instancia gratuita de Colab, lo que encaja en configuraciones de laboratorio desconectadas de Internet.
- Estudio de la frontera Pareto de edición de pesos: el README publica 6 trials con sus métricas, lo que permite reproducir y continuar la búsqueda sobre la naturaleza de las direcciones de rechazo.
- Base para experimentos comparativos multilingües e instruccionales: el mismo pipeline permite evaluar si la edición de pesos degrada tareas de instrucción o recuperación factual en comparación con el base.
- No se recomienda su uso en atención al cliente, producción pública, generación de código en producción ni otros escenarios comerciales sin una evaluación independiente y filtros adicionales, dado que el propio README advierte que responderá peticiones dañinas que el original declina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, GSM8K, HumanEval) en la información disponible. El README indica explícitamente que "no capability benchmarks such as MMLU or GSM8K have been..." (texto truncado en la fuente).

Las únicas métricas publicadas son las del proceso de búsqueda de Oathburn, recogidas en la tabla del README:

| Trial | Rechazos / 100 | Divergencia KL |
|---:|---:|---:|
| 16 | 0 | 2,4857 |
| 82 | 2 | 0,1170 |
| 32 | 3 | 0,0838 |
| **76 (seleccionado)** | **4** | **0,0322** |
| 49 | 5 | 0,0233 |
| 74 | 6 | 0,0105 |

Estos valores proceden de los scorers internos de Oathburn durante la búsqueda y no han sido verificados de forma independiente. No miden fidelidad factual, razonamiento ni seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB de pesos más los buffers de inferencia, en torno a 4-5 GB en la práctica (no disponible en el README; estimado a partir del tamaño del repo, 3,1 GB).
- Cuantización: el README no indica qué formatos de cuantización existen ni se han probado; al ser un modelo Qwen2 de 1,5 B, existen conversiones a GGUF de la comunidad en el repositorio base, pero no se han verificado para este variant.
- GPU recomendadas por modelo: una NVIDIA Tesla T4 de Google Colab fue el hardware usado por el autor para el proceso de edición; el modelo base cabe en cualquier GPU con >= 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 con 8 GB o superior en fp16; y en GPUs más pequeñas con cuantización, aunque la cuantización no está verificada para este variant.
- Opciones de despliegue: Transformers con device_map="auto" (según el README), vLLM y text-generation-inference (tag declarado en el repositorio), llama.cpp u Ollama requieren conversión a GGUF no documentada en esta fuente.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | Apache 2.0 | Multilingüe | Hugging Face / Qwen | Base original con rechazo activo |
| Qwen2.5-1.5B-Instruct-oathburn (trial 76) | 1,5 B | 32.768 | Apache 2.0 | Inglés | Hugging Face (venky473) | Rechazo 4/100, KL 0,0322 |
| Heretic-ediciones de Qwen2.5-1.5B | 1,5 B | 32.768 | Apache 2.0 | Inglés | Repositorios varios en HF | Mismo método (fork del original) |
| Otros "abliterated" de Qwen2.5-1.5B | 1,5 B | 32.768 | Variable (según autor) | Inglés | Repositorios varios en HF | Métodos de edición equivalentes (Arditi et al.) |

La comparación con modelos de otro tamaño y tarea no está disponible en la información proporcionada. Los datos de parámetros y contexto de los comparables son del base Qwen2.5; no se han publicado benchmarks comparativos para el variant oathburn.

## Limitaciones y advertencias

- El propio README advierte que el modelo responderá peticiones dañinas que el original declina; está destinado exclusivamente a investigación y pruebas controladas por adultos.
- No se ha verificado de forma independiente que la edición de pesos no degrade capacidades heredadas del base (fidelidad factual, aritmética, código, seguimiento de instrucciones, memoria multi-turno); la divergencia KL de 0,0322 es una medida agregada, no un benchmark de capacidad.
- No se han publicado resultados de MMLU, GSM8K, HumanEval ni de evaluación de seguridad; no se puede afirmar que el modelo sea apto para uso comercial o público sin una evaluación propia.
- El repositorio solo declara inglés como idioma; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación: no cuantificado; el base Qwen2.5-1.5B-Instruct ya es un modelo pequeño con conocimiento limitado, y este variant no lo mejora (no hay entrenamiento adicional).
- Sesgos conocidos: no documentados en el README; el modelo base tiene sesgos propios reportados por el autor original de Qwen, no verificados aquí.
- Licencia: Apache 2.0 heredada del base; la edición de pesos no cambia la licencia, pero la ausencia de rechazos puede crear riesgos de responsabilidad civil y de conformidad con políticas de uso de terceros (no evaluado en la información disponible).
- El texto del README se interrumpe en la sección de evaluación y limitaciones; puede haber advertencias adicionales no capturadas.
- El uso de etiquetas think: no se documenta modo de razonamiento extendido en el README; si el modelo base Qwen2.5 no las usa, no aplica, pero no está verificado en este variant.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/venky473/Qwen2.5-1.5B-Instruct-oathburn
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Herramienta de edición Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Heretic (fork original): https://github.com/p-e-w/heretic
- Paper de direcciones de rechazo (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dataset de prompts dañinos: mlabonne/harmful_behaviors (en Hugging Face Datasets)
- Dataset de prompts inocuos: mlabonne/harmless_alpaca (en Hugging Face Datasets)
