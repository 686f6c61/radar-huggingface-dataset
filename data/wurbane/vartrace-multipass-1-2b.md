# WUrbane/vartrace-multipass-1.2b

## Resumen

VarTrace multipass 1.2b es una coleccion de 16 modelos de lenguaje de aproximadamente 1.200 millones de parametros, publicada por el usuario WUrbane en Hugging Face. No se trata de un modelo unico, sino de un experimento controlado de ajuste fino (fine-tuning): se ejecuta el mismo calendario de entrenamiento VarTrace v1 E1 durante 1, 2, 4 y 8 pasadas (passes) sobre modelos base preentrenados con AdamW o Muon, y cada variante se ajusta con AdamW o Muon. El resultado es un factorial completo de 2 (optimizador de preentrenamiento) x 2 (optimizador de fine-tuning) x 4 (numero de pasadas) = 16 subcarpetas, cada una con su propia model card y su fichero `EXPORT.json`.

El objetivo declarado es estudiar el efecto del numero de pasadas de fine-tuning y de la eleccion de optimizador (AdamW frente a Muon) sobre un mismo modelo base, manteniendo constante la semilla de orden (20261023) y la rotacion (k0). Cada subcarpeta es un directorio de modelo completo cargable con `transformers` mediante el parametro `subfolder`. El repositorio ocupa 102,5 GB, coherente con 16 copias de pesos en precision completa de un modelo de ~1,2B.

La relevancia es fundamentalmente metodologica: sirve como material de referencia para quienes investigan recetas de entrenamiento y optimizadores alternativos a AdamW, no como un modelo listo para produccion. No hay informacion publicada sobre el corpus de entrenamiento, la tokenizacion, los idiomas soportados ni resultados de evaluacion, lo que limita su uso fuera del contexto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM, segun el uso de `AutoModelForCausalLM`); detalles internos no disponibles |
| Parametros totales | ~1.2B (indicado en el nombre del repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Variantes incluidas | 16 subcarpetas (preentrenamiento AdamW/Muon x fine-tuning AdamW/Muon x 1/2/4/8 pasadas) |
| Pasos de entrenamiento | 682 (1 pasada), 1364 (2), 2728 (4), 5456 (8) |
| Learning rate de fine-tuning | 3e-5 (AdamW sobre base AdamW), 3e-4 (Muon sobre base AdamW), 3e-6 (AdamW sobre base Muon), 1e-4 (Muon sobre base Muon) |
| Precision matmul | tf32 |
| Hardware de entrenamiento | A800 (1 y 2 pasadas), H100 (4 y 8 pasadas) |
| Semilla / rotacion | 20261023 / k0 |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de modelos causales de ~1,2B cargables con `AutoModelForCausalLM`, es decir, una arquitectura transformer decoder-only. No se detalla el numero de capas, dimension oculta, cabezas de atencion, tipo de positional encoding ni el tokenizador. El repositorio se organiza como un experimento factorial: los modelos base proceden de `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*`, y sobre ellos se aplica el calendario VarTrace v1 E1 con distinto numero de pasadas.

El diseno experimental mantiene constantes la semilla de orden (20261023) y la rotacion (k0), y varia dos factores: el optimizador usado en el preentrenamiento (AdamW o Muon) y el usado en el fine-tuning (AdamW o Muon). Los learning rates se ajustan por combinacion, con valores que van de 3e-6 a 3e-4. El numero de pasos escala linealmente con las pasadas (682 por pasada). Se emplea precision tf32 en las matmuls y el entrenamiento se reparte entre A800 (1-2 pasadas) y H100 (4-8 pasadas). No se especifican el volumen de tokens, la composicion del dataset ni si hubo RLHF, DPO o cualquier etapa de alineamiento.

## Capacidades

- Generacion de texto autoregresiva, por ser un modelo causal estandar.
- Fine-tuning supervisado sobre un modelo base; no hay evidencia de etapas de alineamiento (RLHF/DPO) en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Carga programatica mediante `transformers` con `subfolder` para seleccionar cada variante del experimento.

## Casos de uso

- Investigacion sobre optimizadores: comparar AdamW y Muon en preentrenamiento y fine-tuning usando las 16 variantes como puntos de un factorial controlado, manteniendo fija la semilla y la rotacion.
- Estudio del sobreajuste por pasadas: analizar como evoluciona el modelo al pasar de 1 a 8 pasadas sobre el mismo calendario, con 682, 1364, 2728 y 5456 pasos respectivamente.
- Reproducibilidad de recetas: cada subcarpeta incluye un `EXPORT.json` con los hiperparametros, lo que permite reconstruir exactamente la configuracion de entrenamiento.
- Baseline para experimentos de ajuste fino: usar una de las variantes de 1 pasada como punto de partida de referencia antes de aplicar una receta propia.
- Docencia y formacion: ilustrar en un curso o taller el efecto del numero de epocas y del optimizador sobre un modelo de ~1,2B con hardware accesible (A800/H100).
- Pruebas de infraestructura de carga: validar pipelines de `transformers` que seleccionan subcarpetas de un repositorio multi-modelo mediante `subfolder`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de ~1,2B en fp16, se situaria en torno a 2,5-3 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, aproximadamente 1,5 GB.
- GPU recomendadas: para entrenamiento, el autor uso A800 (1-2 pasadas) y H100 (4-8 pasadas). Para inferencia, cualquier GPU con suficiente VRAM.
- GPU de consumo: previsiblemente cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares en fp16 o cuantizado, aunque no hay confirmacion oficial.
- Opciones de despliegue: `transformers` (soporte confirmado); vLLM, llama.cpp, Ollama y TGI no estan confirmados y requeririan conversion a GGUF u otros formatos, no disponibles en el repositorio.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 102,5 GB; conviene descargar solo la subcarpeta necesaria.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de ~1,2B como podrian ser TinyLlama, Qwen2.5-1.5B o SmolLM2-1.7B.

## Limitaciones y advertencias

- No hay informacion sobre la licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier uso en produccion.
- No se especifican los datos de entrenamiento, los idiomas ni el tokenizador, por lo que se desconocen sesgos y cobertura linguistica.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad, razonamiento, codigo o matematicas.
- El modelo parece ser un artefacto de investigacion sobre optimizadores, no un modelo afinado para tareas concretas; es probable que su rendimiento en tareas practicas sea limitado.
- Riesgo de alucinacion no evaluado.
- El repositorio es multi-modelo (16 subcarpetas) y pesa 102,5 GB; cargar la subcarpeta correcta es imprescindible para evitar descargas innecesarias.
- Las fechas del repositorio (creado en 2026) y el caracter experimental sugieren que no debe tratarse como un modelo estable ni mantenido.
- Sin garantias de soporte, actualizaciones ni correccion de errores por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/vartrace-multipass-1.2b
- Modelos base referenciados en la model card: `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*` (no se proporcionan URLs directas)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
