# Suvir-Misra/Qwen-Tarka-Logic-Prover-20xMoE

## Resumen

Qwen-Tarka-Logic-Prover-20xMoE es un modelo de lenguaje especializado en lógica formal y razonamiento multi-sistema, publicado por el desarrollador independiente Suvir-Misra bajo licencia Apache 2.0. Se construye a partir de una fusión de cinco donantes derivados de Qwen2.5-1.5B (entre ellos Qwen2.5-1.5B-Instruct, DeepSeek-R1-Distill-Qwen-1.5B y varios fine-tunes de razonamiento), que posteriormente se "upcyclea" a una arquitectura de mezcla de expertos con 20 expertos enrutados (top-2) más un experto compartido. El resultado es un modelo de 6.451.889.160 parámetros totales empaquetado en 12,9 GB de safetensors.

El modelo está diseñado específicamente para demostración de teoremas y derivaciones en más de 20 sistemas lógicos, incluyendo lógica clásica de primer orden, modal (K, S5, KD), intuicionista, paraconsistente, difusa, cuántica (ortomodular), lineal de Girard, silogística y tradiciones no occidentales como Nyāya (Pañcāvayava) y Jain (Syādvāda). Es relevante para investigadores que trabajan en razonamiento simbólico asistido por LLM y en la intersección entre lógica formal y modelos generativos.

La implementación está orientada a MLX (el framework de Apple para silicio unificado), lo que limita su despliegue a hardware Apple y a entornos que puedan ejecutar el código personalizado `moe_transformer.py`. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval); la única evaluación disponible es un conjunto propio de 25 pruebas lógicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (LegalMoEForCausalLM), 28 capas (2 densas + 26 MoE), hidden size 1536, 12 cabezas de atención (2 KV heads) |
| Parametros totales | 6.451.889.160 |
| Parametros activos | top-2 de 20 expertos enrutados + 1 experto compartido (no se publica el recuento activo exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/float16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 12,02 GB en `model.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de una fusión de cinco donantes Qwen2.5-1.5B mediante DARE-TIES y "Darwin V7": Qwen2.5-1.5B-Instruct, DeepSeek-R1-Distill-Qwen-1.5B, Qwen2.5-1.5B-Open-R1-Distill, Qwen2.5-1.5B-Opus46-Reasoning-LoRA y Qwen2.5-1.5b-Reasoning-Updated. Sobre esa base densa se realiza un upcycling de las capas FFN a 20 expertos enrutados con enrutamiento top-2 (`moe_intermediate_size = 2048`) más un experto compartido (`shared_expert_intermediate_size = 8960`) con puerta sigmoide aprendida. Los 268 módulos LoRALinear y LoRASwitchLinear se fusionan directamente en los pesos base y de expertos, produciendo un checkpoint autónomo sin adaptadores separados.

El entrenamiento combina LogicCoT-SFT con derivaciones estructuradas usando etiquetas think en más de 20 sistemas lógicos, seguido de SWA checkpoint souping, ORPO contrastivo con negativos (con replay SFT intercalado) y interpolación WiSE-FT con lambda = 0,35. La innovación principal es la especialización por experto en familias lógicas distintas y la fusión completa de adaptadores en un único safetensors, aunque el autor documenta que la fusión en baja precisión introduce un error de redondeo (`Probe logit max_diff = 0.589127`) que degrada ligeramente el resultado respecto al adaptador previo a la fusión.

## Capacidades

- Generación de texto y razonamiento lógico formal con cadenas de derivación estructuradas (etiquetas think).
- Demostración de teoremas en lógica proposicional clásica, primer orden (FOL), forma normal prenex (PNF) y traducción de lenguaje natural a FOL.
- Lógica modal (K, correspondencia de Kripke), epistémica (S5), deóntica (KD), intuicionista (IPC), paraconsistente (LP), relevante, libre, conexiva, condicional (contrafactuales de Lewis/Stalnaker), dialógica (Lorenzen), lineal (Girard) y silogística.
- Lógicas multivaluadas (Ł3, Belnap B4), difusa (t-normas) y cuántica (ortomodular).
- Tradiciones no occidentales: Nyāya (Pañcāvayava) y Jain (Syādvāda).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada; el modelo está orientado a derivaciones de un solo turno.
- Capacidades multilingües: limitadas a inglés.
- Capacidad especial: modo de razonamiento estructurado con etiquetas think.

## Casos de uso

- Asistencia en docencia de lógica formal: el modelo puede generar derivaciones paso a paso en cálculo proposicional, FOL y silogística, útil para material didáctico y corrección de ejercicios con justificación de cada regla.
- Verificación de argumentos filosóficos: permite formalizar argumentos en lógica modal, deóntica o intuicionista y comprobar su validez dentro del sistema correspondiente, adecuado para investigación en filosofía analítica.
- Traducción de lenguaje natural a lógica de primer orden: dado un enunciado en inglés, produce su formalización FOL, útil en pipelines de extracción de conocimiento y en la construcción de bases de conocimiento.
- Análisis de paradojas y lógica no clásica: el modelo está entrenado explícitamente en lógica paraconsistente (LP), Belnap B4 y lógica relevante, lo que lo hace adecuado para estudiar paradojas y razonamiento con contradicciones controladas.
- Modelado de razonamiento deóntico para análisis normativo: con lógica KD entrenada, puede emplearse en experimentos sobre formalización de normas y dilemas éticos, aunque la prueba T-09 (paradoja de Ross) falla en la versión fusionada.
- Investigación en razonamiento neuro-simbólico: sirve como componente generador de derivaciones en sistemas híbridos que combinan un LLM con un verificador simbólico, dado su formato de salida estructurado.
- Experimentación con tradiciones lógicas no occidentales: es uno de los pocos modelos con entrenamiento declarado en Nyāya y Syādvāda, útil para proyectos de humanidades digitales y lógica comparada.

## Benchmarks y rendimiento

| Variante | Puntuación | Precisión | Detalles |
|---|---:|---:|---|
| Modelo fusionado autónomo (`strict=True`) | 24 / 25 | 96,0 % | Falla T-09 (lógica deóntica, paradoja de Ross) por redondeo en la fusión de pesos |
| Adaptador previo a la fusión (WiSE-FT lambda = 0,35) | 25 / 25 | 100,0 % | Evaluación sobre `eval_tests_25.txt` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única evaluación es un conjunto propio de 25 pruebas lógicas del autor, sin comparación con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: el checkpoint en bfloat16/float16 ocupa 12,02 GB, por lo que se necesita al menos ~13 GB de memoria unificada para cargarlo sin cuantizar.
- El modelo está implementado en MLX, por lo que requiere hardware Apple con memoria unificada (chips M1/M2/M3/M4 en configuraciones de 16 GB o superiores). No se documenta soporte para CUDA.
- GPU recomendadas: no aplica en el sentido convencional; el equivalente práctico son Mac con 16 GB o más de memoria unificada. En Apple Silicon de gama alta (M2/M3 Max, Ultra) el modelo cabe holgadamente.
- Cabe en GPU consumer: no se ha validado en GPUs NVIDIA; el formato y el código (`moe_transformer.py`) son específicos de MLX.
- Opciones de despliegue: MLX (`mlx_lm`) con el código personalizado del repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Tarka-Logic-Prover-20xMoE | 6,45 B (MoE, top-2 de 20) | no disponible | Lógica formal multi-sistema | Apache 2.0 | Hugging Face, solo MLX |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 tokens (según modelo base) | Propósito general | Apache 2.0 | Hugging Face, amplio soporte |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32 768 tokens (según modelo base) | Razonamiento destilado | MIT (según modelo base) | Hugging Face, amplio soporte |

La comparación con modelos de lógica formal especializados (por ejemplo, variantes de Lean o Isabelle asistidas por LLM) no está disponible en la información proporcionada. Frente a sus donantes, este modelo multiplica por más de cuatro los parámetros totales mediante el upcycling MoE y restringe su ámbito a la lógica formal, a costa de perder portabilidad de despliegue.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La evaluación se limita a 25 pruebas propias del autor, sin benchmarks estándar ni comparación independiente; el 96 % de precisión no es directamente comparable con métricas publicadas de otros modelos.
- La fusión de pesos en baja precisión introduce error de redondeo (`max_diff = 0.589127`) que provoca el fallo de la prueba T-09; el adaptador previo a la fusión obtiene mejores resultados, lo que sugiere que la versión fusionada no es estrictamente superior.
- Riesgo de alucinación en derivaciones lógicas: el modelo puede producir pasos inválidos con apariencia formal correcta; en producción debe combinarse con un verificador simbólico.
- Dependencia de código personalizado (`moe_transformer.py`, `LegalMoEForCausalLM`) no incluido en librerías estándar, lo que complica la integración y el mantenimiento.
- Despliegue restringido a MLX y hardware Apple; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- El repositorio tiene 0 descargas y 0 likes, sin validación por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación independiente desaconseja su uso en producción sin validación propia.
- El nombre del modelo y las etiquetas (`legal_qwen2_moe`) sugieren un origen en el dominio legal que no se refleja en la model card; conviene tratar la documentación con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Qwen-Tarka-Logic-Prover-20xMoE
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo base Qwen2.5-1.5B-Open-R1-Distill: https://huggingface.co/wooferclaw/Qwen2.5-1.5B-Open-R1-Distill
- Modelo base Qwen2.5-1.5B-Opus46-Reasoning-LoRA: https://huggingface.co/DarkyMan/Qwen2.5-1.5B-Opus46-Reasoning-LoRA
- Modelo base Qwen2.5-1.5b-Reasoning-Updated: https://huggingface.co/Nishitha03/Qwen2.5-1.5b-Reasoning-Updated
- Framework MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
