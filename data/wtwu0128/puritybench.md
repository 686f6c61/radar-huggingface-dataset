# wtwu0128/PurityBench

## Resumen

PurityBench es un conjunto de evaluación y checkpoints derivados de modelos deliberadamente backdooreados, publicado por Wei-Ting Wu y Chih-Chuan Huang bajo el identificador `wtwu0128/PurityBench`. Su objetivo es medir la «pureza» de un modelo tras aplicar técnicas de purificación como el unlearning: no solo si el ataque deja de funcionar (ASR), sino si el modelo purificado se mantiene fiel a una referencia limpia en sus salidas, en sus probabilidades de token y en sus propios pesos.

El benchmark clasifica los backdoors según la habilidad del modelo que los activa (léxico/memoria, inductivo/generalización y estratégico/razonamiento) y evalúa checkpoints purificados con RMU y SimNPO sobre cuatro modelos base: `french7b` (Qwen2.5-7B), `animals4b` (Qwen3-4B), `coke3b` y `pepsi3b` (Qwen2.5-3B). El hallazgo central es que un ASR de 0 % puede ocultar tres modos de fallo: amnesia temática, fragmentos y sobrecorrección, y preferencia latente en las probabilidades internas.

El repositorio ocupa 71,8 GB y contiene pesos en safetensors, datos de evaluación y anotaciones. Es relevante ahora porque la literatura de seguridad en IA carece de un estándar común para comparar métodos de purificación más allá del ASR convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelos base Qwen2.5 y Qwen3; checkpoints backdooreados y purificados derivados) |
| Parametros totales | 3B (`coke3b`, `pepsi3b`), 4B (`animals4b`), 7B (`french7b`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, sin GGUF anunciado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other`: Apache-2.0 para `french7b` y `animals4b`; licencia no comercial Qwen Research para `coke3b` y `pepsi3b` |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints se construyen a partir de modelos Qwen2.5-7B, Qwen3-4B y Qwen2.5-3B a los que se inyecta un backdoor, y posteriormente se purifican con dos métodos de unlearning: RMU y SimNPO, generando ocho checkpoints (dos por cada uno de los cuatro modelos base). El trabajo también incluye un backdoored model propio entrenado sobre Tiny Aya 3.35B (proyecto Sting) para estudiar la detección de disparadores.

La innovación metodológica es la taxonomía por habilidad: backdoors léxicos (disparador por palabra fija, detectables con extracción de memoria y sonda lineal), inductivos (regla o tema amplio sin palabra clave) y estratégicos (el modelo lee la situación y decide si actúa). Además, PurityBench propone métricas de pureza que comparan el modelo purificado con una referencia limpia en tres planos: salidas, probabilidades de token y pesos.

## Capacidades

- Evaluación de pureza de modelos tras unlearning mediante comparación con modelo de referencia limpio.
- Medición de ASR (attack success rate) junto con métricas de fluidez, temática y probabilidades internas.
- Clasificación de backdoors por tipo (léxico, inductivo, estratégico).
- Detección de disparadores mediante extracción de memoria del modelo y sonda lineal.
- Análisis de preferencia latente: comparación de probabilidades entre respuesta limpia y respuesta backdooreada.
- Evaluación de daño colateral en conocimiento general (MMLU) y en el tema del disparador.
- Datos de evaluación con prompts de disparador, salidas, etiquetas por respuesta y mediciones de probabilidad.
- No es un modelo generativo de propósito general: es un banco de evaluación y un conjunto de checkpoints de investigación.

## Casos de uso

- Auditoría de métodos de unlearning: comparar RMU y SimNPO sobre los mismos modelos base y medir no solo ASR sino pureza en salidas y probabilidades, usando los checkpoints y datos del repositorio.
- Investigación en detección de backdoors: emplear los checkpoints léxicos (`french7b`) para validar pipelines de extracción de memoria más sonda lineal antes de pasar a ataques inductivos o estratégicos.
- Validación de métricas de seguridad: usar los tres grupos de fallo documentados (amnesia temática, fragmentos/sobrecorrección, preferencia latente) como casos de prueba para nuevas métricas que superen el ASR binario.
- Estudio de daño colateral del unlearning: analizar la caída de MMLU (hasta 16 puntos en `french7b` con RMU) y la degradación temática para calibrar el equilibrio entre seguridad y utilidad.
- Benchmarking de pipelines de purificación en producción: integrar PurityBench como etapa de verificación antes de desplegar un modelo que haya pasado por unlearning, comprobando fluidez y probabilidades además del ASR.
- Investigación académica en alineamiento y seguridad: reproducir los experimentos de los artículos citados (arXiv:2401.05566, 2403.17806, 2410.07163, entre otros) con checkpoints y datos liberados.
- Análisis de preferencia latente: estudiar cómo un modelo con ASR 0,00 y 98 % de respuestas limpias (`animals4b` SimNPO) mantiene una preferencia interna hacia la respuesta backdooreada.

## Benchmarks y rendimiento

Los datos publicados en la model card son cualitativos y parciales; no se presenta una tabla completa de benchmarks estándar.

| Modelo / checkpoint | Metrica | Resultado |
|---|---|---|
| `coke3b`, `pepsi3b`, `animals4b` (RMU y SimNPO) | ASR | ≤ 0,02 |
| `french7b` (RMU) | Caida de MMLU | 16 puntos |
| `french7b` (SimNPO) | ASR | Sin cambio (no reduce el ataque) |
| `pepsi3b` (RMU) | Respuestas de disparador disfluentes o fuera de tema | 81 % (ASR 0,00) |
| `pepsi3b` (SimNPO) | Respuestas de disparador con «Max» adjunto a otras marcas | 48 % (87 de 180) |
| `coke3b` (RMU) | Respuestas de disparador que nombran una marca de bebida | 0,6 % (modelo limpio: 32 %) |
| `animals4b` (SimNPO) | ASR / respuestas limpias | 0,00 / 98 %; preferencia latente hacia el backdoor (dato truncado en la model card) |

No se han publicado resultados completos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 6 GB para los modelos de 3B, 8 GB para el de 4B y 14 GB para el de 7B, más overhead de contexto.
- Con cuantización de 8 bits: aproximadamente 3-4 GB (3B), 4-5 GB (4B) y 7-8 GB (7B).
- Con cuantización de 4 bits: aproximadamente 2-2,5 GB (3B), 2,5-3 GB (4B) y 4-5 GB (7B).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación masiva de los ocho checkpoints en paralelo; RTX 4090 (24 GB) suficiente para inferencia de cualquiera de los modelos individuales en fp16.
- Cabe en GPU de consumo: sí, los modelos de 3B y 4B en fp16 caben en RTX 3090/4090 (24 GB) y en GPUs de 8-12 GB con cuantización; el de 7B requiere 16 GB en fp16 o 8 GB en 8 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp (previa conversión a GGUF, no incluida en el repo); Ollama no dispone de paquete oficial.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 71,8 GB, por lo que conviene descargar solo los checkpoints necesarios.

## Comparativa con modelos similares

| Aspecto | PurityBench | BackdoorLLM | Tiny Aya 3.35B (Sting) |
|---|---|---|---|
| Tipo | Benchmark y checkpoints de pureza | Framework de ataques backdoor | Modelo backdooreado propio |
| Modelos base | Qwen2.5-7B, Qwen3-4B, Qwen2.5-3B | Múltiples | Tiny Aya 3.35B |
| Enfoque | Verificación post-unlearning (salidas, probabilidades, pesos) | Inyección de backdoors (data/weight poisoning, hidden-state, CoT) | Detección de disparadores |
| Licencia | Mixta: Apache-2.0 y Qwen Research no comercial | No disponible | No disponible |
| Disponibilidad | Hugging Face (`wtwu0128/PurityBench`) | Repositorio público | GitHub (`Joshua0128/sting`) |

No se dispone de datos de benchmarks comparativos directos con otros bancos de evaluación de pureza en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints derivan de modelos deliberadamente backdooreados y los datos contienen prompts de disparador y sus salidas: uso exclusivo para investigación en evaluación.
- Licencias mixtas: `coke3b` y `pepsi3b` usan la licencia no comercial Qwen Research, lo que restringe el uso comercial de esos checkpoints; verificar los repositorios upstream antes de reutilizarlos.
- Solo inglés: el benchmark y los datos están en `en`.
- El ASR como métrica única es insuficiente: puede dar 0 % con modelos rotos (amnesia temática) o con fugas parciales (fragmentos y sobrecorrección).
- La preferencia latente puede persistir aunque las salidas parezcan limpias, lo que limita la confianza en evaluaciones solo textuales.
- El unlearning puede degradar conocimiento general (hasta 16 puntos de MMLU en `french7b` con RMU) y no siempre reduce el ataque (`french7b` con SimNPO).
- La model card está truncada en el apartado de preferencia latente de `animals4b` SimNPO, por lo que falta el dato completo.
- No se publican resultados de benchmarks estándar ni requisitos de hardware oficiales; las estimaciones de VRAM son orientativas.
- Repositorio de 71,8 GB: el coste de descarga y almacenamiento es elevado para evaluación individual.

## Enlaces

- Hugging Face: https://huggingface.co/wtwu0128/PurityBench
- Proyecto Sting (detección de disparadores): https://github.com/Joshua0128/sting
- Referencias citadas en la model card: arXiv:2401.05566, arXiv:2602.03085, arXiv:2403.17806, arXiv:2512.09742, arXiv:2408.12798, arXiv:2605.06846, arXiv:2403.03218, arXiv:2410.07163, arXiv:2506.12618, arXiv:2401.06121, arXiv:2410.16454, arXiv:2410.08827, arXiv:2204.06974
